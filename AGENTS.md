# Blender Skills Studio — Universal Agent Instructions

Compatible with **Antigravity**, **WorkBuddy**, **Cursor**, **Claude Code**, **Kiro**, and **Codex**.

## Skill Locations

- `.claude/skills/` — 95 core specialist skills + shared `references/`
- `skills-extra/` — 8 new innovation skills (`guofeng-ink-3d`, `3d-printing-prep`, `product-packshot-studio`, `gaussian-splatting-gs`, `web3d-threejs-babylon`, `grease-pencil-2d3d`, `procedural-terrain-world`, `blender-batch-automation`)
- `.agents/` — Native Antigravity `skills.json` + `plugins/blender-skills-pro/` (plugin manifest, MCP config, rules)
- `.workbuddy/` — Native WorkBuddy `mcp.json`, `settings.json`, and `skills/blender-studio-router/`

## Workflow Directives

1. Use `blender-director` for multi-stage production planning, or run `python tools/blender_skills_cli.py route "<prompt>"`.
2. When a reference image is provided, complete the reference analysis in `.claude/skills/references/reference-image-match.md` before building geometry.
3. When Blender MCP (`localhost:9876`) is connected, execute directly in Blender; otherwise generate self-contained `bpy` scripts compatible with `blender -b`.
4. Always run a mesh/material/export QA check (`scripts/blender/scene_qa_audit.py` or `.claude/skills/references/validation-checklist.md`) before final delivery.
5. Validate repository integrity after edits with `python tools/blender_skills_cli.py validate`.
