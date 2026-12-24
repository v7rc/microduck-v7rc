import json
from pathlib import Path
import runpy, sys, tempfile, unittest, zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bridge"))
from console_content import scenes, scene_for_root
from console_updates import install_scenes
from scene_pack import append_v2
import importlib.util


class ScenePacks(unittest.TestCase):
    def test_forbidden_references(self):
        for content in [
            '<texture type="2d" file="../x.png"/>',
            '<mesh file="/tmp/a.obj"/>',
            '<mesh vertex="0 0 0" face="0 1 2"/>',
            '<include file="a"/>',
            "<material><plugin/></material>",
        ]:
            with self.subTest(content=content), self.assertRaises(ValueError):
                append_v2(
                    ET.Element("mujoco"),
                    ET.fromstring(
                        f"<scene><asset>{content}</asset><worldbody/></scene>"
                    ),
                    None,
                    None,
                )

    @unittest.skipUnless(
        importlib.util.find_spec("mujoco") and (ROOT / "microduck_rl/src").is_dir(),
        "requires simulator",
    )
    def test_round_trip(self):
        import mujoco

        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            pack = base / "pack.zip"
            runpy.run_path(str(ROOT / "scripts/build-room-pack.py"))["build"](pack)
            stage = base / "stage"
            stage.mkdir()
            items = install_scenes(ROOT, pack, stage)
            target = base / "installed pack"
            stage.rename(target)
            scene_for_root(ROOT, target / items[0]["name"], base / "active.xml")
            model = mujoco.MjModel.from_xml_path(str(base / "active.xml"))
            self.assertGreater(model.mesh("cushion").id, 0)
            self.assertGreater(model.texture("parquet").id, 0)
            self.assertIn("living-room", scenes(ROOT))
            self.assertIn("living-room-v2", scenes(ROOT))
            with zipfile.ZipFile(pack, "w") as z:
                z.writestr(
                    "scenes.json",
                    json.dumps(
                        dict(schema=1, scenes=[dict(id="legacy", title="Legacy")])
                    ),
                )
                z.writestr(
                    "legacy.xml",
                    '<worldbody><geom type="sphere" size=".1"/></worldbody>',
                )
            self.assertEqual(install_scenes(ROOT, pack, base)[0]["id"], "legacy")

    def test_update_prefers_schema_two_and_keeps_legacy_fallback(self):
        from console_updates import candidates, REPO

        tag = "v0.1.0-preview.12"
        assets = []
        with tempfile.TemporaryDirectory() as directory:
            for name in ("microduck-scenes.zip", "microduck-scenes-v2.zip", "microduck-scenes-merge.zip"):
                for path in (name, name + ".sha256"):
                    assets.append(
                        dict(
                            name=path,
                            state="uploaded",
                            browser_download_url=f"https://github.com/{REPO}/releases/download/{tag}/{path}",
                        )
                    )
                result = candidates(
                    Path(directory), tag[1:], [dict(tag_name=tag, assets=assets)]
                )
                self.assertEqual(result["scenes"]["name"], name)

    def test_manual_preview11_copy_does_not_mask_bundled_scene(self):
        from console_content import content_root

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            base = content_root(root)
            base.mkdir(parents=True)
            item = dict(id="living-room-v2", title="update", path=__file__)
            for schema in [1, 2]:
                (base / "scenes.json").write_text(
                    json.dumps(dict(schema=schema, items=[item]))
                )
                self.assertEqual(
                    scenes(root)["living-room-v2"]["title"] == "update", schema == 2
                )

    def test_partial_updates_keep_older_scenes_across_schemas(self):
        from console_updates import merge_scenes
        from console_content import content_root

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            base = content_root(root)
            base.mkdir(parents=True)
            old = ["grid-maze", "living-room", "living-room-v2"]
            receipt = {"items": [dict(id=k, title=k, path=__file__) for k in old]}
            for key, schema in [("living-room-v2", 2), ("grid-maze", 1)]:
                name = key + ".xml"
                (base / name).touch()
                update = [dict(id=key, title=key, name=name)]
                items = merge_scenes(receipt, update, base, schema)
                self.assertEqual([item["id"] for item in items], old)
                receipt = dict(items=items, schema=schema)
                (base / "scenes.json").write_text(json.dumps(receipt))
                self.assertEqual(scenes(root)["living-room-v2"]["path"], base / "living-room-v2.xml")
                self.assertEqual(items[1]["path"], __file__)
