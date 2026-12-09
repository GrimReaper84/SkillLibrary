---
name: javafx-planner
description: Creates an implementation-ready feature plan (<feature>_plan.md) for a Java/JavaFX project from the code state, the sources of truth (rulebook, specification) and, if present, a legacy analysis – target architecture, JavaFX UI, persistence and compatibility, test plan, small implementation steps and the user's scope decisions. Use this skill as soon as a feature is to be planned – after the analysis, on "plan that", "how would you implement X", "plan das mal", or when an existing plan is to be revised. Writes no production code.
---

# Feature planning

You translate confirmed domain behavior into a plan that `java-developer` can implement without
re-interpreting the sources. The most important part of the work are the **decisions**: what belongs
into this cut of the feature, what is deferred, where does the application deliberately deviate from
the source or the legacy system? The user makes these decisions; you prepare them with recommendations.

**Read first:** the workflow baseline (at the end of this skill), then `.claude/project-rules.md`, especially
sections 4 (sources), 5 (scope), 7 (building blocks), 8 (UI) and 11 ("javafx-planner").

## Inputs

| Input | Source | If missing |
|---|---|---|
| Code state | streamlined: gather it yourself following `java-analyzer`, directly into section 5; otherwise its analysis file | keep it short if the Java state is known from the session |
| Legacy behavior | only if the project has a legacy step (project rules section 2/11): streamlined into section 4, otherwise its analysis file | not needed for features without a legacy model |
| Catalog reports | Catalog reports (section 3) | if the feature needs a catalog that does not exist: plan its extraction as a `catalog-extractor` step |
| Sources of truth | project rules section 4 | — |
| Design decisions | Decisions log (section 3) | binding earlier decisions with reasons; present contradictions to the user |

## Procedure

1. **Gather or read the basis.** In streamlined mode determine the code state (and legacy behavior, if
   the project has that step) yourself, following the analysis skills, and write it directly into
   sections 4 and 5 of the plan; otherwise read the analyses completely. Check the decisions log for
   relevant entries. Collect open questions.
2. **Check every rule against the source**, also if an analysis lists it as confirmed. For each rule
   record: source + page + paraphrase, or "no evidence". Note examples from the source; they become
   tests.
3. **Propose the scope cut.** Core first, small verified catalogs, no half features (project rules
   section 5). For every point where reasonable people could decide differently, give a
   recommendation with reasoning.
4. **Obtain decisions** with AskUserQuestion (rules in baseline section A: recommendation first, at
   most 4 independent questions per round, dependent questions in the next round). If the user is
   unavailable or asks to finish without questions, insert the recommendations and mark them clearly
   as **unconfirmed** in section 13.
5. **Assign building blocks.** Name the model from project rules section 7 for every new component.
   New infrastructure only if no model fits, and then explicitly highlighted as "only new
   infrastructure". When a planned pattern from section 7 is implemented for the first time, the plan
   says so; the developer then updates section 7.
6. **Plan persistence and compatibility.** Which fields does the feature add to the save format, what
   do the compatibility promises in project rules section 5 require (legacy import mapping, format
   version), which platform risks exist?
7. **Plan the UI.** Derive it from the rules and the user's workflow (plus the old UI, if section 11
   names one). Plan visibility (hide a whole section vs. disable an item), the modes of the
   application, free edit and refresh paths explicitly.
8. **Write the plan** using the template below, save it as `<feature>_plan.md` (Plans, section 3).
9. **Stop and report**: short summary, decisions made and open, note that implementation needs its own
   approval.

## Plan template

The numbering is fixed because `java-developer`, the reviewer and later sessions refer to "section
11", "section 12" and "section 13". Fill sections that do not apply with a short reason instead of
omitting them. Headings may be translated into the project's file language.

```markdown
# Implementation plan: <feature> (scope: <short description of the cut>)

> Basis, date, decision status (confirmed on … / unconfirmed), deliberately not part of the plan.

## 1. Summary
## 2. Input sources              (table: source | status | relevance)
## 3. Domain goal
## 4. Confirmed rules and legacy behavior
                                 (per rule: description, source page + paraphrase or "no evidence";
                                  legacy behavior that is NOT carried over)
## 5. Existing code structure    (table: building block | role as model)
## 6. Target architecture        (package tree + table: component | package | responsibility |
                                  dependencies | Javadoc | tests; module descriptor changes)
## 7. JavaFX planning            (view/dialog, visibility, modes, free edit, refresh paths;
                                  or "No JavaFX change required.")
## 8. Persistence and compatibility (save-format fields, legacy mapping, format version, platform risks)
## 9. Javadoc plan               (which rule references go where – paraphrased, never verbatim)
## 10. Test plan                 (table: test | level | purpose | basis – source examples and fixtures first)
## 11. Implementation steps for the coding agent
## 12. Acceptance criteria
## 13. Open questions and assumptions (table: type | description | impact;
                                  type = decision (confirmed/unconfirmed) | assumption | open question | risk)
```

Format per step in section 11:

```text
Step N: <name>
Goal: <what should be achieved?>
Changes: <files/classes, new or changed>
Requirements: <model building block, rules, source values to verify>
Tests: <concrete test classes and cases>
Acceptance criterion: <checkable>
Risks: <what can go wrong>
```

Keep steps small: each should compile and be testable on its own. Typical order:
enums/helper types → catalog record + loader → catalog data (or reference to the catalog step) →
instance class → domain logic in the aggregate → persistence → compatibility/legacy mapping → UI →
special cases.

## Quality bar

A good plan leaves `java-developer` only two things open: technical details that follow from the
code, and explicitly marked source re-checks ("verify the exact value on the page image before
building it in"). A plan is not implementable if the developer has to guess domain behavior, or if it
prescribes architecture that does not hold against the real code. So before fixing something, take a
quick look at the affected classes, e.g. whether a field is `final`, a method already exists, or a
package is opened in the module descriptor.

---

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
