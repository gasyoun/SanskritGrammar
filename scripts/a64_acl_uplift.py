#!/usr/bin/env python3
"""ACL-grade methodology-uplift evaluation for A64 / SG-WF-008 compound-type kappa.

Preserves frozen P4 assets byte-identically:
  - sangram/articles/tatpurusha/data/pass_A.json (Opus 4.8)
  - sangram/articles/tatpurusha/data/pass_B.json (Sonnet 5)
  - sangram/articles/tatpurusha/data/kappa_result.json
  - sangram/articles/tatpurusha/data/coverage_summary.json

Emits:
  - TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/a64_uplift_metrics.json
  - TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/soft_labels_A64.json
  - TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/data/a64_uplift_tables.md

Stdlib only. Supports --check and --canary.
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import pathlib
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

if str(pathlib.Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from collections import Counter

from a64_uplift_render import (
    CODEBOOK_EXAMPLES,
    METRIC_SIGNATURE,
    SECTION_E_CANARY,
    render_tables_md,
)
from a64_uplift_stats import (
    bootstrap_stat,
    brennan_prediger_kappa,
    calibration_diagnostic,
    cohen_kappa,
    extract_work,
    fleiss_kappa,
    gate_band,
    gwets_ac1,
    jensen_shannon_divergence,
    krippendorff_alpha_nominal,
    pairwise_stats,
    scorer_audit,
    sha256_file,
    shannon_entropy_bits,
    three_way_stats,
    wilson_ci95,
)

__all__ = [
    "brennan_prediger_kappa",
    "cohen_kappa",
    "fleiss_kappa",
    "gate_band",
    "gwets_ac1",
    "jensen_shannon_divergence",
    "krippendorff_alpha_nominal",
    "load_pass_map",
    "scorer_audit",
    "shannon_entropy_bits",
    "verify_frozen_pins",
    "wilson_ci95",
]

ROOT = pathlib.Path(__file__).resolve().parents[1]
FROZEN_DIR = ROOT / "sangram" / "articles" / "tatpurusha" / "data"
A64_DIR = ROOT / "TolchelnikovTalmud_2026" / "papers" / "CompoundTypeKappa_A64"
A64_DATA = A64_DIR / "data"

PASS_A_PATH = FROZEN_DIR / "pass_A.json"
PASS_B_PATH = FROZEN_DIR / "pass_B.json"
KAPPA_PIN_PATH = FROZEN_DIR / "kappa_result.json"
COV_PIN_PATH = FROZEN_DIR / "coverage_summary.json"
SAMPLE_PATH = FROZEN_DIR / "validation_sample.tsv"
CODEBOOK_PATH = FROZEN_DIR / "codebook_leitan.md"
PASS_C_PATH = A64_DATA / "pass_C_deepseek_v4_pro.json"
PASS_C_MANIFEST_PATH = A64_DATA / "pass_C_manifest.json"

OUT_METRICS = A64_DATA / "a64_uplift_metrics.json"
OUT_SOFT = A64_DATA / "soft_labels_A64.json"
OUT_TABLES = A64_DATA / "a64_uplift_tables.md"

PIN_SEED = 20260715
PIN_N_BOOT = 2000
UPLIFT_SEED = 20261226
UPLIFT_N_BOOT = 5000


def verify_frozen_pins(map_a: dict[str, dict], map_b: dict[str, dict]) -> dict:
    """Recompute the exact original sg_wf_008_kappa.py pins and assert byte-value parity."""
    ids = sorted(set(map_a) & set(map_b), key=lambda x: (len(x), x))
    rng = random.Random(PIN_SEED)
    coarse_pairs = [(map_a[i]["coarse"], map_b[i]["coarse"]) for i in ids]
    k_c = round(cohen_kappa(coarse_pairs), 4)
    ci_c, _ = bootstrap_stat(coarse_pairs, cohen_kappa, rng, PIN_N_BOOT)

    tp_ids = [i for i in ids if map_a[i]["coarse"] == "tatpurusa" and map_b[i]["coarse"] == "tatpurusa"]
    fine_pairs = [(map_a[i]["fine"], map_b[i]["fine"]) for i in tp_ids]
    k_f = round(cohen_kappa(fine_pairs), 4)
    ci_f, _ = bootstrap_stat(fine_pairs, cohen_kappa, rng, PIN_N_BOOT)

    pinned = json.loads(KAPPA_PIN_PATH.read_text(encoding="utf-8"))
    ok = (
        k_c == pinned["coarse"]["kappa"]
        and ci_c == pinned["coarse"]["ci95"]
        and k_f == pinned["fine"]["kappa"]
        and ci_f == pinned["fine"]["ci95"]
    )
    return {
        "matches_frozen_pin": ok,
        "recomputed_coarse": {"kappa": k_c, "ci95": ci_c, "n": len(ids)},
        "pinned_coarse": {"kappa": pinned["coarse"]["kappa"], "ci95": pinned["coarse"]["ci95"], "n": pinned["coarse"]["n"]},
        "recomputed_fine": {"kappa": k_f, "ci95": ci_f, "n": len(tp_ids)},
        "pinned_fine": {"kappa": pinned["fine"]["kappa"], "ci95": pinned["fine"]["ci95"], "n": pinned["fine"]["n"]},
    }


def load_pass_map(path: pathlib.Path) -> dict[str, dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for row in data:
        cid = str(row["cpd_token_id"])
        if cid in out:
            raise ValueError(f"Duplicate cpd_token_id {cid} in {path}")
        out[cid] = row
    return out


def compute_all(map_a: dict[str, dict], map_b: dict[str, dict], map_c: dict[str, dict] | None, sample_rows: list[dict[str, str]]) -> tuple[dict, dict, str]:
    sample_ids = sorted([str(r["cpd_token_id"]) for r in sample_rows], key=lambda x: (len(x), x))
    row_by_id = {str(r["cpd_token_id"]): r for r in sample_rows}
    work_by_id = {cid: extract_work(row_by_id[cid]["locus"]) for cid in sample_ids}

    tva_ids = sorted([cid for cid in sample_ids if row_by_id[cid]["head_lemma"] == "tva"], key=lambda x: (len(x), x))
    kalpa_ids = sorted([cid for cid in sample_ids if row_by_id[cid]["head_lemma"] == "kalpa"], key=lambda x: (len(x), x))
    leak_ids = sorted([cid for cid in sample_ids if row_by_id[cid]["compound_reconstructed"] in CODEBOOK_EXAMPLES], key=lambda x: (len(x), x))

    passes_dict: dict[str, dict[str, dict]] = {"A_opus48": map_a, "B_sonnet5": map_b}
    if map_c is not None:
        passes_dict["C_deepseek_v4_pro"] = map_c

    audit = scorer_audit(passes_dict, sample_ids)
    pin_check = verify_frozen_pins(map_a, map_b)

    rng = random.Random(UPLIFT_SEED)
    ab_tp_ids = [i for i in sample_ids if map_a[i]["coarse"] == "tatpurusa" and map_b[i]["coarse"] == "tatpurusa"]

    pairwise: dict[str, dict] = {
        "AB_within_family_coarse": pairwise_stats(sample_ids, map_a, map_b, work_by_id, "coarse", 6, rng),
        "AB_within_family_fine": pairwise_stats(ab_tp_ids, map_a, map_b, work_by_id, "fine", 13, rng),
    }

    three_way: dict = {}
    calib: dict = {}
    if map_c is not None:
        ac_tp_ids = [i for i in sample_ids if map_a[i]["coarse"] == "tatpurusa" and map_c[i]["coarse"] == "tatpurusa"]
        bc_tp_ids = [i for i in sample_ids if map_b[i]["coarse"] == "tatpurusa" and map_c[i]["coarse"] == "tatpurusa"]
        abc_tp_ids = [i for i in sample_ids if map_a[i]["coarse"] == "tatpurusa" and map_b[i]["coarse"] == "tatpurusa" and map_c[i]["coarse"] == "tatpurusa"]

        pairwise["AC_cross_family_coarse"] = pairwise_stats(sample_ids, map_a, map_c, work_by_id, "coarse", 6, rng)
        pairwise["AC_cross_family_fine"] = pairwise_stats(ac_tp_ids, map_a, map_c, work_by_id, "fine", 13, rng)
        pairwise["BC_cross_family_coarse"] = pairwise_stats(sample_ids, map_b, map_c, work_by_id, "coarse", 6, rng)
        pairwise["BC_cross_family_fine"] = pairwise_stats(bc_tp_ids, map_b, map_c, work_by_id, "fine", 13, rng)

        three_way = {
            "coarse_all_120": three_way_stats(sample_ids, [map_a, map_b, map_c], work_by_id, "coarse", rng),
            "fine_unanimous_tatpurusa": three_way_stats(abc_tp_ids, [map_a, map_b, map_c], work_by_id, "fine", rng),
        }
        calib = calibration_diagnostic(sample_ids, map_a, map_b, map_c)

    # Ambiguous / unclear row reported separately beside denominator
    ambiguous_items = [
        {
            "cpd_token_id": i,
            "compound": row_by_id[i]["compound_reconstructed"],
            "A": map_a[i]["coarse"],
            "B": map_b[i]["coarse"],
            **({"C": map_c[i]["coarse"]} if map_c is not None else {}),
        }
        for i in sample_ids
        if "unclear" in ({map_a[i]["coarse"], map_b[i]["coarse"]} | ({map_c[i]["coarse"]} if map_c is not None else set()))
    ]

    # Sensitivity slices (always beside full n=120 / mutual_tp denominator, never replacing it)
    non_leak = [i for i in sample_ids if i not in set(leak_ids)]
    non_tva = [i for i in sample_ids if i not in set(tva_ids)]
    ab_tp_non_leak = [i for i in ab_tp_ids if i not in set(leak_ids)]
    ab_tp_non_tva = [i for i in ab_tp_ids if i not in set(tva_ids)]
    ab_tp_non_both = [i for i in ab_tp_ids if i not in set(leak_ids) | set(tva_ids)]

    sensitivity = {
        "leak_items_in_codebook": [{"cpd_token_id": i, "compound": row_by_id[i]["compound_reconstructed"]} for i in leak_ids],
        "tva_suffix_items": [{"cpd_token_id": i, "compound": row_by_id[i]["compound_reconstructed"]} for i in tva_ids],
        "kalpa_suffix_items": [{"cpd_token_id": i, "compound": row_by_id[i]["compound_reconstructed"]} for i in kalpa_ids],
        "AB_coarse_excl_leak": _compact_pair(non_leak, map_a, map_b, "coarse", rng),
        "AB_fine_excl_leak": _compact_pair(ab_tp_non_leak, map_a, map_b, "fine", rng),
        "AB_coarse_excl_tva": _compact_pair(non_tva, map_a, map_b, "coarse", rng),
        "AB_fine_excl_tva": _compact_pair(ab_tp_non_tva, map_a, map_b, "fine", rng),
        "AB_fine_excl_both": _compact_pair(ab_tp_non_both, map_a, map_b, "fine", rng),
    }
    if map_c is not None:
        abc_tp_ids = [i for i in sample_ids if map_a[i]["coarse"] == "tatpurusa" and map_b[i]["coarse"] == "tatpurusa" and map_c[i]["coarse"] == "tatpurusa"]
        abc_non_both = [i for i in abc_tp_ids if i not in set(leak_ids) | set(tva_ids)]
        abc_non_tva = [i for i in abc_tp_ids if i not in set(tva_ids)]
        sensitivity["ABC_fine_excl_tva"] = _compact_3way(abc_non_tva, [map_a, map_b, map_c], "fine", rng)
        sensitivity["ABC_fine_excl_both"] = _compact_3way(abc_non_both, [map_a, map_b, map_c], "fine", rng)
        sensitivity["AC_fine_excl_tva"] = _compact_pair(
            [i for i in sample_ids if i not in set(tva_ids) and map_a[i]["coarse"] == "tatpurusa" and map_c[i]["coarse"] == "tatpurusa"],
            map_a, map_c, "fine", rng,
        )
        sensitivity["BC_fine_excl_tva"] = _compact_pair(
            [i for i in sample_ids if i not in set(tva_ids) and map_b[i]["coarse"] == "tatpurusa" and map_c[i]["coarse"] == "tatpurusa"],
            map_b, map_c, "fine", rng,
        )

    # Work concentration stats
    work_counts = Counter(work_by_id.values())

    # Soft-label / HLV preservation (un-aggregated distributions across all passes)
    soft_items = []
    for i in sample_ids:
        r = row_by_id[i]
        c_labels = [map_a[i]["coarse"], map_b[i]["coarse"]] + ([map_c[i]["coarse"]] if map_c is not None else [])
        f_labels = [map_a[i]["fine"], map_b[i]["fine"]] + ([map_c[i]["fine"]] if map_c is not None else [])
        c_dist = {k: round(v / len(c_labels), 4) for k, v in sorted(Counter(c_labels).items())}
        f_dist = {k: round(v / len(f_labels), 4) for k, v in sorted(Counter(f_labels).items())}
        soft_items.append({
            "cpd_token_id": i,
            "compound": r["compound_reconstructed"],
            "locus": r["locus"],
            "work": work_by_id[i],
            "head_lemma": r["head_lemma"],
            "artifact_flags": (
                (["codebook_example"] if i in set(leak_ids) else [])
                + (["tva_suffix"] if i in set(tva_ids) else [])
                + (["kalpa_suffix"] if i in set(kalpa_ids) else [])
            ),
            "passes": {
                "A_opus48": {"coarse": map_a[i]["coarse"], "fine": map_a[i]["fine"]},
                "B_sonnet5": {"coarse": map_b[i]["coarse"], "fine": map_b[i]["fine"]},
                **(
                    {"C_deepseek_v4_pro": {"coarse": map_c[i]["coarse"], "fine": map_c[i]["fine"], "confidence": map_c[i]["confidence"]}}
                    if map_c is not None
                    else {}
                ),
            },
            "soft_coarse": c_dist,
            "soft_fine": f_dist,
            "coarse_entropy_bits": round(shannon_entropy_bits(c_labels), 4),
            "fine_entropy_bits": round(shannon_entropy_bits(f_labels), 4),
        })

    # Per-pass provenance digests
    input_hashes = {
        "pass_A_sha256": sha256_file(PASS_A_PATH),
        "pass_B_sha256": sha256_file(PASS_B_PATH),
        "kappa_result_pin_sha256": sha256_file(KAPPA_PIN_PATH),
        "coverage_summary_pin_sha256": sha256_file(COV_PIN_PATH),
        "validation_sample_sha256": sha256_file(SAMPLE_PATH),
        "codebook_leitan_sha256": sha256_file(CODEBOOK_PATH),
        "script_sha256": sha256_file(pathlib.Path(__file__).resolve()),
    }
    pass_c_meta = None
    if map_c is not None:
        input_hashes["pass_C_sha256"] = sha256_file(PASS_C_PATH)
        if PASS_C_MANIFEST_PATH.exists():
            pass_c_meta = json.loads(PASS_C_MANIFEST_PATH.read_text(encoding="utf-8"))
            input_hashes["pass_C_manifest_sha256"] = sha256_file(PASS_C_MANIFEST_PATH)

    metrics = {
        "study": "A64 / SG-WF-008 ACL Methodology Uplift",
        "canary": SECTION_E_CANARY,
        "channels": {
            "A_x_B": "model×model (within-family: Anthropic Opus 4.8 × Anthropic Sonnet 5)",
            "A_x_C": "model×model (cross-family: Anthropic Opus 4.8 × DeepSeek deepseek-v4-pro)" if map_c else "not run",
            "B_x_C": "model×model (cross-family: Anthropic Sonnet 5 × DeepSeek deepseek-v4-pro)" if map_c else "not run",
            "human_gold": "NOT PRESENT — human×human adjudication remains a parked @DECIDE gate",
        },
        "metric_signature": METRIC_SIGNATURE,
        "input_sha256": input_hashes,
        "pass_c_manifest_summary": (
            {
                "requested_model": pass_c_meta.get("requested_model"),
                "served_models": pass_c_meta.get("served_models"),
                "decoding": pass_c_meta.get("decoding"),
                "run_timestamp_utc": pass_c_meta.get("run_timestamp_utc"),
                "usage": pass_c_meta.get("usage"),
            }
            if pass_c_meta
            else None
        ),
        "frozen_pin_verification": pin_check,
        "scorer_audit": audit,
        "sample_clustering": {
            "n_items": len(sample_ids),
            "n_unique_sentences": len({r["sent_dcs_id"] for r in sample_rows}),
            "n_unique_works": len(work_counts),
            "top_10_works": work_counts.most_common(10),
        },
        "ambiguous_unclear_items": ambiguous_items,
        "pairwise": pairwise,
        "three_way": three_way,
        "sensitivity_slices": sensitivity,
        "pass_c_calibration_vs_ab_consensus": calib,
    }

    soft_payload = {
        "canary": SECTION_E_CANARY,
        "hlv_note": "Un-aggregated per-pass labels preserved for interpretive samāsa classification (Plank 2022, 2022.emnlp-main.731; Uma et al. 2021, JAIR). Never silently collapsed to single gold.",
        "n_items": len(soft_items),
        "n_annotators": 3 if map_c is not None else 2,
        "items": soft_items,
    }

    tables_md = render_tables_md(metrics)
    return metrics, soft_payload, tables_md


def _compact_pair(ids: list[str], mx: dict[str, dict], my: dict[str, dict], key: str, rng: random.Random) -> dict:
    pairs = [(mx[i][key], my[i][key]) for i in ids]
    agree = sum(1 for a, b in pairs if a == b)
    k = cohen_kappa(pairs) or 0.0
    ci, _ = bootstrap_stat(pairs, cohen_kappa, rng, UPLIFT_N_BOOT)
    return {
        "n": len(ids),
        "agree": agree,
        "observed_agreement": round(agree / len(ids), 4) if ids else 0.0,
        "cohen_kappa": round(k, 4),
        "ci95_item": ci,
        "gate_band": gate_band(k, ci[0]),
    }


def _compact_3way(ids: list[str], maps: list[dict[str, dict]], key: str, rng: random.Random) -> dict:
    units = [[m[i][key] for m in maps] for i in ids]
    ka = krippendorff_alpha_nominal(units) or 0.0
    ci, _ = bootstrap_stat(units, krippendorff_alpha_nominal, rng, UPLIFT_N_BOOT)
    unanimous = sum(1 for u in units if len(set(u)) == 1)
    return {
        "n": len(ids),
        "unanimous": unanimous,
        "krippendorff_alpha": round(ka, 4),
        "ci95_item": ci,
        "gate_band": gate_band(ka, ci[0]),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if committed outputs differ from recomputed bytes")
    parser.add_argument("--canary", action="store_true", help="Mutate one label in memory and confirm pin/gate catches it")
    args = parser.parse_args()

    map_a = load_pass_map(PASS_A_PATH)
    map_b = load_pass_map(PASS_B_PATH)
    map_c = load_pass_map(PASS_C_PATH) if PASS_C_PATH.exists() else None
    with SAMPLE_PATH.open(encoding="utf-8", newline="") as f:
        sample_rows = list(csv.DictReader(f, delimiter="\t"))

    metrics, soft_payload, tables_md = compute_all(map_a, map_b, map_c, sample_rows)
    assert metrics["frozen_pin_verification"]["matches_frozen_pin"], f"Frozen pin mismatch: {metrics['frozen_pin_verification']}"
    assert metrics["scorer_audit"]["all_clean"], f"Scorer audit failed: {metrics['scorer_audit']}"

    out_m_txt = json.dumps(metrics, ensure_ascii=False, indent=2) + "\n"
    out_s_txt = json.dumps(soft_payload, ensure_ascii=False, indent=2) + "\n"

    if args.check:
        mismatches = []
        for path, expected in [(OUT_METRICS, out_m_txt), (OUT_SOFT, out_s_txt), (OUT_TABLES, tables_md)]:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                mismatches.append(str(path))
        if mismatches:
            print(f"CHECK FAIL — drift in: {mismatches}", file=sys.stderr)
            return 1
        print("CHECK PASS — all A64 uplift artifacts match byte-identically.")
    else:
        A64_DATA.mkdir(parents=True, exist_ok=True)
        OUT_METRICS.write_text(out_m_txt, encoding="utf-8", newline="\n")
        OUT_SOFT.write_text(out_s_txt, encoding="utf-8", newline="\n")
        OUT_TABLES.write_text(tables_md, encoding="utf-8", newline="\n")
        print(f"Wrote: {OUT_METRICS.name}, {OUT_SOFT.name}, {OUT_TABLES.name}")

    if args.canary:
        mut_b = copy.deepcopy(map_b)
        first_id = next(iter(sorted(mut_b)))
        mut_b[first_id]["coarse"] = "dvandva" if mut_b[first_id]["coarse"] != "dvandva" else "bahuvrihi"
        mut_b[first_id]["fine"] = "n/a"
        mut_pin = verify_frozen_pins(map_a, mut_b)
        if mut_pin["matches_frozen_pin"]:
            print("CANARY FAIL — mutated label was NOT caught by frozen pin verification!", file=sys.stderr)
            return 2
        print(f"CANARY PASS — mutated {first_id} caught (recomputed coarse κ={mut_pin['recomputed_coarse']['kappa']} != pinned {mut_pin['pinned_coarse']['kappa']})")

    print(f"Pins OK: coarse={metrics['frozen_pin_verification']['recomputed_coarse']['kappa']} fine={metrics['frozen_pin_verification']['recomputed_fine']['kappa']}")
    print(f"Scorer audit clean: {metrics['scorer_audit']['all_clean']}")
    if metrics["three_way"]:
        t_c = metrics["three_way"]["coarse_all_120"]
        t_f = metrics["three_way"]["fine_unanimous_tatpurusa"]
        print(f"3-way coarse: Fleiss κ={t_c['fleiss_kappa']} Kripp α={t_c['krippendorff_alpha']} {t_c['krippendorff_alpha_ci95_item']} unanimous={t_c['unanimous_3_of_3']}/{t_c['n']}")
        print(f"3-way fine:   Fleiss κ={t_f['fleiss_kappa']} Kripp α={t_f['krippendorff_alpha']} {t_f['krippendorff_alpha_ci95_item']} unanimous={t_f['unanimous_3_of_3']}/{t_f['n']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
