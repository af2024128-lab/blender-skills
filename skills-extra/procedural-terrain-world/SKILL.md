---
name: procedural-terrain-world
description: >-
  Large-scale procedural terrain, heightmap/DEM authoring, erosion-inspired material splatmaps, and biome scattering in Blender.
  Use when building mountains, valleys, cliffs, rivers, islands, Geometry Nodes landscape generators,
  slope/altitude-driven shader masks, instanced foliage biomes, or exporting heightmaps and landscape tiles to Unreal/Unity/Godot.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: terrain, landscape, heightmap, dem, erosion, mountain, biome scatter, splatmap, geometry nodes terrain, 地形, 程序化地形, 高度图, 地貌, 生态散布, 侵蚀
  related-skills: blender-director, geometry-nodes, environment-artist, vegetation-artist, biome-worlds, unreal-export, unity-export
---

# Procedural Terrain & Biome World Specialist (程序化大地形专家)

Design scalable, non-destructive terrain worlds in Blender using **Geometry Nodes**, physical heightmaps/DEMs, slope-altitude splatmap shaders, and camera-optimized biome instancing.

## Terrain Engineering Standards

1. **Macro → Meso → Micro Scale Hierarchy**
   - Never rely on a single Perlin noise node (creates repetitive "lumpy blanket" hills). Combine 3 distinct frequency octaves in Geometry Nodes:
     - **Macro (Tectonic / Ridge Spine)**: Warped Voronoi (`Distance to Edge` or `Smooth F1`) + low-frequency Ridged Multifractal (`1 - abs(noise * 2 - 1)`) for dramatic mountain spines and basins.
     - **Meso (Erosion Gullies & Terraces)**: Domain-warped FBM modulated by slope gradient to carve runoff channels, talus fans, and stratified cliff benches.
     - **Micro (Surface Grit)**: High-frequency detail reserved for **shader Bump / Displacement** rather than dense base geometry.

2. **Non-Destructive Geometry Nodes Terrain Pipeline**
   - Start with a subdivided `Grid` (`100 m – 2000 m`) with an exposed `Resolution` / `Preview vs Render` switch (`Is Viewport` node) so viewport interaction stays at 60 FPS while final renders evaluate full density!
   - Store computed geometric attributes directly on the mesh (`Store Named Attribute`) for downstream shading and scattering:
     - `terrain_height` (normalized `0..1` Z elevation)
     - `terrain_slope` (`1 - dot(Normal, (0, 0, 1))`, where `0` = flat, `1` = vertical cliff)
     - `terrain_flow` (concavity/ridge mask from blurred height delta for moisture/riverbeds)

3. **Multi-Biome Splatmap Material Architecture**
   - Read stored attributes via `Attribute` nodes (or `Geometry → Normal.Z` & `Position.Z`) to drive clean procedural layer masks:
     - **Snow / Alpine**: High altitude + gentle slope (`slope < 0.35`)
     - **Exposed Cliff Rock**: Steep slope (`slope > 0.45`) with triplanar **Box Projection** so vertical cliffs never stretch UVs!
     - **Alpine Grass / Moss**: Mid elevation + moderate moisture (`terrain_flow`)
     - **Riverbed Gravel / Sand**: Lowest elevation band + valley concavities
   - Break up uniform tiling across huge distances using dual-scale texture blending (near UV + macro rotated UV mixed by large low-frequency noise).

4. **Performance-First Biome Instancing (Geometry Nodes)**
   - Scatter trees, boulders, shrubs, and grass as **Collection Instances** (`Realize Instances` OFF unless exporting static merged meshes).
   - Drive density masks strictly from terrain attributes:
     - Trees avoid steep cliffs (`slope < 0.30`) and stay below treeline (`altitude < 0.72`).
     - Boulders cluster near cliff bases (`0.25 < slope < 0.50`).
   - Add **Camera Frustum Culling** + distance-based LOD density falloff inside Geometry Nodes for huge scenes so VRAM stays bounded.

5. **Game Engine Landscape Export (Unreal / Unity / Godot)**
   - **16-bit Heightmap Export**: Render an orthographic top-down camera (`Normalized Z` attribute mapped `0..1`) to **16-bit Grayscale PNG** (standard sizes: `1009x1009`, `2017x2017`, or `4033x4033` for Unreal; `1025`/`2049` for Unity). Never use 8-bit PNG (causes staircase terracing!).
   - **RGBA Splatmap Export**: Bake `R=Rock`, `G=Grass`, `B=Snow`, `A=Sand/Dirt` weight masks from the same orthographic camera.
   - **Tiled Mesh Export**: Split hero cliffs/overhangs (which heightmaps cannot represent) as modular meshes exported via `scripts/blender/batch_export_engine.py`.

## Quality Checklist

- [ ] Viewport preview resolution separated from render resolution via `Is Viewport` node
- [ ] Steep cliffs use triplanar/box projection with zero UV stretching
- [ ] Scatter density respects slope, altitude, and waterline rules (no floating trees on cliffs!)
- [ ] Engine heightmaps exported in **16-bit grayscale** (never 8-bit) with documented Z-range in meters
- [ ] Distance haze / atmospheric aerial perspective aligns with terrain scale
