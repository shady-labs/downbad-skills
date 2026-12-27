"""Rehearse seven fresh + upgraded Codex project skills, without user settings."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LEGACY = "35a477cebb8b77c3ab6fa96fdd3030a4bedd17ce"
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))


def install(cli, client, source):
    # The CLI only sees a throwaway project and home, never a real agent profile.
    home = client / "home"
    home.mkdir(exist_ok=True)
    env = dict(PATH=os.environ["PATH"], HOME=str(home), CODEX_HOME=str(home / ".codex"),
               DISABLE_TELEMETRY="1", CI="1")
    subprocess.run(["node", str(cli), "add", str(source), "--copy", "--skill", "*",
                    "--agent", "codex", "--yes"], cwd=client, env=env, timeout=60,
                   check=True, stdout=subprocess.DEVNULL)
    target = client / ".agents/skills"
    copies = list(client.rglob("SKILL.md"))
    if len(copies) != 7 or set(copies) != {target / p.parent.name / p.name for p in SKILLS}:
        raise ValueError("Unexpected installed IDs, duplicate or missing skills")
    for path in copies:
        if path.is_symlink() or path.read_bytes() != (source / "skills" / path.relative_to(target)).read_bytes():
            raise ValueError(f"Stale or linked skill: {path.parent.name}")
    return target


def rehearse(cli):
    with tempfile.TemporaryDirectory() as d:
        base = Path(d)
        old = base / "before"
        for path in SKILLS:
            relative = path.relative_to(ROOT)
            (old / relative).parent.mkdir(parents=True)
            (old / relative).write_bytes(subprocess.check_output(
                ["git", "show", f"{LEGACY}:{relative.as_posix()}"], cwd=ROOT))
        for mode in ("fresh", "upgraded"):
            client = base / mode
            client.mkdir()
            if mode == "upgraded":
                install(cli, client, old)
            target = install(cli, client, ROOT)
            for path in SKILLS:
                print(mode, (target / path.parent.name).name, "OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cli", type=Path, help="skills@1.12.2 bin/cli.mjs path")
    rehearse(parser.parse_args().cli.resolve(strict=True))
