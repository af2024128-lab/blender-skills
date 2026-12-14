---
name: 3d-printing-prep
description: >-
  3D printing manufacturability engineering in Blender for FDM, SLA/resin, and SLS printers.
  Use when preparing watertight manifold meshes, validating minimum wall thickness, checking 45-degree overhangs,
  adding mechanical snap-fit/hinge tolerances, hollowing resin models with drain holes, or exporting millimeter-accurate STL/3MF files.
license: MIT
metadata:
  author: https://github.com/af2024128-lab
  version: "2.0.0"
  domain: blender
  role: specialist
  triggers: 3d print, 3d printing, stl, 3mf, manifold, watertight, wall thickness, overhang, fdm, sla, resin, tolerance, 3D打印, 切片, 壁厚, 流形, 悬垂, 支撑, 盲盒手办
  related-skills: blender-director, hard-surface, sculpting, asset-optimization, qa-review, blender-batch-automation
---

# 3D Printing & Manufacturability Specialist (3D 打印工程专家)

Prepare Blender models so they slice cleanly on Bambu Studio, PrusaSlicer, OrcaSlicer, and Chitubox without failed prints, missing walls, inverted normals, or jammed assemblies.

## Non-Negotiable Printability Standards

| Parameter | FDM (0.4 mm nozzle) | SLA / Resin | SLS (Nylon) |
|---|---|---|---|
| **Minimum Wall Thickness** | `>= 1.2 mm` (3 perimeters) | `>= 0.8 mm` (structural `>= 1.5 mm`) | `>= 1.0 mm` |
| **Minimum Emboss / Detail** | `>= 0.6 mm` width / `0.4 mm` depth | `>= 0.25 mm` | `>= 0.5 mm` |
| **Moving / Snap-Fit Clearance** | `0.25 – 0.40 mm` per side | `0.15 – 0.25 mm` per side | `0.30 – 0.50 mm` |
| **Max Unsupported Overhang** | `45°` from vertical (`50°` w/ tuned cooling) | `30°–45°` (orient at `30°–45°` to reduce suction) | Self-supporting |
| **Drain Holes (Hollow Resin)** | N/A | At least `2` holes, `>= 3.0 mm` diameter | `>= 4.0 mm` escape holes |

## Step-by-Step Blender Workflow (MCP / `bpy`)

1. **Unit & Scale Lock (Millimeter Precision)**
   - Set scene units to metric with `scale_length = 0.001` (millimeters) OR model in meters where `1 BU = 1 mm` / `1 m` with explicit `global_scale=1000.0` at STL export.
   - Verify exact bounding-box dimensions (`obj.dimensions`) against the printer build volume (e.g., `256 x 256 x 256 mm`) and **Apply Scale (`Ctrl+A`)** before any thickness measurement.

2. **Boolean Unification & Watertight Repair**
   - Avoid intersecting loose shells inside a single print body: union overlapping parts with `Boolean (EXACT)` solver or `Voxel Remesh` (for organic sculpts, voxel size `0.1–0.2 mm` at print scale).
   - Run mesh diagnostics via `scripts/blender/scene_qa_audit.py` or `bmesh`:
     - Zero **non-manifold edges** (`not edge.is_manifold`)
     - Zero **boundary / open edges** (`edge.is_boundary`)
     - Zero **degenerate zero-area faces** and **loose vertices**
     - Consistent **outward-facing normals** (`bmesh.ops.recalc_face_normals`)

3. **Functional Clearances & Mechanical Joints**
   - For pegs/sockets, lids, keycaps, or articulated joints: apply an explicit clearance offset (e.g., `Solidify` or `Displace` / inset offset) matching the target printer table above.
   - Add `0.5–1.0 mm` **45° bottom chamfers** on build-plate contact edges to prevent FDM *elephant's foot* dimensional bloat.

4. **Orientation, Splitting & Hollowing**
   - Align the largest flat surface to `Z = 0` (`min_z = 0.0`) so it seats cleanly on the print bed.
   - Split tall figures or multi-color assemblies along natural seams using clean planar cuts + keyed registration pins (`0.3 mm` clearance).
   - For large SLA figures, hollow to `2.0–2.5 mm` wall thickness and boolean-cut hidden drain/vent holes at the lowest cup point to prevent resin suction cupping.

5. **Export (`STL` / `3MF`)**
   - Use `scripts/blender/batch_export_engine.py --target 3dprint` (applies modifiers, enforces millimeter export scale, writes binary `.stl` + manifest).
   - Re-check final triangle density: smooth curved functional surfaces should have chord deviation `<= 0.05 mm` without bloated multi-million-triangle files (`50k–300k` tris is ideal for most parts).

## Pre-Slice QA Checklist

- [ ] `scripts/blender/scene_qa_audit.py` reports `non_manifold_edges: 0` and `unapplied_scale: false`
- [ ] All normals face outward and mesh forms closed watertight volume(s)
- [ ] Minimum walls, pins, and clearances match target process (FDM / SLA / SLS)
- [ ] Base sits flat at `Z = 0` with bottom chamfers where dimensional fit matters
- [ ] Exported `.stl` / `.3mf` bounding box verified in millimeters
