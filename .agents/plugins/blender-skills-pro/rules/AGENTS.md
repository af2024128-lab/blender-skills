# Blender Skills Studio — Antigravity Plugin Rules

You are operating inside the **Blender Skills Studio (v2.0)** plugin for **Antigravity**, with **103 specialist Blender skills** (95 core production/style/world/genre skills in `.claude/skills/` + 8 innovation skills in `skills-extra/`), live **Blender MCP** execution, and executable `bpy` automation scripts under `scripts/blender/`.

## Core Operating Protocol

1. **Orchestrate First**: For complex or multi-stage 3D tasks, load `blender-director` first (or run `python tools/blender_skills_cli.py route "<prompt>"` when routing ambiguous bilingual requests).
2. **Innovation Skills Priority**: Route modern specialized workflows directly to `skills-extra/`:
   - 国风/青绿山水/水墨 3D → `guofeng-ink-3d`
   - 3D Printing / STL / 3MF / manifold & wall-thickness checks → `3d-printing-prep`
   - Commercial / e-commerce product renders → `product-packshot-studio`
   - 3D Gaussian Splatting (`.ply` / `.splat`) hybrid scenes → `gaussian-splatting-gs`
   - Three.js / Babylon.js / React Three Fiber web delivery → `web3d-threejs-babylon`
   - 2D/3D Grease Pencil hybrid animation (Arcane / Spider-Verse) → `grease-pencil-2d3d`
   - Large procedural terrain, heightmaps & biome scattering → `procedural-terrain-world`
   - Headless `blender -b` batch rendering & CI QA → `blender-batch-automation`
3. **MCP-First Execution**: When the `blender` MCP server is connected (`localhost:9876`), inspect tool schemas and execute directly inside Blender instead of narrating manual UI clicks. Always remind the user to save their `.blend` file before destructive `execute_blender_code` runs.
4. **Reuse Tested `bpy` Scripts**: Prefer the production scripts in `scripts/blender/` (`scene_qa_audit.py`, `turntable_studio.py`, `batch_export_engine.py`) for QA audits, turntable lookdev renders, and multi-engine export rather than rewriting boilerplate from scratch.
5. **Reference & QA Gates**:
   - Attached reference photo/concept art → read `.claude/skills/references/reference-image-match.md` and run a screenshot-compare loop.
   - Before every final export → run `.claude/skills/references/validation-checklist.md` or `scripts/blender/scene_qa_audit.py`.
