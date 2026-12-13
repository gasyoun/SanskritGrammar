# Plan — Grammar Lab anchor-loci registry and fail-closed anchor validation (2026 H2)

_Created: 12-12-2026 · Last updated: 12-12-2026_

This is the cover/index for a one-wave programme that closes the last unwatched surface
of the Grammar Lab evidence graph: **anchor identifiers that no registry validates**.
The bundle now joins ten digitized grammars through 259 typed links, but
[`build_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_grammar_lab.py)
only knows how to validate Whitney anchors and the three Zalizniak works
([`zalizniak_section_loci.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/loci/zalizniak_section_loci.yml)).
Every other family is free text: a typo, a renamed file, or an invented lesson number
builds green and rots silently in the export.

At the 12-12-2026 snapshot (`origin/main` `858158d`) the unvalidated surface is
**47 distinct anchor ids in 6 families**: `kochergina-lesson` 11,
`buhler-topic` 20, `dhatu` 4, `talmud` 1, `knauer-fraza` 6, `apte` 5.
The same snapshot has 259 typed links and 33 published topics.

## Layer documents

| Layer | Document |
|---|---|
| Architecture | [ARCHITECTURE_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ARCHITECTURE_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md) |
| Implementation | [IMPLEMENTATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_W1.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/IMPLEMENTATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_W1.md) |
| Verification | [VERIFICATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/VERIFICATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md) |
| Plan metadata | [PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.meta.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.meta.md) |

## Audit verdict

**Prior art: PARTIAL — build only the validation gap.** Reuse, without rebuilding:

- the registry-and-loader pattern of
  [`zalizniak_section_loci.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/loci/zalizniak_section_loci.yml)
  and `known_zalizniak()` in the builder;
- the anchor-type table of
  [TYPED_LINK_ID_GRAMMAR.md](https://github.com/gasyoun/Uprava/blob/main/TYPED_LINK_ID_GRAMMAR.md)
  §2, which already defines every tail rule (`kochergina-lesson:<RN>`,
  `knauer-fraza:<Nr.n>`, `dhatu:<slug>`, `talmud:<asset>`, `apte:<§>`, `buhler-topic:<key>`);
- the fail-closed classification precedent in
  [`grammar_lab_source_coverage.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/grammar_lab_source_coverage.py),
  which refuses an unknown anchor type instead of skipping it;
- the identifier audit in
  [`IDENTIFIER_AUDIT.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/loci/IDENTIFIER_AUDIT.md).

The missing part is mechanical: one committed registry per source family and a
validator branch that resolves every anchor tail against it.

## Decisions

| # | Decision | Ruling and rationale |
|---:|---|---|
| D1 | Registry granularity | **One YAML file per source family** (`dhatu_*`, `talmud_*`, …), mirroring the Zalizniak file. A family owns its source path, prefix and native apparatus; a single mega-file would mix unrelated inventories. |
| D2 | Where validation runs | **Inside `build_grammar_lab.py --check`.** One gate, not a second command sessions can forget. |
| D3 | Unknown tail semantics | **Error (exit 1), never a warning.** Same policy as the coverage census's unclassified anchor type. |
| D4 | Identifier provenance | **Copied verbatim from the source inventory or TYPED_LINK_ID_GRAMMAR's canonical tail; never re-derived, renumbered or prettified.** |
| D5 | `dhatu` tail rule | **The Docusaurus doc id**: file stem, numeric prefix stripped, `_` → `-`, lowercase (the documented `dhatu:glava7-ukazatel-zaliznyaka` example fixes the rule). |
| D6 | `talmud` tail rule | **Data-file slug** (kebab, no extension), per the canonical example `talmud:morphoclass-crosswalk-1975-2014-2026`. |
| D7 | Export impact | **None.** Registries are source inputs, not feeds: `manifest.json`, `grammar_lab.json` and `typed_links.tsv` stay byte-identical. |
| D8 | Wave-1 scope | **Only ids in use are registered** (47 across 6 families); a new anchor requires its registry row in the same PR. No speculative inventory. |

## Scope and non-goals

**In scope:** six registry files, the builder's loader/validator extension, positive and
negative tests per family, and this four-document set.

**Out of scope:** changing Whitney/Zalizniak validation; adding new topic anchors;
changing the bundle schema or the Type-D field list; touching the 152-FZ corpus; any
network call at build time.

## Deliverables

| # | File | Kind |
|---:|---|---|
| 1 | `data/grammar_lab/loci/kochergina_lesson_loci.yml` | registry |
| 2 | `data/grammar_lab/loci/buhler_topic_loci.yml` | registry |
| 3 | `data/grammar_lab/loci/dhatu_section_loci.yml` | registry |
| 4 | `data/grammar_lab/loci/talmud_asset_loci.yml` | registry |
| 5 | `data/grammar_lab/loci/knauer_fraza_loci.yml` | registry |
| 6 | `data/grammar_lab/loci/apte_section_loci.yml` | registry |
| 7 | [`scripts/build_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_grammar_lab.py) | loader + validator |
| 8 | [`tests/test_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/tests/test_grammar_lab.py) | positive/negative coverage |
| 9 | This document set + `.meta.md` | docs |

## Acceptance

```bash
python scripts/build_grammar_lab.py --check
# expected: check ok

python scripts/grammar_lab_source_coverage.py --check
# expected: coverage report fresh

python -m pytest tests/test_grammar_lab.py -q
# expected: all green (13 existing + the new family matrix)
```

Plus the negative controls in
[VERIFICATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/VERIFICATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md):
a mutated tail in each family must fail the build with a named error.

## Risks and mitigations

| Risk | Early signal | Mitigation |
|---|---|---|
| Registry drifts from the source book | A tail that no longer resolves on the site | D4 verbatim copies; negative control per family; registry row required in the same PR as a new anchor |
| Over-strict gate blocks a legitimate new anchor | A contributor's new `dhatu:` fails with no obvious fix | Error message names the registry file and the accepted set; adding the row is one line |
| Two registries claim the same id | Duplicate-id check in tests | Registry self-test refuses duplicates across families |
| Export churn hides a real change | `manifest.json` hash diff | D7: acceptance requires the bundle to be byte-identical |

## Residuals

No GTD residual: the single wave is agent-executable and produces no human gate. A
`ROADMAP_INDEX` row is deliberately not minted — this is a PLAN for one bounded wave, not
a standing roadmap.

_Dr. Mārcis Gasūns_
