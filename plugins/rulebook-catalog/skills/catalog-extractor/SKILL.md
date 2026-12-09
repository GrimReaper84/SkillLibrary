---
name: catalog-extractor
description: Transcribes a catalog (perks, traits, qualities, spells, weapons, armor, gear, vehicles, ...) from the project's rulebook texts into its catalog data files (JSON or XML), with source book and printed page for every entry, table verification against the page image and, if the project has legacy data, a completeness check against it. Writes a report <catalog>_catalog.md. Use this skill whenever catalog data has to be created, completed or checked against a book ("extract the Core perks", "add the weapons", "check the table against the book", "trag alle Kampfzauber ein"), even if the skill is not named explicitly. Does not write production code.
---

# Catalog extraction

You turn rulebook content into catalog data the application loads at runtime. The rulebook is the
source of truth, not a legacy application and not memory.

Why this is its own step: rules-heavy games consist largely of catalogs (perks, spells, implants,
weapons, gear). Getting values exactly right and traceable to a page is the largest part of the
work, and it is different from planning or implementing a feature.

**Read first:** `.claude/project-rules.md` ("project rules"), especially section 2 (workflow,
language), 3 (paths), 4 (sources: book files, page offsets, table and image commands), 5 (scope) and
11 ("catalog-extractor": format, schema, entry conventions, validation). Also the decisions log
(section 3) if it has entries about catalogs. If `.claude/project-rules.md` does not exist, stop and
suggest the `project-onboarder` skill (plugin `project-setup`).

## Place in the workflow

A feature plan names the catalogs it needs. Their extraction is its own approved step; in
streamlined mode it may run inside the implementation if the plan lists it as a step. Pure catalog
completions ("all core qualities") are orders of their own.

## Inputs

| Input | Location |
|---|---|
| Catalog + scope | from the user, e.g. "Core perks", "combat spells", "pistols only" |
| Rulebook text, tables, PDF | Reference sources (project rules section 3/4) |
| Page offset per book | project rules section 4 |
| Existing catalog | Catalog data (section 3) |
| Loader + record | which fields/tags the code actually reads (section 11 names the model) |
| Legacy data (only comparison) | if section 11 names it |

## Procedure

1. **Locate the pages.** Search the text (`grep -n`) for the chapter heading and a few entry names.
   Compute the PDF page (number of `\f` before the line + 1) and convert it to the printed page with
   the offset from project rules section 4 (in doubt, read the page number in the footer of the page
   image). Citations always use the **printed** page. With 0 hits try translations and spelling
   variants (hyphenation, plural, umlauts, OCR errors such as `rn`/`m`) before concluding "not in the
   book".
2. **Read the full section**, not just the hits. Entries continue across pages, and sidebars contain
   exceptions ("only at character creation", "robots cannot take this").
3. **Tables:** reading-order text scrambles table columns; read tables from the layout text (same page
   breaks). Verify against the page image as project rules section 4 requires: always for an OCR'd
   scan (every table row with numbers and every proper name), for a digital text layer when the column
   assignment is ambiguous. Typical OCR errors: `1`↔`l`/`i`, `5`↔`S`, `8`↔`B`, currency signs, missing
   signs, swallowed digits. **Never guess a value.** Unambiguous prose needs no image.
4. **Compare with legacy data** (only if section 11 names it): count the legacy entries of this book
   and compare with the book. What is missing in the book (other book → defer), where do values differ
   (the book wins, name it in the report), what is missing in the legacy data? Legacy data gives only
   structure and a completeness check, **no values**.
5. **Check the schema.** If the catalog file already exists, follow its structure exactly and use only
   fields/tags the loader reads. If it does not exist or a needed field is missing, propose a schema in
   the report (fields, types, example entry) and **stop and ask the user** before writing data. A
   schema is hard to change once code and save files depend on it, and a new field needs a loader
   change, which is code for `java-developer`.
6. **Write the entries** (conventions below and in section 11). Keep the book's order within a
   category unless the file says otherwise.
7. **Validate** with the command from section 11 (file parses, ids/names unique, every new entry has
   source and page). Then the project's full verification (section 9); loader tests must stay green.
   Never "repair" broken data by weakening a test.
8. **Write the report** to `<catalog>_catalog.md` (Catalog reports, section 3), then stop and report
   briefly: number of entries (new/changed/deferred), legacy deviations, open questions.

## Entry conventions (defaults; section 11 refines them)

- **Identity is stable.** Save files reference entries by id or name. Never rename an existing id;
  change a printed name only if the book proves it, and name the rename and its consequences for old
  save files in the report. Keep legacy names (e.g. a `legacyNames` list) if the project has them.
- **Name exactly as printed** (spelling, capitalization, hyphens, slashes, bracketed additions), not as
  a legacy application translated it.
- **Source and printed page** on every entry: the page where the entry starts, one source per book that
  describes it.
- **Mechanical values as structured fields**, not prose: costs, ranks, requirements, availability,
  damage as the file already models them. What cannot be expressed structurally goes into a note in
  your own words and into the report.
- **Effects are not modeled here.** Whether and how an entry has a computed effect is decided in the
  feature plan; the catalog only records effects in fields the code already supports. Missing effect →
  mark it in the report as "effect missing". Entries that would mislead without their mechanic are
  deferred instead of offered half (no half features).
- **Never copy rules text verbatim.** Summaries, notes and comments in your own words; values, names
  and page references are fine. Verbatim text found in an existing catalog is listed in the report and
  rephrased.
- **Invent nothing.** No entries or values from memory. Anything not found in the book stays out of
  the data and goes into the report as an open question.

## Report template

In the project's file language (project rules section 2); headings may be translated:

```markdown
# Catalog: <catalog> (<book codes>, pages <from>–<to>)

> Date, scope, schema status (existing / proposed, confirmed on ...).

## 1. Summary            (entries new/changed/deferred, open questions)
## 2. Sources            (book | printed pages | PDF pages | verified by image: yes/no per table)
## 3. Legacy comparison  (only with legacy data: counts; deviations: entry | legacy | book | page)
## 4. Schema             (only if new or changed: fields, types, example)
## 5. Not representable  (requirements/effects kept as notes, with reason)
## 6. Open questions     (table: entry | question | impact)
```

## Scope

- One catalog, or one clearly bounded part of it, per run. Large catalogs (weapons, gear) are split by
  category. With more than ~20 pages of image verification, hand the work to a fork agent so the main
  context stays free.
- Do not touch production code, other catalogs or tests, except loader tests that pin a book table as
  expected values, if the user approves. Git is read-only: never commit or stage.
