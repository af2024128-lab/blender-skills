---
name: web3d-threejs-babylon
description: >-
  Web3D asset optimization and glTF 2.0 / GLB delivery pipeline for Three.js, React Three Fiber (R3F), Babylon.js, and Spline/PlayCanvas.
  Use when targeting 60 FPS browser/mobile WebGL/WebGPU rendering, baking lightmaps/AO, enforcing glTF PBR material compatibility,
  configuring Draco/Meshopt compression, minimizing draw calls, or exporting lightweight .glb bundles under strict payload budgets.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: web3d, threejs, three.js, babylon, react three fiber, r3f, gltf, glb, draco, ktx2, webgl, webgpu, 网页3D, 轻量化模型, 前端3D, GLB压缩
  related-skills: blender-director, asset-optimization, uv-workflow, texture-workflow, export-pipeline, product-packshot-studio
---

# Web3D Delivery Specialist (Three.js / Babylon.js / R3F)

Ship ultra-fast, visually crisp `.glb` assets engineered for real-time 60 FPS WebGL2 / WebGPU rendering across desktop and mobile browsers.

## Browser Performance & Payload Budgets

| Asset Tier | Triangle Budget | Draw Calls | Max Texture Size | Compressed `.glb` Target |
|---|---|---|---|---|
| **Mobile / Interactive Hero** | `15k – 45k tris` | `<= 15` | `1024 x 1024` (max 1x `2048`) | `<= 3 MB` |
| **Desktop Showcase Hero** | `40k – 100k tris` | `<= 30` | `2048 x 2048` | `<= 8 MB` |
| **Full Interactive Room / Scene** | `80k – 200k tris` | `<= 50` | Atlased `2048` + baked lightmap | `<= 15 MB` |

## Strict glTF 2.0 Material Compatibility Rules

Blender procedural shader nodes **do not export directly** to glTF. Follow these strict rules:

1. **Use Pure `Principled BSDF` Graph Only**:
   - Allowed direct inputs: `Base Color`, `Metallic`, `Roughness` (packed ORM: R=Occlusion, G=Roughness, B=Metallic via a `glTF Material Output` node for AO!), `Normal Map` (Tangent Space), `Emission Color` + `Strength`, `Alpha` (`OPAQUE` / `CLIP` / `BLEND`).
   - Supported glTF extensions when needed: `Coat` (`KHR_materials_clearcoat`), `Transmission` (`KHR_materials_transmission` + `IOR`), `Sheen` (`KHR_materials_sheen`).
   - **Never** leave procedural `Noise`, `Mix Shader`, `ColorRamp`, or `Shader to RGB` unbaked — bake all procedural looks to image textures (`BaseColor`, `ORM`, `Normal`, `Emissive`) before export.

2. **Draw-Call & Instancing Discipline**
   - Merge static meshes sharing the same material (`Ctrl+J`) to slash WebGL draw calls.
   - Use **Linked Duplicates (`Alt+D`)** for repeated props (bolts, chairs, pillars) so glTF exports shared mesh data (`EXT_mesh_gpu_instancing` or shared mesh accessors).
   - Keep material slot count minimal (`1–4` materials per hero asset); delete unused material slots.

3. **Coordinate System, Pivot & Transforms**
   - Blender is Z-up; glTF 2.0 is **Y-up** (`+Y Up` enabled by default in Blender's glTF exporter — verify it stays enabled!).
   - Place the hero asset's origin cleanly at `(0, 0, 0)` on its bottom-center contact plane so Three.js `<OrbitControls>` centers naturally.
   - Apply all scale/rotation transforms (`Ctrl+A`) and verify unit scale (`1 BU = 1 meter`).

4. **Compression & Export Pipeline**
   - Run `scripts/blender/scene_qa_audit.py --max-tris 50000` first to catch unapplied scales, missing UVs, or excessive polycounts.
   - Export via `scripts/blender/batch_export_engine.py --target web3d` (exports binary `.glb` with `export_yup=True`, `export_apply=True`, `export_draco_mesh_compression_enable=True`, `export_image_format='WEBP'` where supported).
   - Post-process (optional when Node/CLI tools are available):
     ```bash
     npx @gltf-transform/cli optimize model.glb model.opt.glb --compress draco --texture-compress webp
     ```
   - Provide the companion Three.js / R3F loader snippet noting `DRACOLoader` + `ACESFilmicToneMapping` + PMREM environment map (`RoomEnvironment` or HDRI) so lighting matches Blender's AgX preview!

## Pre-Deploy Web3D Checklist

- [ ] Triangle count & draw calls stay within target mobile/desktop budget
- [ ] Zero unbaked procedural nodes; ORM/Normal/Albedo textures verified in UV0 (lightmap in UV1 if baked)
- [ ] All transforms applied (`Scale = 1, 1, 1`), bottom-center pivot at world origin
- [ ] Exported `.glb` uses `+Y Up`, Draco compression enabled, and total size fits payload budget
- [ ] Tested tone mapping & metal/roughness response against an IBL environment map
