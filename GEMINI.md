# Blender Skills Studio (Antigravity Workspace Rules)

This repository ships **103 specialist Blender AI skills** configured natively for **Antigravity** via `.agents/skills.json` and `.agents/plugins/blender-skills-pro/`.

## Mandatory Rules

1. **Skill Discovery**: Antigravity loads all 95 upstream skills from `.claude/skills/` and all 8 innovation skills from `skills-extra/` automatically via `.agents/skills.json`.
2. **Routing**: Start complex 3D pipelines with `blender-director` or use `python tools/blender_skills_cli.py route "<request>"` to identify the exact skill chain (supports English and Chinese prompts).
3. **Blender MCP Execution**: When the `blender` MCP server is connected, execute operations directly via MCP tools (`localhost:9876`) instead of giving manual click-by-click UI tutorials.
4. **Reusable Automation Scripts**: Use the ready-to-run Blender Python scripts in `scripts/blender/`:
   - `scripts/blender/scene_qa_audit.py` — automated mesh/UV/manifold/polycount QA audit
   - `scripts/blender/turntable_studio.py` — studio cyclorama + 3-point lighting + 360° turntable setup
   - `scripts/blender/batch_export_engine.py` — Unity / Unreal / Godot / Web3D / 3D-print batch exporter
5. **Shared Pipeline Standards**: Respect `.claude/skills/references/asset-pipeline.md`, `naming-conventions.md`, `polycount-budgets.md`, and `validation-checklist.md`.
6. **Multi-Host Sync**: After adding or updating any skill, run `python tools/blender_skills_cli.py validate` to verify frontmatter, JSON configs, and Python script syntax.
