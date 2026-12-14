---
name: blender-studio-router
description: >-
  Master WorkBuddy entrypoint and bilingual (中文/English) production router for all 103 Blender specialist skills,
  Blender MCP live execution, and reusable bpy automation scripts. Use when working on any 3D modeling,
  Guofeng ink-wash 3D, 3D printing prep, product packshot rendering, 3D Gaussian Splatting, Web3D/Three.js,
  Grease Pencil 2D/3D animation, procedural terrain, game asset optimization, or headless batch rendering task in WorkBuddy.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  host: workbuddy
  domain: blender
  role: orchestrator
  triggers: Blender, 3D, WorkBuddy, 建模, 渲染, 棚拍, 国风3D, 青绿山水, 3D打印, Three.js, Web3D, 3DGS, Grease Pencil, 批量渲染, 材质, 绑定, 游戏资产
---

# Blender Studio Router (WorkBuddy Edition)

Master orchestrator skill packaged specifically for **Tencent WorkBuddy** (`.workbuddy/skills/`). It routes both Chinese and English 3D production tasks across all **103 specialist skills** (`.claude/skills/` + `skills-extra/`), connects to **Blender MCP** (`.workbuddy/mcp.json`), and dispatches reusable `bpy` automation scripts (`scripts/blender/`).

## Quick Routing Matrix

| User Intent (中文 / English) | Primary Skill(s) to Load | Production Script / Output |
|---|---|---|
| 新中式 / 国风青绿山水 / 水墨 3D / 榫卯古建 | `skills-extra/guofeng-ink-3d/SKILL.md` + `lighting` | Shader + Line Art + AgX lookdev |
| 3D 打印 / STL / 3MF / 壁厚 / 流形修复 | `skills-extra/3d-printing-prep/SKILL.md` | `scripts/blender/scene_qa_audit.py` + `batch_export_engine.py --target 3dprint` |
| 电商产品图 / 工业棚拍 / 透明玻璃 / 转盘展示 | `skills-extra/product-packshot-studio/SKILL.md` | `scripts/blender/turntable_studio.py` |
| 3D Gaussian Splatting / `.ply` 混合场景 | `skills-extra/gaussian-splatting-gs/SKILL.md` | Hybrid proxy + relighting workflow |
| Three.js / Babylon.js / R3F / 网页 3D / Draco glTF | `skills-extra/web3d-threejs-babylon/SKILL.md` | `scripts/blender/batch_export_engine.py --target web3d` |
| 2D/3D 混合手绘 / 双城之战 / 蜘蛛宇宙 / Grease Pencil | `skills-extra/grease-pencil-2d3d/SKILL.md` | Line Art + stepped animation |
| 程序化地形 / 地貌侵蚀 / 生态散布 / 高度图 | `skills-extra/procedural-terrain-world/SKILL.md` | Geometry Nodes terrain + splatmaps |
| 无头批量渲染 / 配色变体矩阵 / 自动化质检 | `skills-extra/blender-batch-automation/SKILL.md` | `blender -b` + `scripts/blender/*.py` |
| 游戏资产 / 硬表面 / 角色 / 恐怖风格 / 引擎导出 | `.claude/skills/blender-director/SKILL.md` + matching specialists | `scripts/blender/batch_export_engine.py` |

## Standard WorkBuddy Execution Steps

1. **Discover & Route**: Run `python tools/blender_skills_cli.py route "<user request>"` (or pick directly from the matrix above) and load the corresponding `SKILL.md` files on demand.
2. **Verify Blender MCP**: Check whether the `blender` MCP connector (`.workbuddy/mcp.json`, port `9876`) is active.
   - **Connected**: Execute operations live inside Blender via MCP tools (`get_scene_info`, `execute_blender_code`, `get_viewport_screenshot`). Remind the user to save their `.blend` file before major edits.
   - **Offline / Headless**: Generate clean, self-contained `bpy` scripts or invoke `scripts/blender/*.py` via `blender -b <file.blend> -P <script.py> -- ...`.
3. **Reference Image Protocol**: If the user shares a reference image, follow `.claude/skills/references/reference-image-match.md` (analyze silhouette, camera focal length, lighting ratio, and material palette before geometry generation).
4. **QA Gate Before Delivery**: Run `scripts/blender/scene_qa_audit.py` or `.claude/skills/references/validation-checklist.md` to confirm transforms, UVs, polycount budgets, and manifold geometry prior to export.
