"""Offline contracts for the seven instruction-only plugin skills."""
import json
from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
ICON = "./assets/icon.png"


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PluginTests(unittest.TestCase):
    def test_same_package(self):
        portable = read("plugin.json")
        self.assertEqual(portable.pop("$schema"), "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        listing = portable.pop("extensions")
        self.assertEqual(list(listing), ["com.openai"])
        self.assertEqual(list(listing["com.openai"]), ["interface"])
        interface = listing["com.openai"]["interface"]
        self.assertEqual(interface["displayName"], "pninefive")
        self.assertEqual(interface["developerName"], "shady-labs")
        self.assertEqual(interface["logo"], ICON)
        self.assertEqual(interface["composerIcon"], ICON)
        self.assertEqual(portable["name"], "pninefive")
        self.assertEqual(portable["homepage"], "https://pninefive.xyz")
        self.assertEqual(portable["repository"], "https://github.com/shady-labs/downbad-skills")
        self.assertEqual(interface["websiteURL"], portable["homepage"])
        self.assertEqual(interface["supportURL"], portable["repository"] + "/issues")
        self.assertEqual(portable["author"]["name"], "shady-labs")
        self.assertRegex(portable["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(set(portable), {
            "name", "version", "description", "author", "homepage", "repository", "license", "keywords"
        })
        self.assertEqual(read(".claude-plugin/plugin.json"), portable)
        self.assertEqual(read(".cursor-plugin/plugin.json"), dict(portable, displayName="pninefive", logo=ICON))
        image = (ROOT / ICON).read_bytes()
        self.assertEqual(image[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", image[16:24]), (640, 640))
        self.assertTrue((ROOT / "assets/LICENSE").is_file())

    def test_marketplaces_install_from_this_root(self):
        for path, source in [
            (".claude-plugin/marketplace.json", "./"),
            (".agents/plugins/marketplace.json", {"source": "local", "path": "./"}),
        ]:
            catalog = read(path)
            self.assertEqual(catalog["name"], "shady-labs")
            item, = catalog["plugins"]
            self.assertEqual(item["name"], "pninefive")
            self.assertEqual(item["source"], source)
            self.assertLessEqual(set(item), {"name", "description", "source", "policy", "category"})
            if path.startswith(".agents"):
                self.assertEqual(item["policy"], {"installation": "AVAILABLE", "authentication": "ON_INSTALL"})

    def test_guide_links(self):
        for doc in (ROOT / "docs").glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                path = link.split("#")[0]
                if path and not path.startswith("https://"):
                    self.assertTrue((doc.parent / path).is_file(), f"{doc.name} links to missing {path}")

    def test_only_shared_skills(self):
        for path in ("hooks", "mcp.json", ".mcp.json", ".app.json", ".lsp.json",
                     "commands", "agents", "rules", "scripts", ".codex-plugin"):
            self.assertFalse((ROOT / path).exists(), path)
        skills = set(ROOT.glob("skills/*/SKILL.md"))
        self.assertEqual(len(skills), 7)
        self.assertEqual(set(ROOT.rglob("SKILL.md")), skills)
        for path in (ROOT / "skills").rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            self.assertTrue(path.is_dir() or path in skills, path)


if __name__ == "__main__":
    unittest.main()
