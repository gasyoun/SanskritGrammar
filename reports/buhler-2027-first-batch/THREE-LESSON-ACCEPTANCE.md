# H8816 · Three-lesson acceptance and continuation (13 December 2026)

**Scope:** XVIII, XXX, XXXI only. Review baseline b5d6e29d (data baseline f9916b9). No merge, publication or larger inventory. These are local review changes; not a claim of complete scholarly acceptance.

## Comparison (reader and evidence reports)

| Unit | XVIII | XXX | XXXI |
|---|---:|---:|---:|
| Top-level numbered rules | 6 | 6 | 5 |
| Nested rule/list/paradigm records | 6 | 15 | 14 |
| Sanskrit→Russian exercise sentences | 13 | 11 | 9 |
| Russian→Sanskrit exercise sentences | 13 | 11 | 10 |
| Separately identified reading verse | 7 | — | 20 |
| Existing renderer topics | 4 | 5 | 6 |
| Russian candidate loci / all loci | 9/17 | 19/32 | 12/17 |
| Wired / external / broken | 12/5/0 | 15/11/0 | 10/7/0 |
| Existing corpus-layer rows | 5 | 0 | 6 |
| Selected Russian lexical questions | 2 | 2 | 2 |
| Contextual readings supported | 0 | 2 | 2 |

The source-pinned machine inventory has 124 records. Rules, subitems, exercises, vocabulary and reading are distinct; parent and child question counts are intentionally not unique-rule counts. Editorial punctuation ordinals are not printed exercise numbers. Verify the printed source if needed; the source MDX identity is pinned. The old corpus layer is not an exhaustive DCS search; its rows are not textbook parallels. Existing sentence reuse counts in the renderer use a different population (18/38/39 records); do not combine these with exercise denominators.

## XXXI independent checks

* Source lines 4331–4578; five main rules. The cardinal table and ordinal lists are grouped subrecords; their contents remain in the source span.
* Russian dictionary: aṣṭan e2860 (exact key), viṁśati e27724 (nasal-notation normalization; raw export contains Unicode, not pure SLP1). The selected forms are aṣṭau and viṅśatir; 2/2 meanings supported in their limited context; see [receipts](lexical-receipts/XXXI.md).
* Russian grammar: Zalizniak §108, lines 1782/1788, supports the alternative aṣṭa/aṣṭā paradigms and the higher-numeral syntactic contrast.
* Whitney §§483/486 supports the corresponding descriptions with older-language variation and exceptions; do not extrapolate a universal.
* Pāṇini 7.2.84 and 7.1.21 explain the core aṣṭā → aṣṭau branch; optionality, markers, alternative branch and full paradigm require further verification. [Evidence](panini-evidence/XXXI.md).
* Textbook parallels: Kochergina lines 8347–8353, C0035/C0036/C0044 exact after wrapping; Knauer line 74, C0099 and C0047 exact after stripping note markers and soft hyphen; C0004 is a variant (राज्ञो vs रज्ञो). C0047 is **not truncated in the pinned current witness**. All six are parallels, not proof of borrowing or DCS attestation.

## Repairs

The Akshara extractor now validates immutable manifest, page and text hashes before extraction; compares re-extracted data in memory and never overwrites the reference. Missing/modified snapshots fail closed. The separate sibling check verifies f9073a84e2daf4134797507ce0fa026c2b4d24c7. Prior 12 dictionary rows unchanged.

Apte §§155/172/180 are actual bold headings at lines 3922/4368/4458; anchored matching replaces the incorrect period-only rule. The taptum pilot now returns to pinned MDX line 4327. Source and link claims remain distinct from semantic agreement.

## Cheap-model continuation

From repository root (Python 3.10+; pytest, PyYAML, BeautifulSoup):

```powershell
python scripts/h8816_acceptance.py preflight --sibling <path-to-SamudraManthanam>
python scripts/h8816_acceptance.py generate
python scripts/h8816_acceptance.py lint
python scripts/h8816_acceptance.py batch --lesson XXXI --stream russian_grammar --limit 4
python -m pytest -q tests/test_h8816_acceptance.py tests/test_occurrence_roundtrip.py tests/test_build_lesson_concordance.py scripts/test_recover_buhler_akshara.py
python scripts/build_russian_concordance.py --check
python scripts/render_occurrence_roundtrip.py --check
python scripts/h8816_acceptance.py check
```

Generate recreates the inventory and selected occurrence metadata; it creates a ledger only when absent, overlaying the small committed seed. It never silently replaces a working ledger. Generated bulk acceptance-inventory.json, acceptance-selected.json and acceptance-ledger.json are local derived files; do not commit them. The committed seed and separate reviews are the carry-forward state. For a proposed update, copy the ledger to a separate path, edit only the dispatched rows, then run `lint --ledger <candidate.json>`. Do not let a cheap model alter the immutable manifest, validator, seed or verifier receipts. Batches contain IDs, locations and pending reasons, no private source text. Fetch bounded public excerpts separately. Preserve exact IDs; emit reason, status and source path/line/excerpt plus matching relation. Do not equate a homonym or derived form with a root, or assign a corpus claim to a textbook parallel.

Start Russian lexical/grammar streams; then Whitney and Pāṇini separately. Four questions per request by default (1–8 bounded); cap request at 2,000 input and 500 output tokens before dispatch, split if needed, no uncontrolled retries. Record model, prompt hash, source revision, cache hit, input/output/charge, accepted question count. Historical six-call lexical run used 2,131 tokens and is closed; historical comparable pair estimate <= USD 0.08 is not current billing. The new validator and witness checks require no model calls.

`lint` exit 0 = structural validation, not correctness. `check` exit 2 = HOLD with outstanding questions; exit 1 = invalid or unavailable evidence. A model may propose or mark unresolved; supported and discretionary excluded statuses require separate Sol receipts bound to evidence/reason hashes. Receipt identity is a workflow control, not cryptographic proof of authorship. Review actual passage and applicability before signing. Never edit gold fixtures merely to make a proposal pass. Evidence path class and quote span are checked mechanically; external evidence receipts still need independent source verification.

## Gates / limitations

See generated per-stream denominator summary from lint/check. The accepted subset is not a claim of a completed 3-lesson concordance. All three lessons remain HOLD for scholarly acceptance: unsearched questions, source scan reconciliation, independent DCS retrieval, full derivational dependencies, and additional return-link checks remain. No further lessons authorized. The infrastructure and three-lesson renderer are ready for low-cost model continuation.
