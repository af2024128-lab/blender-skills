"""Automated Blender mesh and scene QA auditor.

Run headless via Blender CLI:
    blender -b asset.blend -P scripts/blender/scene_qa_audit.py -- --max-tris 50000 --out qa_report.json

Or execute inside Blender MCP via ``execute_blender_code`` by calling ``audit_scene(...)``.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from typing import Any, Optional

try:
    import bmesh  # type: ignore
    import bpy  # type: ignore
except ImportError:  # pragma: no cover - only runs outside Blender
    bmesh = None
    bpy = None


def _is_unit_scale(scale: tuple[float, float, float], eps: float = 1e-3) -> bool:
    return all(abs(axis - 1.0) <= eps for axis in scale)


def audit_scene(
    *,
    collection_name: Optional[str] = None,
    max_tris: Optional[int] = None,
    require_manifold: bool = False,
    require_uv: bool = True,
) -> dict[str, Any]:
    """Inspect all mesh objects in the active scene or target collection."""
    if bpy is None or bmesh is None:
        raise RuntimeError("This script must be executed inside Blender's Python environment (bpy).")

    if collection_name:
        collection = bpy.data.collections.get(collection_name)
        if collection is None:
            raise ValueError(f"Collection not found: {collection_name}")
        objects = [obj for obj in collection.all_objects if obj.type == "MESH"]
    else:
        objects = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]

    depsgraph = bpy.context.evaluated_depsgraph_get()
    mesh_reports: list[dict[str, Any]] = []
    errors: list[str] = []
    warnings: list[str] = []

    total_tris = 0
    total_verts = 0
    total_materials: set[str] = set()

    for obj in sorted(objects, key=lambda item: item.name):
        eval_obj = obj.evaluated_get(depsgraph)
        eval_mesh = eval_obj.to_mesh()
        try:
            eval_mesh.calc_loop_triangles()
            tris = len(eval_mesh.loop_triangles)
            verts = len(eval_mesh.vertices)
            uv_count = len(eval_mesh.uv_layers)

            bm = bmesh.new()
            try:
                bm.from_mesh(eval_mesh)
                ngons = sum(1 for face in bm.faces if len(face.verts) > 4)
                non_manifold = sum(1 for edge in bm.edges if not edge.is_manifold)
                boundary_edges = sum(1 for edge in bm.edges if edge.is_boundary)
                loose_verts = sum(1 for vert in bm.verts if not vert.link_edges)
            finally:
                bm.free()
        finally:
            eval_obj.to_mesh_clear()

        scale_tuple = (float(obj.scale.x), float(obj.scale.y), float(obj.scale.z))
        unapplied_scale = not _is_unit_scale(scale_tuple)
        mat_names = [slot.material.name for slot in obj.material_slots if slot.material]
        total_materials.update(mat_names)
        total_tris += tris
        total_verts += verts

        obj_issues: list[str] = []
        if unapplied_scale:
            msg = f"{obj.name}: unapplied scale {[round(v, 4) for v in scale_tuple]}"
            warnings.append(msg)
            obj_issues.append(msg)
        if require_uv and uv_count == 0:
            msg = f"{obj.name}: missing UV map"
            warnings.append(msg)
            obj_issues.append(msg)
        if ngons > 0:
            msg = f"{obj.name}: {ngons} n-gon face(s)"
            warnings.append(msg)
            obj_issues.append(msg)
        if loose_verts > 0:
            msg = f"{obj.name}: {loose_verts} loose vertex/vertices"
            warnings.append(msg)
            obj_issues.append(msg)
        if require_manifold and (non_manifold > 0 or boundary_edges > 0):
            msg = f"{obj.name}: non-watertight ({non_manifold} non-manifold, {boundary_edges} boundary edges)"
            errors.append(msg)
            obj_issues.append(msg)

        mesh_reports.append(
            {
                "name": obj.name,
                "vertices": verts,
                "triangles": tris,
                "uv_layers": uv_count,
                "materials": mat_names,
                "dimensions_m": [round(float(v), 4) for v in obj.dimensions],
                "unapplied_scale": unapplied_scale,
                "ngons": ngons,
                "non_manifold_edges": non_manifold,
                "boundary_edges": boundary_edges,
                "loose_vertices": loose_verts,
                "issues": obj_issues,
            }
        )

    if max_tris is not None and total_tris > max_tris:
        errors.append(f"Total triangles ({total_tris}) exceeds budget ({max_tris})")

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "blend_file": bpy.data.filepath or "<unsaved>",
        "collection": collection_name or "<entire scene>",
        "passed": len(errors) == 0,
        "summary": {
            "mesh_objects": len(mesh_reports),
            "total_vertices": total_verts,
            "total_triangles": total_tris,
            "unique_materials": len(total_materials),
            "max_tris_budget": max_tris,
            "error_count": len(errors),
            "warning_count": len(warnings),
        },
        "errors": errors,
        "warnings": warnings,
        "objects": mesh_reports,
    }


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit Blender scene geometry and export readiness.")
    parser.add_argument("--collection", default=None, help="Limit audit to a specific collection.")
    parser.add_argument("--max-tris", type=int, default=None, help="Fail if total triangles exceed budget.")
    parser.add_argument(
        "--require-manifold",
        action="store_true",
        help="Fail if any mesh contains non-manifold or open boundary edges (3D printing gate).",
    )
    parser.add_argument("--no-uv-check", action="store_true", help="Skip missing UV map warnings.")
    parser.add_argument("--out", type=Path, default=None, help="Write JSON report to this path.")
    return parser.parse_args(argv)


def main() -> int:
    raw_argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    args = _parse_args(raw_argv)
    report = audit_scene(
        collection_name=args.collection,
        max_tris=args.max_tris,
        require_manifold=args.require_manifold,
        require_uv=not args.no_uv_check,
    )
    serialized = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(serialized + "\n", encoding="utf-8")
    print(serialized)
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
