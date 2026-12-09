# Project rules – <project name>

<!--
Template of the skill library (plugin project-setup). The section numbers 1–11 are a contract:
the skills of java-workflow and rulebook-catalog refer to them ("project rules section 4").
Never renumber, never drop a section: a section that does not apply says so in one line
("Not applicable: no UI."). Headings may be translated into the project language.

Writing rules for this file:
- Only what is specific to this project. What the plugin baselines already say is not repeated.
- One rule per bullet, the reason in one clause ("…, because …"). Standing user decisions carry
  their date: "(user decision 2026-11-18)".
- Tables for paths, building blocks and commands; prose only where a rule needs its reason.
- Remove these comments when the file is filled in.
-->

Rules for every workflow skill in this project. Each skill reads this file before it starts. They
complement the plugin baselines (`java-workflow` baseline); where they differ, this file wins.

## Contents

1. Project in one paragraph
2. Workflow and approvals
3. Artifacts: where things live
4. Sources of truth
5. Scope policy
6. Code conventions
7. Proven building blocks
8. UI conventions
9. Verification
10. Follow-up after an implementation
11. Project additions to the skills

---

## 1. Project in one paragraph

<!-- What is built, for whom, with which stack (language level, build tool, main libraries),
where it came from (rebuild of X? legacy app?), what is public. Architecture details stay in CLAUDE.md. -->

## 2. Workflow and approvals

<!-- Only the project's settings and deviations from the baseline: -->

| Setting | Value |
|---|---|
| Workflow mode | streamlined (baseline default) / step by step |
| Steps | `java-analyzer → javafx-planner → java-developer → java-code-quality-reviewer` (+ project-local steps, e.g. a legacy analyzer) |
| Language of files (code comments, Javadoc, data, docs, plans, reports) | <English / German / …> |
| Language of identifiers | <English> |
| Language of questions and reports to the user | <the language the user writes in / German> |
| Commit message suggestions | <language> |

<!-- Confirmed shortcuts (e.g. "a pure UI layout comparison needs only a short plan"),
extra approval rules, extra skills that are local to this project. -->

## 3. Artifacts: where things live

<!-- The keys in the first column are fixed; the skills refer to them by name. Paths are free.
Mark rows that do not exist as "–". -->

| Key | Path |
|---|---|
| Decisions log | `DECISIONS.md` |
| Plans | `docs/plans/<feature>_plan.md`, finished ones in `docs/plans/archive/` |
| Analyses | `docs/analyses/` (`<feature>_java_analysis.md`, finished ones in `archive/`) |
| Catalog reports | `docs/analyses/<catalog>_catalog.md` |
| Feature status | `docs/feature_checklist.md` |
| Roadmap | |
| Main sources | `src/main/java/<package path>/` |
| Tests | `src/test/java/<package path>/` |
| Catalog data | |
| Reference sources | <rulebooks, specifications, legacy code, see section 4> |

`<feature>` is a short snake_case slug in <language>. Which of these folders are tracked by git: <…>.

## 4. Sources of truth

<!-- What decides domain questions (rulebook, specification, legacy system) and how to work with it.
For rulebooks: files and how they were made, search tips (translations, spelling variants),
page computation and offset per book, how tables are read, how page images are rendered,
citation format, what may never be copied into tracked files. -->

## 5. Scope policy

<!-- What comes first (core book, core feature), what is deferred and how it is marked,
compatibility promises (save files, formats, APIs), derived values computed vs. stored. -->

## 6. Code conventions

<!-- Only additions to the baseline: build tooling and static analysis (Error Prone, NullAway, …),
module system rules, nullness annotation style, known warnings, Java version for the
"modern Java" rule, package structure. -->

## 7. Proven building blocks

<!-- Table: task | model class (and how it is used). Grows with the project. A planned pattern is
marked "planned" until a feature introduces it; then the real class replaces the entry. -->

| Task | Model |
|---|---|

## 8. UI conventions

<!-- Additions to the baseline: layout helpers, modes (creation/advancement, GM mode), design system
(colors, fonts, components), how hints and blocked actions are shown. "Not applicable: no UI." -->

## 9. Verification

| What | Command / rule |
|---|---|
| Full verification | `./gradlew build` |
| Fast compile check | `./gradlew compileJava -q` |
| Test results | `build/test-results` |
| Manual UI check | <who does it, how (beta menu, checklist)> |

<!-- Test conventions: fixtures, book examples, what must never be started by Claude. -->

## 10. Follow-up after an implementation

<!-- What to update after a feature: roadmap, feature status, decisions log, archive the plan. -->

## 11. Project additions to the skills

<!-- One subsection per skill that needs project-specific content. Leave out skills without additions.
Typical content: -->

### java-analyzer
<!-- entry points to start the top-down search from, terms to grep for -->

### javafx-planner
<!-- extra inputs (old UI files, legacy analysis), extra plan content -->

### java-developer
<!-- files to read before writing (aggregate root, main controller, persistence) -->

### java-code-quality-reviewer
<!-- project-specific checkpoints: things that caused real problems or are explicit user rules -->

### catalog-extractor
<!-- catalog format (JSON/XML), schema and model file, entry conventions (id, name, sources),
validation command, report extras (e.g. comparison against legacy data) -->
