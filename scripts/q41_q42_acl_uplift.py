#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Q4.1 / Q4.2 ACL methodology uplift — Wilson CIs, F0.5, clustered SEs,
calibration (Brier/ECE), exact McNemar, and MDE / statistical power.

Pre-existing outputs (`scripts/data/q41_difflib_gold_evaluation.json`,
`scripts/data/q42_tracer_style_recall_evaluation.json`) remain byte-identical
per `/acl-uplift` pin-preservation discipline. This script asserts their key
pins match live `load_gold()` and emits a companion JSON + MD report.

Outputs:
  - scripts/data/q41_q42_acl_uplift.json
  - Q4_1_Q4_2_ACL_UPLIFT_RESULT.md

Run: python scripts/q41_q42_acl_uplift.py
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import q41_difflib_gold_evaluation as q41  # noqa: E402

Q41_JSON = ROOT / "scripts" / "data" / "q41_difflib_gold_evaluation.json"
Q42_JSON = ROOT / "scripts" / "data" / "q42_tracer_style_recall_evaluation.json"
OUT_JSON = ROOT / "scripts" / "data" / "q41_q42_acl_uplift.json"
OUT_REPORT = ROOT / "Q4_1_Q4_2_ACL_UPLIFT_RESULT.md"

Z95 = 1.959963984540054
Z80 = 0.8416212335729143
SEED = 20261226
N_BOOT = 2000


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def wilson_ci(k: int, n: int, z: float = Z95) -> tuple[float | None, float | None]:
    if n <= 0:
        return (None, None)
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z / denom) * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)
    return (round(max(0.0, center - half), 4), round(min(1.0, center + half), 4))


def f_beta(p: float | None, r: float | None, beta: float = 0.5) -> float | None:
    if p is None or r is None:
        return None
    b2 = beta * beta
    denom = b2 * p + r
    if denom == 0.0:
        return 0.0
    return (1.0 + b2) * p * r / denom


def exact_mcnemar(b: int, c: int) -> dict:
    """Two-sided exact binomial McNemar test on discordant pair counts (b, c)."""
    n_disc = b + c
    if n_disc == 0:
        return {"b_only_A": b, "c_only_B": c, "n_discordant": 0, "p_exact_two_sided": 1.0}
    k = min(b, c)
    # Sum lower tail P(X <= k) under Bin(n_disc, 0.5)
    cdf = sum(math.comb(n_disc, i) for i in range(k + 1)) * (0.5 ** n_disc)
    p_val = min(1.0, 2.0 * cdf)
    return {
        "b_only_A": b,
        "c_only_B": c,
        "n_discordant": n_disc,
        "p_exact_two_sided": round(p_val, 6) if p_val >= 1e-6 else float(f"{p_val:.3e}"),
    }


def mde_one_prop(p0: float, n: int, alpha_z: float = Z95, power_z: float = Z80) -> float | None:
    """Two-sided one-proportion MDE (Card et al., EMNLP 2020)."""
    if n <= 0:
        return None
    return round((alpha_z + power_z) * math.sqrt(max(p0 * (1.0 - p0), 0.0) / n), 4)


def mde_paired_mcnemar(p_disc: float, n: int, alpha_z: float = Z95, power_z: float = Z80) -> float | None:
    """Approximate two-sided paired accuracy-delta MDE given discordant fraction p_disc."""
    if n <= 0 or p_disc <= 0.0:
        return None
    return round((alpha_z + power_z) * math.sqrt(p_disc / n), 4)


def mde_two_prop(p_base: float, n_per_arm: int, alpha_z: float = Z95, power_z: float = Z80) -> float | None:
    """Approximate two-sided equal-arm two-proportion MDE (unpaired)."""
    if n_per_arm <= 0:
        return None
    return round((alpha_z + power_z) * math.sqrt(2.0 * p_base * (1.0 - p_base) / n_per_arm), 4)


def required_n_per_arm(p_base: float, delta: float, alpha_z: float = Z95, power_z: float = Z80) -> int | None:
    p2 = min(0.999, max(0.001, p_base + delta))
    if delta <= 0:
        return None
    pbar = 0.5 * (p_base + p2)
    num = (
        alpha_z * math.sqrt(2.0 * pbar * (1.0 - pbar))
        + power_z * math.sqrt(p_base * (1.0 - p_base) + p2 * (1.0 - p2))
    ) ** 2
    return int(math.ceil(num / (delta * delta)))


def clustered_proportion_se(rows: list[dict], y_fn, cluster_fn) -> dict:
    """Ratio-estimator cluster-robust SE (Miller 2024, arXiv:2411.00640)."""
    clusters: dict[str, list[int]] = defaultdict(list)
    ys = []
    for r in rows:
        y = 1 if y_fn(r) else 0
        ys.append(y)
        clusters[cluster_fn(r)].append(y)
    n = len(ys)
    p = sum(ys) / n
    g = len(clusters)
    se_iid = math.sqrt(p * (1.0 - p) / n)
    if g < 2:
        return {"n": n, "n_clusters": g, "p": round(p, 4), "se_iid": round(se_iid, 4), "se_cluster": None, "deff": None, "ci95_cluster": [None, None]}
    # Linearized ratio estimator: sum_c (S_c - p * m_c)^2 * g / ((g - 1) * n^2)
    ss = sum((sum(vals) - p * len(vals)) ** 2 for vals in clusters.values())
    var_cl = (g / (g - 1.0)) * ss / (n * n)
    se_cl = math.sqrt(var_cl)
    deff = var_cl / (se_iid * se_iid) if se_iid > 0 else None
    ci_lo = round(max(0.0, p - Z95 * se_cl), 4)
    ci_hi = round(min(1.0, p + Z95 * se_cl), 4)
    return {
        "n": n,
        "n_clusters": g,
        "p": round(p, 4),
        "se_iid": round(se_iid, 4),
        "se_cluster": round(se_cl, 4),
        "deff": round(deff, 3) if deff is not None else None,
        "ci95_cluster": [ci_lo, ci_hi],
    }


def book_of_id(sid: str) -> str:
    return sid.split("-")[0]


def book_pair_of(r: dict) -> str:
    return "↔".join(sorted((book_of_id(r["a_id"]), book_of_id(r["b_id"]))))


def bootstrap_f_cis(rows: list[dict], cutoff: float, mode: str, seed: int = SEED, n_boot: int = N_BOOT) -> dict:
    """Seeded bootstrap 95% CIs for within-pool F0.5 and F1 at `cutoff`."""
    is_tp = (lambda r: r["verdict"] == q41.TP_VERDICT) if mode == "strict" else (
        lambda r: r["verdict"] in (q41.TP_VERDICT, q41.BOUNDARY_VERDICT)
    )
    rng = random.Random(seed)
    m = len(rows)
    f05s, f1s = [], []
    for _ in range(n_boot):
        samp = [rows[rng.randrange(m)] for _ in range(m)]
        total_tp = sum(1 for r in samp if is_tp(r))
        retained = [r for r in samp if r["score"] >= cutoff]
        tp_ret = sum(1 for r in retained if is_tp(r))
        p = tp_ret / len(retained) if retained else 0.0
        rec = tp_ret / total_tp if total_tp else 0.0
        f05s.append(f_beta(p, rec, 0.5) or 0.0)
        f1s.append(f_beta(p, rec, 1.0) or 0.0)
    f05s.sort()
    f1s.sort()
    return {
        "f05_ci95": [round(f05s[int(0.025 * len(f05s))], 4), round(f05s[int(0.975 * len(f05s)) - 1], 4)],
        "f1_ci95": [round(f1s[int(0.025 * len(f1s))], 4), round(f1s[int(0.975 * len(f1s)) - 1], 4)],
    }


def calibration_stats(rows: list[dict], mode: str, bins: list[tuple[float, float]]) -> dict:
    """Brier score and ECE treating difflib ratio() in [0.82, 1.0] as confidence."""
    is_tp = (lambda r: r["verdict"] == q41.TP_VERDICT) if mode == "strict" else (
        lambda r: r["verdict"] in (q41.TP_VERDICT, q41.BOUNDARY_VERDICT)
    )
    n = len(rows)
    brier = sum((r["score"] - (1.0 if is_tp(r) else 0.0)) ** 2 for r in rows) / n
    ece = 0.0
    bin_rows = []
    for lo, hi in bins:
        sub = [r for r in rows if (lo <= r["score"] < hi) or (hi >= 1.0 and lo <= r["score"] <= hi)]
        if not sub:
            continue
        acc = sum(1.0 for r in sub if is_tp(r)) / len(sub)
        conf = sum(r["score"] for r in sub) / len(sub)
        ece += (len(sub) / n) * abs(acc - conf)
        bin_rows.append({"bin": f"[{lo:.2f},{hi:.2f}{']' if hi >= 1.0 else ')'}", "n": len(sub), "mean_conf": round(conf, 4), "empirical_acc": round(acc, 4), "gap": round(conf - acc, 4)})
    return {"mode": mode, "brier_score": round(brier, 4), "ece": round(ece, 4), "bins": bin_rows}


def evaluate_cutoffs(rows: list[dict]) -> list[dict]:
    total_tp_strict = sum(1 for r in rows if r["verdict"] == q41.TP_VERDICT)
    total_tp_lenient = sum(1 for r in rows if r["verdict"] in (q41.TP_VERDICT, q41.BOUNDARY_VERDICT))
    total_fp_strict = len(rows) - total_tp_strict
    total_fp_lenient = len(rows) - total_tp_lenient

    out = []
    for idx, tau in enumerate(q41.SWEEP_CUTOFFS):
        base = q41.precision_at(rows, tau)
        n_ret = base["n_retained"]
        tp_s = base["tp_spelling_variant"]
        tp_l = base["tp_spelling_variant"] + base["boundary_length_mismatch"]
        fp_s = n_ret - tp_s
        fp_l = base["fp_low_similarity"]

        p_s = tp_s / n_ret if n_ret else None
        p_l = tp_l / n_ret if n_ret else None
        r_s = tp_s / total_tp_strict if total_tp_strict else None
        r_l = tp_l / total_tp_lenient if total_tp_lenient else None
        fpr_s = fp_s / total_fp_strict if total_fp_strict else None
        fpr_l = fp_l / total_fp_lenient if total_fp_lenient else None

        cis_s = bootstrap_f_cis(rows, tau, "strict", SEED + 10 * idx)
        cis_l = bootstrap_f_cis(rows, tau, "lenient", SEED + 10 * idx + 5)

        out.append({
            **base,
            "strict": {
                "precision": round(p_s, 4) if p_s is not None else None,
                "precision_wilson95": list(wilson_ci(tp_s, n_ret)),
                "recall_within_pool": round(r_s, 4) if r_s is not None else None,
                "recall_wilson95": list(wilson_ci(tp_s, total_tp_strict)),
                "fpr_within_pool": round(fpr_s, 4) if fpr_s is not None else None,
                "f1": round(f_beta(p_s, r_s, 1.0), 4) if p_s is not None else None,
                "f1_boot95": cis_s["f1_ci95"],
                "f05": round(f_beta(p_s, r_s, 0.5), 4) if p_s is not None else None,
                "f05_boot95": cis_s["f05_ci95"],
                "harm_true_dropped": total_tp_strict - tp_s,
                "fp_removed": total_fp_strict - fp_s,
            },
            "lenient": {
                "precision": round(p_l, 4) if p_l is not None else None,
                "precision_wilson95": list(wilson_ci(tp_l, n_ret)),
                "recall_within_pool": round(r_l, 4) if r_l is not None else None,
                "recall_wilson95": list(wilson_ci(tp_l, total_tp_lenient)),
                "fpr_within_pool": round(fpr_l, 4) if fpr_l is not None else None,
                "f1": round(f_beta(p_l, r_l, 1.0), 4) if p_l is not None else None,
                "f1_boot95": cis_l["f1_ci95"],
                "f05": round(f_beta(p_l, r_l, 0.5), 4) if p_l is not None else None,
                "f05_boot95": cis_l["f05_ci95"],
                "harm_true_dropped": total_tp_lenient - tp_l,
                "fp_removed": total_fp_lenient - fp_l,
            },
            "mde_precision_80pct": mde_one_prop(p_l, n_ret) if p_l is not None else None,
        })
    return out


def mcnemar_cutoffs_vs_baseline(rows: list[dict]) -> list[dict]:
    """Compare predicting positive at tau vs always positive at 0.82 (paired accuracy)."""
    out = []
    for mode in ("strict", "lenient"):
        is_tp = (lambda r: r["verdict"] == q41.TP_VERDICT) if mode == "strict" else (
            lambda r: r["verdict"] in (q41.TP_VERDICT, q41.BOUNDARY_VERDICT)
        )
        for tau in (0.85, 0.90, 0.95):
            b = 0  # baseline 0.82 correct, cutoff tau wrong
            c = 0  # cutoff tau correct, baseline 0.82 wrong
            for r in rows:
                y = is_tp(r)
                ok_base = y  # base predicts positive for every pair in the 0.82 pool
                ok_tau = (r["score"] >= tau) == y
                if ok_base and not ok_tau:
                    b += 1
                elif ok_tau and not ok_base:
                    c += 1
            mc = exact_mcnemar(b, c)
            p_d = (b + c) / len(rows)
            out.append({
                "mode": mode,
                "comparison": f"cutoff_{tau:.2f}_vs_baseline_0.82",
                "n_pairs": len(rows),
                "acc_baseline": round(sum(1 for r in rows if is_tp(r)) / len(rows), 4),
                "acc_cutoff": round(sum(1 for r in rows if (r["score"] >= tau) == is_tp(r)) / len(rows), 4),
                "delta_acc": round((c - b) / len(rows), 4),
                **mc,
                "mde_paired_80pct": mde_paired_mcnemar(p_d, len(rows)),
            })
    return out


from q41_q42_report import render_q41_q42_report as render_report  # noqa: E402

def main() -> None:
    rows = q41.load_gold()
    q41_pin = json.loads(Q41_JSON.read_text(encoding="utf-8"))
    q42_pin = json.loads(Q42_JSON.read_text(encoding="utf-8"))

    # Pin preservation checks
    assert len(rows) == q41_pin["n_pairs"] == 123
    op = q41.precision_at(rows, q41.OPERATING_THRESHOLD)
    assert op["tp_spelling_variant"] == q41_pin["precision_at_operating_threshold"]["tp_spelling_variant"] == 56
    assert op["boundary_length_mismatch"] == q41_pin["precision_at_operating_threshold"]["boundary_length_mismatch"] == 20
    assert op["fp_low_similarity"] == q41_pin["precision_at_operating_threshold"]["fp_low_similarity"] == 47

    gr = q42_pin["gold_recall_regression_floor"]
    assert gr["n_true_pairs"] == 76 and gr["n_recovered_by_seeding"] == 75

    sweep = evaluate_cutoffs(rows)
    mcnemar_rows = mcnemar_cutoffs_vs_baseline(rows)

    clustered = []
    for mode in ("strict", "lenient"):
        y_fn = (lambda r: r["verdict"] == q41.TP_VERDICT) if mode == "strict" else (
            lambda r: r["verdict"] in (q41.TP_VERDICT, q41.BOUNDARY_VERDICT)
        )
        for key_name, key_fn in [
            ("unique_a_id", lambda r: r["a_id"]),
            ("script", lambda r: r["script"]),
            ("book_pair", book_pair_of),
        ]:
            clustered.append({"mode": mode, "cluster_key": key_name, **clustered_proportion_se(rows, y_fn, key_fn)})

    bins = [(0.82, 0.85), (0.85, 0.90), (0.90, 0.95), (0.95, 1.00)]
    cal_strict = calibration_stats(rows, "strict", bins)
    cal_lenient = calibration_stats(rows, "lenient", bins)

    missed_keys = {(m["a"], m["b"]) for m in gr["missed_pairs"]}
    missed_verdicts = Counter(m["verdict"] for m in gr["missed_pairs"])
    q42_floor = [
        {
            "subset": "all_true (spelling + boundary)",
            "recovered": gr["n_recovered_by_seeding"],
            "n": gr["n_true_pairs"],
            "recall": round(gr["n_recovered_by_seeding"] / gr["n_true_pairs"], 4),
            "wilson95": list(wilson_ci(gr["n_recovered_by_seeding"], gr["n_true_pairs"])),
            "mcnemar_vs_shipped": exact_mcnemar(gr["n_true_pairs"] - gr["n_recovered_by_seeding"], 0),
        },
        {
            "subset": "spelling_variant only",
            "recovered": 56 - missed_verdicts.get("spelling_variant", 0),
            "n": 56,
            "recall": round((56 - missed_verdicts.get("spelling_variant", 0)) / 56, 4),
            "wilson95": list(wilson_ci(56 - missed_verdicts.get("spelling_variant", 0), 56)),
            "mcnemar_vs_shipped": exact_mcnemar(missed_verdicts.get("spelling_variant", 0), 0),
        },
        {
            "subset": "length_mismatch only",
            "recovered": 20 - missed_verdicts.get("length_mismatch", 0),
            "n": 20,
            "recall": round((20 - missed_verdicts.get("length_mismatch", 0)) / 20, 4),
            "wilson95": list(wilson_ci(20 - missed_verdicts.get("length_mismatch", 0), 20)),
            "mcnemar_vs_shipped": exact_mcnemar(missed_verdicts.get("length_mismatch", 0), 0),
        },
    ]

    p_strict = 56 / 123
    p_lenient = 76 / 123
    mde_summary = {
        "q41_one_prop_strict_n123": mde_one_prop(p_strict, 123),
        "q41_one_prop_lenient_n123": mde_one_prop(p_lenient, 123),
        "paired_mcnemar_sensitivity_n123": [
            {"p_discordant": pd, "mde_80pct": mde_paired_mcnemar(pd, 123)}
            for pd in (0.05, 0.10, 0.20, 0.30, 0.40)
        ],
        "two_prop_review_budget": [
            {"delta": 0.10, "n_per_arm": required_n_per_arm(p_lenient, 0.10), "note": "detect +10 pp above 0.6179"},
            {"delta": 0.15, "n_per_arm": required_n_per_arm(p_lenient, 0.15), "note": "SG-H4 target (+15 pp)"},
            {"delta": 0.20, "n_per_arm": required_n_per_arm(p_lenient, 0.20), "note": "detect +20 pp above 0.6179"},
        ],
    }

    result = {
        "roadmap_items": ["Q4.1", "Q4.2"],
        "seed": SEED,
        "n_bootstrap": N_BOOT,
        "metric_signature": "NFC+IAST-unified+m_dot_above(U+1E41) | Wilson95 | F0.5(beta=0.5) | exact_McNemar_2s | MDE(alpha=0.05,power=0.80)",
        "inputs": {
            "gold_tsv": {"path": str(q41.GOLD_TSV.relative_to(ROOT)).replace("\\", "/"), "sha256_lf": sha256_lf(q41.GOLD_TSV)},
            "q41_json": {"path": str(Q41_JSON.relative_to(ROOT)).replace("\\", "/"), "sha256_lf": sha256_lf(Q41_JSON)},
            "q42_json": {"path": str(Q42_JSON.relative_to(ROOT)).replace("\\", "/"), "sha256_lf": sha256_lf(Q42_JSON)},
        },
        "q41_majority_baseline": {"strict": round(p_strict, 4), "lenient": round(p_lenient, 4)},
        "q41_sweep": sweep,
        "q41_mcnemar_vs_baseline": mcnemar_rows,
        "q41_clustered_se": clustered,
        "q41_calibration_strict": cal_strict,
        "q41_calibration_lenient": cal_lenient,
        "q42_seeding_floor_wilson": q42_floor,
        "q42_missed_keys": sorted(missed_keys),
        "q42_unverified_candidates_by_chunk": {
            k: v["n_new_candidates"] for k, v in q42_pin["new_candidates_by_chunk_size"].items()
        },
        "mde_summary": mde_summary,
    }

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_REPORT.write_text(render_report(result), encoding="utf-8")

    print(
        f"[Q4.1] @0.85 strict F0.5={sweep[1]['strict']['f05']} lenient F0.5={sweep[1]['lenient']['f05']} "
        f"| MDE(lenient,123)={mde_summary['q41_one_prop_lenient_n123']}",
        file=sys.stderr,
    )
    print(f"wrote {OUT_JSON}", file=sys.stderr)
    print(f"wrote {OUT_REPORT}", file=sys.stderr)


if __name__ == "__main__":
    main()
