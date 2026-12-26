# Q4.1 / Q4.2 ACL uplift — Wilson CIs, F0.5, clustered SEs, McNemar, and MDE

_Created: 26-12-2026 · Generator: [`scripts/q41_q42_acl_uplift.py`](scripts/q41_q42_acl_uplift.py)_

Additive statistical uplift over committed [`Q4_1_DIFFLIB_EVALUATION_RESULT.md`](Q4_1_DIFFLIB_EVALUATION_RESULT.md) and [`Q4_2_TRACER_STYLE_RECALL_EVALUATION_RESULT.md`](Q4_2_TRACER_STYLE_RECALL_EVALUATION_RESULT.md) (both pre-existing JSONs remain byte-identical; pins re-checked on run).

## Provenance & Unicode/Script Signature

- **Gold TSV:** `scripts/data/matches_review.tsv` (SHA-256 LF: `bc2a91ee36a9bb6d…`), **128 raw / 123 live** (5 vanished sides skipped per H9050).
- **Q4.1 JSON pin:** `a9c3243b40d2112f…` (verified: `n=123, tp=56, boundary=20, fp=47`).
- **Q4.2 JSON pin:** `fcac043cd4f63fc0…` (verified: `75/76` seeding floor, `223/47/15/6/0` unverified candidates).
- **Normalization:** `extract_sentences.normalize_for_match` (NFC + IAST-unified cross-script since Z63 + `ṁ` U+1E41 fix since H9050; whitespace stripped).
- **Channel label:** single-annotator H327 verdicts (`human×1`, NO `κ` claimed — per standing 2026 guidance).

## 1. Q4.1 Sweep with Wilson 95% CIs, Within-Pool Recall, F0.5, F1 & Harm

_Recall/F0.5/F1 are **within the 0.82-flagged pool** (NOT corpus recall)._

### Strict (TP = `spelling_variant` only, n_TP = 56)

| cutoff | n | P (Wilson 95% CI) | R_pool (Wilson 95% CI) | F0.5 (boot 95% CI) | F1 | FP removed | True dropped (harm) |
|---|--:|---|---|---|---|--:|--:|
| 0.82 | 123 | 0.4553 [0.37, 0.5433] | 1.0000 [0.9358, 1.0] | **0.5109** [0.419, 0.5993] | 0.6257 | 0 | 0 |
| 0.85 | 73 | 0.7671 [0.6583, 0.8492] | 1.0000 [0.9358, 1.0] | **0.8046** [0.7143, 0.8839] | 0.8682 | 50 | 0 |
| 0.9 | 44 | 0.7500 [0.6056, 0.8543] | 0.5893 [0.4588, 0.7083] | **0.7112** [0.5947, 0.8108] | 0.6600 | 56 | 23 |
| 0.95 | 15 | 1.0000 [0.7961, 1.0] | 0.2679 [0.1696, 0.3959] | **0.6466** [0.4737, 0.7554] | 0.4225 | 67 | 41 |
| 0.98 | 3 | 1.0000 [0.4385, 1.0] | 0.0536 [0.0184, 0.1461] | **0.2206** [0.0, 0.407] | 0.1017 | 67 | 53 |
| 0.99 | 1 | 1.0000 [0.2065, 1.0] | 0.0179 [0.0032, 0.0945] | **0.0833** [0.0, 0.2381] | 0.0351 | 67 | 55 |

### Lenient (TP = `spelling_variant` + `length_mismatch`, n_TP = 76)

| cutoff | n | P (Wilson 95% CI) | R_pool (Wilson 95% CI) | F0.5 (boot 95% CI) | F1 | FP removed | True dropped (harm) |
|---|--:|---|---|---|---|--:|--:|
| 0.82 | 123 | 0.6179 [0.5297, 0.699] | 1.0000 [0.9519, 1.0] | **0.6690** [0.5835, 0.7439] | 0.7638 | 0 | 0 |
| 0.85 | 73 | 0.9863 [0.9264, 0.9976] | 0.9474 [0.8723, 0.9793] | **0.9783** [0.9509, 0.9973] | 0.9664 | 46 | 4 |
| 0.9 | 44 | 1.0000 [0.9197, 1.0] | 0.5789 [0.4668, 0.6835] | **0.8730** [0.8155, 0.9163] | 0.7333 | 47 | 32 |
| 0.95 | 15 | 1.0000 [0.7961, 1.0] | 0.1974 [0.1234, 0.3004] | **0.5515** [0.3774, 0.6667] | 0.3297 | 47 | 61 |
| 0.98 | 3 | 1.0000 [0.4385, 1.0] | 0.0395 [0.0135, 0.1097] | **0.1705** [0.0, 0.3365] | 0.0759 | 47 | 73 |
| 0.99 | 1 | 1.0000 [0.2065, 1.0] | 0.0132 [0.0023, 0.0708] | **0.0625** [0.0, 0.1852] | 0.0260 | 47 | 75 |

## 2. Exact McNemar Tests — Cutoff vs Shipped `0.82` Baseline (n = 123)

| Mode | Comparison | acc_0.82 | acc_τ | Δ acc | b (0.82 only) | c (τ only) | exact McNemar p | MDE_paired (80%) |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| strict | `cutoff_0.85_vs_baseline_0.82` | 0.4553 | 0.8618 | **+0.4065** | 0 | 50 | 1.776e-15 | 0.1611 |
| strict | `cutoff_0.90_vs_baseline_0.82` | 0.4553 | 0.7236 | **+0.2683** | 23 | 56 | 0.000264 | 0.2024 |
| strict | `cutoff_0.95_vs_baseline_0.82` | 0.4553 | 0.6667 | **+0.2114** | 41 | 67 | 0.015749 | 0.2367 |
| lenient | `cutoff_0.85_vs_baseline_0.82` | 0.6179 | 0.9593 | **+0.3415** | 4 | 46 | 4.462e-10 | 0.1611 |
| lenient | `cutoff_0.90_vs_baseline_0.82` | 0.6179 | 0.7398 | **+0.1220** | 32 | 47 | 0.11466 | 0.2024 |
| lenient | `cutoff_0.95_vs_baseline_0.82` | 0.6179 | 0.5041 | **-0.1138** | 61 | 47 | 0.210766 | 0.2367 |

## 3. Clustered SEs (Miller 2024, `arXiv:2411.00640`) at `0.82`

| Mode | Cluster key | G clusters | p | SE_iid | SE_cluster | DEFF | 95% cluster CI |
|---|---|--:|--:|--:|--:|--:|---|
| strict | `unique_a_id` | 101 | 0.4553 | 0.0449 | 0.0525 | 1.37 | [0.3523, 0.5583] |
| strict | `script` | 2 | 0.4553 | 0.0449 | 0.2168 | 23.312 | [0.0304, 0.8802] |
| strict | `book_pair` | 3 | 0.4553 | 0.0449 | 0.1516 | 11.392 | [0.1582, 0.7523] |
| lenient | `unique_a_id` | 101 | 0.6179 | 0.0438 | 0.0542 | 1.53 | [0.5117, 0.7241] |
| lenient | `script` | 2 | 0.6179 | 0.0438 | 0.206 | 22.099 | [0.2142, 1.0] |
| lenient | `book_pair` | 3 | 0.6179 | 0.0438 | 0.1432 | 10.689 | [0.3371, 0.8986] |

## 4. Calibration of Raw `difflib.ratio()` (treated as confidence)

- **Strict:** Brier = `0.4005`, ECE = `0.4325` (majority baseline accuracy = `0.4553`).
- **Lenient:** Brier = `0.2718`, ECE = `0.3503` (majority baseline accuracy = `0.6179`).

## 5. Q4.2 Seeding Floor (Wilson 95% CI & Exact McNemar)

| Subset | Recovered / n | Recall | Wilson 95% CI | McNemar vs whole≥0.82 (b, c, p) |
|---|---|---|---|---|
| all_true (spelling + boundary) | 75/76 | **0.9868** | [0.9292, 0.9977] | b=1, c=0, p=1.0 |
| spelling_variant only | 55/56 | **0.9821** | [0.9055, 0.9968] | b=1, c=0, p=1.0 |
| length_mismatch only | 20/20 | **1.0000** | [0.8389, 1.0] | b=0, c=0, p=1.0 |

## 6. MDE & Power Planning (Card et al., EMNLP 2020; α=0.05 two-sided, 80% power)

- **One-proportion MDE on Q4.1 (n=123):** strict `±0.1258`, lenient `±0.1227`.
- **Equal-arm sample size needed to detect a Δ recall/precision gain over baseline `p=0.6179`:**

| Target Δ | n per arm (80% power) | Notes |
|---|--:|---|
| +0.10 | 348 | detect +10 pp above 0.6179 |
| +0.15 | 148 | SG-H4 target (+15 pp) |
| +0.20 | 79 | detect +20 pp above 0.6179 |

## Caveats

1. **Single-annotator gold:** H327 verdicts are single-pass (`human×1`); Wilson CIs measure sampling noise of the 123-pair pool, NOT inter-annotator variance.
2. **Within-pool recall:** Q4.1 cannot observe true matches below `0.82` — F0.5/F1 above rank cutoffs inside the flagged pool only.
3. **Unverified Q4.2 candidates:** the `223/47/15/6` chunk-window candidates are NOT human-labeled; do NOT report a verified Δ recall until reviewed.
4. **Cluster count:** `book_pair` has only `G = 3` clusters, so its cluster-robust SE is unstable (reported beside `unique_a_id`, which has far more clusters).

## Raw numbers

[`scripts/data/q41_q42_acl_uplift.json`](scripts/data/q41_q42_acl_uplift.json).

_Dr. Mārcis Gasūns_
