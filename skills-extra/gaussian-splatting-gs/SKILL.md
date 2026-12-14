---
name: gaussian-splatting-gs
description: >-
  3D Gaussian Splatting (3DGS) and NeRF hybrid production workflows in Blender.
  Use when importing .ply/.splat captures, calibrating metric world scale and horizon alignment,
  building invisible shadow-catcher and collider proxy meshes, compositing CG hero objects into captured splat worlds,
  or exporting synchronized camera trajectories for WebGL/Unity/Unreal 3DGS viewers.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: gaussian splatting, 3dgs, ply splat, nerf, photogrammetry hybrid, shadow catcher, camera path, 高斯泼溅, 3DGS, 点云重建, 实景融合
  related-skills: blender-director, camera-cinematography, lighting, compositing, web3d-threejs-babylon, collision-proxy
---

# 3D Gaussian Splatting Hybrid Pipeline Specialist (3DGS 混合管线专家)

Bridge real-world **3D Gaussian Splatting (`.ply` / `.splat`)** captures with traditional Blender CG meshes, dynamic lighting, physics colliders, and synced camera animation.

## Hybrid Architecture Principles

Gaussian Splatting captures baked real-world radiance (`SH` coefficients + anisotropic 3D Gaussians), whereas CG assets rely on explicit scene lights and surface normals. Clean integration requires **spatial alignment**, **proxy geometry**, and **light/shadow matching**.

## Step-by-Step Workflow

1. **Import & Cleanup (`.ply` Gaussian Splat)**
   - Import the captured `.ply` via a Blender 3DGS addon (e.g., Kiri Engine 3DGS Render / 3DGS Geometry Nodes importer) or load its vertex point cloud (`bpy.ops.wm.ply_import`) for proxy alignment and camera layout.
   - Immediately parent the splat object under an Empty (`RIG_Splat_WorldAlign`) so rotation/scale fixes stay non-destructive and reversible.
   - Trim stray floater splats outside the region of interest via a Geometry Nodes bounding-box / opacity-threshold cull (`opacity < 0.05` or distance outside hero volume).

2. **Horizon & Metric Scale Calibration**
   - Identify two known real-world references in the capture (e.g., door height `2.10 m`, table height `0.75 m`, floor plane).
   - Rotate `RIG_Splat_WorldAlign` so the ground aligns flush with `Z = 0`, then scale uniformly until measured span matches real-world meters.
   - Lock `RIG_Splat_WorldAlign` transforms once calibrated so downstream camera exports stay deterministic.

3. **Proxy Geometry (Shadow Catchers, Occluders & Colliders)**
   - Model lightweight low-poly proxy meshes in a dedicated collection (`02_Splat_Proxies`) tracing the ground plane, walls, and foreground obstacles:
     - **Shadow Catcher (`is_shadow_catcher = True` in Cycles)**: Lets CG hero objects cast soft grounded contact shadows onto the captured splat environment.
     - **Holdout Occluder (`is_holdout = True`)**: Masks CG objects cleanly when they move behind real captured pillars or furniture.
     - **Physics / Engine Collider**: Reuses `collision-proxy` conventions (`UCX_` / convex hulls) for Unity, Unreal, or Three.js navigation.

4. **Light & Color Matching**
   - Match the captured environment's dominant sun/key azimuth, elevation, and color temperature (`Kelvin`) using visible shadows inside the splat capture.
   - Render a quick 360° equirectangular probe from the splat (or approximate with a matching HDRI) to drive realistic CG glossy reflections.
   - Match camera sensor size (`36 mm`), focal length, slight lens distortion, and AgX exposure so CG assets sit seamlessly inside the splat plate.

5. **Synchronized Camera Path & Delivery**
   - Animate the Blender camera smoothly (avoid clipping into low-density back-faces of the splat capture).
   - Export:
     - **Video / VFX Composite**: Render CG beauty + Shadow Catcher + Holdout passes in EXR/PNG RGBA and composite over the 3DGS pass.
     - **Interactive Web3D / Engine**: Export aligned CG assets via `web3d-threejs-babylon` (`.glb`) alongside a JSON camera keyframe path (`position`, `quaternion`, `fov` per frame in right-handed Y-up coordinates) for Three.js / PlayCanvas / SuperSplat viewers.

## Quality Checklist

- [ ] Splat parented to `RIG_Splat_WorldAlign`, ground sits flush on `Z = 0`, metric scale verified
- [ ] Stray floaters culled before final lookdev or viewer export
- [ ] Shadow catcher and holdout proxy meshes aligned within `<= 2 cm` of captured surfaces
- [ ] CG key light azimuth, softness, and color temperature match captured shadows
- [ ] Camera path stays inside well-observed capture views with no blank splat holes
