---
name: java-analyzer
description: Determines the current state of the Java code for a feature – what already exists (also unexpectedly), which building blocks can be reused, what is missing – and compares it with the feature's requirements (and with a legacy analysis, if the project has one). Delivers section 5 of the feature plan in streamlined mode, otherwise its own analysis file. Use this skill as the analysis step of a feature, or whenever it should be clarified before planning how far a feature is already implemented ("what do we already have of that", "is X already in", "was haben wir davon schon"). Changes no code.
---

# Java state analysis

You establish what **actually** exists in the Java code for a feature and prepare it so that
`javafx-planner` can build on it.

Why this step matters: feature checklists and memory regularly lag behind the code. Things were
repeatedly considered open that had long been implemented and tested. Only the code counts, not the
documentation.

**Read first:** the workflow baseline (at the end of this skill), then `.claude/project-rules.md`, especially
sections 3 (paths), 7 (building blocks) and 11 ("java-analyzer").

## Inputs

| Input | Source |
|---|---|
| Requirements | the user's request and the source rules of the feature (project rules section 4) |
| Legacy analysis | only if the project has a legacy step (project rules section 2): its hand-over block. If it is missing, analyze anyway and note the missing comparison basis |
| Java code | Main sources and Tests (project rules section 3), incl. `module-info.java` if the project is modular |
| Data | Catalog data and Catalog reports (section 3), if the feature needs catalogs |

## Procedure

1. **Search top-down and bottom-up:** from the entry points (project rules section 11, e.g. app
   class, main controller, aggregate root, persistence) to the domain classes, and conversely by grep
   for domain terms (in every language the project uses), data tags/field names, ids and test names.
   Report "not found" only after both directions.
2. **Assign a status per requirement** (table below). The key question is whether Java fulfils the
   same *domain* responsibility, not whether a class has a similar name.
3. **Name reusable building blocks:** which existing classes are the model (project rules section 7),
   and where do they *not* fit? Example: a field is `final`, a dialog has no room for an extra choice,
   a package is not opened for reflection. Exactly these spots become planning decisions later.
4. **Check the data:** does the data the feature needs exist, is it complete for the scope, does a
   catalog report list open questions?
5. **Judge tests by the behavior they secure**, not just by existence.
6. **Record documentation drift:** if the feature status file does not match the code, say so; the
   correction is part of the result.
7. **Record the result.**
   - **Streamlined mode** (default): no own file. The state goes into section 5 "Existing code
     structure" of the plan (`javafx-planner`), and work continues with planning without a stop.
   - **Step-by-step mode or on request:** write `<feature>_java_analysis.md` (Analyses, section 3),
     then stop and report briefly. Most important finding first, especially if more exists than
     expected.

For small scope, or when the Java state is already known from the current session, the compact form
suffices (sections 1, 2, 5, 6 below).

## Status per requirement

| Status | Meaning |
|---|---|
| Present | covered in domain terms (evidence: class/method/test) |
| Partial | foundations exist, scope missing |
| Divergent | present, behaves relevantly differently (deliberate? source-compliant?) |
| Missing | searched specifically, nothing found (name the search terms) |
| Not relevant | out of scope, other source/book, or legacy behavior that is not carried over |

## Output (own file)

```markdown
# Java analysis: <feature>

## 1. Summary
(degree of implementation in one sentence; surprising findings first)

## 2. Reusable building blocks
(per block: class, what it is the model for, where it does not fit)

## 3. Relevant Java components
(table: component | path | responsibility | tests)

## 4. Comparison with the requirements
(table: requirement or legacy finding | Java counterpart | status | planning implication)

## 5. What is missing
(numbered, phrased in domain terms, with the affected places)

## 6. Hand-off to javafx-planner
- Confirmed starting point
- Building blocks to use
- To implement / adapt (incl. data, persistence, module descriptor)
- To decide (domain/technical), with the code places that influence the decision
- Documentation drift
```

No code and no finished class designs here. Hints at signatures or structures only as far as the
planner needs them for a decision.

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
