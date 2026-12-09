---
name: project-onboarder
description: Prepares a project for the skill-library workflows by writing its standardized, easy-to-read rules file .claude/project-rules.md (fixed sections 1–11) from the code and a short interview, and enables the matching plugins. Later reviews and refines that file – drift against the code, duplicates of the plugin baselines, outdated decisions, new lessons learned – and migrates projects that still carry their own copies of the workflow skills. Use this skill at the start of a new project ("set up the project", "onboard this repo", "richte das Projekt ein"), when the project rules need an overhaul ("refine the project rules", "are the project rules still right", "überarbeite die Projektregeln"), or when a workflow skill reports that .claude/project-rules.md is missing.
---

# Project onboarding

You give a project the one file every workflow skill of the library reads first:
`.claude/project-rules.md`. It holds only what is specific to this project, in a fixed structure, so
that a skill finds "project rules section 4" in every project and the user can read the file in a few
minutes. Generic workflow rules live in the plugin baselines and are **not** repeated there.

Both references are at the end of this skill: **Appendix A** is the template with the section
contract, **Appendix B** the baseline of the `java-workflow` plugin, i.e. what the project file must
not repeat. A project that does not use `java-workflow` has no baseline: then sections 2, 6, 8 and 9
carry the full rules.

## Choose the mode

| Situation | Mode |
|---|---|
| No `.claude/project-rules.md`, no old rules file | **Set up** |
| Old local copies of the workflow skills or a rules file elsewhere (e.g. `.claude/skills/_shared/project-rules.md`) | **Migrate** |
| `.claude/project-rules.md` exists | **Refine** |

Ask only if the situation is ambiguous.

## What makes a good rules file

- **Only project-specific content.** If the baseline already says it, leave it out. If the project
  deviates from the baseline, say so explicitly ("Workflow mode: step by step, because …").
- **Fixed sections 1–11**, never renumbered; a section that does not apply has one line saying why.
  Section 3 keeps the fixed keys in its first column, because the skills look paths up by key.
- **One rule per bullet, with its reason in one clause.** A rule without reason gets applied wrongly at
  the edges. Standing user decisions carry their date.
- **Tables** for paths, commands and building blocks; prose only where a rule needs its reason.
- **Verified against the code.** Every class, path and command named in the file exists. Planned
  patterns are marked "planned".
- **Readable in a few minutes:** aim for under ~300 lines. A long design system or reference material
  goes into its own file that the section links to.

## Mode: Set up

1. **Inspect the project** before asking anything: build files (Gradle/Maven, Java version, modules,
   static analysis), `README.md`, `CLAUDE.md`, existing `docs/`, `.gitignore`, package structure,
   tests, data files. Derive what you can: stack, paths, verification command, existing patterns that
   are candidates for section 7.
2. **Interview the user** with AskUserQuestion, recommendation first, at most 4 independent questions
   per round; dependent questions come in the next round. Ask only what the code cannot tell:
   - Round 1: language of files and of communication; workflow mode (streamlined recommended); what is
     the source of truth (rulebook, specification, legacy system); which plugins to enable.
   - Round 2 (depending on the answers): book files and offsets or legacy paths; scope order (core
     first?); compatibility promises (save files, formats); UI modes; may Claude start the app?
   - Standing personal rules the user wants in every project belong in the baseline, not here: note
     them as "candidate for the library" (see below).
3. **Write `.claude/project-rules.md`** from the template. Remove the template comments. Unknown
   content stays a short `TODO: …` line rather than invented text.
4. **Connect the project:**
   - `CLAUDE.md`: a short "Workflows" section that points to `.claude/project-rules.md` and names the
     skills with their plugin names (`java-workflow:java-developer` …). Do not copy rules into it.
   - `.claude/settings.json`: enable the chosen plugins (keep existing keys):
     ```json
     {
       "enabledPlugins": {
         "java-workflow@skill-library": true,
         "rulebook-catalog@skill-library": true
       }
     }
     ```
     If the marketplace is published on GitHub, also add it under `extraKnownMarketplaces`, so other
     contributors get it:
     `"extraKnownMarketplaces": { "skill-library": { "source": { "source": "github", "repo": "<owner>/<repo>" } } }`.
   - Folders from section 3 that hold copyrighted or personal material: make sure they are gitignored.
5. **Stop and report:** the file in a few sentences, the `TODO`s, the candidates for the library, and
   that nothing was committed (with a suggested commit message).

## Mode: Migrate

For projects that still have their own copies of the workflow skills.

1. **Read the old rules file and every local skill completely.** Compare them with the library: the
   baseline is Appendix B; the library skills themselves live in the installed plugins, outside the
   project. If reading them is refused, ask the user once to allow it (`/add-dir` with the plugin or
   library folder) rather than guessing what they contain.
2. **Sort every rule and every skill difference** into one of:
   - **already in the baseline or library skill** → drop it (list it in the report);
   - **project-specific** → the matching section 1–10 of the new file;
   - **project-specific addition to one skill** (extra checkpoint, extra input, catalog format,
     entry points) → section 11 under that skill's name;
   - **generic improvement the library does not have yet** → "candidate for the library", do not put
     it into the project file.
3. **Write `.claude/project-rules.md`** as in Set up, step 3. Keep dated user decisions with their
   dates.
4. **Local skills that the library replaces:** list them and ask before deleting them. Skills that
   exist only in this project (e.g. a legacy analyzer) stay local; update their "read first" line to
   `.claude/project-rules.md` (and the baseline path) and their section references.
5. **Fix references** in `CLAUDE.md`, `README.md` and other tracked docs that point to the old rules
   file or the old skill paths (`grep -rn` for the old path).
6. Connect the project (Set up, step 4) and **stop and report**: what moved where, what was dropped as
   duplicate, the candidates for the library, the deleted/kept local skills, the suggested commit
   message.

## Mode: Refine

1. **Collect the reasons for the overhaul:** the user's request, lessons from the current session
   (rules that were missing, misunderstood or broken), and the checks below.
2. **Check the file:**
   - **Structure:** sections 1–11 present and in order, section 3 keys intact.
   - **Drift against the code:** every class, path, command and package named exists and still plays
     the described role (grep for each one). "Planned" entries that the code has meanwhile introduced.
   - **Duplicates of the baseline** (the baseline may have grown since the file was written).
   - **Outdated decisions:** dated decisions that the code, `DECISIONS.md` or later decisions
     contradict.
   - **Readability:** length, rules without reasons, prose that should be a table, contradictions
     between sections, content that belongs in `CLAUDE.md` (architecture) or in a decisions log.
3. **Present the proposed changes** as a short list (section | change | reason), with generic
   improvements marked as "candidate for the library". Ask with AskUserQuestion where a change alters
   a rule rather than fixing drift.
4. **Apply the approved changes**, then stop and report with a suggested commit message.

## Candidates for the library

Some rules turn out to be generic: they would help every project, not just this one. Do not edit the
library from a project session. List them in the report and offer to record them with the
`library-feedback` skill (same plugin): it writes each one as a ready-to-apply proposal into
`LIBRARY_FEEDBACK.md`, which is processed centrally in the skill library repository, so every
project gets the change with the next plugin update.

## Do not

- Never invent project facts. Unknown → `TODO` or a question.
- Never renumber sections or rename the keys of section 3.
- No writing git actions. Delete local skill files only after the user approved it.

---

# Appendix A: project rules template

<!-- BEGIN INCLUDE plugins/project-setup/skills/project-onboarder/project-rules-template.md -->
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
<!-- END INCLUDE -->

---

# Appendix B: java-workflow baseline

<!-- BEGIN INCLUDE plugins/java-workflow/baseline.md -->
# Workflow baseline – java-workflow

Shared rules for `java-analyzer`, `javafx-planner`, `java-developer` and
`java-code-quality-reviewer`, embedded at the end of each of them. Every skill applies these rules
and reads the project's rules file `.claude/project-rules.md` ("project rules"). **Where the project rules differ, they win.**

The project rules have fixed sections that the skills refer to by number:
1 project · 2 workflow and approvals · 3 artifacts · 4 sources of truth · 5 scope · 6 code ·
7 building blocks · 8 UI · 9 verification · 10 follow-up · 11 project additions to the skills.
Always read section 11 for the skill you are running.

If `.claude/project-rules.md` does not exist, stop and suggest running the `project-onboarder`
skill (plugin `project-setup`) first. Do not guess the project's paths and commands.

## A. Workflow and approvals

```
java-analyzer → javafx-planner → java-developer → java-code-quality-reviewer
 (code state)    (plan)           (implementation) (final review, diff mode)
```

A project may put its own steps in front (e.g. a legacy analyzer) or beside (`catalog-extractor`);
project rules section 2 lists them.

**Streamlined mode (default).** Saves tokens, because separate documents re-read the same files:

1. **One document** `<feature>_plan.md` (Plans, section 3): code state, source check, scope decisions
   and steps. The analysis skills deliver their results as sections of this plan; separate analysis
   files only if the user asks for them or the plan would otherwise become unreadable (ask first).
2. **One approval** for the whole plan.
3. **All steps in one go**, full verification (section 9) after every step, no stop in between as long
   as the build is green and no user decision is touched.
4. **One** fresh-context review at the end of the feature; the user picks the findings.

**Step-by-step mode** (if project rules section 2 says so, or the user asks): each skill writes its
own file, then stops and reports; the user approves every step.

**Approvals.** A finished plan is *not* an approval to implement. Code is written only when the user
explicitly says so ("go", "implement it", "leg los", "setz das um", "implement step 3"), not even as a
small fix on the side, because the user wants to control when code is written.

**Decisions belong to the user.** Open domain or scope questions are asked with AskUserQuestion:
recommendation as the first option, at most 4 questions per round, and a round only holds questions
that can be answered independently. A question that depends on another answer comes in the next
round, phrased on the basis of that answer. Small technical details that follow clearly from code or
conventions: decide and mention them in the result.

**Git is read-only.** Never commit, stage, stash, push, reset or change branches. Suggest a commit
message instead (language: project rules section 2).

**Language.** Files and reports follow project rules section 2. Templates in the skills are written
in English; translate their headings into the project's file language, keep the numbering.

## B. Hand-over between steps

Each skill reads its predecessors' artifacts from the paths in project rules section 3 and writes
its own there, so the next step can continue in a new session without loss of context. A document of
an older feature may be in the archive; if it is missing entirely, that is not an error: the code
counts, not the documentation.

## C. Sources of truth

- The reference named in project rules section 4 (rulebook, specification) decides, **not** a legacy
  application or memory. Legacy code and its comments are claims, not evidence.
- Every rule and every data value is checked against the source before it counts as confirmed.
  Record it with source, page/section and a paraphrase, or as "no evidence (searched: …)".
- Search spelling variants and translations before concluding "not in the source".
- **Never copy source text verbatim into tracked files** (code, Javadoc, data, UI texts, tracked docs):
  values, names, page references and descriptions in your own words only. Short quotes are allowed in
  untracked working documents if section 4 says so.
- **Invent nothing.** Data only from a source that was actually read.

## D. Code conventions (Java)

- **One top-level type per file.** No nested or inner classes, records, enums or interfaces, not even
  `private`. Helper types get their own file, package-private if only used locally. (Standing user rule.)
- **Packages by feature area.** New classes never into a root package if a feature package fits.
- **Domain logic in the model**, not in controllers, so it is testable. One central method per rule;
  no duplicates between model and view.
- **Null handling** (with NullAway): check nullable fields **directly** (`if (field == null) return;`);
  no local helper variable just for NullAway. Only if a lambda captures the field and NullAway really
  fails the build, solve it structurally.
- **Static analysis findings on intended code** (Error Prone, NullAway, Sonar, …): only if the flagged
  code is deliberate, suppress that one check at the smallest enclosing declaration with a comment
  giving the reason – e.g. `@SuppressWarnings("ReferenceEquality")` on the method when `==` means the
  same instance. Never as a shortcut around a fixable finding, and never disable a check globally in
  the build configuration, because it catches real bugs everywhere else.
- **Javadoc** for public and domain-relevant APIs: purpose, rule reference (source + page + own
  words), preconditions, deliberate deviations. Do not repeat the method name.
- **Modern Java:** code targets the language level of the project's Java version (project rules
  section 6). Prefer the current idiom over older equivalents: `getFirst()`/`getLast()`/`reversed()`
  instead of `get(0)`/`get(size() - 1)`, `Stream.toList()`, `List.of`/`Set.of`/`Map.of` (they reject
  `null`, also in `contains(null)`), records, switch expressions, pattern matching (`instanceof Foo foo`,
  record and type patterns in `switch`), text blocks, unnamed variables `_` for unused lambda and
  catch parameters, flexible constructor bodies where a check must run before `this(…)`/`super(…)`.
  Third-party APIs without the new methods stay as they are.
- **Decimal values** with `BigDecimal` or a fixed integer unit, rounded at exactly one domain-defined
  place. No `double` sums.
- No refactorings outside the task, no global reformatting, no new dependencies without a plan.

## E. UI conventions (JavaFX)

- **Unusable list items stay visible but disabled**, with the reason shown, so the user sees that they
  exist and why they are locked. Disabled controls show no tooltip: put it on a wrapper or use a
  styled "blocked" state.
- **No `setDisable()` from live state in a build method** if the view is not rebuilt when that state
  changes; check in the handler instead and show a warning. (Was a real bug.)
- **Soft warnings instead of hard blocks** unless the rule clearly forbids the action. A GM/free-edit
  mode must be able to override validation.
- **Refresh paths:** when a model change affects another view, plan and implement how that view is
  rebuilt.
- New control types: check the stylesheet, otherwise they fall back to the default Modena look.

## F. Verification

- The full verification command (project rules section 9) is the proof. Report test count and failures.
- **Evidence before claims:** a step, a fix or a feature is finished only when the verification ran in
  this pass after the last change and its output was read. Test numbers come from that run, not from
  older results or memory. "Should be green now" replaces no run. Anything not checked (e.g. UI
  behavior) is named as unchecked in the report.
- **Do not start the application** unless project rules section 9 allows it: the display is usually
  the user's real desktop. The user checks UI behavior.
- No UI test infrastructure (TestFX) without an explicit request. Build domain logic so it is
  testable without UI.
- **Examples from the source as unit tests** (recompute them exactly), plus edge cases.
- Never delete or weaken tests to get green. Broken data is never "repaired" by weakening a test.

## G. Debugging (bug fix without a plan)

1. **Prove the cause before changing anything:** reproduce the error, preferably with a failing unit
   test, otherwise with the concrete code location and the data flow to it. If the cause is a domain
   rule, check the source first: is the code or the expectation wrong?
2. **One hypothesis, one change.** Do not "fix along" several guesses at once.
3. **Fix at the origin**, not at the symptom (the wrong sum in the model, not a correction in the view).
   Look for the same cause in other places.
4. **A regression test** keeps the case; then run the full verification.
5. **Stop after two failed approaches** and report finding, attempts and suspicion to the user instead
   of trying on.

## H. Follow-up after an implementation

Project rules section 10 lists what to update (roadmap, feature status, decisions log, plan archive).
In addition, always:

- If the implementation introduced a pattern that project rules section 7 lists as "planned", replace
  the entry with the real class.
- Name deviations from the plan, new source findings and open points in the final report.
<!-- END INCLUDE -->
