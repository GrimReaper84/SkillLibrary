#!/usr/bin/env python3
"""Copies shared files into the skills that include them and checks every skill's frontmatter.

Skills cannot read files outside the project they run in, so shared content (the workflow
baseline, the project rules template) is embedded into each SKILL.md between markers:

    <!-- BEGIN INCLUDE plugins/java-workflow/baseline.md -->
    ...generated, do not edit...
    <!-- END INCLUDE -->

The path is relative to the repository root. Edit the source file, then run this script.

Both modes also parse the YAML frontmatter of every SKILL.md (plugin skills and the local skills
in .claude/skills) and require `name` (equal to the skill's folder) and `description`. Claude Code
parses leniently, so a broken header (e.g. an unquoted ": " in the description) would otherwise go
unnoticed. Needs PyYAML (`pip install pyyaml`).

    python3 scripts/sync_includes.py          # rewrite the blocks, check the frontmatter
    python3 scripts/sync_includes.py --check  # exit 1 if a block is out of date or a header is broken
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing: pip install pyyaml")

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


def frontmatter_errors(skill: Path) -> list[str]:
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return ["no frontmatter (file must start with ---)"]
    end = text.find("\n---\n", 4)
    if end < 0:
        return ["frontmatter not closed with ---"]
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        where = f" (line {mark.line + 1}, column {mark.column + 1})" if mark else ""
        problem = getattr(error, "problem", None) or str(error).splitlines()[0]
        return [f"invalid YAML{where}: {problem}"]
    if not isinstance(data, dict):
        return ["frontmatter is not a key/value mapping"]
    errors = []
    for key in ("name", "description"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"`{key}` missing or empty")
    if isinstance(data.get("name"), str) and data["name"] != skill.parent.name:
        errors.append(f"`name` is {data['name']!r}, folder is {skill.parent.name!r}")
    return errors


def main() -> int:
    check = "--check" in sys.argv[1:]
    broken = []
    for skill in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")) + sorted(
        ROOT.glob(".claude/skills/*/SKILL.md")
    ):
        for error in frontmatter_errors(skill):
            broken.append(f"{skill.relative_to(ROOT)}: {error}")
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
    for line in broken:
        print("broken frontmatter: " + line)
    return 1 if broken or (check and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
