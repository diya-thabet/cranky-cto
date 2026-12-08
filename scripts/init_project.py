#!/usr/bin/env python3
"""Scaffolds the workflow's files into a project. Never overwrites an existing file.

Usage: init_project.py <project-folder> --name "<Project>" [--lang python|node|dotnet|java|go|rust]
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
AREAS = (
    "01-product", "02-architecture", "03-domain", "04-phases", "05-quality", "06-operations", "07-management",
    "08-user-help", "adr",
)
COPIES = {
    "templates/CLAUDE.md": "CLAUDE.md",
    "templates/docs-README.md": "docs/README.md",
    "templates/llm_guidelines.md": "docs/00-llm/llm_guidelines.md",
    "templates/llm_hands_off.md": "docs/00-llm/llm_hands_off.md",
    "templates/still_wanted_from_team.md": "docs/07-management/still_wanted_from_team.md",
    "templates/adr.md": "docs/adr/0000-template.md",
    "templates/pull_request_template.md": ".github/pull_request_template.md",
    "scripts/merge_guard.py": "tools/ci/merge_guard.py",
    "templates/merge_guard.json": "tools/ci/merge_guard.json",
    "scripts/check_links.py": "tools/docs/check_links.py",
}


LANGUAGES = tuple(sorted(p.stem for p in (SKILL / "templates/ci").glob("*.yml")))
CI_CHECKS = ["build-and-test", "security", "docs"]


def scaffold(root: Path, name: str, today: str, lang: str | None = None) -> list[str]:
    """Writes what is missing and returns the paths written. With a language, its CI starter too, and its jobs
    become the merge guard's required checks."""
    written = []
    files = {target: (SKILL / source).read_text(encoding="utf-8") for source, target in COPIES.items()}
    files.update({f"docs/{area}/README.md": f"# {area}\n\nIndex of this folder.\n" for area in AREAS})
    if lang:
        files[".github/workflows/ci.yml"] = (SKILL / f"templates/ci/{lang}.yml").read_text(encoding="utf-8")
        guard = json.loads(files["tools/ci/merge_guard.json"])
        guard["required_checks"] = CI_CHECKS
        files["tools/ci/merge_guard.json"] = json.dumps(guard, indent=2) + "\n"
    for target, text in files.items():
        path = root / target
        if path.exists():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text.replace("{{PROJECT}}", name).replace("{{DATE}}", today), encoding="utf-8", newline="\n")
        written.append(target)
    return written


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--name", required=True)
    parser.add_argument("--lang", choices=LANGUAGES)
    args = parser.parse_args(argv)
    written = scaffold(args.folder, args.name, datetime.date.today().isoformat(), args.lang)
    print("\n".join(written) if written else "Nothing to add: every file exists.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
