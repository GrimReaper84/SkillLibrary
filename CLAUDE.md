# CLAUDE.md

This repository is a Claude Code plugin marketplace (`.claude-plugin/marketplace.json`) with the
user's workflow skills. See `README.md` for structure and use.

## Rules for changes

- **Everything is English** (skills, baseline, template, README). Projects choose their own
  language in their rules file; the skills adapt to it.
- **The section numbers 1–11 of `project-rules-template.md` are a contract** with every project's
  `.claude/project-rules.md` and with all skills. Never renumber; a new topic goes into an existing
  section or into section 11. Same for the fixed keys of section 3 and the plan sections 11/12/13.
- **Generic vs. project-specific:** a rule that would help every project goes into
  `plugins/java-workflow/baseline.md` or the skill; anything naming a concrete class, path or game
  belongs in a project's rules file, not here.
- **Skills cannot read plugin files at runtime** (Claude Code blocks reads outside the project, also
  `!` commands). Shared content is embedded via `<!-- BEGIN INCLUDE <path> -->` blocks: edit the source
  (`plugins/java-workflow/baseline.md`, `project-rules-template.md`), never the block, then run
  `python3 scripts/sync_includes.py`. A skill that needs another skill's instructions invokes it with
  the Skill tool (`java-workflow:java-code-quality-reviewer`) instead of reading its file.
- After a change: `python3 scripts/sync_includes.py --check` (also catches broken skill frontmatter), `claude plugin validate .` and `claude plugin validate plugins/<plugin>`, then raise
  the plugin's `version` (semver: wording fix = patch, new rule/step = minor, changed section
  contract = major).
- Proposals from projects arrive in `<project>/LIBRARY_FEEDBACK.md`; process them with the
  local skill `process-library-feedback` (`.claude/skills/`).
- Git is read-only for Claude (global rule): suggest commit messages, never commit.
