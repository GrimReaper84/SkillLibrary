# Skill Library

A Claude Code plugin marketplace with my workflow skills, maintained in one place and used by
every project.

| Plugin | Skills | Purpose |
|---|---|---|
| `project-setup` | `project-onboarder`, `library-feedback` | Sets up `.claude/project-rules.md` for a new project, migrates old local skill copies, refines the rules later; records lessons as proposals for this library |
| `java-workflow` | `java-analyzer`, `javafx-planner`, `java-developer`, `java-code-quality-reviewer` | Feature workflow for Java/JavaFX: analysis → plan → implementation → fresh-context review, with approvals |
| `rulebook-catalog` | `catalog-extractor` | Catalog data from rulebook PDFs/texts into JSON/XML, with page references |

## How it fits together

```
skill library (this repo)                         project
─────────────────────────                         ───────
java-workflow/baseline.md   generic rules   ←──   .claude/project-rules.md   project-specific rules
skills/*/SKILL.md           generic steps         (fixed sections 1–11, template in project-setup)
```

Every skill reads the plugin baseline first, then the project's `.claude/project-rules.md`; the
project rules win where they differ. Skills refer to the project rules by section number, so the
numbering of the template (`plugins/project-setup/skills/project-onboarder/project-rules-template.md`)
is a contract. Section 11 holds project-specific additions per skill.

## Use in a project

Once (per machine), add the marketplace:

```
/plugin marketplace add GrimReaper84/SkillLibrary         # from GitHub
/plugin marketplace add ~/IdeaProjects/SkillLibrary       # or the local clone
```

In the project, run the onboarder (`/plugin install project-setup@skill-library`, then ask
"onboard this project"). It writes `.claude/project-rules.md` and enables the plugins in the
project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "skill-library": { "source": { "source": "github", "repo": "GrimReaper84/SkillLibrary" } }
  },
  "enabledPlugins": {
    "java-workflow@skill-library": true,
    "rulebook-catalog@skill-library": true
  }
}
```

Plugin skills are namespaced: `java-workflow:java-developer`. Claude also picks them by their
description, so "leg los" after a plan still triggers the developer.

## Changing a skill

1. Edit it here. Shared content (`plugins/java-workflow/baseline.md`, the project rules template) is
   embedded into the skills between `<!-- BEGIN INCLUDE … -->` markers, because a skill cannot read
   files outside the project it runs in. Edit the source file, never the embedded block, then run
   `python3 scripts/sync_includes.py` (`--check` only reports stale blocks; both modes also check every skill's YAML frontmatter, needs PyYAML).
2. Try it without installing: `claude --plugin-dir ~/IdeaProjects/SkillLibrary/plugins/java-workflow`
   (loads the working copy for one session).
3. Validate: `claude plugin validate .` (marketplace) and `claude plugin validate plugins/<plugin>`.
4. Raise `version` in `plugins/<plugin>/.claude-plugin/plugin.json` (installed copies only update on
   a new version).
5. Commit and push; in the projects: `/plugin marketplace update skill-library`, then
   `/plugin update <plugin>@skill-library` and restart.

## Feedback loop

```
project session                                  skill library session
───────────────                                  ─────────────────────
lesson learned                                   process-library-feedback (local skill)
  → library-feedback skill                         → collects open entries from all projects
  → LIBRARY_FEEDBACK.md (project inbox)    → user decides each one
  → optional bridge rule in project-rules.md       → edit, sync, validate, raise version
                                                   → marks entries applied/rejected
            ←────────── /plugin update ───────────
```

In a project: "das sollte in die Bibliothek" (or "add this to the library"). Here: "process the
feedback". Project-only lessons go into the project's rules file, never into this library.

## License

MIT – see [LICENSE](LICENSE).
