#!/usr/bin/env python3
"""Copies shared files into the skills that include them.

Skills cannot read files outside the project they run in, so shared content (the workflow
baseline, the project rules template) is embedded into each SKILL.md between markers:

    <!-- BEGIN INCLUDE plugins/java-workflow/baseline.md -->
    ...generated, do not edit...
    <!-- END INCLUDE -->

The path is relative to the repository root. Edit the source file, then run this script.

    python3 scripts/sync_includes.py          # rewrite the blocks
    python3 scripts/sync_includes.py --check  # exit 1 if a block is out of date
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(
    r"(<!-- BEGIN INCLUDE (?P<path>\S+) -->\n)(?P<body>.*?)(<!-- END INCLUDE -->)", re.DOTALL
)


def render(text: str) -> str:
    def replace(match: re.Match) -> str:
        source = ROOT / match.group("path")
        if not source.is_file():
            sys.exit(f"include source missing: {match.group('path')}")
        body = source.read_text(encoding="utf-8")
        if not body.endswith("\n"):
            body += "\n"
        return match.group(1) + body + match.group(4)

    return BLOCK.sub(replace, text)


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for skill in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        new = render(text)
        if new != text:
            stale.append(skill.relative_to(ROOT))
            if not check:
                skill.write_text(new, encoding="utf-8")
    for path in stale:
        print(("out of date: " if check else "updated: ") + str(path))
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
