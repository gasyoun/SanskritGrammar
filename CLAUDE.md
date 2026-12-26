# CLAUDE.md

_Created: 20-07-2026 · Last updated: 26-12-2026 — audit truth sync: 11/11 CI validators, #1313 pre-push gates landed, MonierWilliams_1899 claims directory noted_

This file provides guidance to Claude Code (claude.ai/code) when working with code in
this repository.

> Org-level conventions (hubs, `.ai_state.md` protocol, Windows encoding rules, the
> csl-orig fence) live in [`gasyoun/Uprava/CLAUDE.md`](https://github.com/gasyoun/Uprava/blob/main/CLAUDE.md) and load automatically. Before
> touching encodings, transliteration, or corpus data, read the
> [Sanskrit context primer](https://github.com/gasyoun/github-spine/blob/main/SANSKRIT_CONTEXT_PRIMER.md).
> This file covers only what is specific to **this** repository.

## What this repository is

Three layers in one repo (full orientation:
[README.md](https://github.com/gasyoun/SanskritGrammar/blob/main/README.md)):

1. **A raw-source archive** of classic Sanskrit-grammar textbooks — one directory per
   work, named `<Author><ShortTitle>_<year>` (ApteSyntax_1885, BuhlerLeitfaden_1923,
   GasunsDhatu_2014, KnauerFrazy_1908, KocherginaUchebnik_1998, SpeyerSyntax_1886,
   TolchelnikovTalmud_2026, WhitneyGrammar_1889, ZalizniakKonspekt_2004/
   Morphology_1975/Ocherk_1978) — kept as legacy `.doc`/`.docx` beside their faithful
   `.mdx` extraction.
2. **A Docusaurus site** to read them rendered
   ([docusaurus.config.mjs](https://github.com/gasyoun/SanskritGrammar/blob/main/docusaurus.config.mjs)
   auto-discovers every top-level directory holding a **tracked** `.mdx` — adding a work
   needs no config edit; gitignored MDX is never read).
3. **A research layer**: the Sangram consolidation ([sangram/](https://github.com/gasyoun/SanskritGrammar/tree/main/sangram)),
   the Bühler/Knauer/Kochergina [Concordance](https://github.com/gasyoun/SanskritGrammar/tree/main/Concordance)
   and [SubjectConcordance](https://github.com/gasyoun/SanskritGrammar/tree/main/SubjectConcordance),
   the [digital-pedagogy field doc](https://github.com/gasyoun/SanskritGrammar/blob/main/DIGITAL_SANSKRIT_PEDAGOGY_FIELD_2026.md),
   the [DCS-derived numbers ledger](https://github.com/gasyoun/SanskritGrammar/blob/main/DCS_DERIVED_NUMBERS_LEDGER_2026.md),
   and the [ACL 2026–2027 roadmap](https://github.com/gasyoun/SanskritGrammar/blob/main/ROADMAP_GRAMMAR_CORPUS_ACL_2026_2027.md).
   Live queue: [.ai_state.md](https://github.com/gasyoun/SanskritGrammar/blob/main/.ai_state.md).
   The site also serves the slovari.ru Russian-grammar harvest at its root
   ([`rugram/`](https://github.com/gasyoun/SanskritGrammar/tree/main/rugram), since 27-11-2026) and an agent-readable site index
   ([`llms.txt`](https://github.com/gasyoun/SanskritGrammar/blob/main/llms.txt), mirrored into `static/`).

## The conversion pipeline — sources vs generated files

- **`npm run convert`** regenerates the `.mdx`: `scripts/docx_to_mdx.py` (Pandoc) then
  `scripts/mdx_postprocess.py` (MDX-safety); a `.mdx` newer than its `.docx` is skipped
  unless the script gets `--force`. Pandoc runs with
  `markdown-simple_tables-multiline_tables`, so every table becomes a GFM pipe table or
  a grid table; **each grid table is wrapped in a plain ```` ```rst-table ```` fenced
  block**, rendered by the pure-JS remark plugin in
  [src/remark/](https://github.com/gasyoun/SanskritGrammar/tree/main/src/remark)
  (`rstTable.mjs` + `rstTableAst.mjs` + `rstTableParser.mjs`).
- **A hand-corrected `.docx` is authoritative** — conversion skips a `.doc` when a
  `.docx` sits beside it, and fixes belong in the `.docx` (or the postprocessor), never
  in the generated `.mdx`.
- **Generated files are never hand-edited**: every book's `ERRATA.mdx` + the root
  `ERRATA.md` index (regenerate with `npm run errata`; the hand-edited source is
  `<Book>/errata.yml`), `Concordance/catalog.mdx`, `LessonConcordance/catalog.mdx`
  (`python scripts/build_lesson_concordance.py`), and `review/<sheet_id>_review.html`
  (source: `review/specs/<sheet_id>.json`).
- ⚠️ The three-file `rstTable*` remark plugin exists as **three hand-synced copies**
  (canonical TypeScript in [buhler-sanskrit-book](https://github.com/gasyoun/buhler-sanskrit-book/tree/main/src/remark),
  `.mjs` ports here and in csl-guides) — keep all three in sync by hand; a drift-guard
  is wave-1 lane-3 work ([H1394](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1394-Sonnet_sanskrit-util_reuse-context-w1-consolidation-finish_20.07.26.md)).
- **SG-MO-021 is a hard-cutover content pipeline.** Its source and generated
  artifacts live under
  [`content/sangram/articles/future/`](https://github.com/gasyoun/SanskritGrammar/tree/main/content/sangram/articles/future),
  and [`pipelines/sg-mo-021-future.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/pipelines/sg-mo-021-future.yml)
  pins the DCS SQLite input and dispatches
  [`packages/sg_tooling/src/sg_tooling/generators/sg_mo_021_future.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/packages/sg_tooling/src/sg_tooling/generators/sg_mo_021_future.py).
  Run `uv run sg pipeline check sg-mo-021-future`
  before generation; the runtime SHA refusal is intentional. The independent
  and override implementations were reconciled in
  [`docs/architecture/H1913_DUAL_RUN_RECONCILIATION.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/architecture/H1913_DUAL_RUN_RECONCILIATION.md).

## Common commands

| Command | What it does |
|---|---|
| `npm run convert` | regenerate `.mdx` from the Word sources (Pandoc + postprocess) |
| `npm run build` / `npm run start` | build / serve the Docusaurus site |
| `npm run errata` | regenerate every book's `ERRATA.mdx` + the root `ERRATA.md` index from `errata.yml` |
| `npm run claims` / `npm run check-claims` | rebuild / consistency-check the grammar-claims layer (+ claims schema validate) |
| `npm run bibtex` / `npm run check-bibtex` | rebuild / staleness-check the static BibTeX layer (`static/bibtex/*.bib` + `all.bib`, the `/id/` pages, the people registry) |
| `uv run sg pipeline check sg-mo-021-future` | validate the pinned SG-MO-021 Slice C pipeline before generation |
| `python -m pytest` | run the script test suite ([tests/](https://github.com/gasyoun/SanskritGrammar/tree/main/tests)) |

**CI enforcement (H1840):** `.github/workflows/ci.yml` job `quality` ("Required
Python, contract, frontend, and site gates"; step "Pipeline validators") is a **blocking** gate on every PR/push to `main`. It runs, each with nonzero-exit failure:

1. `python scripts/refresh_published_figures.py --check` (H2298 — shape guard on the vendored cross-repo asset)
2. `python scripts/check_claims_consistency.py`
3. `python scripts/claims_schema_validate.py --all` (H1842)
4. `python scripts/check_denominator_commensurability.py`
5. `python scripts/toc_validate.py`
6. `python scripts/article_validate.py --all`
7. `python scripts/consolidation_ledger_refresh.py --check`
8. `python scripts/build_grammar_lab.py --check`
9. `python scripts/build_relations.py --check`
10. `python scripts/build_bibtex.py --check`
11. `python scripts/check_comparison_method.py`

If `--check` fails with "stale", refresh and commit: `python scripts/consolidation_ledger_refresh.py` (no `--check`) — a nightly
([`.github/workflows/consolidation-ledger-nightly.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/.github/workflows/consolidation-ledger-nightly.yml),
H7967) delivers the same refresh through ONE rolling branch `chore/ledger-refresh` +
ONE PR, so fetch before hand-refreshing. A planted stale aorist figure in any `*/claims.yml` is caught by step 2 (see `tests/test_claims_consistency.py::test_scan_flags_a_planted_stale`).
`claims-errata-regen.yml` refuses a real drift in the generated claims/errata
registers on a PR touching `*/claims.yml` or `*/errata.yml` (fix: `npm run claims &&
`npm run errata`). GitHub Actions are SHA-pinned (26-11-2026); `codeql.yml` runs on
push, PR and weekly.

**⚠️ We consume a VisualDCS asset (H2298).** `check_claims_consistency.py` check 3 compares our DCS-2021 figures against
[`data/dcs_published_figures.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/dcs_published_figures.json),
a vendored copy of what [VisualDCS publishes](https://github.com/gasyoun/VisualDCS/blob/main/dcs_published_figures.json)
(CI checks out one repo, so a sibling-clone read is impossible). Refresh with `python scripts/refresh_published_figures.py`
after upstream regenerates via `regen_widgets.py --figures-only`. **Before adding a pair, read
[docs/CROSSREPO_FIGURE_COMMENSURABILITY_DCS_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/CROSSREPO_FIGURE_COMMENSURABILITY_DCS_2026.md)** —
our `imperfect_tokens` (47,554, five codes) is **not** the pair for a published `Imperfect Active`
(40,363, codes 4+8); `imperfect_active_tokens` is. An `incommensurable` report means re-adjudicate the pair, never edit a number to match.

Operator runbooks (RQ4 go-live, pedagogy-export hop, etc.): [docs/runbooks/](https://github.com/gasyoun/SanskritGrammar/tree/main/docs/runbooks).

## Traps

- ⚠️ **DCS never tags `Formation` outside the indicative** ([H3878](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H3878-Opus_VisualDCS_past-nonindicative-formation-audit_02.09.26.md),
  VisualDCS G22) — so a bucket defined as "past tense with **no** formation tag" over *finite*
  tokens silently swallows the entire non-indicative past. In
  [`ZalizniakOcherk_1978/imperfect_switching_stats.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/imperfect_switching_stats.py)
  the `PERF` bucket as v0.48.0 defined it (`feat_tense='Past' AND feat_formation IS NULL`,
  finite filter `feat_person IS NOT NULL`, **no** `feat_mood='Ind'` guard) was
  **10,15 % non-indicative** corpus-wide —
  8 726 of 85 955 tokens (Jus 4 067 · Imp 1 700 · Sub 1 317 · Opt 1 065 · Prec 577), mostly
  augmentless injunctives; the `AOR` and `IMPF` buckets are clean (12 054 and 46 695 tokens,
  0 non-indicative). **Put `feat_mood='Ind'` in every new finite past-tense bucket.** The guarded
  re-run shipped 06-09-2026 as [HK-15 report v0.49](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/IMPERFECT_SWITCHING_HK15_REPORT_V049.md) ([H3966](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H3966-Opus_SanskritGrammar_t2607-26-mood-guarded-rerun-v049_02.09.26.md), [PR #912](https://github.com/gasyoun/SanskritGrammar/pull/912)):
  the instrument now carries the guard on all three `CAT_SQL` branches plus an
  `assert_mood_guard()` refusal and a regression test, and
  [v0.48.0](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/IMPERFECT_SWITCHING_HK15_REPORT.md)
  stays superseded-but-unaltered as the pre-registration record — **still do not silently
  re-derive its numbers.** ⚠️ **The re-run's own lesson: a corpus-wide contamination share can
  badly misestimate a slice.** 10,15 % corpus-wide was **29,22 %** in the vedic slice and 0,88 %
  in the puranic one — injunctive is a vedic category. Measure contamination *per analysed
  stratum*, not once over the corpus, before deciding a caveat is small enough to publish under.
- ⚠️ **`Concordance/Usha-PhD-Sampurna.pdf` has a broken text layer** (Sanskrit2003
  font, no ToUnicode map) — text extraction yields garbage; use page rendering +
  vision OCR instead.
- The `.doc` files are legacy Word 97 binary (Composite Document File V2) — convert via
  LibreOffice headless to `.docx` first; never edit them in place.
- Whitney chapters under `WhitneyGrammar_1889/` are **generated** from
  [WhitneyRoots](https://github.com/gasyoun/WhitneyRoots) by `scripts/build_whitney.py`
  — fix the generator or the source repo, not the output.

## Operational hazard notes

Destructive-risk facts for this repo (do-not-rerun scripts, decoys, traps) are
registered centrally in an org-private hub
([Uprava DANGER_FACTS.md](https://github.com/gasyoun/Uprava/blob/main/DANGER_FACTS.md),
org members only); the public-safe subset is mirrored in the generated block of
[AGENTS.md](https://github.com/gasyoun/SanskritGrammar/blob/main/AGENTS.md). Check them
before running anything that writes.

## Agent skills

### Issue tracker

Issues live in this repo's GitHub Issues via the `gh` CLI; PRs are NOT a triage
surface (intake OFF). See `docs/agents/issue-tracker.md`.

### Triage labels

Default five-role vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`,
`ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout (root `CONTEXT.md` + `docs/adr/`, created lazily —
do not scaffold them upfront). See `docs/agents/domain.md`.

## Memory store

This repo keeps a committed memory store at [`.claude/projects/SanskritGrammar/memory/`](https://github.com/gasyoun/SanskritGrammar/tree/main/.claude/projects/SanskritGrammar/memory) per the org Memory-routing rule ([`/danger-memory`](https://github.com/gasyoun/claude-config/blob/main/commands/danger-memory.md)) — write dangerous/durable facts there and index each in its `MEMORY.md` (H4547).

## Repo guards

The shared main tree is guarded: `.githooks/pre-commit` blocks main-tree commits
(escape `ALLOW_MAIN_TREE_COMMIT=1`, solo only) and `.githooks/post-checkout`
auto-reverts a foreign branch-switch back to `main` (shared-tree branch-switch guard,
03-10-2026, PR #1004; escape `ALLOW_MAIN_TREE_CHECKOUT=1`). The same `pre-commit` runs
the token-size gate (`.githooks/token_size_gate.py`, 5 000 tokens per staged file) and
`scripts/check_prose_number_drift.py`; `.githooks/pre-push` runs the stale-base
silent-revert block (`scripts/pre_push_stale_base_check.py`; escape
`ALLOW_STALE_BASE_PUSH=1` for a deliberate revert only), the CRLF-in-blob gate and the
CHANGELOG `[Unreleased]` queue gate. Work in a session-unique worktree;
`core.hooksPath=.githooks`.
`scripts/changelog_unreleased_gate.py` and `scripts/pushed_conflict_markers.py` landed
in PR #1313, and `scripts/pre_push_main_line_gate.py` + `scripts/guard_firing_log.py`
landed in PR #1316 (no longer dormant). Only `scripts/guard_escape_gate.py` remains
absent here (falls back to `~/.claude/hooks/`).

_Dr. Mārcis Gasūns_
