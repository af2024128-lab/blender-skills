<div align="center">

# Blender Skills Studio (v2.0)

**103 Specialized Blender AI Skills · Native Antigravity & WorkBuddy Integration · Executable `bpy` Automation Suite**

**面向 Antigravity、WorkBuddy、Cursor、Claude Code、Kiro 与 Codex 的 103 项 Blender 专业 AI 技能库 + 可执行 `bpy` 自动化脚本套件**

[![CI](https://github.com/af2024128-lab/blender-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/af2024128-lab/blender-skills/actions/workflows/validate-skills.yml)
[![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)](version.json)
[![Skills](https://img.shields.io/badge/skills-103-orange.svg)](skills-extra/)
[![Antigravity](https://img.shields.io/badge/Antigravity-native_plugin-4285F4.svg)](docs/ANTIGRAVITY_SETUP.md)
[![WorkBuddy](https://img.shields.io/badge/WorkBuddy-ready_+_zip-00A870.svg)](docs/WORKBUDDY_SETUP.md)
[![Blender MCP](https://img.shields.io/badge/Blender_MCP-integrated-blueviolet.svg)](docs/BLENDER_MCP_SETUP.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

</div>

---

## What's New in v2.0 / 2.0 核心创新升级

Expanded from the MIT-licensed [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (95 core production, genre, style, and world skills) into a **6-host, executable 3D AI studio**:

1. **Native Antigravity Support (`Antigravity` 原生插件与零复制接入)**
   - [`.agents/skills.json`](.agents/skills.json) automatically mounts all **103 skills** (`.claude/skills/` + `skills-extra/`) with zero file duplication.
   - [`.agents/plugins/blender-skills-pro/`](.agents/plugins/blender-skills-pro/) bundles `plugin.json`, `mcp_config.json`, and consolidated `rules/AGENTS.md` alongside root [`GEMINI.md`](GEMINI.md) & [`AGENTS.md`](AGENTS.md).
2. **Native WorkBuddy Support (`WorkBuddy` 原生目录 + 桌面端一键 `.zip` 技能包)**
   - Ships [`.workbuddy/mcp.json`](.workbuddy/mcp.json), [`.workbuddy/settings.json`](.workbuddy/settings.json), and the bilingual master orchestrator [`.workbuddy/skills/blender-studio-router/SKILL.md`](.workbuddy/skills/blender-studio-router/SKILL.md).
   - Export a ready-to-import WorkBuddy Desktop archive in one command: `python tools/blender_skills_cli.py export-workbuddy-zip`.
3. **8 Brand-New Production Skills (`skills-extra/` — 8 大全新原创专业技能)**
   - [`guofeng-ink-3d`](skills-extra/guofeng-ink-3d/SKILL.md) — 新中式 / 国风青绿山水、水墨着色器、书法 Line Art 与榫卯古建
   - [`3d-printing-prep`](skills-extra/3d-printing-prep/SKILL.md) — FDM/SLA/SLS 3D 打印流形修复、壁厚/悬垂检查、装配公差与毫米级 STL/3MF 导出
   - [`product-packshot-studio`](skills-extra/product-packshot-studio/SKILL.md) — 电商与工业级产品棚拍、无限背景、渐变柔光箱与玻璃/金属质感渲染
   - [`gaussian-splatting-gs`](skills-extra/gaussian-splatting-gs/SKILL.md) — 3D Gaussian Splatting (`.ply`/`.splat`) 实景对齐、阴影捕捉代理与混合渲染
   - [`web3d-threejs-babylon`](skills-extra/web3d-threejs-babylon/SKILL.md) — Three.js / Babylon.js / React Three Fiber 轻量化 glTF 2.0 + Draco 60 FPS 交付
   - [`grease-pencil-2d3d`](skills-extra/grease-pencil-2d3d/SKILL.md) — Grease Pencil 三渲二与 2D/3D 混合手绘动画（蜘蛛宇宙 / 双城之战风格）
   - [`procedural-terrain-world`](skills-extra/procedural-terrain-world/SKILL.md) — Geometry Nodes 程序化大地形、坡度/海拔 Splatmap 与 16-bit 高度图导出
   - [`blender-batch-automation`](skills-extra/blender-batch-automation/SKILL.md) — `blender -b` 无头批量渲染、配色变体矩阵与自动化质检
4. **Executable Multi-Host CLI & Production `bpy` Scripts (可执行工具链)**
   - [`tools/blender_skills_cli.py`](tools/blender_skills_cli.py) — Zero-dependency Python 3.10+ CLI for **bilingual (中文/English) prompt routing**, skill auditing, multi-host installation, and WorkBuddy `.zip` packaging.
   - [`scripts/blender/scene_qa_audit.py`](scripts/blender/scene_qa_audit.py) — Automated mesh QA (unapplied scale, n-gons, non-manifold edges, missing UVs, triangle budget JSON report).
   - [`scripts/blender/turntable_studio.py`](scripts/blender/turntable_studio.py) — Auto-framed 3-point studio lighting & multi-angle turntable renderer.
   - [`scripts/blender/batch_export_engine.py`](scripts/blender/batch_export_engine.py) — Multi-engine batch exporter (`web3d`, `unity`, `unreal`, `godot`, `3dprint`) with JSON manifest.

---

## Supported AI Hosts / 支持的 AI 客户端

| Host | Config / Entrypoint | Setup Guide |
|---|---|---|
| **Antigravity** | `.agents/skills.json` + `.agents/plugins/blender-skills-pro/` + `GEMINI.md` | [docs/ANTIGRAVITY_SETUP.md](docs/ANTIGRAVITY_SETUP.md) |
| **WorkBuddy** | `.workbuddy/mcp.json` + `.workbuddy/settings.json` + `.workbuddy/skills/blender-studio-router/` | [docs/WORKBUDDY_SETUP.md](docs/WORKBUDDY_SETUP.md) |
| **Cursor** | `.cursor/skills/` + `.cursor/mcp.json` | [QUICKSTART.md](QUICKSTART.md) |
| **Claude Code** | `.claude/skills/` + `.claude-plugin/` + `.mcp.json` | [QUICKSTART.md](QUICKSTART.md) |
| **Kiro** | Install via `blender_skills_cli.py install --host kiro` | [QUICKSTART.md](QUICKSTART.md) |
| **Codex** | `AGENTS.md` + `blender_skills_cli.py install --host codex` | [QUICKSTART.md](QUICKSTART.md) |

---

## Quick Start / 快速开始

### 1. Antigravity (Zero-Config Workspace Discovery)

```bash
git clone https://github.com/af2024128-lab/blender-skills.git
# Open directly in Antigravity — .agents/skills.json & plugin auto-load all 103 skills!

# Or install globally across all Antigravity workspaces:
python tools/blender_skills_cli.py install --host antigravity --scope global
```

### 2. WorkBuddy (CLI Install or Desktop `.zip` Import)

```bash
# Option A: Install directly into ~/.workbuddy/skills/
python tools/blender_skills_cli.py install --host workbuddy --scope global

# Option B: Package a .zip for WorkBuddy Desktop -> Skills -> 导入本地技能包
python tools/blender_skills_cli.py export-workbuddy-zip --output dist/blender-skills-workbuddy.zip
```

### 3. Smart Bilingual Skill Router (`route`)

```bash
# Chinese prompt example
python tools/blender_skills_cli.py route "做一个新中式青绿山水凉亭，并导出Three.js网页轻量化模型"

# English prompt example
python tools/blender_skills_cli.py route "Prepare a watertight STL for 3D printing with 1.5mm wall thickness"
```

### 4. Headless `bpy` Production Scripts

```bash
# Automated mesh QA audit (returns exit code 1 if non-manifold or over triangle budget)
blender -b asset.blend -P scripts/blender/scene_qa_audit.py -- --max-tris 50000 --require-manifold --out qa.json

# Auto-framed 8-angle studio turntable render
blender -b product.blend -P scripts/blender/turntable_studio.py -- --target Hero --angles 8 --out renders/

# Multi-target engine export (web3d | unity | unreal | godot | 3dprint)
blender -b scene.blend -P scripts/blender/batch_export_engine.py -- --target web3d --out dist/
```

---

## Complete Skill Catalog (103 Specialist Skills + WorkBuddy Router)

| Category | Skills |
|---|---|
| **v2.0 Innovation Pack (NEW)** | `guofeng-ink-3d`, `3d-printing-prep`, `product-packshot-studio`, `gaussian-splatting-gs`, `web3d-threejs-babylon`, `grease-pencil-2d3d`, `procedural-terrain-world`, `blender-batch-automation` |
| **Orchestration** | `blender-director`, `blender-studio-router` (WorkBuddy) |
| **Modeling (10)** | `blender-modeler`, `hard-surface`, `prop-artist`, `vehicle-artist`, `environment-artist`, `vegetation-artist`, `character-artist`, `creature-artist`, `character-archetypes`, `meshy-3d` |
| **Production (8)** | `sculpting`, `retopology`, `uv-workflow`, `materials`, `texture-workflow`, `hair-groom`, `cloth-sim`, `lookdev` |
| **Technical (9)** | `geometry-nodes`, `lighting`, `camera-cinematography`, `rendering`, `compositing`, `animation`, `rigging`, `vfx-fx`, `physics-sim` |
| **Pipeline & Export (12)** | `procedural-modeling`, `scene-assembly`, `set-dressing`, `asset-optimization`, `lod-pipeline`, `collision-proxy`, `export-pipeline`, `unity-export`, `unreal-export`, `godot-export`, `qa-review`, `archviz` |
| **Styles, Horror, Worlds, Moods & Genres (55)** | Full 55-skill creative direction library inherited from upstream — see [SKILLS_GUIDE.md](SKILLS_GUIDE.md) |

---

## Project Structure / 项目结构

```text
blender-skills/
├── .agents/                          # Native Antigravity skills.json + plugin bundle
│   ├── skills.json
│   └── plugins/blender-skills-pro/
│       ├── plugin.json
│       ├── mcp_config.json
│       └── rules/AGENTS.md
├── .workbuddy/                       # Native WorkBuddy MCP, settings & router skill
│   ├── mcp.json
│   ├── settings.json
│   └── skills/blender-studio-router/SKILL.md
├── .claude/skills/                   # 95 upstream specialist skills + shared references/
├── .cursor/                          # Cursor skills & MCP config
├── skills-extra/                     # 8 brand-new original v2.0 specialist skills
├── scripts/blender/                  # Executable bpy QA, studio turntable & batch export scripts
├── tools/blender_skills_cli.py       # Zero-dependency multi-host CLI & bilingual router
├── tests/test_blender_skills.py      # Unit & integration test suite
├── .github/workflows/validate-skills.yml
├── docs/                             # Antigravity, WorkBuddy & Blender MCP setup guides
├── GEMINI.md / AGENTS.md / CLAUDE.md
└── README.md
```

---

## Validation & Testing / 校验与测试

```bash
python tools/blender_skills_cli.py validate
python -m unittest discover -s tests -v
```

---

## Attribution & License / 致谢与协议

- **MIT License** — See [LICENSE](LICENSE).
- Core 95 specialist skills and shared reference framework originally created by [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (MIT License), inspired by [jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills).
- v2.0 Antigravity plugin, WorkBuddy integration, 8 innovation skills, bilingual CLI router, `bpy` automation scripts, and CI test suite authored by [`af2024128-lab`](https://github.com/af2024128-lab).
