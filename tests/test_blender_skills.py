"""Unit and integration tests for Blender Skills Studio (Antigravity + WorkBuddy + Innovation Pack)."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import blender_skills_cli as cli  # noqa: E402


class BlenderSkillsStudioTests(unittest.TestCase):
    def _run_cli(self, argv: list[str]) -> tuple[int, str, str]:
        out_buf = io.StringIO()
        err_buf = io.StringIO()
        with redirect_stdout(out_buf), redirect_stderr(err_buf):
            code = cli.main(["--repo-root", str(REPO_ROOT), *argv])
        return code, out_buf.getvalue(), err_buf.getvalue()

    def test_validate_repository_passes(self) -> None:
        report = cli.validate_repo(REPO_ROOT)
        self.assertTrue(report["passed"], f"Validation errors: {report['errors']}")
        self.assertEqual(report["counts"]["extra"], 8)
        self.assertGreaterEqual(report["counts"]["workbuddy"], 1)
        self.assertGreaterEqual(report["counts"]["validated_bpy_scripts"], 3)

    def test_antigravity_and_workbuddy_configs_valid(self) -> None:
        skills_json = json.loads((REPO_ROOT / ".agents" / "skills.json").read_text(encoding="utf-8"))
        paths = [entry["path"] for entry in skills_json["entries"]]
        self.assertIn(".claude/skills", paths)
        self.assertIn("skills-extra", paths)

        agy_plugin = json.loads(
            (REPO_ROOT / ".agents" / "plugins" / "blender-skills-pro" / "plugin.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(agy_plugin["name"], "blender-skills-pro")

        agy_mcp = json.loads(
            (REPO_ROOT / ".agents" / "plugins" / "blender-skills-pro" / "mcp_config.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertIn("blender", agy_mcp["mcpServers"])

        wb_mcp = json.loads((REPO_ROOT / ".workbuddy" / "mcp.json").read_text(encoding="utf-8"))
        self.assertIn("blender", wb_mcp["mcpServers"])

        wb_settings = json.loads(
            (REPO_ROOT / ".workbuddy" / "settings.json").read_text(encoding="utf-8")
        )
        self.assertEqual(wb_settings["skills"]["entrySkill"], "blender-studio-router")

    def test_bilingual_routing_chinese_and_english(self) -> None:
        skills = cli.discover_skills(REPO_ROOT)

        zh_guofeng = cli.route_prompt("做一个新中式青绿山水凉亭，并导出Three.js网页轻量化模型", skills)
        top_names = [m["name"] for m in zh_guofeng["matches"]]
        self.assertIn("guofeng-ink-3d", top_names)
        self.assertIn("web3d-threejs-babylon", top_names)
        self.assertTrue(any("web3d" in cmd for cmd in zh_guofeng["recommended_scripts"]))

        en_print = cli.route_prompt("Prepare a watertight STL for 3D printing with 1.5mm wall thickness", skills)
        self.assertEqual(en_print["matches"][0]["name"], "3d-printing-prep")
        self.assertTrue(any("3dprint" in cmd for cmd in en_print["recommended_scripts"]))

        zh_packshot = cli.route_prompt("搭建香水瓶电商棚拍转盘渲染", skills)
        self.assertEqual(zh_packshot["matches"][0]["name"], "product-packshot-studio")
        self.assertTrue(any("turntable_studio.py" in cmd for cmd in zh_packshot["recommended_scripts"]))

    def test_install_antigravity_and_workbuddy_to_temp_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_dir = Path(tmp).resolve()

            agy_report = cli.install_host(
                REPO_ROOT,
                "antigravity",
                scope="project",
                target=project_dir,
            )
            self.assertGreaterEqual(agy_report["installed_count"], 8)
            self.assertTrue((project_dir / ".agents" / "skills" / "guofeng-ink-3d" / "SKILL.md").is_file())
            self.assertTrue(
                (project_dir / ".agents" / "plugins" / "blender-skills-pro" / "mcp_config.json").is_file()
            )

            wb_report = cli.install_host(
                REPO_ROOT,
                "workbuddy",
                scope="project",
                target=project_dir,
            )
            self.assertGreaterEqual(wb_report["installed_count"], 9)
            self.assertTrue(
                (project_dir / ".workbuddy" / "skills" / "blender-studio-router" / "SKILL.md").is_file()
            )
            self.assertTrue((project_dir / ".workbuddy" / "mcp.json").is_file())

    def test_export_workbuddy_zip_bundle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_zip = Path(tmp).resolve() / "bundle.zip"
            report = cli.export_workbuddy_zip(REPO_ROOT, out_zip, include_upstream=True)
            self.assertTrue(out_zip.is_file())
            self.assertGreaterEqual(report["skill_count"], 9)
            with zipfile.ZipFile(out_zip, "r") as archive:
                names = set(archive.namelist())
                self.assertIn("blender-studio-router/SKILL.md", names)
                self.assertIn("guofeng-ink-3d/SKILL.md", names)
                self.assertIn("3d-printing-prep/SKILL.md", names)
                self.assertIn("mcp.json", names)
                self.assertIn("manifest.json", names)

    def test_cli_list_and_validate_subcommands(self) -> None:
        code, out, err = self._run_cli(["validate", "--json"])
        self.assertEqual(code, 0, err)
        parsed = json.loads(out)
        self.assertTrue(parsed["passed"])

        code, out, err = self._run_cli(["list", "--source", "extra", "--json"])
        self.assertEqual(code, 0, err)
        extra_skills = json.loads(out)
        self.assertEqual(len(extra_skills), 8)


if __name__ == "__main__":
    unittest.main()
