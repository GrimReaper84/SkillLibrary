---
name: process-library-feedback
description: Collects the open improvement proposals that the library-feedback skill wrote into the projects (<project>/LIBRARY_FEEDBACK.md), lets the user decide each one, applies the accepted ones to the baseline, skills or template of this skill library, syncs the embedded copies, validates, raises the plugin versions and marks the entries as processed. Use this skill in the skill library repository when feedback is to be processed ("process the feedback", "was liegt an Feedback vor", "übernimm die Vorschläge aus Fallout").
---

# Process library feedback

You apply lessons from the projects to the library. Every change here reaches every project with the
next plugin update, so the user decides each entry; you prepare the decision.

Rules for changes to this repository: `CLAUDE.md` (generic vs. project-specific, section contract,
includes, versions). They apply in full.

## Procedure

1. **Find the inboxes:** `ls ~/IdeaProjects/*/LIBRARY_FEEDBACK.md`, plus any project path the
   user names. Reading outside this repository needs the user's permission once; ask for it rather
   than skipping a project. Collect all entries with `Status: open`.
2. **Assess each entry** against the current library (not against the state the proposer saw):
   - already covered → the entry is "already in vX.Y.Z" (or only a wording problem);
   - project-specific after all → reject, suggest moving it into that project's rules;
   - conflicts with another entry or an existing rule → present both;
   - otherwise: final wording, target file and section, and which plugins get a new version.
   Merge entries from different projects that make the same point.
3. **Let the user decide** with AskUserQuestion: per entry apply (as proposed / with your adjusted
   wording) · reject · defer. Recommendation first, at most 4 entries per round. Show the proposed
   text in the question so the decision stands on its own.
4. **Apply the accepted entries.** Edit the source files only (`plugins/java-workflow/baseline.md`,
   a `SKILL.md`, `project-rules-template.md`), never an embedded `BEGIN INCLUDE` block. Keep the style
   of the target file: one rule per bullet, reason in one clause.
5. **Sync and validate:** `python3 scripts/sync_includes.py`, then
   `python3 scripts/sync_includes.py --check`, `claude plugin validate .` and
   `claude plugin validate plugins/<plugin>` for each changed plugin.
6. **Raise the versions** in `plugins/<plugin>/.claude-plugin/plugin.json` of every plugin whose files
   changed, including plugins that only received a synced include (patch: wording, minor: new rule or
   step, major: changed section contract).
7. **Mark the entries** in each project's inbox (needs the user's permission to write there):
   `Status: applied in <plugin> <version>` · `rejected: <reason>` · `deferred: <reason>`. Delete
   nothing; the project's user removes old entries and bridge rules with their next commit.
8. **Report:** per entry the decision and where it landed; the new versions; for each project the
   bridge rules that can now be removed from its `.claude/project-rules.md`; a major change that
   requires projects to update their rules (onboarder in refine mode); the update commands
   (`/plugin marketplace update skill-library`, `/plugin update <plugin>@skill-library`) and suggested
   commit messages for this repository and for each touched project. Git stays read-only.
