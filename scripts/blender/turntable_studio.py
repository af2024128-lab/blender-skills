"""Studio 3-point lighting, optional cyclorama sweep, and multi-angle turntable renderer.

Run headless via Blender CLI:
    blender -b product.blend -P scripts/blender/turntable_studio.py -- --target Hero --angles 8 --out renders/
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path
import sys
from typing import Optional

try:
    import bpy  # type: ignore
    from mathutils import Vector  # type: ignore
except ImportError:  # pragma: no cover - only runs outside Blender
    bpy = None
    Vector = None


def _compute_bounds(objects: list[object]) -> tuple[object, float]:
    """Return world-space (center, bounding_radius) across target mesh objects."""
    xs: list[float] = []
    ys: list[float] = []
    zs: list[float] = []
    for obj in objects:
        for corner in obj.bound_box:
            world_pt = obj.matrix_world @ Vector(corner)
            xs.append(world_pt.x)
            ys.append(world_pt.y)
            zs.append(world_pt.z)
    if not xs:
        return Vector((0.0, 0.0, 0.0)), 1.0
    min_v = Vector((min(xs), min(ys), min(zs)))
    max_v = Vector((max(xs), max(ys), max(zs)))
    center = (min_v + max_v) * 0.5
    radius = max((max_v - min_v).length * 0.5, 0.1)
    return center, radius


def _add_area_light(
    name: str,
    location: tuple[float, float, float],
    target: object,
    energy: float,
    size: float,
    color: tuple[float, float, float],
) -> object:
    light_data = bpy.data.lights.new(name=name, type="AREA")
    light_data.energy = energy
    light_data.size = size
    light_data.color = color
    light_obj = bpy.data.objects.new(name=name, object_data=light_data)
    bpy.context.scene.collection.objects.link(light_obj)
    light_obj.location = location
    direction = target - light_obj.location
    light_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return light_obj


def setup_and_render_turntable(
    *,
    target_name: Optional[str] = None,
    angles: int = 8,
    resolution: tuple[int, int] = (1280, 1280),
    samples: int = 64,
    focal_mm: float = 85.0,
    elevation_deg: float = 18.0,
    out_dir: Path = Path("renders"),
    engine: str = "CYCLES",
) -> list[str]:
    """Create a balanced 3-point studio rig around the target and render evenly spaced angles."""
    if bpy is None or Vector is None:
        raise RuntimeError("This script must be executed inside Blender's Python environment (bpy).")

    scene = bpy.context.scene
    if target_name:
        coll = bpy.data.collections.get(target_name)
        if coll is not None:
            targets = [obj for obj in coll.all_objects if obj.type == "MESH"]
        else:
            obj = bpy.data.objects.get(target_name)
            targets = [obj] if obj is not None else []
    else:
        targets = [obj for obj in scene.objects if obj.type == "MESH"]

    if not targets:
        raise ValueError("No target mesh objects found to frame.")

    center, radius = _compute_bounds(targets)
    distance = radius * (focal_mm / 18.0) * 1.35

    # Studio 3-point lighting scaled to object radius.
    scale_power = max(radius * radius * 28.0, 20.0)
    _add_area_light(
        "STUDIO_Key",
        (center.x + radius * 2.4, center.y - radius * 2.2, center.z + radius * 2.1),
        center,
        energy=scale_power * 2.2,
        size=radius * 1.8,
        color=(1.0, 0.98, 0.95),
    )
    _add_area_light(
        "STUDIO_Fill",
        (center.x - radius * 2.6, center.y - radius * 1.8, center.z + radius * 1.2),
        center,
        energy=scale_power * 0.75,
        size=radius * 2.4,
        color=(0.88, 0.94, 1.0),
    )
    _add_area_light(
        "STUDIO_Rim",
        (center.x - radius * 0.6, center.y + radius * 2.8, center.z + radius * 1.9),
        center,
        energy=scale_power * 1.6,
        size=radius * 1.2,
        color=(0.95, 0.98, 1.0),
    )

    cam_data = bpy.data.cameras.new("STUDIO_Camera")
    cam_data.lens = focal_mm
    cam_obj = bpy.data.objects.new("STUDIO_Camera", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj

    scene.render.engine = engine
    scene.render.resolution_x, scene.render.resolution_y = resolution
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    if engine == "CYCLES":
        scene.cycles.samples = samples
        scene.cycles.use_denoising = True
        scene.cycles.seed = 42

    out_dir.mkdir(parents=True, exist_ok=True)
    rendered_paths: list[str] = []
    elev_rad = math.radians(elevation_deg)

    for idx in range(max(1, angles)):
        azimuth = (2.0 * math.pi * idx) / max(1, angles)
        horiz = distance * math.cos(elev_rad)
        cam_x = center.x + horiz * math.sin(azimuth)
        cam_y = center.y - horiz * math.cos(azimuth)
        cam_z = center.z + distance * math.sin(elev_rad)
        cam_obj.location = (cam_x, cam_y, cam_z)
        direction = center - cam_obj.location
        cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

        frame_path = out_dir / f"turntable_{idx:03d}.png"
        scene.render.filepath = str(frame_path.resolve())
        bpy.ops.render.render(write_still=True)
        rendered_paths.append(str(frame_path.resolve()))

    return rendered_paths


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render a studio multi-angle turntable in Blender.")
    parser.add_argument("--target", default=None, help="Target object or collection name.")
    parser.add_argument("--angles", type=int, default=8, help="Number of evenly spaced camera angles.")
    parser.add_argument("--width", type=int, default=1280, help="Output image width in pixels.")
    parser.add_argument("--height", type=int, default=1280, help="Output image height in pixels.")
    parser.add_argument("--samples", type=int, default=64, help="Cycles samples per frame.")
    parser.add_argument("--focal", type=float, default=85.0, help="Camera focal length in mm.")
    parser.add_argument("--elevation", type=float, default=18.0, help="Camera elevation in degrees.")
    parser.add_argument("--engine", default="CYCLES", choices=("CYCLES", "BLENDER_EEVEE_NEXT"))
    parser.add_argument("--out", type=Path, default=Path("renders"), help="Output directory.")
    return parser.parse_args(argv)


def main() -> int:
    raw_argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    args = _parse_args(raw_argv)
    paths = setup_and_render_turntable(
        target_name=args.target,
        angles=args.angles,
        resolution=(args.width, args.height),
        samples=args.samples,
        focal_mm=args.focal,
        elevation_deg=args.elevation,
        out_dir=args.out,
        engine=args.engine,
    )
    print(f"Rendered {len(paths)} turntable frame(s) to {args.out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
