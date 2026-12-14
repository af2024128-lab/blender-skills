---
name: grease-pencil-2d3d
description: >-
  Hybrid 2D/3D stylized animation and Grease Pencil illustration pipeline in Blender (Spider-Verse, Arcane, and anime-linework aesthetics).
  Use when layering Grease Pencil Line Art modifiers over 3D geometry, painting brush-textured cel shaders,
  animating on 2s/3s stepped keys, adding 2D comic impact/smear VFX in 3D space, or building 2.5D animated shots.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: grease pencil, 2d 3d hybrid, line art, spider-verse, arcane style, stepped animation, smear frame, cel ink, 蜡笔, 三渲二, 2D3D混合, 蜘蛛宇宙, 双城之战, 描边动画
  related-skills: blender-director, anime-style, comic-book-style, animation, materials, compositing, guofeng-ink-3d
---

# Grease Pencil 2D/3D Hybrid Animation Specialist (三渲二与蜡笔混合专家)

Fuse 3D spatial camera freedom with tactile, hand-drawn 2D Grease Pencil ink lines, painterly lighting masks, and stylized stepped animation timing.

## Hybrid Pipeline Architecture

1. **Clean 3D Base Geometry Designed for Line Art**
   - Silhouette readability beats micro-noise: avoid noisy high-frequency bevel micro-details that cause flickering Grease Pencil strokes across frames.
   - Mark intentional artistic ink lines explicitly as **Freestyle Edges (`Mark Freestyle Edge`)** so the Line Art modifier draws crisp facial/panel creases without messy triangulation artifacts.
   - Keep custom split normals (or `Data Transfer` from a simplified proxy sphere/oval for stylized character faces!) so shadow terminators stay clean and graphic across head rotations.

2. **Grease Pencil Line Art Modifier Stack**
   - Create a dedicated Grease Pencil object (`GP_LineArt_Hero`) with an active `Line Art` modifier targeting a specific Collection (`01_Hero_Geo`) — never target the entire unorganized scene.
   - Enable: `Contour`, `Crease` (`135°`), `Material Borders`, and `Edge Marks`.
   - Layer stylization modifiers in strict order:
     1. **Thickness**: Taper along stroke (`Custom Curve` thinner at ends) + slight depth attenuation so foreground subjects carry bolder ink (`6–10 px`) than background scenery (`2–4 px`).
     2. **Noise**: Subtle position jitter (`0.004–0.01`) + thickness variation (`0.2–0.35`) with **Step = 2 or 3 frames** to produce authentic hand-drawn *line boil* (*线条沸腾感*).
     3. **Tint / Hue**: Avoid pure `#000000` ink everywhere — tint shadows deep indigo, warm umber, or burgundy to harmonize with the scene's ambient bounce!

3. **Painterly / Halftone 3D Surface Shading (EEVEE)**
   - Drive shadow bands with `Diffuse BSDF → Shader to RGB → ColorRamp (Constant / B-Spline)`.
   - Multiply shadow masks with screen-space or triplanar **halftone dots / cross-hatching / brush-stroke textures** (Spider-Verse / Arcane look) so shadow regions feel hand-painted rather than flat plastic.
   - Keep specular highlights crisp and shaped via a custom vector/ramp mask.

4. **Stepped Animation & 2D Smear / Impact VFX**
   - **Camera on 1s (24 fps)** + **Character/Hero action on 2s (12 fps) or 3s (8 fps)** using the `Stepped Interpolation` F-Curve modifier for iconic tactile contrast.
   - Paint 2D Grease Pencil **motion arcs, dust puffs, speed lines, and comic impact flashes** directly in 3D world space (Canvas placement: `3D Cursor` or `Surface`) on a separate `GP_VFX_2D` layer using `Additive` or `Alpha` blend modes.
   - For fast sword swings or punches, hide/hold the limb for 1–2 frames and substitute a bold 2D Grease Pencil **smear stroke**.

5. **Compositing & Render Lock**
   - Render in **EEVEE** with **Z-Pass** enabled so Grease Pencil depth sorting matches 3D geometry accurately (`Stroke Depth Order: 3D Location`).
   - Add subtle paper-grain overlay + chromatic aberration only on extreme impact frames (`Compositor`).
   - Bake Line Art (`Bake All Line Art`) before final farm or headless rendering (`blender-batch-automation`) so stroke calculation is deterministic.

## Quality Checklist

- [ ] Line Art targets clean Collections (no accidental flickering from hidden/proxy meshes)
- [ ] Ink color tinted to match scene mood rather than harsh dead black
- [ ] Facial/hero shading normals smoothed (via Data Transfer if stylized character)
- [ ] Line boil step rate matches character stepped animation rate (on 2s/3s)
- [ ] Line Art baked before final render to guarantee zero frame-to-frame popping
