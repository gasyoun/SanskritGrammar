# Sol 6.2 handoff · H8816 · Hard · Russian-first concordance for Bühler XVIII and XXX with methodology evaluation

Start from the GitHub review branch review/buhler-xviii-xxx-1212. The reviewed data baseline is f9916b9. Follow repository handoff and worktree rules. Read the [approved roadmap](Buhler-2027-roadmap.md), [glossary](CONTEXT.md), [lexical specification](execution-spec.md) and [reviewed results](akshara-review-ru.md).

## Assignment confirmed 12 December 2026

Sol 6.2 coordinates, inspects evidence and verifies outcomes. Delegate implementation through recorded handoffs to DeepSeek Flash. Reserve Astra for exceptional problems or brainstorming only when explicitly requested. If a lane fails, retain partial results and report the blocker. Do not escalate automatically.

Finish XVIII and XXX before starting the 48-lesson inventory. The roadmap describes future scope. No additional lessons, merge or publication in this assignment.

## Execution order

1. **Protect the baseline.** First assign DeepSeek Flash a read-only preflight for [the manifest](akshara_verified.json). Compare 12 keys, five unique page hashes under ~/.cache/buhler-akshara/canonical and 12 UTF-8 text hashes in ~/.cache/buhler-akshara/verified_ru.json against the committed baseline. Verify sibling SamudraManthanam at f9073a84e2daf4134797507ce0fa026c2b4d24c7. Missing or changed files must identify affected keys and stop regeneration without writing. Test absent and modified snapshots in a temporary directory. The existing extractor overwrites the reference manifest. Never use that output to validate itself. Keep private sources out of Git and model prompts.
2. **Reconcile denominators.** Compare [XVIII](buhler_XVIII_ru.md) and [XXX](buhler_XXX_ru.md) with the pinned edition. Export item IDs, rule or exercise type, direction, subitem, locator, selection reason and search outcome. Reconcile both directions and every rule against printed numbering. Document discrepancies and exclusions.
3. **Check evidence.** Preserve the 11 direct dictionary matches and one PWG cross-reference. Keep nominal dṛś as negative evidence and both isolated causatives provisional. Check the [pilot](../../LessonConcordance/occurrence_roundtrip.mdx) in both directions. Distinguish kāraya in the corpus from the lesson example and check the Knauer taptum parallel independently. Test homonym, derived stem, variant and missing witness. Run the five Knauer and one Kochergina witness regression.
4. **Check each stream.** After each Russian pass, independently verify Whitney scope and Pāṇinian derivation, including applicability and dependencies. Separate DCS attestation from each textbook parallel. Count applicable, searched, supported, unresolved and excluded questions per lesson and stream. Cite a reason for every exclusion.
5. **Sol verifies.** From repository root run the following baseline tests, add the new preflight tests and rebuild twice in isolation. Compare generated files and check every return link. Require a clean repeat build, no unexplained inventory gaps and visible unresolved cases.

~~~sh
python -m pytest -q tests/test_occurrence_roundtrip.py tests/test_build_lesson_concordance.py scripts/test_recover_buhler_akshara.py
~~~

Deliver two acceptance reports, changed paths, commands and results, per-stream denominators, blockers and a measured next-batch estimate. State pass or hold for each lesson. Stop there.

The completed lexical run used 2,131 tokens across six calls. Reuse its [receipts](deepseek-proposals-unreviewed.json). The old six-call allocation is closed. Estimate and cap each new batch before dispatch. Record retries, cached input, output and available charges. Keep estimates separate from billing.

## 13 December extension — XXXI and cheap-model continuation

MG explicitly added lesson XXXI to the comparison. The new scoped acceptance work is recorded in [THREE-LESSON-ACCEPTANCE.md](THREE-LESSON-ACCEPTANCE.md), including the source-pinned inventory, review seed, validator, linter, witness evals and stage-by-stage commands. Sol's local checks repaired three Apte heading matches and the taptum return link. The first 12 Akshara records remain immutable. Cheap models may propose evidence only in bounded batches; Sol retains independent adjudication. All three lessons remain HOLD for full scholarly acceptance; no publication, merge or expansion beyond XXXI. The existing roadmap's 48-lesson inventory is still future scope.
## Delivery ruling — 13 December 2026

MG: push all deliverables to GitHub rather than leave local-only files, because local links are inaccessible to him; merge after push in this assignment. This explicit later authorization supersedes the earlier no-merge instruction for the tooling/report delivery, not the scholarly HOLD or the restriction against additional lessons. The main catalog at 898219bf was incorporated and evidence reports regenerated; 40 tests passed, one native sibling check skipped in the isolated archive and run separately. No private snapshot data or generated bulk ledger was pushed.