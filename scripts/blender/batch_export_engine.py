"""Multi-target batch asset exporter for Unity, Unreal, Godot, Web3D, and 3D Printing.

Run headless via Blender CLI:
    blender -b scene.blend -P scripts/blender/batch_export_engine.py -- --target web3d --out dist/
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from typing import Any, Optional

try:
    import bpy  # type: ignore
except ImportError:  # pragma: no cover - only runs outside Blender
    bpy = None


TARGET_PROFILES: dict[str, dict[str, Any]] = {
    "web3d": {
        "extension": ".glb",
        "description": "Three.js / Babylon.js / React Three Fiber compressed glTF 2.0 binary",
        "draco": True,
    },
    "godot": {
        "extension": ".glb",
        "description": "Godot 4 glTF 2.0 binary with +Y up and applied modifiers",
        "draco": False,
    },
    "unity": {
        "extension": ".glb",
        "description": "Unity glTFast / modern GLB asset delivery",
        "draco": False,
    },
    "unreal": {
        "extension": ".fbx",
        "description": "Unreal Engine 5 FBX with smoothing groups and -Y forward / +Z up",
        "draco": False,
    },
    "3dprint": {
        "extension": ".stl",
        "description": "3D printing binary STL scaled to millimeters (1000x meters)",
        "draco": False,
    },
}


def export_selected(target: str, output_file: Path) -> None:
    """Export currently selected objects using the named engine profile."""
    if bpy is None:
        raise RuntimeError("This script must be executed inside Blender's Python environment (bpy).")

    output_file.parent.mkdir(parents=True, exist_ok=True)
    if target in ("web3d", "godot", "unity"):
        bpy.ops.export_scene.gltf(
            filepath=str(output_file),
            export_format="GLB",
            use_selection=True,
            export_apply=True,
            export_yup=True,
            export_draco_mesh_compression_enable=bool(TARGET_PROFILES[target]["draco"]),
        )
    elif target == "unreal":
        bpy.ops.export_scene.fbx(
            filepath=str(output_file),
            use_selection=True,
            use_mesh_modifiers=True,
            mesh_smooth_type="FACE",
            axis_forward="-Y",
            axis_up="Z",
            add_leaf_bones=False,
        )
    elif target == "3dprint":
        if hasattr(bpy.ops.wm, "stl_export"):
            bpy.ops.wm.stl_export(
                filepath=str(output_file),
                export_selected_objects=True,
                apply_modifiers=True,
                global_scale=1000.0,
            )
        else:
            bpy.ops.export_mesh.stl(
                filepath=str(output_file),
                use_selection=True,
                use_mesh_modifiers=True,
                global_scale=1000.0,
            )
    else:
        raise ValueError(f"Unsupported export target: {target}")


def batch_export(
    *,
    target: str,
    out_dir: Path,
    collection_name: Optional[str] = None,
    per_object: bool = False,
) -> dict[str, Any]:
    """Batch-export meshes to *out_dir* and write a JSON manifest."""
    if bpy is None:
        raise RuntimeError("This script must be executed inside Blender's Python environment (bpy).")
    if target not in TARGET_PROFILES:
        raise ValueError(f"Unknown target {target!r}. Choices: {sorted(TARGET_PROFILES)}")

    ext = TARGET_PROFILES[target]["extension"]
    out_dir.mkdir(parents=True, exist_ok=True)

    if collection_name:
        coll = bpy.data.collections.get(collection_name)
        if coll is None:
            raise ValueError(f"Collection not found: {collection_name}")
        meshes = [obj for obj in coll.all_objects if obj.type == "MESH"]
    else:
        meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]

    exported: list[dict[str, Any]] = []
    bpy.ops.object.select_all(action="DESELECT")

    if per_object:
        for obj in sorted(meshes, key=lambda item: item.name):
            bpy.ops.object.select_all(action="DESELECT")
            obj.select_set(True)
            bpy.context.view_layer.objects.active = obj
            safe_name = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in obj.name)
            out_path = out_dir / f"{safe_name}{ext}"
            export_selected(target, out_path)
            exported.append(
                {
                    "object": obj.name,
                    "file": str(out_path.resolve()),
                    "bytes": out_path.stat().st_size if out_path.exists() else 0,
                }
            )
    elif meshes:
        for obj in meshes:
            obj.select_set(True)
        bpy.context.view_layer.objects.active = meshes[0]
        bundle_name = collection_name or Path(bpy.data.filepath or "scene").stem
        out_path = out_dir / f"{bundle_name}{ext}"
        export_selected(target, out_path)
        exported.append(
            {
                "objects": [obj.name for obj in meshes],
                "file": str(out_path.resolve()),
                "bytes": out_path.stat().st_size if out_path.exists() else 0,
            }
        )

    manifest = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "target": target,
        "profile": TARGET_PROFILES[target],
        "count": len(exported),
        "exports": exported,
    }
    manifest_path = out_dir / f"export-manifest-{target}.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Batch-export Blender meshes by target engine profile.")
    parser.add_argument("--target", required=True, choices=sorted(TARGET_PROFILES.keys()))
    parser.add_argument("--out", type=Path, default=Path("dist"), help="Output directory.")
    parser.add_argument("--collection", default=None, help="Export only meshes in this collection.")
    parser.add_argument("--per-object", action="store_true", help="Export each mesh into its own file.")
    return parser.parse_args(argv)


def main() -> int:
    raw_argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    args = _parse_args(raw_argv)
    manifest = batch_export(
        target=args.target,
        out_dir=args.out,
        collection_name=args.collection,
        per_object=args.per_object,
    )
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
