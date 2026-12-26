# SanskritGrammar

_Created: 05-07-2026 · Last updated: 05-11-2026_

A raw-source archive of classic Sanskrit-grammar textbooks and reference
works — Apte's syntax reference, Bühler's exercise course, Gasūns's
root-morphophonology dissertation, Knauer's phrasebook, Kochergina's textbook,
Tolchelnikov's Sanskrit course, Whitney's reference grammar, and Zalizniak's
three grammar sketches — kept beside their faithful
[`.mdx`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/Buhler_Unicode.mdx)
extraction, plus a small [Docusaurus](https://docusaurus.io) site to actually
read them rendered (tables included).

---

## Why this repo exists

Several teaching and digitization projects in this org need the text of
older, often hard-to-find Sanskrit grammar textbooks. These sources arrive
as large legacy `.doc`/`.docx` files, not something to duplicate across
every consuming repo and not something to edit in place. This repo is the
**one place** they live — one directory per work — so a consuming repo (e.g.
[`buhler-sanskrit-book`](https://github.com/gasyoun/buhler-sanskrit-book),
which republishes the Bühler exercises as its own Docusaurus site) can point
back to a stable source instead of maintaining its own copy.

## Structure

One directory per source work, named `<Author><ShortTitle>_<year>`. Thirteen source
directories are currently present — seventeen works in all, counting the five
reader/chrestomathy works inside the BibliothecaSanscritica series folder
(plus `MonierWilliams_1899/`, which holds a DCS-validated grammar-claims audit
layer with no `.mdx` extraction yet, and the generated cross-reference folders
[Concordance](#concordance-shared-exercise-sentences-bühler-knauer-kochergina)
and [SubjectConcordance](#subject-concordance-what-each-grammar-covers-whitneys-spine),
covered below, and the three newer catalog folders
[LessonConcordance](https://github.com/gasyoun/SanskritGrammar/tree/main/LessonConcordance),
[GrammarRelations](https://github.com/gasyoun/SanskritGrammar/tree/main/GrammarRelations)
and [GrammarIndexes](https://github.com/gasyoun/SanskritGrammar/tree/main/GrammarIndexes)
described after the table):

| Directory | Work | Format present | Grid tables |
|---|---|---|---:|
| [ApteSyntax_1885](https://gasyoun.github.io/SanskritGrammar/grammars/ApteSyntax_1885/Apte-unicode) | Apte, Sanskrit syntax reference (reprint dated 1885; underlying `.doc` metadata shows a 2022 electronic edition) | `.doc`, `.docx`, `.mdx` | 8 |
| [BibliothecaSanscritica](https://github.com/gasyoun/SanskritGrammar/tree/main/BibliothecaSanscritica) | *Bibliotheca Sanscritica* series — five related reader/chrestomathy editions (Frish chrestomathy II, Knauer textbook, Likhushina chrestomathy, Miller handbook, *Канун древнеиндийской философии*; 2021–2022), six `.mdx` in per-work subfolders | `.mdx` only (no `.doc`/`.docx`) | 0 |
| [BuhlerLeitfaden_1923](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/Buhler_Unicode) | Bühler, *Leitfaden für den elementaren Cursus des Sanskrit* (Stockholm, 1923) — electronic edition v2.0 by N. P. Likhushina | `.doc`, `.docx`, `.mdx` | 97 |
| [GasunsDhatu_2014](https://gasyoun.github.io/SanskritGrammar/grammars/GasunsDhatu_2014/02_gasuns-dhatu-PhD-text2) | Gasūns, *Морфонологическая запись глагольных корней санскрита* (dissertation, 2014) — under editorial revision for a 2026 print edition (see [`revision-2026/`](https://github.com/gasyoun/SanskritGrammar/tree/main/GasunsDhatu_2014/revision-2026)) | `.docx`, `.mdx` | 5 |
| [KnauerFrazy_1908](https://gasyoun.github.io/SanskritGrammar/grammars/KnauerFrazy_1908/Frazy-Knauer-03.05.2023) | Knauer, Sanskrit phrase collection (`Frazy-Knauer`, reprint reference 1908) | `.doc`, `.docx`, `.mdx` | 0 (prose) |
| [KocherginaUchebnik_1998](https://gasyoun.github.io/SanskritGrammar/grammars/KocherginaUchebnik_1998/Kochergina_unicode) | Kochergina, Sanskrit textbook (*Учебник санскрита*, 1998) | `.docx`, `.mdx` | 124 |
| [MonierWilliams_1899](https://github.com/gasyoun/SanskritGrammar/tree/main/MonierWilliams_1899) | Monier-Williams, *A Sanskrit-English Dictionary* (1899) — grammar-claims audit layer (`claims.yml`, 655 validated entries, DCS probes) | `claims.yml` + reports (no `.mdx`) | — |
| [SpeyerSyntax_1886](https://github.com/gasyoun/SanskritGrammar/tree/main/SpeyerSyntax_1886) | Speyer, *Sanskrit Syntax* (Leiden, 1886) — claims-harvest backlog only (H4483); no `.doc`/`.docx`/`.mdx` conversion yet | `claims_harvest.yml` + README | — |
| [TolchelnikovTalmud_2026](https://gasyoun.github.io/SanskritGrammar/grammars/TolchelnikovTalmud_2026/talmud-00-vvedenie) | Tolchelnikov, *Талмуд санскрита* — a modern Sanskrit course (lessons + apparatus), 2026 | `.docx`, `.mdx` | 60 |
| [WhitneyGrammar_1889](https://gasyoun.github.io/SanskritGrammar/grammars/WhitneyGrammar_1889/00_index) | Whitney, *A Sanskrit Grammar* (2nd ed., 1889; 7th issue 1950) — 18 chapters + an appendix, 1316 §, generated from [WhitneyRoots](https://github.com/gasyoun/WhitneyRoots) | `.mdx` (generated) | 0 (§-linked to Wikisource) |
| [ZalizniakKonspekt_2004](https://gasyoun.github.io/SanskritGrammar/grammars/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t) | Zalizniak, grammar conspectus (2004) | `.doc`, `.docx`, `.mdx` | 6 |
| [ZalizniakMorphology_1975](https://gasyoun.github.io/SanskritGrammar/grammars/ZalizniakMorphology_1975/zalizniak-morphophonological-classification-en) | Zalizniak, morphophonological classification of the Sanskrit verb (1975) — English translation by I. Tolchelnikov, ed. M. Ishimbaev | `.docx`, `.mdx` | 6 |
| [ZalizniakOcherk_1978](https://gasyoun.github.io/SanskritGrammar/grammars/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned) | Zalizniak, *Очерк грамматики санскрита* (grammar sketch, 1978) — aligned edition | `.doc`, `.docx`, `.mdx` | 55 |

The folder set is not fixed — the Docusaurus config auto-registers any
top-level directory that contains an `.mdx` (see
[Reading the archive](#reading-the-archive) below), so dropping in a new work
adds it to the site with no config edit.

Three newer catalog folders sit beside the works:
[LessonConcordance/](https://github.com/gasyoun/SanskritGrammar/tree/main/LessonConcordance)
is a per-lesson concordance of Bühler's 48 lessons against every other digitized
source on the site (live at
[grammars/LessonConcordance/catalog](https://gasyoun.github.io/SanskritGrammar/grammars/LessonConcordance/catalog));
[GrammarRelations/](https://github.com/gasyoun/SanskritGrammar/tree/main/GrammarRelations)
is a relations map across the digitized grammars — genealogy, borrowings,
doctrine divergences, student fit (live at
[grammars/GrammarRelations/grammar-relations-map](https://gasyoun.github.io/SanskritGrammar/grammars/GrammarRelations/grammar-relations-map));
[GrammarIndexes/](https://github.com/gasyoun/SanskritGrammar/tree/main/GrammarIndexes)
holds the Sanskrityatina «указатели указателей» index catalog and its
claims-audit mapping as data (TSV/MD), with no `.mdx` — it is not on the site.

A generated citation layer ships beside the works:
[scripts/build_bibtex.py](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_bibtex.py)
reads the book and people catalogs
([scripts/data/books.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/data/books.yml),
[scripts/data/people.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/data/people.yml))
and regenerates the per-book `.bib` files plus the combined
[`static/bibtex/all.bib`](https://github.com/gasyoun/SanskritGrammar/blob/main/static/bibtex/all.bib),
the stable `static/id/<key>` landing pages (one HTML + JSON page per book and
person, served under `/id/`) and the
[`static/people/`](https://github.com/gasyoun/SanskritGrammar/tree/main/static/people)
author registry with its name-variant map (landed as 22daf9c, 3e9dc39,
681eb22). CI re-runs the builder with `--check` to catch drift; refresh locally
with `npm run bibtex`.

All `.doc` files are legacy Microsoft Word 97 binary format (`Composite
Document File V2`), mostly containing Devanāgarī + IAST text with embedded
formatting; several carry editorial metadata (author, revision count, last
save date) from the scanning/typing pass that produced them.

## How the `.mdx` are produced

Every `.mdx` is generated by the org-wide
`/docx-to-md`
skill and its two scripts, so the conversion is fully reproducible:

```sh
npm run convert     # scripts/docx_to_mdx.py  (Pandoc)  then  scripts/mdx_postprocess.py  (MDX-safety)
```

1. **`.doc → .docx`** via LibreOffice headless — skipped when a hand-corrected
   `.docx` already exists beside it (the `.docx` is authoritative).
2. **`.docx → .mdx`** via [`scripts/docx_to_mdx.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/docx_to_mdx.py):
   Pandoc with `markdown-simple_tables-multiline_tables` (forcing every table
   into a GFM **pipe** table or a **grid** table — Pandoc's default "simple
   table" style isn't valid GFM/MDX and renders as inert text), each grid table
   wrapped in a plain ```` ```rst-table ```` fenced block.
3. **MDX-safety pass** via [`scripts/mdx_postprocess.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/mdx_postprocess.py):
   raw Pandoc markdown is **not** valid MDX v3, so this neutralizes every
   construct that crashes `npm run build` — `[x]{.underline}`→`<u>`, strip
   `{#id}`/`{width=}` attribute blocks, escape literal `{ }`, strip stray raw
   `<p>`/`<td>`/`<colgroup>` block-HTML, drop degenerate single-border
   rst-tables, add YAML frontmatter, and convert escaped `\<`/`\>` (etymology
   `a < ā`, or a literal `<TBODY>` pasted into the Word source) to `&lt;`/`&gt;`.
   Every one of these was found the hard way to silently corrupt data or crash
   the build the first time this pipeline ran (06-07-2026).

## Errata

**Most book folders carry an `errata.yml`** (seeded empty if they have no
corrections yet) → a generated `ERRATA.mdx`, rendered live on the Docusaurus
site alongside the book — text corrections, separate from the book's own
[`CHANGELOG.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/GasunsDhatu_2014/CHANGELOG.md)
(which records changes to *our digital* edition; see
[Per-book releases](#per-book-releases) below — the
[root CHANGELOG](https://github.com/gasyoun/SanskritGrammar/blob/main/CHANGELOG.md)
now covers cross-book infra only). Every erratum is tagged with
**who found it** (the reporting edition/errata sheet, an edition diff, or a
person) and **when it entered this list**.

Errata enter a book two ways — a printed sheet is **not** assumed:

- **A printed errata sheet** — some editions ship their own list (e.g. Knauer's
  1908 print + the 2011/2015/2023 sheets); transcribe it.
- **Edition diff** — a book with no printed sheet (e.g. Kochergina) accrues
  errata by **comparing versions of its own text file over time**. When the file
  changes, `python scripts/build_errata.py diff <Book> <old-ref> [<new-ref>]`
  emits `errata.candidates.yml` (each changed reading as read/instead, tagged
  with the diff + date) to review and fold into `errata.yml`.

Same "source + generate" pattern as the `.mdx`:

| File | Role |
|---|---|
| [`<Book>/errata.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/KnauerFrazy_1908/errata.yml) | hand-edited structured source (one entry per correction) |
| [`<Book>/ERRATA.mdx`](https://github.com/gasyoun/SanskritGrammar/blob/main/KnauerFrazy_1908/ERRATA.mdx) | **generated** table — never hand-edited; `.mdx` so it renders on the site like the book itself |
| [`ERRATA.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/ERRATA.md) (root) | generated per-book index with open/fixed counts |

```sh
npm run errata                              # regenerate every book's ERRATA.mdx + the index
python scripts/build_errata.py KnauerFrazy_1908   # one book
```

The generator ([`scripts/build_errata.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_errata.py))
sorts by page, **de-duplicates** (an erratum reported by several sheets becomes
one row citing all of them), and cross-references **that book's own
CHANGELOG** (falling back to the root CHANGELOG for any `fixed_in` set before
the per-book split): set `fixed_in: v0.X.Y` on an entry once the typo is
corrected in the digital source and it renders `✓ fixed in v0.X.Y` instead of
`open`. Every entry also carries a three-tier ACL-style correction record —
**erratum** (note read alongside the original), **revision** (a full
replacement; its `id` gains a `.v2`/`.v3`/... suffix via `revises: <id>`), or
**retraction** (withdrawn, watermarked, never deleted; needs a `reason`) —
per the [ACL corrections model](https://aclanthology.org/info/corrections/),
plus a stable `id` (`YEAR.VOLUME.NUMBER`-style, per the
[ACL id policy](https://aclanthology.org/info/ids/)) and a content
`checksum`; see the doc comment in any `errata.yml`. The whole workflow —
ingesting a pasted errata sheet, the edition-diff path, regenerating, and the
monthly CHANGELOG cross-check — is wrapped in the `/errata` skill. Eight
books have an `errata.yml`
([ApteSyntax_1885](https://github.com/gasyoun/SanskritGrammar/blob/main/ApteSyntax_1885/errata.yml),
BuhlerLeitfaden_1923, GasunsDhatu_2014, KnauerFrazy_1908, KocherginaUchebnik_1998,
TolchelnikovTalmud_2026, ZalizniakKonspekt_2004, ZalizniakOcherk_1978); six
lists are populated (for live open/fixed counts see the generated
[`ERRATA.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/ERRATA.md) index):
[`GasunsDhatu_2014`](https://github.com/gasyoun/SanskritGrammar/blob/main/GasunsDhatu_2014/ERRATA.mdx)
(accrued from the 2026 revision passes),
[`KnauerFrazy_1908`](https://github.com/gasyoun/SanskritGrammar/blob/main/KnauerFrazy_1908/ERRATA.mdx)
(from the 1908 print and the 2011/2015/2023 errata sheets),
[`BuhlerLeitfaden_1923`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/ERRATA.mdx)
(from H797 claims-verification and later passes),
[`KocherginaUchebnik_1998`](https://github.com/gasyoun/SanskritGrammar/blob/main/KocherginaUchebnik_1998/ERRATA.mdx)
(edition-diff `digitization` fixes and later additions),
[`ZalizniakOcherk_1978`](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/ERRATA.mdx)
(from the H978 crosswalk encoding pass), plus
[`TolchelnikovTalmud_2026`](https://github.com/gasyoun/SanskritGrammar/blob/main/TolchelnikovTalmud_2026/ERRATA.mdx)
(a labelled schema demonstration, not real corrections: no book in this
corpus has yet had a genuine revision or retraction, so H1514 parked one
worked example of each tier there so all three render on the site). The other
two (`ApteSyntax_1885`, `ZalizniakKonspekt_2004`)
are seeded empty and ready to fill. `ZalizniakMorphology_1975`,
`SpeyerSyntax_1886`, `MonierWilliams_1899`, `BibliothecaSanscritica`, `Concordance`,
`SubjectConcordance`, `LessonConcordance`, `GrammarRelations`, and
`GrammarIndexes` are not yet wired into the errata side of the system
(no `errata.yml`; BibliothecaSanscritica carries its own series
`CHANGELOG.md` but no errata list).

## Per-book releases

Each book with an `errata.yml` also carries its own
[`<Book>/CHANGELOG.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/GasunsDhatu_2014/CHANGELOG.md)
and tags/releases **independently**, `<book-slug>-vX.Y.Z` (e.g.
`gasuns-dhatu-v0.1.0`, `knauer-frazy-v0.1.0`) — a correction to one book
shouldn't force a version bump on the others. The root
[`CHANGELOG.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/CHANGELOG.md)
still exists for cross-book/infra changes (the errata system itself, site
tooling, docs) and tags plainly as `vX.Y.Z`. Run `/cut-release` scoped to a
single book folder to cut that book's release; run it at the repo root for an
infra release.

## Reading the archive

**Russian documentation has one entry point:**
[`docs/RU_START_HERE_2026-12-07.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/RU_START_HERE_2026-12-07.md) —
routes a reader by role (student · teacher · editor · planner) to the Lesson XXX
guide, the five-part Bühler методичка, the roadmap set and the method documents.
Everything under `docs/` is GitHub-only: only `*.mdx` becomes a site route.

This repo is itself a small Docusaurus site over the book `.mdx` files directly
(no copy into a `docs/` folder), configured in
[`docusaurus.config.mjs`](https://github.com/gasyoun/SanskritGrammar/blob/main/docusaurus.config.mjs).
The config auto-discovers book folders — every top-level directory that
contains at least one `.mdx` (skipping `node_modules`, `build`, `src`, etc.) is
registered automatically, so adding a work needs no `include` edit:

```sh
npm install
npm start          # dev server with hot reload
npm run build      # production build (onBrokenLinks: 'throw' — a dead link fails the build)
```

[`src/remark/rstTable.mjs`](https://github.com/gasyoun/SanskritGrammar/blob/main/src/remark/rstTable.mjs)
(+ [`rstTableParser.mjs`](https://github.com/gasyoun/SanskritGrammar/blob/main/src/remark/rstTableParser.mjs)
+ [`rstTableAst.mjs`](https://github.com/gasyoun/SanskritGrammar/blob/main/src/remark/rstTableAst.mjs))
is the pure-JS remark plugin that renders `rst-table` fenced blocks as real
`<table>`s with true `rowSpan`/`colSpan` — no Pandoc dependency at build time.
Canonical original:
[`buhler-sanskrit-book/src/remark/rstTable.ts`](https://github.com/gasyoun/buhler-sanskrit-book);
also ported into
[`csl-guides/src/remark/rstTable.mjs`](https://github.com/sanskrit-lexicon/csl-guides/blob/main/src/remark/rstTable.mjs).
Keep all three copies in sync by hand — there is no shared npm package yet.

## Live pages

The works as Docusaurus pages, deployed to GitHub Pages by the `deploy` job in
[`ci.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/.github/workflows/ci.yml)
on every push to `main`. One representative entry page per work is listed below;
regenerate the full per-`.mdx` list any time with `python scripts/site_tools.py links`:

- [Apte — Sanskrit Syntax (1885)](https://gasyoun.github.io/SanskritGrammar/grammars/ApteSyntax_1885/Apte-unicode)
- [Bühler — Leitfaden (1923)](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/Buhler_Unicode)
- [Gasūns — Dhātu dissertation (2014)](https://gasyoun.github.io/SanskritGrammar/grammars/GasunsDhatu_2014/02_gasuns-dhatu-PhD-text2)
- [Knauer — Phrases (1908)](https://gasyoun.github.io/SanskritGrammar/grammars/KnauerFrazy_1908/Frazy-Knauer-03.05.2023)
- [Kochergina — Uchebnik (1998)](https://gasyoun.github.io/SanskritGrammar/grammars/KocherginaUchebnik_1998/Kochergina_unicode)
- [Tolchelnikov — Талмуд санскрита (2026)](https://gasyoun.github.io/SanskritGrammar/grammars/TolchelnikovTalmud_2026/talmud-00-vvedenie)
- [Whitney — A Sanskrit Grammar (1889)](https://gasyoun.github.io/SanskritGrammar/grammars/WhitneyGrammar_1889/00_index)
- [Zalizniak — Konspekt (2004)](https://gasyoun.github.io/SanskritGrammar/grammars/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t)
- [Zalizniak — Morphophonological Classification (1975, EN)](https://gasyoun.github.io/SanskritGrammar/grammars/ZalizniakMorphology_1975/zalizniak-morphophonological-classification-en)
- [Zalizniak — Ocherk (1978)](https://gasyoun.github.io/SanskritGrammar/grammars/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned)
- [Concordance — Bühler/Knauer/Kochergina shared exercise sentences](https://gasyoun.github.io/SanskritGrammar/grammars/Concordance/catalog)
- [Subject concordance — what each grammar covers, on Whitney's spine](https://gasyoun.github.io/SanskritGrammar/grammars/SubjectConcordance/catalog)
- [Lesson concordance — Bühler's 48 lessons against every other digitized source](https://gasyoun.github.io/SanskritGrammar/grammars/LessonConcordance/catalog)
- [Grammar relations map — genealogy, borrowings, doctrine divergences across the digitized grammars](https://gasyoun.github.io/SanskritGrammar/grammars/GrammarRelations/grammar-relations-map)

Locally (`npm start`) the same routes serve from `http://localhost:3000/SanskritGrammar/…`.

## Grammar Lab — Whitney + Zalizniak evidence bundle (H2492)

Wave-1 data contract for the paid Systema Grammar Lab: a neutral topic graph
over root alternation and verbal morphology. SanskritGrammar owns the versioned
static bundle; Systema imports it (G2).

| Path | Role |
|---|---|
| [data/grammar_lab/topics/](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/topics/) | 32 published YAML topics + 1 `needs_review` omit |
| [data/grammar_lab/export/grammar_lab.json](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/export/grammar_lab.json) | Consumer bundle |
| [data/grammar_lab/export/typed_links.tsv](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/export/typed_links.tsv) | Type-D edges |
| [data/grammar_lab/export/manifest.json](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/export/manifest.json) | Semver + sha256 feeds |
| [data/grammar_lab/loci/IDENTIFIER_AUDIT.md](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/loci/IDENTIFIER_AUDIT.md) | Whitney reuse + Zalizniak locus rules |

```sh
python scripts/grammar_lab_inventory.py --emit   # regenerate curated YAML from the inventory table
python scripts/build_grammar_lab.py              # bundle, Type-D TSV, vectors, queries, manifest
python scripts/build_grammar_lab.py --check      # hash + evidence-contract gate (also in CI)
python -m pytest tests/test_grammar_lab.py
```

Plan: [PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_2026H2.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_2026H2.md).
G2–G4 stay in Systema.

## Concordance — shared exercise sentences (Bühler / Knauer / Kochergina)

[`Concordance/catalog.mdx`](https://github.com/gasyoun/SanskritGrammar/blob/main/Concordance/catalog.mdx)
is a **generated** cross-reference of exercise sentences that recur across
Bühler (1878/1923), Knauer (1908), and Kochergina (1998) — 182 shared-sentence
clusters (16 attested in all three books, 136 Bühler–Knauer, 23 Bühler–Kochergina,
7 Knauer–Kochergina), ordered chronologically by earliest
attestation. Source data
and the extraction/matching/rendering pipeline:

| File | Role |
|---|---|
| [`scripts/extract_sentences.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/extract_sentences.py) | pulls Devanagari- and IAST-script sentence candidates out of Bühler/Knauer/Kochergina/Apte (lesson-structured `.mdx`) plus the two connected passages in Whitney's Appendix (roadmap Q4.3, 5 books on the spine), tagged by book/lesson/script; then normalizes both script pools to IAST and pairwise-matches them (`difflib`, similarity ≥ 0.82) |
| [`scripts/build_catalog.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_catalog.py) | clusters pairwise matches (union-find) into `scripts/data/catalog.json` / `.csv` |
| [`scripts/render_catalog_mdx.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/render_catalog_mdx.py) | renders `catalog.json` into the generated `Concordance/catalog.mdx` page — never hand-edit it |

```sh
python scripts/extract_sentences.py extract
python scripts/extract_sentences.py match
python scripts/build_catalog.py
python scripts/render_catalog_mdx.py
```

This is a first automated pass, not a philological edition — see the caveats
section on the page itself (Bühler here is the 1923 reprint, not the 1878
original; IAST matching is noisier than Devanagari; catalog numbering
(`C0001`…) is independent of each book's own numbering). The near-match
spot-check review is documented in
[H327](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H327-Sonnet_SanskritGrammar_buhler-knauer-kochergina-concordance_07.07.26.md).

## Whitney — *A Sanskrit Grammar* (1889), the reference spine

[`WhitneyGrammar_1889/`](https://github.com/gasyoun/SanskritGrammar/tree/main/WhitneyGrammar_1889)
is a **generated** book folder — 18 per-chapter `.mdx` + an
[appendix](https://github.com/gasyoun/SanskritGrammar/blob/main/WhitneyGrammar_1889/19_Appendix.mdx)
+ an [index](https://github.com/gasyoun/SanskritGrammar/blob/main/WhitneyGrammar_1889/00_index.mdx) —
built from the [WhitneyRoots](https://github.com/gasyoun/WhitneyRoots) source data
by [`scripts/build_whitney.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_whitney.py):

```sh
python scripts/build_whitney.py    # reads ../WhitneyRoots/src/{wg_text.txt,whitney_sections.json}
```

The body is segmented into Whitney's own 18 chapters and 1316 numbered sections
(§); each **§N** links to the authoritative
[English Wikisource edition](https://en.wikisource.org/wiki/Sanskrit_Grammar_(Whitney)).
Because the source is a flat OCR of the print body, Whitney's **paradigm tables**
and some **Vedic accents** are not reconstructed here — the §-links and the
[scanned PDF](https://github.com/gasyoun/WhitneyRoots/blob/main/src/Whitney-Grammar_Wikisource_2023.pdf)
are the authority for those (10 of 1316 § had no discrete marker in the OCR and
are merged into the preceding section — reported by the build script). Whitney is
public domain; this digital text is CC BY-SA 4.0 via Wikisource.

## Subject concordance — what each grammar covers (Whitney's spine)

[`SubjectConcordance/catalog.mdx`](https://github.com/gasyoun/SanskritGrammar/blob/main/SubjectConcordance/catalog.mdx)
is a **generated** student-reference cross-index: which grammatical **subject**
each work in this repo treats, laid out on Whitney's 18 chapters + 41 fine-grained
form categories (from
[`form_section_concordance.json`](https://github.com/gasyoun/WhitneyRoots/blob/main/src/form_section_concordance.json)).
This is the *subject* counterpart to the *sentence*-level `Concordance/` above.

```sh
python scripts/build_subject_concordance.py
```

Coverage of the non-Whitney works is an **automated first pass**: a curated
multilingual keyword lexicon (EN/RU/DE + Sanskrit technical terms — most editions
here are Russian-medium) is scanned over each work's full text, and each cell
reports how many distinct subject terms occur (● ≥3 covered, ○ 1–2 mentioned,
— none). It is a finding-aid, not a philological mapping — the page carries the
caveats and each work's own extracted table of contents. Follow-up in
[H319](https://github.com/gasyoun/Uprava/blob/main/handoffs/H319-Opus_SanskritGrammar_whitney-add-and-subject-concordance_07.07.26.md).

## Tooling — [`scripts/site_tools.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/site_tools.py)

Four re-runnable commands over the converted `.mdx`, all idempotent:

| Command | What it does |
|---|---|
| `python scripts/site_tools.py fidelity` | QA report per book: replacement chars (`�`), leftover bare-dash simple tables, grid + pipe table counts, relative-image check. |
| `python scripts/site_tools.py images` | Downscale (>1400px) + WebP-convert `*_media` rasters and rewrite the **owning** book's `.mdx` links (path-scoped, not bare-basename — `image1.png` recurs across books). Needs [Pillow](https://pypi.org/project/pillow/). |
| `python scripts/site_tools.py site` | The one-command book-site flow: idempotent Docusaurus scaffold (vendors the `rstTable` plugin, pins `webpack 5.97.1`) + `npm install`/`npm run build` + per-book rendered-`<table>` counts. |
| `python scripts/site_tools.py links` | Print each `.mdx` as its Docusaurus route (deployed URL), read from `docusaurus.config.mjs` — the source of the **Live pages** list above. |

**Coverage + OCR** — the `/mdx-coverage`
skill audits a whole tree of `.doc`/`.docx`/`.pdf` for whether each already has an
`.mdx` sibling (routing the gaps to `/docx-to-md`),
and **batch-OCRs any image-only PDF** that has no text layer (detected with `pdftotext`,
OCR'd with `ocrmypdf` + tesseract, langs `san+rus+deu+eng`) to a `<name>.ocr.pdf` before
conversion.

## Review sheets («визы») — [`scripts/build_visa_sheet.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_visa_sheet.py)

An author «виза» is the human gate before a Sangram article is published: a
self-contained HTML sheet of approve/reject/defer cards that exports a
`<sheet_id>_decisions.json`. Sheets live in [`review/`](https://github.com/gasyoun/SanskritGrammar/tree/main/review).

**The generator is the only sanctioned way to author a new sheet** (H1315). Every
sheet predating it was a hand-authored copy-paste of the same inline
`<style>`/`<script>` skeleton — the drift the org review-sheet standard exists to
kill. The shell now comes from one place, [`csl-pyutil`](https://github.com/sanskrit-lexicon/csl-pyutil)'s
`render_review_sheet` at the v0.3.0 standard (visible card-id chips, taller notes,
save-path banner, Cyrillic highlighting; no rating row — visa sheets are
categorical, they do not score on a scale).

| Command | What it does |
|---|---|
| `python scripts/build_visa_sheet.py review/specs/<sheet_id>.json` | Build a sheet. `review/specs/<sheet_id>.json` is the hand-edited SOURCE; `review/<sheet_id>_review.html` is GENERATED and must never be edited by hand. |
| `python scripts/visa_sheet_spec_from_html.py <sheet>.html -o review/specs/<id>.json` | Migration aid — read an old hand-authored sheet back into a spec. |

Two standing rules: `generated` is read from the spec and never stamped at build
time, so a rebuild cannot silently re-date a sheet a human already voted; and an
**already-voted sheet is never regenerated in place**, which would orphan its
`decisions.json`. Existing sheets are not being rewritten en masse — only new ones
use the generator. [`tests/test_visa_sheet_generator.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/tests/test_visa_sheet_generator.py)
pins the fidelity claim: an existing sheet round-trips through the generator with
identical sheet_id, card ids, titles, questions and panels.

## Use cases

- **Read a grammar with its tables rendered.** `npm start`, then browse the
  works under `/grammars/…` — declension/conjugation tables render as real HTML
  tables (e.g. Bühler's 97 conjugation tables), not raw `+---+` text.
- **Reuse a source in another book site.** Point a consuming repo (the
  [`buhler-sanskrit-book`](https://github.com/gasyoun/buhler-sanskrit-book)
  pattern) at a stable `.docx`/`.mdx` here instead of maintaining its own copy.
- **Re-generate after editing a source.** Correct a `.docx`, then
  `npm run convert` re-runs the whole Pandoc + MDX-safety pipeline; `--force`
  regenerates even up-to-date files.
- **Stand up a brand-new book site from scratch.** Drop `.doc`/`.docx` into
  per-work folders, `npm run convert`, then
  `python scripts/site_tools.py site` scaffolds Docusaurus + the plugin and
  builds it green in one step.
- **QA an extraction before trusting it.** `python scripts/site_tools.py fidelity`
  confirms no encoding loss (Devanāgarī/IAST/Cyrillic intact), no unrenderable
  simple tables, and relative image links.
- **Shrink page weight for the web.** `python scripts/site_tools.py images`
  WebP-optimizes the extracted scans.
- **Port the whole pipeline to a new repo.** Run
  `/docx-to-md`
  on any tree of Word files; it emits MDX-safe `.mdx` + the `site_tools.py`
  commands, so a new grammar/reader archive is a one-skill setup.
- **Audit which sources are still un-converted.**
  `/mdx-coverage`
  walks any tree, reports every `.doc`/`.docx`/`.pdf` that lacks an `.mdx`, and
  routes each gap to the skill that closes it.
- **OCR scanned PDFs in batch.** For image-only PDFs with no text layer,
  `/mdx-coverage` batch-OCRs them (`ocrmypdf`, Devanāgarī + Cyrillic + German +
  English) to a searchable `<name>.ocr.pdf` so they can then be converted.

## Research layer

Beyond the archive, this repo hosts an active research track that draws on these
sources: a one-year research agenda in
[`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)
and the decision-locked
[Grammar Lab plan](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_2026H2.md),
which turns the Whitney/Zalizniak concordance and dictionary/corpus evidence into an
entitlement-gated Systema learner service,
and the polemic article **A54** — a response to Kulikov on Sanskrit alternations,
drafted for *Indo-Iranian Languages*
([`IIL_ZALIZNIAK_ALTERNATIONS_ARTICLE_2027.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/IIL_ZALIZNIAK_ALTERNATIONS_ARTICLE_2027.md),
plan in
[`IIL_ZALIZNIAK_ALTERNATIONS_POLEMIC_PLAN_2027.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/IIL_ZALIZNIAK_ALTERNATIONS_POLEMIC_PLAN_2027.md)).
Paper status is tracked in the org inventory
[`Uprava/ARTICLES.md`](https://github.com/gasyoun/Uprava/blob/main/ARTICLES.md).

One-off corpus studies live beside the book they answer to: [`ZalizniakOcherk_1978/IMPERFECT_SWITCHING_HK15_REPORT_V049.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/IMPERFECT_SWITCHING_HK15_REPORT_V049.md)
tests whether the imperfect marks narrative switching among perfects (verdict: **partially
confirmed** — clustering yes, topic-shift microscopic). The v0.48.0 run's `PERF` bucket was
**10,15 % non-indicative** ([H3878](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H3878-Opus_VisualDCS_past-nonindicative-formation-audit_02.09.26.md));
the mood-guarded re-run shipped 06-09-2026 as **v0.49** ([H3966](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H3966-Opus_SanskritGrammar_t2607-26-mood-guarded-rerun-v049_02.09.26.md), [PR #912](https://github.com/gasyoun/SanskritGrammar/pull/912)) and
the verdict held — the contamination turned out to be a **vedic** phenomenon (vedic `PERF`
−29,22 %, not the even 10,15 %), and the study's one substantive signal got *stronger*
(vedic turnover +1,5 → +2,5 pp). [v0.48.0](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/IMPERFECT_SWITCHING_HK15_REPORT.md)
stays in place, superseded and unaltered, as the pre-registration record.

## Caveats found in the source files

- File-embedded metadata shows these `.doc` files were produced/edited by
  different people at different times (e.g. `anatoly.artemenko@gmail.com` for
  Apte, `Sumeru`/"Certified Windows" for Knauer) — provenance is mixed and not
  independently verified here.
- `KnauerFrazy_1908` and `ApteSyntax_1885`'s year suffixes refer to the
  original print edition; the actual `.doc` files are modern electronic
  transcriptions (2022–2023), not scans of the 1885/1908 originals.
- No license file governs the individual textbook contents. The repo-level
  [LICENSE](https://github.com/gasyoun/SanskritGrammar/blob/main/LICENSE) covers
  the code/tooling here under MIT, **not** the third-party textbook text.
  Text/source status therefore varies by work. An unrecorded or `unknown`
  determination is a provenance gap, never permission; consult each work's
  source notes and the original publication record before redistribution.


## Related

- [`buhler-sanskrit-book`](https://github.com/gasyoun/buhler-sanskrit-book) — republishes the Bühler exercises as a standalone book site; **canonical** home of the `rstTable` remark plugin.
- [`WhitneyRoots`](https://github.com/gasyoun/WhitneyRoots) — source data the generated `WhitneyGrammar_1889/` and `SubjectConcordance/` folders are built from.
- [`csl-guides`](https://github.com/sanskrit-lexicon/csl-guides) — Cologne Digital Sanskrit Lexicon guides site; carries the ported `rstTable.mjs`.
- `/docx-to-md` — the org-wide conversion skill this repo's `.mdx` are built with.

---

_Dr. Mārcis Gasūns_
