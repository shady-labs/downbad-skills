"""Offline contracts for the Git catalogs and the standalone OpenAI submission."""
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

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


class OpenAIPackageTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)

    def package(self, name, *options, success=True):
        path = self.directory / name
        result = subprocess.run(
            [sys.executable, ROOT / ".github/package_openai.py", path, *options], capture_output=True
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertEqual(result.returncode, 2)
            self.assertFalse(path.exists())
        return path

    def test_reproducible_archive(self):
        draft = self.package("draft.zip")
        self.assertEqual(draft.read_bytes(), self.package("again.zip").read_bytes())
        with ZipFile(draft) as archive:
            self.assertIsNone(archive.testzip())
            shared = ["LICENSE", "assets/LICENSE", "assets/icon.png"]
            shared.extend(p.relative_to(ROOT).as_posix() for p in ROOT.glob("skills/*/SKILL.md"))
            self.assertEqual(len(shared), 10)
            self.assertCountEqual(archive.namelist(), [".codex-plugin/plugin.json", ".mcp.json", *shared])
            for path in shared:
                self.assertEqual(archive.read(path), (ROOT / path).read_bytes())
            plugin = json.loads(archive.read(".codex-plugin/plugin.json"))
            self.assertEqual((plugin["name"], plugin["version"]), ("pninefive", "1.1.0"))
            listing = plugin["extensions"]["com.openai"]
            self.assertNotIn("$schema", plugin)
            self.assertEqual(plugin["skills"], "./skills/")
            self.assertEqual(plugin["mcpServers"], "./.mcp.json")
            interface = plugin["interface"]
            self.assertNotIn("privacyPolicyURL", interface)
            self.assertNotIn("termsOfServiceURL", interface)
            self.assertLessEqual(len(interface["shortDescription"]), 30)
            self.assertEqual(interface["logo"], ICON)
            self.assertTrue(listing["publication"]["release_notes"])
            cases = listing["review"]["test_cases"]
            self.assertEqual(len(cases["positive"]), 5)
            self.assertEqual(len(cases["negative"]), 3)
            for case in cases["positive"] + cases["negative"]:
                self.assertTrue(case["prompt"] and case["description"])
            for case in cases["positive"]:
                self.assertTrue(case["tools_triggered"] and case["expected_behavior"])

    def test_public_oauth_client_only(self):
        with ZipFile(self.package("oauth.zip")) as archive:
            mcp = json.loads(archive.read(".mcp.json"))
        api = "https://api.pninefive.xyz"
        auth = {
            "type": "oauth",
            "authorizationServerBase": api,
            "authorizationUrl": "https://pninefive.xyz/app/auth/oauth/authorize",
            "tokenUrl": api + "/oauth/token",
            "resource": api + "/mcp",
            "client": {"mode": "provided", "clientId": "pninefive-openai", "tokenEndpointAuthMethod": "none"},
            "baseScopes": ["monitors:read", "incidents:read", "servers:read", "status:read", "alerts:read", "deployments:read"],
        }
        # Reject extra servers, headers, credentials, launch commands or write scopes.
        self.assertEqual(mcp, {"mcpServers": {"pninefive": {
            "url": api + "/mcp", "extensions": {"com.openai": {"auth": auth}},
        }}})

    def test_policy_links_supplied_together(self):
        terms = "https://example.org/terms"
        privacy = "https://example.org/privacy"
        self.package("missing.zip", "--terms-url", terms, success=False)
        for bad in ["http://example.org", "https://u:p@example.org", "https://example.org/?key=x"]:
            self.package("bad.zip", "--terms-url", terms, "--privacy-url", bad, success=False)
        with ZipFile(self.package("review.zip", "--privacy-url", privacy, "--terms-url", terms)) as archive:
            interface = json.loads(archive.read(".codex-plugin/plugin.json"))["interface"]
            self.assertEqual(interface["termsOfServiceURL"], terms)
            self.assertEqual(interface["privacyPolicyURL"], privacy)


if __name__ == "__main__":
    unittest.main()
