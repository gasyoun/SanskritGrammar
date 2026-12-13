# Architecture — Grammar Lab anchor-loci registry and fail-closed validation

_Created: 12-12-2026 · Last updated: 12-12-2026_

The Grammar Lab evidence graph joins ten digitized grammars. Its anchor side is a
Type-D identifier (`<anchor_type>:<tail>`); the tail must name a real locus in the
source work. Today only Whitney and Zalizniak tails are resolved by the builder.
This architecture adds a **per-family registry** and a **fail-closed dispatch** so
every anchor either resolves or stops the build.

## 1. Invariants

| # | Invariant | Enforced by |
|---:|---|---|
| I1 | An anchor id is copied from the source inventory, never invented | review + D4 in the [plan](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.md) |
| I2 | One family has exactly one canonical registry | loader keyed by `anchor_type` |
| I3 | An unknown tail is a hard error, never a skip | `lint_edge()` exit semantics |
| I4 | Registries are inputs, not exports | manifest feed list unchanged |
| I5 | The build is offline and dependency-free | no new imports beyond stdlib + PyYAML |

## 2. Component map

| Component | File | Responsibility |
|---|---|---|
| Registries | `data/grammar_lab/loci/*_loci.yml` | declare the legal ids per family |
| Registry loader | [`scripts/build_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_grammar_lab.py) | parse all registries into `{anchor_type: {ids}}` |
| Anchor validator | `lint_edge()` in the same file | dispatch per `anchor_type`; append an error for an unknown id |
| Coverage census | [`scripts/grammar_lab_source_coverage.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/grammar_lab_source_coverage.py) | already fail-closed on an unknown anchor *type*; unchanged |
| Tests | [`tests/test_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/tests/test_grammar_lab.py) | one positive + one negative per family, duplicate check |

## 3. Registry data contract

```yaml
schema_version: "1.0.0"
family: dhatu                      # = anchor_type
works:
  gasuns-2014:
    work_id: gasuns-2014
    title: Gasūns 2014 dhātu dissertation
    year: 2014
    source_path: GasunsDhatu_2014/
    native_paragraphs: false       # true only when the work has its own § apparatus
    note: "Tails are Docusaurus doc ids (numeric prefix stripped, _ → -)."
    loci:
      - {id: "dhatu:glava4-kross-uok-omonimiya", title: "Гл. 4. Кросс-уок и омонимия корней", order: 4}
```

Rules:

1. `family` equals the `anchor_type` it governs; the loader refuses a mismatch.
2. `loci[].id` is the full anchor id, not the bare tail (same shape as the Zalizniak registry).
3. `order` is document order in the source work, not priority.
4. `native_paragraphs: true` means the tail may be the work's own § number; otherwise the
   tail is a slug of a titled block or file.
5. A `reserved` list may name ids that are legal but unused; Wave 1 leaves it empty.

The existing Zalizniak registry keeps its current shape and is folded into the same
loader result under the three `zalizniak-*` keys.

## 4. Validation flow

```
topic YAML
   │
   ▼
lint_edge(edge, topic_id, known)
   │
   ├─ anchor_type in WHITNEY_RULES ──► regex + § range
   ├─ anchor_type in ZALIZNIAK_RULES ─► registry membership (+ sandhi fence)
   ├─ anchor_type in FAMILY_REGISTRIES ─► registry membership
   └─ otherwise ─────────────────────► no check (unchanged)
   │
   ▼
errors[] ──► build/check exit 1 with "topic: unknown <type> locus <id>"
```

The dispatch is a table, not an if-chain: adding a family is one registry file plus one
entry, with no edit to the other families.

## 5. Failure modes

| Mode | Detection | Behaviour |
|---|---|---|
| Unknown family | `family != anchor_type` | loader error, exit 1 |
| Malformed registry YAML | `yaml.safe_load` exception | build error, exit 1 |
| Duplicate id across registries | registry self-test | build error, exit 1 |
| Anchor tail absent from registry | `lint_edge` | `"<topic>: unknown <family> locus <id>"`, exit 1 |
| Registry row never used | not an error in Wave 1 | reported only, so a reserved id stays legal |
| Registry file missing | loader glob | build error naming the family |

## 6. Compatibility and export boundary

- The bundle format (`schema_version` 1.0.0), the Type-D field list, and the feed manifest
  are unchanged: the registries are authoring inputs.
- `manifest.json`, `grammar_lab.json`, `typed_links.tsv` and `topic_vectors.json` must be
  byte-identical before and after the wave; their hashes are the regression witness.
- Consumers (Systema import) see no difference.

## 7. Ownership and extension protocol

SanskritGrammar owns the registries and the validator. Adding a source family:

1. add `<family>_loci.yml` with the used ids;
2. add the family to the loader table;
3. add one positive and one negative test;
4. add the anchor to a topic in the same PR.

No consumer change, no schema change, no manifest change.

## 8. Boundaries

- No network access, no new third-party dependency.
- No 152-FZ corpus content is read or exported; registries carry ids and titles only.
- No change to the topic schema enum: `dhatu`, `talmud`, `kochergina-lesson`,
  `knauer-fraza`, `apte` and `buhler-topic` are already listed in
  [`topic.schema.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/schemas/topic.schema.json).

_Dr. Mārcis Gasūns_
