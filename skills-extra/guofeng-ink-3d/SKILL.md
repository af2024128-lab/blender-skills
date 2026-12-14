---
name: guofeng-ink-3d
description: >-
  Traditional Chinese aesthetics (国风 / 新中式 / 青绿山水 / 水墨 3D) lookdev, architecture, and shader engineering in Blender.
  Use when building Shan-Shui ink-wash landscapes, Song-dynasty celadon/azurite-malachite (青绿) materials,
  mortise-and-tenon (榫卯) pavilions, calligraphic Line Art contours, or volumetric cloud-mist scenes via Blender MCP or bpy.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: guofeng, chinese ink, shan shui, xuan paper, celadon, mortise tenon, 国风, 新中式, 水墨, 青绿山水, 敦煌, 宋式美学, 榫卯, 古建, 凉亭
  related-skills: blender-director, environment-artist, materials, lighting, grease-pencil-2d3d, procedural-terrain-world
---

# Guofeng & Ink-Wash 3D Artist (国风青绿与水墨 3D 专家)

Create authentic Chinese aesthetic 3D worlds in Blender—ranging from Song-dynasty *Qinglü Shan-Shui* (青绿山水, azurite & malachite mineral pigments on silk) to expressive monochrome *Shuimo* (水墨, ink-wash diffusion on Xuan paper) and classical timber architecture.

## Core Visual Pillars

1. **Color Palette Discipline (传统矿物色系)**
   - **青绿山水 (Qinglü)**: 石青 Azurite `#1F4E6E`, 石绿 Malachite `#2E7D6B`, 赭石 Ochre `#9C6644`, 宣纸米白 Warm Silk `#ECE3CE`, 墨黑 Pine Soot `#1C1F22`.
   - **水墨意境 (Shuimo)**: 焦/浓/重/淡/清 five ink tonal steps mapped via a discrete-soft ColorRamp (`Ease` / `B-Spline`), leaving 25–40% negative space (**留白**) in frame composition.
   - **宋式雅器 (Song Celadon / Lacquer)**: Ru-ware sky blue `#8BA8A8` with subtle micro-crackle bump & low roughness coat (`Coat Weight 0.65`, `Roughness 0.12`).

2. **Ink-Wash & Mineral Shader Node Recipe (EEVEE / Cycles)**
   - **EEVEE Stylized Ink (recommended for real-time & Line Art)**:
     1. `Diffuse BSDF` → `Shader to RGB` → `RGB to BW`.
     2. Mix with procedural `Noise Texture` (Detail `8`, Roughness `0.65`, Distortion `0.4`) using `Overlay` (`Factor 0.18–0.30`) to simulate Xuan-paper ink bleed.
     3. Feed into a 4-stop `ColorRamp` (Ink Core → Mid Wash → Mineral Tint → Paper Highlight).
     4. Add `Layer Weight (Fresnel / Facing)` to paint dark ink rims along glancing angles and delicate golden/cyan rim accents on mountain ridges.
   - **Cycles Compatible Variant**: Replace `Shader to RGB` with `Geometry (Normal · Light Vector)` or `Ambient Occlusion` + `Pointiness` driven `ColorRamp` into `Principled BSDF` (`Roughness 0.78–0.92`, `Specular IOR Level 0.15`) + subtle paper-fiber bump.

3. **Calligraphic Contour Strokes (书法线条)**
   - Add a **Grease Pencil → Collection Line Art** object bound to the active camera.
   - Enable **Contour**, **Crease** (`130°–145°`), and **Material Borders**.
   - Stack modifiers:
     1. `Thickness` (Distance/Noise taper so stroke weight mimics brush pressure—*顿挫提按*).
     2. `Noise` (`Position 0.008`, `Thickness 0.25`, `Randomize` off for serene scenes, on step-2 for animated ink).
     3. `Opacity` fade by camera depth so distant mountain layers dissolve into mist.

4. **Layered Shan-Shui Composition (三远构图: 高远 / 深远 / 平远)**
   - Organize depth into 4 explicit collections: `01_Foreground_PineRock`, `02_Midground_Pavilion`, `03_Background_Peaks`, `04_Mist_Volumes`.
   - Use **Volume Scatter** boxes or layered alpha-gradient mist cards between ridge silhouettes so every mountain tier separates cleanly by luminance value.
   - Avoid harsh modern lens distortion: use **50 mm – 135 mm** telephoto focal lengths to compress mountain planes like a classical handscroll (*手卷*).

5. **Classical Timber & Mortise-and-Tenon Detailing (古建比例与檐角)**
   - Follow proportional silhouette beats first: stone plinth (*台基*) → tapered columns (*柱网*) → bracket set (*斗拱* simplified into clean stepped bevel tiers at mid/far distance) → sweeping upturned eaves (*飞檐翘角* via Lattice or Simple Deform bend + curve profile).
   - Keep roof tiles modular via **Geometry Nodes** instancing along roof curve ribs instead of destructive booleans.

## Execution Workflow (MCP / `bpy`)

1. Lock aspect ratio & scroll framing (`16:9` cinematic or `21:9` / `3:1` handscroll) and set Color Management to **AgX** (or **Standard** for strict flat-ink fidelity).
2. Block out the 3–4 depth planes and verify value separation via `get_viewport_screenshot` in grayscale/clay first.
3. Apply the mineral/ink shader + depth-fading mist volumes + camera-linked Grease Pencil Line Art.
4. Run `scripts/blender/scene_qa_audit.py` before exporting (for Web3D/game delivery, bake procedural ink washes to albedo + lightmap textures via `web3d-threejs-babylon`).

## Quality Checklist

- [ ] At least 25% deliberate negative space (**留白**) preserved in camera composition
- [ ] Distinct luminance separation across foreground, midground, and distant mountain planes
- [ ] Line Art strokes taper naturally without noisy z-fighting or tangled interior lines
- [ ] Roof eave curvature flows continuously without pinched shading normals
- [ ] AgX / Standard color management verified with no clipped white paper highlights
