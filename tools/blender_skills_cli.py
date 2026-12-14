"""Multi-host CLI manager, bilingual skill router, validator, and packager for Blender Skills Studio.

Zero external runtime dependencies (Python 3.10+ standard library only).

Subcommands:
    list                 List and filter discovered Blender skills
    route                Route an English or Chinese 3D prompt to skills and bpy scripts
    validate             Audit all SKILL.md frontmatters, host JSON configs, and bpy script syntax
    install              Install skills and MCP configs for Antigravity, WorkBuddy, Cursor, Claude, Kiro, or Codex
    export-workbuddy-zip Package a ready-to-import .zip archive for WorkBuddy Desktop
"""

from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import sys
from typing import Any, Optional, Sequence
import zipfile

REPO_ROOT = Path(__file__).resolve().parent.parent

SUPPORTED_HOSTS = ("antigravity", "workbuddy", "cursor", "claude", "codex", "kiro")

STOP_WORDS = frozenset(
    {
        "the",
        "and",
        "for",
        "with",
        "from",
        "into",
        "that",
        "this",
        "when",
        "use",
        "your",
        "using",
        "build",
        "make",
        "create",
        "asset",
        "model",
        "blender",
    }
)

# Curated bilingual (Chinese + English) routing boosts for high-precision matching.
BILINGUAL_INTENT_BOOSTS: dict[str, tuple[str, ...]] = {
    "guofeng-ink-3d": (
        "国风",
        "新中式",
        "青绿",
        "青绿山水",
        "山水",
        "水墨",
        "宋式",
        "敦煌",
        "榫卯",
        "古建",
        "凉亭",
        "宣纸",
        "guofeng",
        "shan shui",
        "shanshui",
        "ink wash",
        "celadon",
    ),
    "3d-printing-prep": (
        "3d打印",
        "打印",
        "切片",
        "壁厚",
        "流形",
        "水密",
        "悬垂",
        "支撑",
        "手办",
        "盲盒",
        "stl",
        "3mf",
        "3d print",
        "3d printing",
        "manifold",
        "watertight",
        "fdm",
        "sla",
        "resin",
        "overhang",
    ),
    "product-packshot-studio": (
        "棚拍",
        "电商",
        "产品图",
        "白底图",
        "工业渲染",
        "商业渲染",
        "香水",
        "瓶子",
        "质感",
        "转盘",
        "packshot",
        "product render",
        "cyclorama",
        "e-commerce",
        "commercial",
        "turntable",
    ),
    "gaussian-splatting-gs": (
        "高斯泼溅",
        "高斯",
        "3dgs",
        "点云",
        "实景融合",
        "gaussian",
        "splatting",
        "splat",
        "nerf",
        "ply",
    ),
    "web3d-threejs-babylon": (
        "网页3d",
        "前端3d",
        "轻量化",
        "three.js",
        "threejs",
        "babylon",
        "r3f",
        "react three fiber",
        "web3d",
        "webgl",
        "webgpu",
        "glb",
        "gltf",
        "draco",
        "ktx2",
    ),
    "grease-pencil-2d3d": (
        "三渲二",
        "蜡笔",
        "2d3d",
        "2d/3d",
        "描边",
        "蜘蛛宇宙",
        "双城之战",
        "grease pencil",
        "line art",
        "spider-verse",
        "arcane",
        "stepped animation",
    ),
    "procedural-terrain-world": (
        "地形",
        "程序化地形",
        "高度图",
        "地貌",
        "侵蚀",
        "生态散布",
        "山脉",
        "terrain",
        "heightmap",
        "dem",
        "erosion",
        "splatmap",
        "landscape",
    ),
    "blender-batch-automation": (
        "批量渲染",
        "无头",
        "自动化",
        "批量导出",
        "配色变体",
        "质检",
        "脚本",
        "batch",
        "headless",
        "blender -b",
        "automation",
        "bpy",
        "qa audit",
    ),
    "hard-surface": ("硬表面", "机械", "机甲", "科幻", "武器", "工业", "hard surface", "sci-fi", "mech", "weapon"),
    "environment-artist": ("场景", "环境", "走廊", "关卡", "模块化", "environment", "corridor", "modular"),
    "character-artist": ("角色", "人物", "人像", "character", "humanoid"),
    "creature-artist": ("怪物", "生物", "异兽", "creature", "monster"),
    "archviz": ("建筑", "室内", "家装", "archviz", "interior", "architectural"),
    "horror-style": ("恐怖", "惊悚", "阴森", "寂静岭", "horror", "creepy"),
    "anime-style": ("二次元", "动漫", "赛璐璐", "anime", "cel shade"),
    "lowpoly-style": ("低模", "低多边形", "lowpoly", "low-poly"),
    "voxel-style": ("体素", "像素块", "voxel"),
    "animation": ("动画", "动作", "走路", "animation", "walk cycle"),
    "rigging": ("绑定", "骨骼", "权重", "rigging", "armature", "skeleton"),
    "lighting": ("灯光", "打光", "布光", "氛围光", "lighting"),
    "materials": ("材质", "着色器", "pbr", "material", "shader"),
    "unity-export": ("unity",),
    "unreal-export": ("unreal", "ue5", "虚幻"),
    "godot-export": ("godot",),
}

SCRIPT_RECOMMENDATIONS: dict[str, tuple[str, ...]] = {
    "3d-printing-prep": (
        "scripts/blender/scene_qa_audit.py --require-manifold",
        "scripts/blender/batch_export_engine.py --target 3dprint",
    ),
    "product-packshot-studio": ("scripts/blender/turntable_studio.py",),
    "web3d-threejs-babylon": (
        "scripts/blender/scene_qa_audit.py --max-tris 50000",
        "scripts/blender/batch_export_engine.py --target web3d",
    ),
    "blender-batch-automation": (
        "scripts/blender/scene_qa_audit.py",
        "scripts/blender/turntable_studio.py",
        "scripts/blender/batch_export_engine.py",
    ),
    "unity-export": ("scripts/blender/batch_export_engine.py --target unity",),
    "unreal-export": ("scripts/blender/batch_export_engine.py --target unreal",),
    "godot-export": ("scripts/blender/batch_export_engine.py --target godot",),
}


@dataclass
class SkillEntry:
    """Metadata for one discovered SKILL.md."""

    name: str
    description: str
    source: str
    directory: Path
    skill_file: Path
    license: str = ""
    triggers: list[str] = field(default_factory=list)
    related_skills: list[str] = field(default_factory=list)
    role: str = ""
    version: str = ""

    def to_dict(self, relative_to: Optional[Path] = None) -> dict[str, Any]:
        rel = self.skill_file
        if relative_to is not None:
            try:
                rel = self.skill_file.relative_to(relative_to)
            except ValueError:
                pass
        return {
            "name": self.name,
            "source": self.source,
            "description": self.description,
            "license": self.license,
            "role": self.role,
            "version": self.version,
            "triggers": list(self.triggers),
            "related_skills": list(self.related_skills),
            "path": rel.as_posix(),
        }


def _unquote(raw: str) -> str:
    value = raw.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, Any], list[str]]:
    """Parse YAML frontmatter from a SKILL.md without external YAML libraries."""
    cleaned = text.lstrip("\ufeff")
    lines = cleaned.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, ["Missing opening '---' YAML frontmatter delimiter"]

    end_idx: Optional[int] = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, ["Missing closing '---' YAML frontmatter delimiter"]

    fm_lines = lines[1:end_idx]
    data: dict[str, Any] = {"metadata": {}}
    i = 0
    while i < len(fm_lines):
        line = fm_lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue

        if not line.startswith(" ") and ":" in line:
            key, rest = line.split(":", 1)
            key = key.strip()
            rest = rest.strip()
            if key == "metadata" and not rest:
                i += 1
                while i < len(fm_lines):
                    sub = fm_lines[i]
                    if sub.strip() == "" or sub.strip().startswith("#"):
                        i += 1
                        continue
                    if not sub.startswith((" ", "\t")):
                        break
                    if ":" in sub:
                        m_key, m_val = sub.strip().split(":", 1)
                        data["metadata"][m_key.strip()] = _unquote(m_val)
                    i += 1
                continue

            if rest in (">-", ">", "|-", "|"):
                block_lines: list[str] = []
                i += 1
                while i < len(fm_lines):
                    sub = fm_lines[i]
                    if sub.strip() == "":
                        block_lines.append("")
                        i += 1
                        continue
                    if not sub.startswith((" ", "\t")):
                        break
                    block_lines.append(sub.strip())
                    i += 1
                joiner = "\n" if rest.startswith("|") else " "
                data[key] = joiner.join(part for part in block_lines if part).strip()
                continue

            data[key] = _unquote(rest)
        i += 1

    return data, []


def discover_skills(repo_root: Path = REPO_ROOT) -> list[SkillEntry]:
    """Discover all skills across upstream (.claude/skills), skills-extra, and .workbuddy/skills."""
    roots = (
        ("upstream", repo_root / ".claude" / "skills", {"references"}),
        ("extra", repo_root / "skills-extra", set()),
        ("workbuddy", repo_root / ".workbuddy" / "skills", set()),
    )
    entries: list[SkillEntry] = []
    for source, base_dir, excluded in roots:
        if not base_dir.is_dir():
            continue
        for child in sorted(base_dir.iterdir(), key=lambda p: p.name.lower()):
            if not child.is_dir() or child.name in excluded:
                continue
            skill_file = child / "SKILL.md"
            if not skill_file.is_file():
                continue
            parsed, _errors = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
            meta = parsed.get("metadata", {})
            if not isinstance(meta, dict):
                meta = {}
            triggers = [t.strip() for t in str(meta.get("triggers", "")).split(",") if t.strip()]
            related = [r.strip() for r in str(meta.get("related-skills", "")).split(",") if r.strip()]
            entries.append(
                SkillEntry(
                    name=str(parsed.get("name", child.name)),
                    description=str(parsed.get("description", "")),
                    source=source,
                    directory=child,
                    skill_file=skill_file,
                    license=str(parsed.get("license", "")),
                    triggers=triggers,
                    related_skills=related,
                    role=str(meta.get("role", "")),
                    version=str(meta.get("version", "")),
                )
            )
    entries.sort(key=lambda item: (item.source, item.name))
    return entries


def validate_repo(repo_root: Path = REPO_ROOT) -> dict[str, Any]:
    """Run comprehensive integrity checks across skills, host configs, and bpy scripts."""
    errors: list[str] = []
    warnings: list[str] = []

    skill_roots = (
        ("upstream", repo_root / ".claude" / "skills", {"references"}),
        ("extra", repo_root / "skills-extra", set()),
        ("workbuddy", repo_root / ".workbuddy" / "skills", set()),
    )
    seen_specialists: dict[str, Path] = {}
    counts: dict[str, int] = {"upstream": 0, "extra": 0, "workbuddy": 0}

    for source, base_dir, excluded in skill_roots:
        if not base_dir.is_dir():
            if source in ("extra", "workbuddy"):
                errors.append(f"Missing required skill directory: {base_dir.relative_to(repo_root).as_posix()}")
            continue
        for child in sorted(base_dir.iterdir(), key=lambda p: p.name.lower()):
            if not child.is_dir() or child.name in excluded:
                continue
            skill_file = child / "SKILL.md"
            rel = child.relative_to(repo_root).as_posix()
            if not skill_file.is_file():
                errors.append(f"{rel}: missing SKILL.md")
                continue

            parsed, fm_errors = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
            if fm_errors:
                errors.extend(f"{rel}/SKILL.md: {err}" for err in fm_errors)
                continue

            name = str(parsed.get("name", "")).strip()
            description = str(parsed.get("description", "")).strip()
            if not name:
                errors.append(f"{rel}/SKILL.md: missing required 'name' field")
            elif name != child.name:
                errors.append(f"{rel}/SKILL.md: frontmatter name {name!r} != directory name {child.name!r}")
            if not description:
                errors.append(f"{rel}/SKILL.md: missing required 'description' field")

            counts[source] += 1
            if source in ("upstream", "extra") and name:
                if name in seen_specialists:
                    errors.append(
                        f"Duplicate skill name {name!r} in {rel} and "
                        f"{seen_specialists[name].relative_to(repo_root).as_posix()}"
                    )
                else:
                    seen_specialists[name] = child

    # Validate required Antigravity & WorkBuddy JSON manifests.
    required_json_files = (
        ".agents/skills.json",
        ".agents/plugins/blender-skills-pro/plugin.json",
        ".agents/plugins/blender-skills-pro/mcp_config.json",
        ".workbuddy/mcp.json",
        ".workbuddy/settings.json",
    )
    optional_json_files = (".mcp.json", "version.json", ".claude-plugin/plugin.json")

    for rel_path in required_json_files + optional_json_files:
        full_path = repo_root / rel_path
        if not full_path.exists():
            if rel_path in required_json_files:
                errors.append(f"Missing required host config: {rel_path}")
            continue
        try:
            payload = json.loads(full_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel_path}: {exc}")
            continue

        if rel_path == ".agents/skills.json":
            entries_list = payload.get("entries")
            if not isinstance(entries_list, list) or not entries_list:
                errors.append(".agents/skills.json must declare a non-empty 'entries' list")
            else:
                for entry in entries_list:
                    declared = entry.get("path", "")
                    if declared and not (repo_root / declared).exists():
                        warnings.append(f".agents/skills.json entry path not present yet: {declared}")

        if rel_path in (".agents/plugins/blender-skills-pro/mcp_config.json", ".workbuddy/mcp.json"):
            servers = payload.get("mcpServers")
            if not isinstance(servers, dict) or "blender" not in servers:
                errors.append(f"{rel_path} must declare mcpServers.blender")

    # Validate syntax of all Blender Python automation scripts.
    scripts_dir = repo_root / "scripts" / "blender"
    validated_scripts: list[str] = []
    if not scripts_dir.is_dir():
        errors.append("Missing scripts/blender/ automation directory")
    else:
        for script_path in sorted(scripts_dir.glob("*.py")):
            rel = script_path.relative_to(repo_root).as_posix()
            try:
                ast.parse(script_path.read_text(encoding="utf-8"), filename=rel)
                validated_scripts.append(rel)
            except SyntaxError as exc:
                errors.append(f"SyntaxError in {rel}: {exc}")

    return {
        "passed": len(errors) == 0,
        "counts": {
            "upstream": counts["upstream"],
            "extra": counts["extra"],
            "workbuddy": counts["workbuddy"],
            "total_specialist_skills": counts["upstream"] + counts["extra"],
            "total_skill_files": sum(counts.values()),
            "validated_bpy_scripts": len(validated_scripts),
        },
        "scripts": validated_scripts,
        "errors": errors,
        "warnings": warnings,
    }


def route_prompt(
    prompt: str,
    skills: Sequence[SkillEntry],
    *,
    top_n: int = 5,
    repo_root: Path = REPO_ROOT,
) -> dict[str, Any]:
    """Score and rank matching Blender skills and helper scripts for a Chinese or English prompt."""
    prompt_lc = prompt.lower().strip()
    ascii_tokens = {
        tok
        for tok in re.findall(r"[a-z0-9][a-z0-9\-_.+#]*", prompt_lc)
        if len(tok) >= 2 and tok not in STOP_WORDS
    }

    scored: list[tuple[int, SkillEntry, list[str]]] = []
    for skill in skills:
        if skill.source == "workbuddy":
            continue
        score = 0
        reasons: list[str] = []

        name_spaced = skill.name.replace("-", " ")
        if skill.name in prompt_lc or name_spaced in prompt_lc:
            score += 12
            reasons.append(f"direct skill match ({skill.name})")

        for kw in BILINGUAL_INTENT_BOOSTS.get(skill.name, ()):
            if kw in prompt_lc:
                score += 10
                reasons.append(f"intent:{kw}")

        for trigger in skill.triggers:
            trig_lc = trigger.lower()
            if len(trig_lc) >= 2 and trig_lc in prompt_lc:
                score += 5
                reasons.append(f"trigger:{trigger}")

        desc_lc = skill.description.lower()
        for tok in ascii_tokens:
            if tok in desc_lc:
                score += 1

        if score > 0:
            scored.append((score, skill, reasons[:5]))

    scored.sort(key=lambda item: (-item[0], 0 if item[1].source == "extra" else 1, item[1].name))
    top_matches = scored[: max(1, top_n)]

    pipeline: list[str] = []
    available_names = {s.name for s in skills}
    if "blender-director" in available_names and len(top_matches) >= 2:
        pipeline.append("blender-director")
    for _score, skill, _reasons in top_matches:
        if skill.name not in pipeline:
            pipeline.append(skill.name)

    recommended_scripts: list[str] = []
    for _score, skill, _reasons in top_matches:
        for cmd in SCRIPT_RECOMMENDATIONS.get(skill.name, ()):
            if cmd not in recommended_scripts:
                recommended_scripts.append(cmd)
    if not recommended_scripts and top_matches:
        recommended_scripts.append("scripts/blender/scene_qa_audit.py")

    return {
        "prompt": prompt,
        "recommended_pipeline": pipeline,
        "matches": [
            {
                "name": skill.name,
                "source": skill.source,
                "score": score,
                "reasons": reasons,
                "path": skill.skill_file.relative_to(repo_root).as_posix()
                if skill.skill_file.is_relative_to(repo_root)
                else str(skill.skill_file),
            }
            for score, skill, reasons in top_matches
        ],
        "recommended_scripts": recommended_scripts,
    }


def _copy_skill_dir(src: Path, dst: Path, *, dry_run: bool) -> None:
    if dry_run:
        return
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def _write_mcp_safely(src_mcp: Path, dst_mcp: Path, *, scope: str, dry_run: bool) -> tuple[Path, str]:
    target_path = dst_mcp
    note = "installed"
    if scope == "global" and dst_mcp.exists():
        target_path = dst_mcp.with_name(f"{dst_mcp.stem}.blender{dst_mcp.suffix}")
        note = "existing global MCP config preserved; wrote sidecar config"
    if not dry_run:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_mcp, target_path)
    return target_path, note


def install_host(
    repo_root: Path,
    host: str,
    *,
    scope: str = "project",
    target: Optional[Path] = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Install all Blender skills and host-specific MCP configs for a target AI host."""
    if host not in SUPPORTED_HOSTS:
        raise ValueError(f"Unsupported host {host!r}. Choose from: {', '.join(SUPPORTED_HOSTS)}")
    if scope not in ("project", "global"):
        raise ValueError("scope must be 'project' or 'global'")

    base_target = Path.home() if scope == "global" else (target.resolve() if target else Path.cwd())
    skills = discover_skills(repo_root)
    installed_skills: list[str] = []
    config_notes: list[dict[str, str]] = []

    if host == "antigravity":
        root_cfg = base_target / ".gemini" / "config" if scope == "global" else base_target / ".agents"
        skills_dst = root_cfg / "skills"
        plugin_dst = root_cfg / "plugins" / "blender-skills-pro"
        if not dry_run:
            skills_dst.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            if skill.source in ("upstream", "extra"):
                _copy_skill_dir(skill.directory, skills_dst / skill.name, dry_run=dry_run)
                installed_skills.append(skill.name)
        plugin_src = repo_root / ".agents" / "plugins" / "blender-skills-pro"
        if plugin_src.is_dir():
            _copy_skill_dir(plugin_src, plugin_dst, dry_run=dry_run)
            config_notes.append({"path": str(plugin_dst), "note": "installed native Antigravity plugin"})

    elif host == "workbuddy":
        root_cfg = base_target / ".workbuddy"
        skills_dst = root_cfg / "skills"
        if not dry_run:
            skills_dst.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            _copy_skill_dir(skill.directory, skills_dst / skill.name, dry_run=dry_run)
            installed_skills.append(skill.name)
        src_mcp = repo_root / ".workbuddy" / "mcp.json"
        if src_mcp.is_file():
            written, note = _write_mcp_safely(src_mcp, root_cfg / "mcp.json", scope=scope, dry_run=dry_run)
            config_notes.append({"path": str(written), "note": note})
        src_settings = repo_root / ".workbuddy" / "settings.json"
        if src_settings.is_file() and scope == "project":
            if not dry_run:
                shutil.copy2(src_settings, root_cfg / "settings.json")
            config_notes.append({"path": str(root_cfg / "settings.json"), "note": "installed WorkBuddy settings"})

    else:
        host_dir_map = {
            "cursor": ".cursor",
            "claude": ".claude",
            "codex": ".codex",
            "kiro": ".kiro",
        }
        root_cfg = base_target / host_dir_map[host]
        skills_dst = root_cfg / "skills"
        if not dry_run:
            skills_dst.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            if skill.source in ("upstream", "extra"):
                _copy_skill_dir(skill.directory, skills_dst / skill.name, dry_run=dry_run)
                installed_skills.append(skill.name)
        if host in ("cursor", "claude"):
            src_mcp = repo_root / ".workbuddy" / "mcp.json"
            dst_mcp = (root_cfg / "mcp.json") if host == "cursor" else (base_target / ".mcp.json")
            if src_mcp.is_file():
                written, note = _write_mcp_safely(src_mcp, dst_mcp, scope=scope, dry_run=dry_run)
                config_notes.append({"path": str(written), "note": note})

    # Copy shared upstream references if present so relative links keep working.
    refs_src = repo_root / ".claude" / "skills" / "references"
    if refs_src.is_dir():
        _copy_skill_dir(refs_src, skills_dst / "references", dry_run=dry_run)

    return {
        "host": host,
        "scope": scope,
        "dry_run": dry_run,
        "skills_destination": str(skills_dst),
        "installed_count": len(installed_skills),
        "configs": config_notes,
    }


def export_workbuddy_zip(
    repo_root: Path,
    output_zip: Path,
    *,
    include_upstream: bool = True,
) -> dict[str, Any]:
    """Create a WorkBuddy Desktop ready-to-import .zip bundle."""
    skills = discover_skills(repo_root)
    selected = [
        skill
        for skill in skills
        if include_upstream or skill.source in ("extra", "workbuddy")
    ]
    output_zip = output_zip.resolve()
    output_zip.parent.mkdir(parents=True, exist_ok=True)

    file_count = 0
    with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for skill in selected:
            for item in sorted(skill.directory.rglob("*")):
                if item.is_file():
                    arcname = f"{skill.name}/{item.relative_to(skill.directory).as_posix()}"
                    archive.write(item, arcname)
                    file_count += 1

        refs_dir = repo_root / ".claude" / "skills" / "references"
        if include_upstream and refs_dir.is_dir():
            for item in sorted(refs_dir.rglob("*")):
                if item.is_file():
                    arcname = f"references/{item.relative_to(refs_dir).as_posix()}"
                    archive.write(item, arcname)
                    file_count += 1

        wb_mcp = repo_root / ".workbuddy" / "mcp.json"
        if wb_mcp.is_file():
            archive.write(wb_mcp, "mcp.json")
            file_count += 1

        manifest = {
            "name": "blender-skills-studio-workbuddy",
            "version": "2.0.0",
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "skill_count": len(selected),
            "skills": [s.name for s in selected],
        }
        archive.writestr("manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        file_count += 1

    return {
        "archive": str(output_zip),
        "skill_count": len(selected),
        "file_count": file_count,
        "bytes": output_zip.stat().st_size,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="blender-skills-cli",
        description="Manage, route, validate, and package Blender Skills Studio across AI hosts.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=REPO_ROOT,
        help="Repository root directory (defaults to parent of tools/).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List and filter available Blender skills.")
    p_list.add_argument("--source", choices=("all", "upstream", "extra", "workbuddy"), default="all")
    p_list.add_argument("--query", default="", help="Case-insensitive substring filter.")
    p_list.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_route = sub.add_parser("route", help="Recommend skills and scripts for a 3D prompt (EN/ZH).")
    p_route.add_argument("prompt", help="Natural language description of your Blender task.")
    p_route.add_argument("--top", type=int, default=5, help="Max skills to return (default: 5).")
    p_route.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_val = sub.add_parser("validate", help="Validate SKILL.md files, JSON configs, and bpy scripts.")
    p_val.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_inst = sub.add_parser("install", help="Install skills and MCP config for a specific AI host.")
    p_inst.add_argument("--host", required=True, choices=SUPPORTED_HOSTS)
    p_inst.add_argument("--scope", choices=("project", "global"), default="project")
    p_inst.add_argument("--target", type=Path, default=None, help="Target project directory for project scope.")
    p_inst.add_argument("--dry-run", action="store_true", help="Preview installation without writing files.")
    p_inst.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_zip = sub.add_parser("export-workbuddy-zip", help="Export a WorkBuddy Desktop importable .zip bundle.")
    p_zip.add_argument("--output", type=Path, default=Path("dist/blender-skills-workbuddy.zip"))
    p_zip.add_argument(
        "--extra-only",
        action="store_true",
        help="Package only the WorkBuddy router and 8 innovation skills.",
    )
    p_zip.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    repo_root = args.repo_root.resolve()

    if args.command == "list":
        skills = discover_skills(repo_root)
        if args.source != "all":
            skills = [s for s in skills if s.source == args.source]
        if args.query:
            q = args.query.lower()
            skills = [
                s
                for s in skills
                if q in s.name.lower()
                or q in s.description.lower()
                or any(q in trig.lower() for trig in s.triggers)
            ]
        if args.as_json:
            print(json.dumps([s.to_dict(relative_to=repo_root) for s in skills], indent=2, ensure_ascii=False))
        else:
            print(f"Found {len(skills)} skill(s):")
            for s in skills:
                print(f"  [{s.source:<9}] {s.name:<30} {s.description[:72]}")
        return 0

    if args.command == "route":
        skills = discover_skills(repo_root)
        result = route_prompt(args.prompt, skills, top_n=args.top, repo_root=repo_root)
        if args.as_json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"Prompt:   {result['prompt']}")
            print(f"Pipeline: {' -> '.join(result['recommended_pipeline']) or 'blender-director'}")
            for match in result["matches"]:
                reasons = ", ".join(match["reasons"]) if match["reasons"] else "description match"
                print(f"  - {match['name']} [{match['source']}] (score={match['score']}): {reasons}")
            if result["recommended_scripts"]:
                print("Scripts:")
                for cmd in result["recommended_scripts"]:
                    print(f"  - {cmd}")
        return 0

    if args.command == "validate":
        report = validate_repo(repo_root)
        if args.as_json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            status = "PASS" if report["passed"] else "FAIL"
            counts = report["counts"]
            print(
                f"[{status}] skills={counts['total_skill_files']} "
                f"(upstream={counts['upstream']}, extra={counts['extra']}, workbuddy={counts['workbuddy']}) "
                f"bpy_scripts={counts['validated_bpy_scripts']}"
            )
            for warn in report["warnings"]:
                print(f"  WARN:  {warn}")
            for err in report["errors"]:
                print(f"  ERROR: {err}", file=sys.stderr)
        return 0 if report["passed"] else 1

    if args.command == "install":
        report = install_host(
            repo_root,
            args.host,
            scope=args.scope,
            target=args.target,
            dry_run=args.dry_run,
        )
        if args.as_json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            mode = "DRY RUN" if report["dry_run"] else "INSTALLED"
            print(
                f"[{mode}] host={report['host']} scope={report['scope']} "
                f"skills={report['installed_count']} -> {report['skills_destination']}"
            )
            for cfg in report["configs"]:
                print(f"  config: {cfg['path']} ({cfg['note']})")
        return 0

    if args.command == "export-workbuddy-zip":
        report = export_workbuddy_zip(
            repo_root,
            args.output,
            include_upstream=not args.extra_only,
        )
        if args.as_json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            print(
                f"Created WorkBuddy bundle: {report['archive']} "
                f"({report['skill_count']} skills, {report['file_count']} files, {report['bytes']} bytes)"
            )
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
