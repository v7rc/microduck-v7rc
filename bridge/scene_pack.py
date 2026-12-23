"""Schema 2 accepts static scenery, inline triangle meshes and local PNGs only."""

import io
import math
import re

TEXTURE = re.compile(r"textures/[a-z][a-z0-9_-]{0,47}\.png")
FIELDS = {
    "geom": "type name pos size quat euler rgba contype conaffinity friction material mesh",
    "light": "name type pos dir diffuse specular attenuation castshadow",
    "texture": "name type file",
    "material": "name texture texrepeat specular shininess emission rgba",
    "mesh": "name vertex face",
}
TYPES = {
    "geom": {"box", "sphere", "cylinder", "capsule", "ellipsoid", "mesh"},
    "texture": {"cube", "2d"},
    "light": {"point", "directional", "spot"},
}


def unpack_texture(bundle, stage, name):
    from PIL import Image

    if not TEXTURE.fullmatch(name):
        raise ValueError("Invalid texture path")
    dst = stage / name
    if dst.exists():
        return
    data = bundle.read(name)
    with Image.open(io.BytesIO(data), formats=["PNG"]) as im:
        if max(im.size) > 2048 or im.mode not in ("RGB", "RGBA") or im.is_animated:
            raise ValueError("Unsupported texture format or dimensions")
        im.load()
        dst.parent.mkdir(exist_ok=True)
        im.save(dst, format="PNG")


def validate_leaf(e, allowed):
    if e.tag not in allowed or len(e) or set(e.attrib) - set(FIELDS[e.tag].split()):
        raise ValueError("Unsupported scene element or attribute")
    if e.tag in TYPES and e.get("type") not in TYPES[e.tag]:
        raise ValueError("Unsupported scene type")
    if e.tag == "mesh":
        v = e.get("vertex", "").split()
        f = e.get("face", "").split()
        if (
            not 12 <= len(v) <= 30000
            or len(v) % 3
            or not 3 <= len(f) <= 60000
            or len(f) % 3
        ):
            raise ValueError("Invalid mesh dimensions")
        if any(not math.isfinite(float(x)) or abs(float(x)) > 100 for x in v) or any(
            not 0 <= int(i) < len(v) // 3 for i in f
        ):
            raise ValueError("Invalid mesh coordinates or triangle indices")
    if e.tag == "geom" and e.get("type") == "mesh":
        if e.get("contype") != "0" or e.get("conaffinity") != "0":
            raise ValueError("Use primitives for collisions")


def append_v2(scene, fragment, bundle, stage):
    if (
        fragment.tag != "scene"
        or fragment.attrib
        or sorted(e.tag for e in fragment) != ["asset", "worldbody"]
    ):
        raise ValueError("Expected asset and worldbody in scene")
    assets = fragment.find("asset")
    world = fragment.find("worldbody")
    if (
        assets.attrib
        or world.attrib
        or len(assets) > 64
        or len(world) > 800
        or len(world.findall("light")) > 4
        or len(assets.findall("texture")) > 8
    ):
        raise ValueError("Scene exceeds limits")
    for e in assets:
        validate_leaf(e, {"texture", "material", "mesh"})
        if e.tag == "texture":
            unpack_texture(bundle, stage, e.get("file", ""))
    for e in world:
        validate_leaf(e, {"geom", "light"})
    scene.extend([assets, world])
