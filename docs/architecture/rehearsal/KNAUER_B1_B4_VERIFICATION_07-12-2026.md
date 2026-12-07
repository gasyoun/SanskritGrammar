# H8797 · KnauerFrazy_1908 B1–B4 — independent verification re-run

_Created: 07-12-2026 · Last updated: 07-12-2026_

Independent re-run of the merged staging rehearsal ([PR #1236](https://github.com/gasyoun/SanskritGrammar/pull/1236)) against the current default head. The 06-12-2026 receipt is pinned at the merge commit; this note records that the same 27 checks still hold at `origin/main` on 07-12-2026, with no change to the three-valued verdicts. Re-run by DeepSeek v4.1 Flash (openrouter/deepseek/deepseek-v4.1-flash).

Staging only: no production cutover, no January 2027 exercise rollout.

## Pins

- re-run: `origin/main` `e7cb3e8b69d89785d3164def973e489d560b4f4f` (07-12-2026, fresh worktree)
- original receipt: [`KNAUER_B1_B4_STAGING_REHEARSAL_06-12-2026.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/architecture/rehearsal/KNAUER_B1_B4_STAGING_REHEARSAL_06-12-2026.md), pinned at `5fbbd923363cbb192c71ef7531cd6712752113be`
- B0 record: [`h1912_b0_invariants.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/architecture/baseline/h1912_b0_invariants.json), frozen at `acc37412c16d3500425726af67b03d5f0862c113`

## Command

```bash
git worktree add <tmp> origin/main && cd <tmp>
python3 scripts/knauer_b1_b4_rehearsal.py \
  --json-out <tmp>/fresh.json --md-out <tmp>/fresh.md
```

Exit code 3 = no FAIL, at least one INCONCLUSIVE (the script's documented contract).

## Result

| Gate | 06-12 receipt (5fbbd92) | 07-12 re-run (e7cb3e8) |
|--|--|--|
| B1 | PASS | PASS |
| B2 | INCONCLUSIVE | INCONCLUSIVE |
| B3 | PASS | PASS |
| B4 | PASS | PASS |
| overall | INCONCLUSIVE | INCONCLUSIVE |

All 27 check rows match on gate, check name and verdict. Only `generated_at`, the `pins` block and the timing row differ (elapsed 7.1 s in the re-run). The run covered the same two route fixtures, the 19 + 1 anchor checks, the deterministic double run, the cross-day date-token drift check, the consumer smoke and the byte-identical rollback.

## What remains

- **B2 remainder** — the legacy renderer entry points and the docx→mdx converter are still outside `sg_tooling`; the single INCONCLUSIVE row is unchanged. This is the remaining B2 unit, not a regression.
- **B0 anchor record** — the 19 anchors pass by slug text while heading levels moved h1→h2; the frozen record needs re-freezing. Tracked as GTD `Z82` (minted 07-12-2026).
- **`F821` in** [`scripts/knauer_rehearsal/gates.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/knauer_rehearsal/gates.py) — `Ledger` appears in annotations without an import; the `undefined-names` gate was red on `main` independently of this re-run. Fixed in this PR (the missing import is added), so GTD `Z6J` (minted 06-12-2026) closes on merge.
- No production cutover and no assessed-exercise rollout: both still require separate authorization.

## Reproduce

```bash
git worktree add ../SG-verify origin/main
cd ../SG-verify
python3 scripts/knauer_b1_b4_rehearsal.py --json-out /tmp/knauer_fresh.json --md-out /tmp/knauer_fresh.md
```

_Dr. Mārcis Gasūns_
