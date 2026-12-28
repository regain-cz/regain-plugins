import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from build_chatgpt import ROOT, SERVICES, build


class WebCatalog(unittest.TestCase):
    def test_brain_copy_guidance(self):
        brain = ROOT / "plugins/regain-brain"
        portable = json.loads((brain / "plugin.json").read_bytes())
        claude = json.loads((brain / ".claude-plugin/plugin.json").read_bytes())
        for field in ("name", "version", "description"):
            self.assertEqual(portable[field], claude[field])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "output"
            build({"brain": "connector_test"}, out)
            with ZipFile(out / "regain-brain.zip") as archive:
                save = archive.read("skills/save-knowledge/SKILL.md").decode()
                intake = archive.read("skills/intake/SKILL.md").decode()
                for skill in (save, intake):
                    for term in ("sourceReferences", "release_expired", "read_operation"):
                        self.assertIn(term, skill)
                for right in ("permissions.read", "permissions.copy", "permissions.edit"):
                    self.assertIn(right, save)
                self.assertNotIn("rejects source-derived saves across libraries", save)
                self.assertNotIn("blocked for publication under the current cross-library policy", intake)

    def test_isolation_and_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            for team in ("alpha", "beta"):
                out = Path(tmp) / team
                apps = {s: "connector_" + team + s for s in SERVICES}
                build(apps, out)
                market = out / "catalog/.agents/plugins/marketplace.json"
                entries = json.loads(market.read_bytes())["plugins"]
                self.assertEqual([x["name"] for x in entries], ["regain-" + s for s in SERVICES])
                for entry in entries:
                    name = entry["name"]
                    src = ROOT / "plugins" / name
                    dest = out / "catalog" / entry["source"]["path"]
                    with ZipFile(out / (name + ".zip")) as z:
                        files = set(z.namelist())
                        shared = {p.relative_to(src).as_posix() for p in src.rglob("*")
                                  if p.is_file() and p.suffix in (".md", ".png")}
                        self.assertEqual(files, shared | {"plugin.json", ".app.json"})
                        for f in files:
                            self.assertEqual(z.read(f), (dest / f).read_bytes())
                            if f in shared:
                                self.assertEqual(z.read(f), (src / f).read_bytes())
                        manifest = json.loads(z.read("plugin.json"))
                        self.assertEqual(manifest["extensions"]["com.openai"].pop("apps"), "./.app.json")
                        self.assertEqual(manifest, json.loads((src / "plugin.json").read_bytes()))
                        self.assertEqual(json.loads(z.read(".app.json"))["apps"],
                                         {name: {"id": apps[name[7:]], "required": True}})
                        for f in ("mcp.json", ".mcp.json"):
                            server = json.loads((src / f).read_bytes())["mcpServers"][name]
                            self.assertEqual(server["url"], f"https://{name[7:]}.regain.cloud/mcp")
                with self.assertRaises(FileExistsError):
                    build(apps, out)

    def test_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "invalid"
            for bad in ({}, {"x": "connector_test"}, {"brain": "plugin_test"},
                        {"mail": "https://example.org"}, {"mail": ""},
                        {"brain": "connector_test", "mail": "connector_test"}):
                with self.assertRaises(ValueError):
                    build(bad, path)
                self.assertFalse(path.exists())
            with self.assertRaises(ValueError):
                build({"brain": "connector_test"}, ROOT / "output")
