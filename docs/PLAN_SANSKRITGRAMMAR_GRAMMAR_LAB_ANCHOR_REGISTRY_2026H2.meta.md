# PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.meta.md — metadata for the anchor-registry plan

_Created: 12-12-2026 · Last updated: 12-12-2026_

This metadocument accompanies
[PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.md).
It records purpose, provenance, limitations and improvement ownership without duplicating
the plan.

## Subject

- **Purpose:** execution authority for one bounded wave that makes every Grammar Lab anchor resolvable against a committed registry.
- **Audience:** Grammar Lab maintainers, executor and verifier sessions, and the author.
- **Contract:** four cross-linked layers, 8 fixed decisions, no blocking fork, full blob URLs, dated plain Markdown.

## Provenance

- **Created:** 12-12-2026 after the four Gasūns drain PRs (#1269–#1272) made the non-Zalizniak anchor surface visible; authored from `origin/main` `858158d`.
- **Measured basis:** 259 typed links, 33 published topics, 47 distinct unvalidated anchor ids in 6 families (census in the implementation doc §S0).
- **Prior art:** [TYPED_LINK_ID_GRAMMAR.md](https://github.com/gasyoun/Uprava/blob/main/TYPED_LINK_ID_GRAMMAR.md) §2, [`zalizniak_section_loci.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/loci/zalizniak_section_loci.yml), [`IDENTIFIER_AUDIT.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/loci/IDENTIFIER_AUDIT.md), [`grammar_lab_source_coverage.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/grammar_lab_source_coverage.py).

## Ranked improvement backlog

| Rank | Improvement | Why | Status |
|---:|---|---|---|
| 1 | Anchor-loci registry + fail-closed validation | Protects every drain already merged; silent anchor rot otherwise | **this plan** |
| 2 | Continue coverage drains (Talmud 10, Knauer 6, Bühler 19, Kochergina 19, Gasūns 7 of 33) | Cheapest way to widen the evidence graph | queued as per-book roadmap rows |
| 3 | Gasūns claims register | The only grammar book besides the Talmud without `claims.yml` | needs a genre check + instrument first |
| 4 | Gasūns errata triage | 93 errata rows, many still `open` | one implementation doc |
| 5 | Gasūns per-root morphoclass column | Documented coder substitution in Q3.4 | `@DECIDE` brief only — human gate |

## Known limitations

- Wave 1 registers only ids already in use; a new family member still needs a one-line registry row.
- Registry titles are human-readable labels, not a philological edition of the source.
- The gate verifies identifier existence, not that the anchor is *topically right*; that stays a curation verdict.

## Intended use and known misuse

Use it to wire and test the registry mechanism without reopening the bundle format. Do not
use it as authority to add new anchors, change coverage numbers, or validate
Whitney/Zalizniak differently.

## Maintenance and sunset

After wave 1 lands, the plan becomes a historical decision record. New families follow the
architecture §7 extension protocol; this plan is not re-opened for them.

## Deprecation status

`active` until wave 1 merges; then `historical`.

## Related documents

- [Anchor-registry architecture](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ARCHITECTURE_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md)
- [Anchor-registry implementation](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/IMPLEMENTATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_W1.md)
- [Anchor-registry verification](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/VERIFICATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md)
- [Grammar Lab plan](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_2026H2.md)
- [Source coverage report](https://github.com/gasyoun/SanskritGrammar/blob/main/reports/GRAMMAR_LAB_SOURCE_COVERAGE.md)

## Revision history

| Date | Event | Author |
|---|---|---|
| 12-12-2026 | Initial metadocument with the four-doc spec set | SubQ Savant 1.4 Free (`subq-savant-1.4-free`) |

---

_Dr. Mārcis Gasūns_
