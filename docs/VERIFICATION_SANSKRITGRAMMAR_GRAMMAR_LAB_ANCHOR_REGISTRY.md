# Verification — Grammar Lab anchor-loci registry and fail-closed validation

_Created: 12-12-2026 · Last updated: 12-12-2026_

Acceptance contract for the [plan](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.md)
and its [implementation](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/IMPLEMENTATION_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_W1.md).
Every row is machine-checkable; no row is satisfied by prose.

## 1. Requirements

| # | Requirement | Source |
|---:|---|---|
| R1 | Every anchor family in use has one committed registry | plan D1, D8 |
| R2 | Every anchor id in the bundle resolves against its registry | plan acceptance |
| R3 | An unknown tail fails the build with a named error | plan D3 |
| R4 | Whitney and Zalizniak validation is unchanged | architecture §6 |
| R5 | The exported bundle is byte-identical before/after | plan D7 |
| R6 | No new dependency, no network at build time | architecture §8 |
| R7 | Registry ids are unique and family-prefixed | implementation S4 |

## 2. Evidence

| # | Check | Command | Expected |
|---:|---|---|---|
| E1 | Build + validation | `python scripts/build_grammar_lab.py --check` | `check ok`, exit 0 |
| E2 | Coverage census | `python scripts/grammar_lab_source_coverage.py --check` | `coverage report fresh: ...`, exit 0 |
| E3 | Tests | `python -m pytest tests/test_grammar_lab.py -q` | all green (13 existing + 12 new parametrized cases) |
| E4 | Export unchanged | `git diff --stat origin/main -- data/grammar_lab/export/` | empty |
| E5 | Manifest hashes | `python - <<'EOF'` compare `manifest.json` feed sha256 to `sha256sum` of each feed | all match, bundle hash equal to `origin/main` |
| E6 | No new imports | `git diff origin/main -- scripts/build_grammar_lab.py` | only stdlib/PyYAML already imported |

## 3. Negative controls (one per family)

For each family, call the validator on a topic edge whose tail is `not-a-real-locus` and
assert exactly one error naming the id:

| Family | Injected id | Expected error fragment |
|---|---|---|
| `dhatu` | `dhatu:not-a-real-locus` | `unknown dhatu locus dhatu:not-a-real-locus` |
| `talmud` | `talmud:not-a-real-locus` | `unknown talmud locus` |
| `kochergina-lesson` | `kochergina-lesson:not-a-real-locus` | `unknown kochergina-lesson locus` |
| `buhler-topic` | `buhler-topic:not-a-real-locus` | `unknown buhler-topic locus` |
| `knauer-fraza` | `knauer-fraza:not-a-real-locus` | `unknown knauer-fraza locus` |
| `apte` | `apte:not-a-real-locus` | `unknown apte locus` |

A family that passes its negative control by *not* failing is a red row: the gate is not
wired.

## 4. Regression controls

| # | Check | Expected |
|---:|---|---|
| G1 | Zalizniak sandhi fence still refuses `zalizniak-2004:sandhi` | error `Sandhi locus is fenced` |
| G2 | Whitney § range still refuses `whitney-sec:1317` | error `whitney-sec out of range` |
| G3 | Existing 13 tests unchanged in name and verdict | 13 pass |
| G4 | Coverage report text unchanged | byte-identical to `origin/main` |

## 5. Independent logic check

A second session (not the implementing model) re-runs §2 and §3 from a clean worktree of
the PR head and records per-row PASS/FAIL in the PR body. A single red row blocks the
merge. The verifier family must differ from the executor family (H4430).

## 6. Reproduction

```bash
git worktree add ../SanskritGrammar-verify origin/main --detach
cd ../SanskritGrammar-verify
git fetch origin pull/<PR>/head:verify-anchor-registry
git checkout verify-anchor-registry
python scripts/build_grammar_lab.py --check
python scripts/grammar_lab_source_coverage.py --check
python -m pytest tests/test_grammar_lab.py -q
```

## 7. Out of scope

- Adding new topic anchors or changing coverage counts.
- Changing the bundle schema, the Type-D field list, or the manifest feeds.
- Validating `whitney-sec`/`whitney-root` beyond their existing checks.
- Any 152-FZ corpus read or export.

_Dr. Mārcis Gasūns_
