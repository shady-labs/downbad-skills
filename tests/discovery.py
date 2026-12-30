"""Check skills.sh visibility separately from direct installation. Offline unless --live."""
import html
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor

SOURCE = "shady-labs/downbad-skills"
BRAND = "pninefive"
SKILLS = sorted(p.parent.name for p in Path(__file__).resolve().parents[1].glob("skills/*/SKILL.md"))


def fetch(path):
    # Use the public page host directly. Treat unexpected redirects as inconclusive.
    base = "https://skills.sh/" if path.startswith("api/") else "https://www.skills.sh/"
    result = subprocess.run([
        "curl", "-q", "-sS", "--proto", "=https", "--max-time", "15", "--retry", "1",
        "--max-filesize", "2000000", "-w", "\\n%{http_code}", base + path,
    ], capture_output=True)
    if result.returncode:
        return 0, ""
    body, _, status = result.stdout.rpartition(b"\n")
    return int(status), body.decode("utf-8", "replace")


def listing(skill, status, page):
    if status == 404:
        return "missing"
    if status != 200:
        return "unknown"
    # Missing skills can still return HTTP 200 with the correct title.
    visible = re.sub(r"<(script|style)\b.*?</\1>", "", page, flags=re.S | re.I)
    text = " ".join(html.unescape(re.sub("<[^>]+>", " ", visible)).split())
    if "available in this repository" in text and f"404 {skill} " in text:
        return "missing"
    command = f"npx skills add https://github.com/{SOURCE} --skill {skill}"
    return "found" if re.search(re.escape(command) + r"(?:\s|$)", text) else "unknown"


def search(term, status, body):
    # Same anonymous lookup as skills find. Treat schema changes as inconclusive.
    if status != 200:
        return None
    try:
        data = json.loads(body)
        rows = data["skills"]
        if data["query"] != term or not isinstance(rows, list):
            return None
        return {row["id"]: row.get("installs") for row in rows if row["source"] == SOURCE}
    except (ValueError, TypeError, KeyError, AttributeError):
        return None


def live():
    if len(SKILLS) != 7 or not all(re.fullmatch(r"downbad-[a-z-]+", s) for s in SKILLS):
        sys.exit("Validate the local skill catalog first.")
    paths = [f"{SOURCE}/{s}" for s in SKILLS]
    terms = [BRAND, *SKILLS]
    paths.extend(f"api/search?q={term}&limit=50" for term in terms)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = dict(zip(paths, pool.map(fetch, paths)))
    matches = {t: search(t, *results[f"api/search?q={t}&limit=50"]) for t in terms}
    states = set()
    print("skill  page  name-search  pninefive-search  installs")
    for skill in SKILLS:
        key = f"{SOURCE}/{skill}"
        row = [listing(skill, *results[key])]
        for term in (skill, BRAND):
            hits = matches[term]
            row.append("unknown" if hits is None else "found" if key in hits else "missing")
        states.update(row)
        installs = (matches[skill] or {}).get(key)
        print(skill, *row, installs if type(installs) is int else "unavailable")
    return 2 if "unknown" in states else int("missing" in states)


class Visibility(unittest.TestCase):
    def test_direct_page(self):
        skill = "downbad-setup"
        command = f"npx skills add https://github.com/{SOURCE} --skill {skill}"
        self.assertEqual(listing(skill, 200, f"<code>{command}</code>"), "found")
        absent = f"<script>{command}</script>404 {skill} isn’t available in this repository."
        self.assertEqual(listing(skill, 200, absent), "missing")
        self.assertEqual(listing(skill, 200, command + "-other"), "unknown")
        self.assertEqual(listing(skill, 429, ""), "unknown")

    def test_search_identity(self):
        key = f"{SOURCE}/downbad-setup"
        data = {"query": BRAND, "skills": [{"id": key, "source": "another/repo"}]}
        self.assertEqual(search(BRAND, 200, json.dumps(data)), {})
        data["skills"] = [{"id": key, "source": SOURCE, "installs": 0}]
        self.assertEqual(search(BRAND, 200, json.dumps(data)), {key: 0})
        self.assertIsNone(search(BRAND, 200, "{}"))
        self.assertIsNone(search(BRAND, 503, ""))


if __name__ == "__main__":
    if sys.argv[1:] == ["--live"]:
        sys.exit(live())
    unittest.main()
