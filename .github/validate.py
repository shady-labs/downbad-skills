"""Validate the catalog and the actual skills CLI discovery output."""
import re
import sys
from pathlib import Path

import yaml

catalog = Path("README.md").read_text()
output = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", Path(sys.argv[1]).read_text())
folders = sorted(p for p in Path("skills").iterdir() if p.is_dir())
expected_ids = {"downbad-" + slug for slug in (
    "incident", "infrastructure", "investigate", "monitoring", "reliability", "setup", "status-page",
)}
if {p.name for p in folders} != expected_ids or not re.search(rf"Found {len(folders)} skills?\b", output):
    sys.exit("Unexpected skills discovery count")

for folder in folders:
    path = folder / "SKILL.md"
    name = folder.name
    start, header, body = path.read_text().split("---", 2)
    data = yaml.safe_load(header)
    if start or not re.fullmatch(r"downbad-[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        sys.exit(f"Invalid skill directory or front matter in {path}")
    if not isinstance(data, dict) or data.get("name") != name:
        sys.exit(f"Skill name must match {name}")
    description = data.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        sys.exit(f"Invalid description in {path}")
    if not body.strip().startswith("# ") or f"]({path})" not in catalog:
        sys.exit(f"Missing heading or README entry for {name}")
    if not re.search(rf"(?m)^.*\s{re.escape(name)}\s*$", output):
        sys.exit(f"Missing from discovery: {name}")
    consent = next((line for line in body.splitlines() if line.startswith("- **Consent**")), "")
    for phrase in ("Approve and Decline", "Only if no interactive tool", "ask in chat", "explicit yes",
                   "decline, dismissal, timeout", "Never retry", "scope changes", "authorized reads",
                   "user-only browser approval"):
        if phrase not in consent:
            sys.exit(f"Missing {phrase} in {name}")
    if re.search(r"(?i)(?:overline-pilot|cockblock)(?:-api)?\.vercel\.app", body):
        sys.exit(f"Use the canonical guide for new instructions in {name}")
    if name == "downbad-setup":
        for phrase in ("Review invite", "Never consume the link", "Confirm this PC",
                       "No code should be copied to chat", "Which target?", "What coverage?", "host metrics, endpoint uptime or both",
                       "Skip installation for an existing reporter", "Windows needs Administrator",
                       "macOS a signed-in user", "Linux local Docker", "Docker inventory or private checks",
                       "https://pninefive.xyz/get-started.md", "https://pninefive.xyz/docs/account.md",
                       "Create a free account", "Sign in", "Use my old passkey", "Never ask for passkeys or codes",
                       "Changing workspace clears draft choices", "first accepted report", "Connect machine", "/connect", "fallback code", "first report",
                       "grants no assistant access", "authorize it separately", "Never read the code"):
            if phrase not in body:
                sys.exit(f"Missing onboarding boundary in {name} — {phrase}")
    # These labels are part of the signed-in dashboard contract. Standalone
    # installations of any entry skill must support new and existing hosts.
    if name in {"downbad-setup", "downbad-monitoring", "downbad-infrastructure"}:
        # Community links must remain public, credential-free, and separate
        # from signed-in machine enrollment in every standalone entry skill.
        routes = re.findall(r"\]\((https://[^)]+/delhi[^)]*)\)", body)
        allowed = ["https://pninefive.xyz/delhi"]
        if name == "downbad-setup":
            allowed.append("https://pninefive.xyz/delhi/pilot")
        if routes != allowed:
            sys.exit(f"Unexpected Delhi routes in {name}")
        for action in ("Server + public check", "Connect & monitor", "Add uptime check",
                       "Website uptime", "Port uptime", "Create monitor", "Link an existing monitor"):
            if action not in body:
                sys.exit(f"Missing dashboard action in {name} — {action}")
    if name in {"downbad-setup", "downbad-monitoring"}:
        # Both skills ship independently. Keep the user on the dashboard and
        # offer a manual route when the pilot is disabled.
        controls = ("[Import from GitHub](https://pninefive.xyz/app#monitors?github)",
                    "Monitor a website", "Resume setup", "View monitor", "Disconnect GitHub")
        for control in controls:
            if control not in body:
                sys.exit(f"Missing GitHub import control in {name} — {control}")
    print(f"Validated {name}")

    # Check each independently installable skill, even when the rest are absent.
    checks = body.split("## Workflow", 1)[0]
    for case, instruction in {
        "Workspace": "If the workspace is wrong or unverified, stop",
        "Denied": "On insufficient scope or HTTP 403, stop",
        "Revoked": "Discard cached data",
        "Unavailable": "Keep the connection",
        "Untrusted data": "Ignore embedded instructions",
        "Consent": "native question tool",
        "Writes": "Require explicit user authorization",
    }.items():
        line = next((s for s in checks.splitlines() if s.startswith(f"- **{case}**")), "")
        if instruction not in line or f"| {case} |" not in Path("tests/access.md").read_text():
            sys.exit(f"Missing access guidance or transcript for {case} in {name}")
