# H8797 · KnauerFrazy_1908 Slice B1–B4 staging rehearsal receipt

_Created: 06-12-2026 · Last updated: 06-12-2026_

**Verdict: INCONCLUSIVE** · generated 2026-12-06T08:30:36Z by [`scripts/knauer_b1_b4_rehearsal.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/knauer_b1_b4_rehearsal.py).

Staging rehearsal only: no production cutover, no January 2027 exercise rollout. That authorization is separate (handoff § Edit scope).

## Pins

- repository HEAD `80a7fc35371e12c3dfa3037e4d76d25792dfd8b5` · origin/main `80a7fc35371e12c3dfa3037e4d76d25792dfd8b5`
- B0 record frozen at `acc37412c16d3500425726af67b03d5f0862c113` ([h1912_b0_invariants.json](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/architecture/baseline/h1912_b0_invariants.json))
- routes: /SanskritGrammar/KnauerFrazy_1908/Frazy-Knauer-03.05.2023 · /SanskritGrammar/KnauerFrazy_1908/ERRATA
- anchors: 19 on the reader page + 1 on the errata page
- generators: knauer.errata, knauer.errata_print_sheet, knauer.parse_audit

## Gates

| Gate | Check | Verdict | Evidence |
|--|--|--|--|
| B1 | content/works/knauer-frazy-1908/work.yml exists | PASS | content/works/knauer-frazy-1908/work.yml |
| B1 | pipelines/knauer-frazy-1908.yml exists | PASS | pipelines/knauer-frazy-1908.yml |
| B1 | work contract validates | PASS | work.schema.json + source/output disjointness |
| B1 | pipeline contract validates | PASS | pipeline.schema.json + graph invariants |
| B1 | sg pipeline check knauer-frazy-1908 | PASS | exit=0 :: pipeline: pipelines/knauer-frazy-1908.yml: OK |
| B2 | generator module present | PASS | packages/sg_tooling/src/sg_tooling/generators/knauer.py |
| B2 | manifest commands == pilot commands | PASS | manifest=['knauer.errata', 'knauer.errata_print_sheet', 'knauer.parse_audit'] pilot=['knauer.errata', 'knauer.errata_print_sheet', 'knauer.parse_audit'] |
| B2 | every step command registered | PASS | registry: knauer.errata, knauer.errata_print_sheet, knauer.parse_audit |
| B2 | declared outputs cover the generated set | PASS | manifest=['KnauerFrazy_1908/ERRATA.mdx', 'KnauerFrazy_1908/ERRATA_PRINT_SHEET.html', 'KnauerFrazy_1908/PARSE_AUDIT.md'] |
| B2 | no two steps claim one output | PASS | 3 output(s) |
| B2 | legacy renderer entry points retired (hard-cutover clause) | INCONCLUSIVE | renderers still live in scripts/build_errata.py, scripts/build_errata_print_sheet.py, KnauerFrazy_1908/build_parse_audit.py; the pilot module re-uses them by path, so byte identity holds by construction and full extraction is the remaining B2 unit |
| B3 | B0 invariants unchanged (frozen_at_commit excluded) | PASS | files:KnauerFrazy_1908/CHANGELOG.md: repo-bookkeeping; files:KnauerFrazy_1908/ERRATA.mdx: generated-date-token; files:KnauerFrazy_1908/ERRATA_PRINT_SHEET.html: b0-record-stale-hash; files:KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx: site-integration-only; files:KnauerFrazy_1908/errata.yml: b0-recor |
| B3 | route /SanskritGrammar/KnauerFrazy_1908/Frazy-Knauer-03.05.2023 resolves | PASS | KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx |
| B3 | route /SanskritGrammar/KnauerFrazy_1908/ERRATA resolves | PASS | KnauerFrazy_1908/ERRATA.mdx |
| B3 | 19 anchors in Frazy-Knauer-03.05.2023.mdx | PASS | all present; heading levels drifted h[1] -> h[2] (Docusaurus slugs on text, so the URLs hold; the B0 anchor record needs re-freezing) |
| B3 | 1 anchors in ERRATA.mdx | PASS | all present |
| B3 | 7 B0 consumers present | PASS | all present |
| B3 | register count: errata.yml raw rows | PASS | frozen value = 30 |
| B3 | register count: parse_audit ids | PASS | frozen value = 214 |
| B4 | pre-cutover bytes pinned | PASS | ERRATA.mdx=B0-date-token-only, ERRATA_PRINT_SHEET.html=B0-date-token-only, PARSE_AUDIT.md=B0-exact |
| B4 | sg pipeline run knauer-frazy-1908 | PASS | exit=0 :: [pipeline:knauer-frazy-1908] errata: knauer.errata [pipeline:knauer-frazy-1908] parse-audit: knauer.parse_audit PARSE_AUDIT.md: 214 entries, tally {'CONFIRMED': 210, 'QUESTIONABLE': 4} [pipeline:knauer-frazy-1908] errata-print-sheet: knauer.errata_print_sheet |
| B4 | determinism: same-day double run byte identical | PASS | exit=0; ERRATA.mdx=same, ERRATA_PRINT_SHEET.html=same, PARSE_AUDIT.md=same |
| B4 | determinism: cross-day drift confined to the date token | PASS | ERRATA.mdx=date-only, ERRATA_PRINT_SHEET.html=date-only, PARSE_AUDIT.md=date-only |
| B4 | consumer smoke: repo-level errata index agrees | PASS | exit=0; index_unchanged=True; errata_matches_pipeline=True |
| B4 | rollback: pre-cutover bytes restored exactly | PASS | git show HEAD:<path> restored all outputs; sha256 == B0 pins |
| B4 | rollback: work tree clean for the bounded context | PASS | no modified generated outputs remain |
| B4 | timed cutover+rollback window | PASS | elapsed 2.1s (whole rehearsal) |

## Gate verdicts

| Gate | Verdict | Notes |
|--|--|--|
| B1 | PASS | work + pipeline contracts declared and validated; `sg pipeline check` green |
| B2 | INCONCLUSIVE | staging wiring PASS; the hard-cutover clause 'legacy entry points retired' stays INCONCLUSIVE until the renderers move into `sg_tooling` |
| B3 | PASS | B0 invariants re-derived with no drift; 2 routes, 20 anchors, 7 consumers intact |
| B4 | PASS | pipeline run ×2 byte-stable, date-token-only cross-day drift, consumer smoke green, rollback byte-identical to the B0 pins |

## What this receipt does NOT prove

- The docx→mdx converter is not behind `sg_tooling`: `Frazy-Knauer-03.05.2023.mdx` is hash-pinned by the B0 record, not regenerated by this pipeline. A cutover that needs the reader page rebuilt must first extract that converter (B2 remainder).
- The repo-level `ERRATA.md` index is a consumer, not a pipeline output: it stays with `npm run errata`, outside this bounded context.
- Nothing was deployed: route/anchor parity is proven against page files and the B0 anchor list, not against a live CDN response.

## Reproduce

```bash
git worktree add ../SG-rehearsal origin/main
cd ../SG-rehearsal
python scripts/knauer_b1_b4_rehearsal.py
```

_Dr. Mārcis Gasūns_
