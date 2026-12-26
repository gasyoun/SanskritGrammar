"""Markdown report renderer for scripts/q41_q42_acl_uplift.py."""


def render_q41_q42_report(res: dict) -> str:
    lines = [
        "# Q4.1 / Q4.2 ACL uplift — Wilson CIs, F0.5, clustered SEs, McNemar, and MDE",
        "",
        "_Created: 26-12-2026 · Generator: [`scripts/q41_q42_acl_uplift.py`](scripts/q41_q42_acl_uplift.py)_",
        "",
        "Additive statistical uplift over committed [`Q4_1_DIFFLIB_EVALUATION_RESULT.md`](Q4_1_DIFFLIB_EVALUATION_RESULT.md) "
        "and [`Q4_2_TRACER_STYLE_RECALL_EVALUATION_RESULT.md`](Q4_2_TRACER_STYLE_RECALL_EVALUATION_RESULT.md) "
        "(both pre-existing JSONs remain byte-identical; pins re-checked on run).",
        "",
        "## Provenance & Unicode/Script Signature",
        "",
        f"- **Gold TSV:** `{res['inputs']['gold_tsv']['path']}` (SHA-256 LF: `{res['inputs']['gold_tsv']['sha256_lf'][:16]}…`), **128 raw / 123 live** (5 vanished sides skipped per H9050).",
        f"- **Q4.1 JSON pin:** `{res['inputs']['q41_json']['sha256_lf'][:16]}…` (verified: `n=123, tp=56, boundary=20, fp=47`).",
        f"- **Q4.2 JSON pin:** `{res['inputs']['q42_json']['sha256_lf'][:16]}…` (verified: `75/76` seeding floor, `223/47/15/6/0` unverified candidates).",
        "- **Normalization:** `extract_sentences.normalize_for_match` (NFC + IAST-unified cross-script since Z63 + `ṁ` U+1E41 fix since H9050; whitespace stripped).",
        "- **Channel label:** single-annotator H327 verdicts (`human×1`, NO `κ` claimed — per standing 2026 guidance).",
        "",
        "## 1. Q4.1 Sweep with Wilson 95% CIs, Within-Pool Recall, F0.5, F1 & Harm",
        "",
        "_Recall/F0.5/F1 are **within the 0.82-flagged pool** (NOT corpus recall)._",
        "",
        "### Strict (TP = `spelling_variant` only, n_TP = 56)",
        "",
        "| cutoff | n | P (Wilson 95% CI) | R_pool (Wilson 95% CI) | F0.5 (boot 95% CI) | F1 | FP removed | True dropped (harm) |",
        "|---|--:|---|---|---|---|--:|--:|",
    ]
    for row in res["q41_sweep"]:
        s = row["strict"]
        lines.append(
            f"| {row['cutoff']} | {row['n_retained']} | {s['precision']:.4f} {s['precision_wilson95']} | "
            f"{s['recall_within_pool']:.4f} {s['recall_wilson95']} | **{s['f05']:.4f}** {s['f05_boot95']} | "
            f"{s['f1']:.4f} | {s['fp_removed']} | {s['harm_true_dropped']} |"
        )
    lines += [
        "",
        "### Lenient (TP = `spelling_variant` + `length_mismatch`, n_TP = 76)",
        "",
        "| cutoff | n | P (Wilson 95% CI) | R_pool (Wilson 95% CI) | F0.5 (boot 95% CI) | F1 | FP removed | True dropped (harm) |",
        "|---|--:|---|---|---|---|--:|--:|",
    ]
    for row in res["q41_sweep"]:
        l = row["lenient"]
        lines.append(
            f"| {row['cutoff']} | {row['n_retained']} | {l['precision']:.4f} {l['precision_wilson95']} | "
            f"{l['recall_within_pool']:.4f} {l['recall_wilson95']} | **{l['f05']:.4f}** {l['f05_boot95']} | "
            f"{l['f1']:.4f} | {l['fp_removed']} | {l['harm_true_dropped']} |"
        )

    lines += [
        "",
        "## 2. Exact McNemar Tests — Cutoff vs Shipped `0.82` Baseline (n = 123)",
        "",
        "| Mode | Comparison | acc_0.82 | acc_τ | Δ acc | b (0.82 only) | c (τ only) | exact McNemar p | MDE_paired (80%) |",
        "|---|---|--:|--:|--:|--:|--:|--:|--:|",
    ]
    for m in res["q41_mcnemar_vs_baseline"]:
        lines.append(
            f"| {m['mode']} | `{m['comparison']}` | {m['acc_baseline']:.4f} | {m['acc_cutoff']:.4f} | "
            f"**{m['delta_acc']:+.4f}** | {m['b_only_A']} | {m['c_only_B']} | {m['p_exact_two_sided']} | {m['mde_paired_80pct']} |"
        )

    lines += [
        "",
        "## 3. Clustered SEs (Miller 2024, `arXiv:2411.00640`) at `0.82`",
        "",
        "| Mode | Cluster key | G clusters | p | SE_iid | SE_cluster | DEFF | 95% cluster CI |",
        "|---|---|--:|--:|--:|--:|--:|---|",
    ]
    for c in res["q41_clustered_se"]:
        lines.append(
            f"| {c['mode']} | `{c['cluster_key']}` | {c['n_clusters']} | {c['p']:.4f} | "
            f"{c['se_iid']:.4f} | {c['se_cluster']} | {c['deff']} | {c['ci95_cluster']} |"
        )

    lines += [
        "",
        "## 4. Calibration of Raw `difflib.ratio()` (treated as confidence)",
        "",
        f"- **Strict:** Brier = `{res['q41_calibration_strict']['brier_score']}`, ECE = `{res['q41_calibration_strict']['ece']}` (majority baseline accuracy = `{res['q41_majority_baseline']['strict']:.4f}`).",
        f"- **Lenient:** Brier = `{res['q41_calibration_lenient']['brier_score']}`, ECE = `{res['q41_calibration_lenient']['ece']}` (majority baseline accuracy = `{res['q41_majority_baseline']['lenient']:.4f}`).",
        "",
        "## 5. Q4.2 Seeding Floor (Wilson 95% CI & Exact McNemar)",
        "",
        "| Subset | Recovered / n | Recall | Wilson 95% CI | McNemar vs whole≥0.82 (b, c, p) |",
        "|---|---|---|---|---|",
    ]
    for row in res["q42_seeding_floor_wilson"]:
        mc = row.get("mcnemar_vs_shipped")
        mc_str = f"b={mc['b_only_A']}, c={mc['c_only_B']}, p={mc['p_exact_two_sided']}" if mc else "—"
        lines.append(f"| {row['subset']} | {row['recovered']}/{row['n']} | **{row['recall']:.4f}** | {row['wilson95']} | {mc_str} |")

    lines += [
        "",
        "## 6. MDE & Power Planning (Card et al., EMNLP 2020; α=0.05 two-sided, 80% power)",
        "",
        f"- **One-proportion MDE on Q4.1 (n=123):** strict `±{res['mde_summary']['q41_one_prop_strict_n123']}`, lenient `±{res['mde_summary']['q41_one_prop_lenient_n123']}`.",
        "- **Equal-arm sample size needed to detect a Δ recall/precision gain over baseline `p=0.6179`:**",
        "",
        "| Target Δ | n per arm (80% power) | Notes |",
        "|---|--:|---|",
    ]
    for row in res["mde_summary"]["two_prop_review_budget"]:
        lines.append(f"| {row['delta']:+.2f} | {row['n_per_arm']} | {row['note']} |")

    lines += [
        "",
        "## Caveats",
        "",
        "1. **Single-annotator gold:** H327 verdicts are single-pass (`human×1`); Wilson CIs measure sampling noise of the 123-pair pool, NOT inter-annotator variance.",
        "2. **Within-pool recall:** Q4.1 cannot observe true matches below `0.82` — F0.5/F1 above rank cutoffs inside the flagged pool only.",
        "3. **Unverified Q4.2 candidates:** the `223/47/15/6` chunk-window candidates are NOT human-labeled; do NOT report a verified Δ recall until reviewed.",
        "4. **Cluster count:** `book_pair` has only `G = 3` clusters, so its cluster-robust SE is unstable (reported beside `unique_a_id`, which has far more clusters).",
        "",
        "## Raw numbers",
        "",
        "[`scripts/data/q41_q42_acl_uplift.json`](scripts/data/q41_q42_acl_uplift.json).",
        "",
        "_Dr. Mārcis Gasūns_",
        "",
    ]
    return "\n".join(lines)
