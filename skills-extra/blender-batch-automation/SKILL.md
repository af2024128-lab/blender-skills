---
name: blender-batch-automation
description: >-
  Headless Blender CLI (blender -b) batch rendering, JSON-driven colorway/material variant matrices,
  automated turntable contact sheets, and CI mesh QA scripting with bpy.
  Use when automating repetitive multi-asset exports, rendering product/asset catalogs unattended,
  integrating Blender QA gates into CI/CD, or writing deterministic parameterized bpy scripts.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: batch render, headless blender, blender -b, bpy script, automation pipeline, variant render, turntable script, ci qa, 批量渲染, 无头渲染, 自动化脚本, 配色变体, 自动化质检
  related-skills: blender-director, rendering, export-pipeline, qa-review, product-packshot-studio, web3d-threejs-babylon
---

# Blender Headless Batch & `bpy` Automation Engineer (批量渲染与自动化专家)

Turn Blender into a deterministic, headless production engine powered by `blender -b`, parameterized `bpy` scripts, JSON job manifests, and automated quality gates.

## Reusable Scripts Shipped in This Repo

Before writing a custom script from scratch, check and reuse the tested scripts under `scripts/blender/`:

| Script | Purpose | Example Headless Invocation |
|---|---|---|
| `scripts/blender/scene_qa_audit.py` | Audits transforms, n-gons, non-manifold edges, UVs, and triangle budgets; writes JSON + Markdown report | `blender -b asset.blend -P scripts/blender/scene_qa_audit.py -- --max-tris 50000 --out qa.json` |
| `scripts/blender/turntable_studio.py` | Auto-frames target object/collection, builds studio cyclorama + 3-point lighting, renders multi-angle or 360° preview | `blender -b asset.blend -P scripts/blender/turntable_studio.py -- --target Hero --angles 8 --out renders/` |
| `scripts/blender/batch_export_engine.py` | Batch-exports collections/objects with preset profiles (`unity`, `unreal`, `godot`, `web3d`, `3dprint`) + JSON manifest | `blender -b asset.blend -P scripts/blender/batch_export_engine.py -- --target web3d --out dist/` |

## Production `bpy` Scripting Rules

1. **Clean Argument Parsing After `--`**:
   Always parse only arguments appearing after Blender's `--` separator:
   ```python
   import sys
   argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
   ```
2. **Avoid Context-Sensitive `bpy.ops` When Data API Works**:
   - Prefer `bpy.data.objects`, `mesh.calc_loop_triangles()`, `bmesh`, and direct `obj.location` / `mat.node_tree` manipulation over `bpy.ops.*`, which can fail in headless mode (`blender -b`) without an active 3D Viewport context.
   - Whenever an operator is unavoidable (e.g., export operators), explicitly set selection/active object via `bpy.context.view_layer.objects.active` or `bpy.context.temp_override(...)`.
3. **Deterministic Seeds & Render Isolation**:
   - Set `scene.cycles.seed = 42` (or per-variant deterministic seed) and `scene.cycles.use_animated_seed = False` for reproducible visual diffs.
   - Always configure GPU/CPU fallback gracefully: query `preferences.addons['cycles'].preferences` and fall back cleanly to `CPU` in headless CI runners without GPUs.
4. **JSON-Driven Variant Matrix Pattern**:
   Drive colorway, material, camera, and resolution combinations from a clean JSON config file:
   ```json
   {
     "variants": [
       {"name": "obsidian", "material": "MAT_Body", "base_color": [0.04, 0.04, 0.05, 1.0], "roughness": 0.28},
       {"name": "celadon",  "material": "MAT_Body", "base_color": [0.54, 0.66, 0.66, 1.0], "roughness": 0.14}
     ],
     "resolutions": [[1920, 1080], [1080, 1080]]
   }
   ```
   Output a structured `manifest.json` alongside every batch run recording input `.blend`, git commit/timestamp, variant parameters, render time, and exit status.
5. **Non-Zero Exit Codes on QA Failure**:
   In automated pipelines, call `sys.exit(1)` whenever critical QA checks fail (e.g., non-manifold edges on a 3D print part or triangle budget exceeded) so CI/CD blocks broken exports automatically.

## Batch Pipeline Checklist

- [ ] Script runs cleanly with `blender -b --factory-startup` (no UI-only context assumptions)
- [ ] CLI parameters parsed strictly after `--` with `--help` documented
- [ ] Output directories created automatically (`Path.mkdir(parents=True, exist_ok=True)`)
- [ ] Every batch run emits a machine-readable JSON manifest and returns POSIX exit codes (`0` / `1`)
- [ ] Original `.blend` file is never destructively overwritten unless explicitly requested
