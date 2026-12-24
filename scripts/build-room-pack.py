"""Export the bundled living room as a portable Schema 2 scene update."""

from pathlib import Path
import xml.etree.ElementTree as ET
import hashlib
import json
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bridge"))
from console_content import BUILTIN_SCENES


def build(output):
    name = "living-room-v2"
    entry = BUILTIN_SCENES[name]
    source = ROOT / entry["path"]
    scene = ET.parse(source)
    fragment = ET.Element("scene")
    fragment.extend([scene.find("asset"), scene.find("worldbody")])
    manifest = {"schema": 2, "scenes": [{"id": name, "title": entry["title"]}]}
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr("scenes.json", json.dumps(manifest))
        bundle.writestr(name + ".xml", ET.tostring(fragment))
        for tex in fragment.findall("asset/texture"):
            path = tex.attrib["file"]
            bundle.write(source.parent / path, path)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(".zip.sha256").write_text(f"{digest}  {output.name}\n")


if __name__ == "__main__":
    build(ROOT / "dist/living-room-v2/microduck-scenes-merge.zip")
