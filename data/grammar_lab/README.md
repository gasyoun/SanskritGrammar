# Grammar Lab data (Wave 1 / H2492)

_Created: 13-08-2026 · Last updated: 12-12-2026_

Curated YAML → versioned static bundle for Systema. Rebuild with
`python scripts/build_grammar_lab.py`. Evidence contract: every `published`
topic has Whitney + Zalizniak anchors, dictionary and corpus cards, one
deterministic exercise, and four-script aliases.

## Crosswalk pilot (12-12-2026)

[`topics/absolutive.yml`](topics/absolutive.yml) is the first topic that links
one neutral concept to every digitized grammar's own locus, textbook sources
included: `buhler-topic:XXIX.absolutivum-tvaa/-ya`, `kochergina-lesson:XXIII`,
`knauer-fraza:Nr.19`, `apte:158-162`, `talmud:talmud-2-1-6` beside the
Whitney/Zalizniak spine. Speyer 1886 is not digitized in this repo;
GasunsDhatu 2014 has no absolutive treatment. The `sourceEdge.anchor_type`
enum in [`schemas/topic.schema.json`](schemas/topic.schema.json) now mirrors the
grammar-source prefixes of the Type-D ID grammar: adding a value is additive,
removing or renaming one is a major bump.

Do not hand-edit files under `export/` or `queries/frozen_queries.json`.
Sandhi loci in the 2004 registry are registered only so the builder can refuse them.

_Dr. Mārcis Gasūns_
