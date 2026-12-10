#!/usr/bin/env python3
"""Checks for the bot-team protocol. Exit 1 on any failure.

What it enforces, and why each one is here:

  required files   the kit is incomplete without them, and a missing protocol file is
                   the kind of thing nobody notices until they are rebuilding.
  slug parity      the README catalogue and the archetype table must describe the same
                   bots. They drifted once already; a human caught it by hand.
  links            every relative link resolves. A dead link in a rebuild kit sends
                   someone hunting for a file that moved.
  placeholders     template/ is *meant* to hold fill-in prompts, so it is exempt.
                   Everywhere else an angle-bracket token is either a known slot
                   (<slug>, <project>, <task>) or leakage from a half-finished edit.
  filler           {{...}}, lorem, TBD: shipped prose must be written, not outlined.
  secrets          the repository is public and takes contributions.

Usage: python3 tools/validate.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md", "INTAKE.md", "LICENSE", "HISTORY.md",
    "archetypes/README.md",
    "protocols/01-intake-gate.md", "protocols/02-operating-rules.md",
    "protocols/03-connectors-and-credentials.md", "protocols/04-model-routing.md",
    "protocols/05-names-and-brands.md", "protocols/06-hosting-and-channels.md",
    "protocols/07-engineering-and-release.md", "protocols/08-marketing-review.md",
    "template/README.md", "template/bot/profile.md", "template/bot/soul.md",
    "template/bot/connectors.md", "template/bot/routines.md", "template/bot/protocol.md",
    "template/bot/settings.json",
]

# Slots that are legitimate outside template/ — path notation and the worked example.
ALLOWED_TOKENS = {"slug", "project", "task"}

ANGLE = re.compile(r"<([^<>\n]{1,40})>")
CURLY = re.compile(r"\{\{[^}]+\}\}")
FILLER = re.compile(r"\blorem ipsum\b|\bTBD\b", re.I)
SECRET = re.compile(
    r"BEGIN [A-Z ]*PRIVATE KEY|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|github_pat_[A-Za-z0-9_]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}"
    r"|sk_live_[A-Za-z0-9]{8,}|sk-[A-Za-z0-9_-]{20,}"
)
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

SKIP_DIRS = {".git", "__pycache__", "tools"}


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def files(suffixes):
    for p in ROOT.rglob("*"):
        if p.is_file() and p.suffix in suffixes and not SKIP_DIRS.intersection(p.relative_to(ROOT).parts):
            yield p


def main() -> int:
    err: list[str] = []

    for name in REQUIRED:
        if not (ROOT / name).is_file():
            err.append(f"missing required file: {name}")

    # --- slug parity: README catalogue vs archetype table ---------------------
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    arch = (ROOT / "archetypes" / "README.md").read_text(encoding="utf-8")
    readme_slugs = set(re.findall(r"^\| `([a-z][a-z-]+)` \|", readme, re.M))
    arch_slugs = set(re.findall(r"^\| `([a-z][a-z-]+)` \| \*\*", arch, re.M))
    for s in sorted(readme_slugs - arch_slugs):
        err.append(f"slug in README but not in archetypes: {s}")
    for s in sorted(arch_slugs - readme_slugs):
        err.append(f"slug in archetypes but not in README: {s}")
    if not readme_slugs:
        err.append("README catalogue table not found (slug | role | owns | add it when)")

    # --- links, placeholders, filler, secrets ---------------------------------
    for p in files({".md"}):
        text = p.read_text(encoding="utf-8")
        in_template = p.relative_to(ROOT).parts[0] == "template"

        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            if not (p.parent / target.split("#")[0]).exists():
                err.append(f"{rel(p)}: dead link -> {target}")

        if not in_template:
            for token in ANGLE.findall(text):
                if token.lower() not in ALLOWED_TOKENS:
                    err.append(f"{rel(p)}: unfilled placeholder <{token}>")
            if CURLY.search(text):
                err.append(f"{rel(p)}: unfilled {{{{...}}}} placeholder")
            if FILLER.search(text):
                err.append(f"{rel(p)}: placeholder prose (lorem/TBD)")

        if SECRET.search(text):
            err.append(f"{rel(p)}: secret-shaped string")

    for p in files({".json", ".yml", ".yaml", ".sh", ".py"}):
        if SECRET.search(p.read_text(encoding="utf-8", errors="ignore")):
            err.append(f"{rel(p)}: secret-shaped string")

    for line in err:
        print(f"  {line}", file=sys.stderr)
    if err:
        print(f"validate: {len(err)} problem(s)", file=sys.stderr)
        return 1
    print(f"validate: OK ({len(readme_slugs)} bots, {len(REQUIRED)} required files present)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
