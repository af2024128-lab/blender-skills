---
name: product-packshot-studio
description: >-
  Commercial e-commerce and industrial product visualization studio pipeline in Blender (Cycles / AgX).
  Use when rendering consumer electronics, cosmetics, bottles, jewelry, sneakers, or hero packshots with
  infinite cyclorama sweeps, softbox rim gradients, macro depth of field, and multi-ratio batch turnarounds.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: packshot, product render, studio lighting, cyclorama, commercial render, cosmetics, bottle, electronics, e-commerce, turntable, 电商渲染, 产品棚拍, 工业渲染, 白底图, 质感渲染, 展示转盘
  related-skills: blender-director, hard-surface, materials, lighting, camera-cinematography, rendering, blender-batch-automation
---

# Product Packshot & Commercial Studio Artist (产品棚拍专家)

Deliver clean, agency-grade commercial product renders in Cycles with optical-grade specular highlights, true physical material response, and repeatable multi-angle framing.

## Studio Architecture

1. **Physical Real-World Scale**
   - Always build products to exact real-world millimeters/centimeters (e.g., perfume bottle `12 cm` tall, smartphone `14.7 cm`) so depth of field (`f/5.6 – f/11`), glass absorption, and area-light falloff behave physically accurately.
   - Bevel **every** machined or molded edge (`0.15–0.8 mm` with 3+ segments + `Weighted Normal`) — sharp mathematical 90° edges immediately look CG.

2. **Infinite Cyclorama & Grounding**
   - Use a smooth L-curve sweep (`turntable_studio.py --cyclorama`) with generous floor radius (`>= 4x` product height) so no horizon seam appears.
   - Keep backdrop roughness `0.65–0.85` for soft editorial grounding, or glossy acrylic (`Roughness 0.06`, `Coat 0.8`) for luxury reflection packshots.

3. **Commercial Lighting Blueprint (Gradient Softboxes)**
   - **Key Softbox**: Large rectangular Area Light (`Spread 60°–90°`) positioned `35°–50°` off-axis with a subtle linear gradient texture (`ColorRamp` on Emission) to carve crisp specular roll-off across curved glass or metal.
   - **Rim / Edge Kicker**: Narrow vertical strip Area Light opposite the key to separate the product silhouette from dark or mid-tone backgrounds.
   - **Fill / Bounce Card**: Soft low-energy bounce (`15–25%` of key) or negative-fill black flag (`Principled BSDF`, `#050505`, `Roughness 1.0`) next to transparent glass to create crisp dark refraction edges!
   - **World HDRI**: Keep low (`Strength 0.1–0.25`) so deliberate softbox reflections dominate rather than muddy environmental clutter.

4. **Hero Commercial Material Recipes**
   - **Clear Glass / Liquid**: `IOR 1.50` (glass) / `1.333` (water), `Transmission Weight 1.0`, `Roughness 0.01–0.03`, `Volume Absorption` for realistic colored tinting; overlap liquid mesh by `0.05 mm` into inner glass wall to eliminate air-gap refraction artifacts.
   - **Anodized / Brushed Aluminum**: `Metallic 1.0`, `Roughness 0.18–0.28`, `Anisotropic 0.55`, stretched directional noise into fine micro-bump (`Distance 0.0005`).
   - **Matte Soft-Touch Polymer**: `Roughness 0.42–0.55`, subtle fine micro-grain bump + slight `Coat Weight 0.08` for tactile sheen.
   - **Printed Labels / Foil Stamping**: Separate metallic foil mask (`Metallic 1.0`, `Roughness 0.12`) from matte paper substrate (`Roughness 0.72`).

5. **Camera, Color Management & Multi-Aspect Delivery**
   - Use **85 mm – 135 mm** studio prime focal lengths to eliminate wide-angle product distortion; enable Shift Y for vertical-line architectural neutrality on tall bottles/packaging.
   - Color Management: **AgX** (`Medium High Contrast` or `Punchy` for dark luxury; `Base Contrast` for pure-white e-commerce packshots).
   - Cycles light paths: `Max Bounces 12`, `Transmission 12`, `Glossy 8`, `Caustics` / `Filter Glossy 0.5`, OpenImageDenoise enabled.
   - Automate studio rig + 360° or hero multi-angle renders via `scripts/blender/turntable_studio.py` (`1:1` 2048px e-commerce hero, `4:5` social feed, `16:9` landing banner, `9:16` vertical reel).

## Delivery Checklist

- [ ] Real-world dimensions & applied scale verified before lighting/DOF
- [ ] Every visible edge has realistic micro-bevel catching specular highlights
- [ ] Glass/liquid contact overlap verified with no black refraction seam (`Transmission Bounces >= 8`)
- [ ] Product silhouette cleanly separated via rim highlight or negative fill
- [ ] Rendered with AgX color management and denoised with zero fireflies
