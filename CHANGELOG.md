# Changelog

All notable changes to **Blender Skills Studio** (forked and expanded from `arjun988/blender-skills`).

Format: [Semantic Versioning](https://semver.org/) — `Major.Minor.Patch`

---

## [2.0.0] — 2026-12-14

### Added
- **Native Antigravity Integration**:
  - `.agents/skills.json` zero-duplication discovery across all 103 skills (`.claude/skills/` + `skills-extra/`)
  - `.agents/plugins/blender-skills-pro/` native plugin (`plugin.json`, `mcp_config.json`, `rules/AGENTS.md`)
  - Workspace-level `GEMINI.md` and `AGENTS.md` + `docs/ANTIGRAVITY_SETUP.md`
- **Native WorkBuddy Integration**:
  - `.workbuddy/mcp.json`, `.workbuddy/settings.json`, and bilingual master router `.workbuddy/skills/blender-studio-router/SKILL.md`
  - One-click `.zip` packager (`export-workbuddy-zip`) for WorkBuddy Desktop GUI import + `docs/WORKBUDDY_SETUP.md`
- **8 Brand-New Specialist Skills (`skills-extra/`)**:
  - `guofeng-ink-3d` (新中式 / 国风青绿山水与水墨 3D)
  - `3d-printing-prep` (3D 打印流形/壁厚/悬垂/公差与 STL/3MF 交付)
  - `product-packshot-studio` (电商与工业级产品棚拍渲染)
  - `gaussian-splatting-gs` (3D Gaussian Splatting `.ply` 混合管线)
  - `web3d-threejs-babylon` (Three.js / Babylon.js / R3F 轻量化 glTF 2.0 交付)
  - `grease-pencil-2d3d` (Grease Pencil 三渲二与 2D/3D 混合动画)
  - `procedural-terrain-world` (程序化大地形、侵蚀贴图与生态散布)
  - `blender-batch-automation` (无头批量渲染与 `bpy` 自动化管线)
- **Executable Multi-Host CLI & Production `bpy` Script Library**:
  - `tools/blender_skills_cli.py` (`list`, bilingual `route`, `validate`, multi-host `install`, `export-workbuddy-zip`)
  - `scripts/blender/scene_qa_audit.py` (automated mesh/UV/manifold/triangle budget QA)
  - `scripts/blender/turntable_studio.py` (auto-framed 3-point studio lighting & turntable renderer)
  - `scripts/blender/batch_export_engine.py` (Unity/Unreal/Godot/Web3D/3D-print batch exporter)
- **Automated Testing & CI**:
  - `tests/test_blender_skills.py` & `.github/workflows/validate-skills.yml` across Python 3.10–3.13

### Changed
- Total specialist skills expanded **95 → 103** (plus WorkBuddy master router)
- Supported AI hosts expanded **4 → 6** (added **Antigravity** and **WorkBuddy**)

---

## [1.3.0] — 2026-07-10

### Added
- Deep `references/` docs for production skills (prop, vehicle, hair, cloth, VFX, camera, compositing, physics, engine exports, LOD, collision, scene, QA, styles, vegetation, set-dressing, archviz, lookdev)
- **Extended art styles:** cartoon, comic-book, manga, pixel-art, hand-painted, painterly, stop-motion-craft, chibi, noir, minimalist, vector, retro-8bit, retro-16bit, hd-2d, frutiger-aero
- **Horror packs:** cosmic-eldritch, body-horror, analog-found-footage, liminal-space, folk-horror, mascot-puppet, dream-weirdcore, indie-horror-aesthetics
- **Worlds:** fantasy-worlds, sci-fi-punk-worlds, historical-worlds, apocalypse-worlds, biome-worlds
- **Moods:** cozy-wholesome, dark-gritty, dream-surreal, neon-retrofuturism, brutalist
- **Gameplay genre direction:** action-combat, shooter, rpg, survival, stealth, puzzle-platformer, metroidvania-roguelike, soulslike, strategy-sim, racing-sports, narrative-vn, card-party-idle, open-world-sandbox
- **character-archetypes**, **visual-console-eras**
- Subtype coverage map in `SKILLS_GUIDE.md` (genres/styles map into pack skills + refs)

### Changed
- Skill count **46 → 94**; references **~40 → 175**
- `blender-director` routing expanded for genre/style/world/mood packs

---

## [1.2.0] — 2026-07-10

### Added
- **Modeling:** `prop-artist`, `vehicle-artist`, `vegetation-artist`
- **Character / sim:** `hair-groom`, `cloth-sim`
- **Technical:** `vfx-fx`, `camera-cinematography`, `compositing`, `physics-sim`, `lookdev`
- **Pipeline:** `unity-export`, `unreal-export`, `godot-export`, `lod-pipeline`, `collision-proxy`, `scene-assembly`, `set-dressing`, `qa-review`, `archviz`
- **Styles:** `anime-style`, `voxel-style`, `isometric-style`, `psx-horror-style`
- Expanded `blender-director` routing tables and multi-skill workflows

---

## [1.1.0] — 2026-07-05

### Added
- Reference image match pipeline (`reference-image-match.md`, `reference-analysis-template.md`, `visual-match-checklist.md`)
- `docs/local_skill_development.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `LICENSE`, `version.json`, `ROADMAP.md`

---

## [1.0.0] — 2026-07-05

### Added
- Initial 23 specialist Blender skills, shared references, and Blender MCP integration by `arjun988/blender-skills`.
