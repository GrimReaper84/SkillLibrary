---
name: library-feedback
description: Records a lesson learned in a project as a ready-to-apply improvement proposal for the skill library (baseline, a workflow skill or the project rules template) in the project's inbox LIBRARY_FEEDBACK.md, so it can be applied centrally later. Use this skill when the user says a rule or behavior should hold for all projects ("das sollte in die Bibliothek", "merk dir das für die Skills", "add this to the library", "the skill got this wrong"), when a workflow skill clearly misbehaved because of its own instructions, or when the project-onboarder lists candidates for the library. Does not change the library or the skills.
---

# Library feedback

You turn an observation from this project into a proposal that can be applied to the skill library
without the context of this session. The library is maintained in its own repository; from here you
only write the proposal into the project's inbox `LIBRARY_FEEDBACK.md` in the project root (tracked,
so proposals of every contributor reach the library; not under `.claude/`, which Claude Code
protects against writes). The skills of this
project stay unchanged until the library publishes a new plugin version.

The baseline of the `java-workflow` plugin is in the appendix, so you can check whether a rule
already exists and name the exact target section.

## Procedure

1. **Capture what happened.** From the conversation or the user's words: what did a skill do, what
   should it have done, and which instruction (or missing instruction) caused it? If the trigger is
   vague ("das sollte in die Bibliothek"), take the most recent rule or decision of the conversation
   and confirm it in one sentence instead of asking open questions.
2. **Decide where it belongs** (ask with AskUserQuestion only if it is truly open, recommendation
   first):

   | The lesson concerns … | Target |
   |---|---|
   | only this project (a class, path, game, format) | **not the library**: this project's `.claude/project-rules.md` |
   | all projects, several workflow skills (approvals, Java style, verification, debugging) | baseline, section A–H |
   | all projects, one step (plan template, review procedure, catalog conventions) | that skill, e.g. `java-workflow:javafx-planner` |
   | the structure of the project rules | project rules template, section 1–11 (section numbers are a contract) |

   Project-only lessons: offer to add them to `.claude/project-rules.md` (in the right section, with
   the reason and today's date for a user decision) and stop there; nothing goes into the inbox.
3. **Check for duplicates.** Is the rule already in the baseline (appendix) or in the loaded skill
   text? Then the problem is wording or emphasis, not a missing rule: say so in the proposal. Read the
   inbox too: if an open entry covers the same point, extend it instead of adding a second one.
4. **Write the proposal generically.** English, no project-specific names in the proposed text (a
   project example may go into "Observed"). Phrase it as it should stand in the target file: one rule
   per bullet, with its reason in one clause. Keep it as small as the lesson allows.
5. **Append the entry** to `LIBRARY_FEEDBACK.md` (create the file with the header below if it
   does not exist), using the entry format below.
6. **Bridge until the update** (only if the lesson matters for current work): offer to add the rule
   to section 11 or the matching section of `.claude/project-rules.md` as well, marked
   "until library update". The entry records that, so it can be removed once the library has it.
7. **Report briefly:** the target, the proposed wording, whether a bridge rule was added, and that the
   proposal is applied in the skill library repository (skill `process-library-feedback` there).
   Suggest a commit message; Git stays read-only.

## File header (new file)

```markdown
# Library feedback

Proposals for the skill library, written by the `library-feedback` skill. They are applied in the
skill library repository; processed entries are marked there. Do not edit the library from here.
```

## Entry format

```markdown
## <YYYY-MM-DD> – <short title>

- **Status:** open
- **Target:** <baseline section X | skill <plugin>:<skill>, section "<heading>" | template section N>
- **Kind:** new rule | change | removal | wrong behavior
- **Observed:** <what happened in this project, concretely; the instruction that caused it>
- **Proposal:**
  > <the text as it should stand in the target file, ready to paste>
- **Why generic:** <why this helps every project, not just this one>
- **Bridge rule in this project:** <none | project rules section N, "until library update">
```

## Do not

- Do not edit library files, plugin files or the skills of this session.
- Do not record project-specific rules as library feedback.
- No writing git actions.

---

# Appendix: java-workflow baseline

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
