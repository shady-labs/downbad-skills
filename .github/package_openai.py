"""Build the OAuth plugin separately from the instruction-only Git catalogs."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / ".github/openai"


def source_bytes(source):
    if source.resolve() != source:
        raise ValueError(f"Refusing linked file {source}")
    return source.read_bytes()


def public_url(value):
    url = urlsplit(value)
    if (url.scheme != "https" or not url.hostname or url.username is not None
            or url.query or "\\" in value or len(value) > 1024 or any(c.isspace() for c in value)):
        raise argparse.ArgumentTypeError("Use a public HTTPS URL without credentials or query parameters")
    return value


def manifest(privacy_url, terms_url):
    plugin = json.loads(source_bytes(ROOT / "plugin.json"))
    # The portable 1.0.0 server schema rejects OpenAI's required OAuth extension.
    # Use OpenAI's standalone Codex format so installed clients load the server.
    del plugin["$schema"]
    plugin["version"] = "1.1.0"
    plugin["skills"] = "./skills/"
    plugin["mcpServers"] = "./.mcp.json"
    plugin["description"] = "Investigate uptime, server health and incidents in one connected pninefive workspace."
    listing = plugin["extensions"]["com.openai"]
    plugin["interface"] = listing.pop("interface")
    plugin["interface"].update({
        "shortDescription": "Check uptime and server health",
        "longDescription": (
            "For developers and operators using pninefive. Check monitor status, investigate recent failures, "
            "compare deployments with incidents and review server metrics, status pages and alert deliveries. "
            "Connect one workspace with read-only access. Seven skills also help you plan setup and draft updates. "
            "The connection cannot change settings, publish updates or send alerts."
        ),
        "capabilities": ["Check uptime", "Review server health", "Investigate incidents"],
        "defaultPrompt": [
            "Which monitors are down, and when were they last checked?",
            "Show recent CPU and memory readings for my servers.",
            "Did an incident start near a deployment?",
        ],
    })
    if privacy_url:
        plugin["interface"].update({"privacyPolicyURL": privacy_url, "termsOfServiceURL": terms_url})
    listing["review"] = {"test_cases": json.loads(source_bytes(PACKAGE / "cases.json"))}
    listing["publication"] = {"release_notes": "Connect one workspace over OAuth for read-only monitoring alongside seven pninefive skills."}
    return (json.dumps(plugin, ensure_ascii=False, indent=2) + "\n").encode()


def build(path, privacy_url, terms_url):
    skills = sorted(ROOT.glob("skills/*/SKILL.md"))
    if len(skills) != 7:
        raise ValueError("Expected seven skills")
    files = {
        ".codex-plugin/plugin.json": manifest(privacy_url, terms_url),
        ".mcp.json": source_bytes(PACKAGE / "mcp.json"),
    }
    for source in [ROOT / "LICENSE", ROOT / "assets/LICENSE", ROOT / "assets/icon.png", *skills]:
        files[source.relative_to(ROOT).as_posix()] = source_bytes(source)
    # Fixed dates, modes and uncompressed entries keep the small archive reproducible.
    with ZipFile(path, "x") as output:
        for name, data in files.items():
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            output.writestr(entry, data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New ZIP path outside the checkout")
    parser.add_argument("--privacy-url", type=public_url)
    parser.add_argument("--terms-url", type=public_url)
    args = parser.parse_args()
    if bool(args.privacy_url) != bool(args.terms_url):
        parser.error("Provide both --privacy-url and --terms-url or neither")
    if not args.privacy_url:
        print("Draft only. OpenAI review requires approved privacy and terms URLs.")
    build(args.destination, args.privacy_url, args.terms_url)
    print(hashlib.sha256(args.destination.read_bytes()).hexdigest(), args.destination)
