#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""S2 / Q3.4 uplift — SG-H5b: DCS frequency-band Krippendorff's alpha & Fleiss' kappa.

Hypothesis (docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md, SG-H5):
  "Pairwise and three-way chance-corrected agreement (Krippendorff alpha) between
  Zaliznyak 1975, Gasuns 2014, and Tolchelnikov 2026 -- treated as three coders of
  the same 876 roots -- is high overall (alpha > 0.7) but drops by >= 0.15 in the
  lowest corpus-frequency band relative to the highest."

Coder substitution (inherited verbatim from scripts/q34_three_scheme_agreement.py):
  Gasuns 2014 has no independent per-root classification in this repo; substituted
  with Zaliznyak 1978 (Ocherk, `ryad_1978`). All pre-existing Q3.4 outputs stay
  byte-identical -- this companion script extends Q3.4 with frequency stratification.

Inputs:
  - TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv (committed)
  - data/whitney_dcs_vidyut_crosswalk.csv (committed; VisualDCS DCS-2021 log10 bands)
  - Optional sibling read-only: ../WhitneyRoots/src/dcs_freq.json (DCS-2026 CoNLL-U
    counts for quartile back-off and homonym_shared sensitivity check)

Outputs:
  - TolchelnikovTalmud_2026/data/q34_sgh5b_freq_bands.json
  - S2_MORPHOCLASS_SGH5B_FREQ_BANDS_RESULT.md

Run: python scripts/q34_sgh5b_freq_bands.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import random
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import q34_three_scheme_agreement as q34  # noqa: E402

VDCS_CROSSWALK = ROOT / "data" / "whitney_dcs_vidyut_crosswalk.csv"
WR_DCS_FREQ = ROOT.parent / "WhitneyRoots" / "src" / "dcs_freq.json"
OUT_JSON = ROOT / "TolchelnikovTalmud_2026" / "data" / "q34_sgh5b_freq_bands.json"
OUT_REPORT = ROOT / "S2_MORPHOCLASS_SGH5B_FREQ_BANDS_RESULT.md"

SEED = 20261226
N_BOOT = 2000
N_PERM = 2000
SGH5_DROP_THRESHOLD = 0.15


def sha256_lf(path: Path) -> str:
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def load_vdcs_rows(path: Path = VDCS_CROSSWALK) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_wr_entries(path: Path = WR_DCS_FREQ) -> tuple[dict | None, dict | None]:
    if not path.exists():
        return None, None
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("entries", {}), data.get("metadata", {})


def pool_band_dcs2021(raw_band: str) -> str:
    """Collapse sparse log10 bands 1 (hapax, n~29) + 2 (rare) -> '1-2_low'."""
    b = (raw_band or "").strip()
    if not b:
        return "unattested"
    if b in {"1", "2"}:
        return "1-2_low"
    if b == "3":
        return "3_uncommon"
    if b == "4":
        return "4_common"
    if b == "5":
        return "5_very_common"
    return f"other:{b}"


def assign_quartiles(items: list[dict], count_key: str = "dcs2026_total") -> None:
    """Mutate items in place adding 'dcs2026_quartile' ('unattested' or 'Q1'..'Q4')."""
    attested = sorted(it[count_key] for it in items if it[count_key] > 0)
    if not attested:
        for it in items:
            it["dcs2026_quartile"] = "unattested"
        return
    m = len(attested)
    q1 = attested[int(0.25 * (m - 1))]
    q2 = attested[int(0.50 * (m - 1))]
    q3 = attested[int(0.75 * (m - 1))]
    for it in items:
        c = it[count_key]
        if c <= 0:
            it["dcs2026_quartile"] = "unattested"
        elif c <= q1:
            it["dcs2026_quartile"] = "Q1_lowest"
        elif c <= q2:
            it["dcs2026_quartile"] = "Q2_low_mid"
        elif c <= q3:
            it["dcs2026_quartile"] = "Q3_high_mid"
        else:
            it["dcs2026_quartile"] = "Q4_highest"


def build_joined_items(
    cw_rows: list[dict],
    vd_rows: list[dict],
    wr_entries: dict | None,
    granularity: str,
    dedup_whitney_no: bool = False,
    only_matched_status: bool = False,
) -> tuple[list[dict], dict]:
    """Join crosswalk rows with frequency metadata and filter to complete triplets."""
    assert len(cw_rows) == len(vd_rows), "crosswalk length mismatch"
    items: list[dict] = []
    seen_wno: set[str] = set()
    n_missing = 0
    n_uncertain = 0
    n_dedup_dropped = 0
    n_status_dropped = 0

    for cw, vd in zip(cw_rows, vd_rows):
        if cw["whitney_no"] != vd["whitney_no"] or cw["root"] != vd["root_iast"]:
            raise ValueError(
                f"row misalignment: ({cw['whitney_no']}, {cw['root']}) != "
                f"({vd['whitney_no']}, {vd['root_iast']})"
            )
        wno = cw["whitney_no"]
        if dedup_whitney_no:
            if wno in seen_wno:
                n_dedup_dropped += 1
                continue
            seen_wno.add(wno)

        wr = wr_entries.get(wno) if wr_entries is not None else None
        status = wr.get("dcs_status", "unknown") if wr is not None else "unknown"
        if only_matched_status and status != "matched":
            n_status_dropped += 1
            continue

        codes: dict[str, str] = {}
        any_missing = False
        any_uncertain = False
        z_raw_norm = None
        for coder in q34.CODERS:
            raw = cw[q34.COLUMN_OF[coder]]
            code, uncertain = q34.normalize(raw)
            if code is None:
                any_missing = True
                continue
            if uncertain:
                any_uncertain = True
            if coder == "2026":
                z_raw_norm = code
            codes[coder] = q34.series_letter(code) if granularity == "letter" else code

        if any_missing:
            n_missing += 1
            continue
        if any_uncertain:
            n_uncertain += 1
            continue

        rec = dict(codes)
        rec["whitney_no"] = wno
        rec["root"] = cw["root"]
        rec["z_is_zero_variant"] = bool(z_raw_norm and z_raw_norm.endswith("0"))
        raw_band = (vd.get("dcs_freq_band") or "").strip()
        rec["dcs2021_band_raw"] = raw_band if raw_band else "unattested"
        rec["dcs2021_band_pooled"] = pool_band_dcs2021(raw_band)
        rec["dcs2026_total"] = int(wr.get("total", 0)) if wr is not None else 0
        rec["dcs2026_status"] = status
        items.append(rec)

    if wr_entries is not None:
        assign_quartiles(items, "dcs2026_total")

    meta = {
        "n_items": len(items),
        "n_missing_any_coder": n_missing,
        "n_uncertain_excluded": n_uncertain,
        "n_dedup_dropped": n_dedup_dropped,
        "n_status_dropped": n_status_dropped,
        "n_unique_whitney_no": len({it["whitney_no"] for it in items}),
    }
    return items, meta


def compute_band_stats(items: list[dict], band_key: str, band_order: list[str], seed: int) -> dict:
    """Compute alpha, kappa, pairwise Cohen kappa, 0-variant share per band."""
    by_band: dict[str, list[dict]] = {b: [] for b in band_order}
    for it in items:
        b = it[band_key]
        by_band.setdefault(b, []).append(it)

    bands_out = []
    for idx, b in enumerate(band_order):
        sub = by_band.get(b, [])
        if not sub:
            bands_out.append({"band": b, "n": 0})
            continue
        rng = random.Random(seed + 100 * (idx + 1))
        kappa, p_bar = q34.fleiss_kappa(sub)
        alpha = q34.krippendorff_alpha(sub)
        alpha_ci = q34.bootstrap_ci(sub, lambda s: (q34.krippendorff_alpha(s),), rng, n_boot=N_BOOT)
        rng_k = random.Random(seed + 100 * (idx + 1))
        kappa_ci = q34.bootstrap_ci(sub, q34.fleiss_kappa, rng_k, n_boot=N_BOOT)
        z0_count = sum(1 for it in sub if it["z_is_zero_variant"])
        n_disagree_all3 = sum(1 for it in sub if len({it[c] for c in q34.CODERS}) == 3)
        bands_out.append({
            "band": b,
            "n": len(sub),
            "n_categories": len({it[c] for it in sub for c in q34.CODERS}),
            "fleiss_kappa": round(kappa, 4) if kappa is not None else None,
            "fleiss_kappa_ci95": list(kappa_ci),
            "krippendorff_alpha": round(alpha, 4) if alpha is not None else None,
            "krippendorff_alpha_ci95": list(alpha_ci),
            "observed_agreement_p_bar": round(p_bar, 4) if p_bar is not None else None,
            "landis_koch": q34.landis_koch_band(kappa),
            "n_all_three_disagree": n_disagree_all3,
            "z_zero_variant_count": z0_count,
            "z_zero_variant_share": round(z0_count / len(sub), 4),
            "pairwise": q34.pairwise_stats(sub),
        })
    return {"band_field": band_key, "bands": bands_out}


def compare_high_vs_low(
    items: list[dict],
    band_key: str,
    low_band: str,
    high_band: str,
    seed: int = SEED,
    n_boot: int = N_BOOT,
    n_perm: int = N_PERM,
) -> dict:
    """Test delta_alpha = alpha(high) - alpha(low) with bootstrap CI & permutation p."""
    low = [it for it in items if it[band_key] == low_band]
    high = [it for it in items if it[band_key] == high_band]
    if not low or not high:
        return {"low_band": low_band, "high_band": high_band, "n_low": len(low), "n_high": len(high), "delta_alpha": None}

    a_low = q34.krippendorff_alpha(low)
    a_high = q34.krippendorff_alpha(high)
    obs = a_high - a_low

    rng = random.Random(seed)
    boot_deltas = []
    for _ in range(n_boot):
        s_low = [low[rng.randrange(len(low))] for _ in range(len(low))]
        s_high = [high[rng.randrange(len(high))] for _ in range(len(high))]
        al = q34.krippendorff_alpha(s_low)
        ah = q34.krippendorff_alpha(s_high)
        if al is not None and ah is not None:
            boot_deltas.append(ah - al)
    boot_deltas.sort()
    ci_lo = boot_deltas[int(0.025 * len(boot_deltas))]
    ci_hi = boot_deltas[int(0.975 * len(boot_deltas)) - 1]
    p_ge_threshold = sum(1 for d in boot_deltas if d >= SGH5_DROP_THRESHOLD) / len(boot_deltas)

    # Two-sided and one-sided (high > low) permutation test
    pooled = low + high
    n_low = len(low)
    rng_p = random.Random(seed + 777)
    ge_one = 0
    ge_two = 0
    for _ in range(n_perm):
        idx = list(range(len(pooled)))
        rng_p.shuffle(idx)
        p_low = [pooled[i] for i in idx[:n_low]]
        p_high = [pooled[i] for i in idx[n_low:]]
        al = q34.krippendorff_alpha(p_low)
        ah = q34.krippendorff_alpha(p_high)
        if al is None or ah is None:
            continue
        d = ah - al
        if d >= obs - 1e-12:
            ge_one += 1
        if abs(d) >= abs(obs) - 1e-12:
            ge_two += 1
    p_one = (ge_one + 1) / (n_perm + 1)
    p_two = (ge_two + 1) / (n_perm + 1)

    if obs >= SGH5_DROP_THRESHOLD and ci_lo > 0:
        verdict = "CONFIRMED"
    elif obs >= SGH5_DROP_THRESHOLD and ci_lo <= 0:
        verdict = "INCONCLUSIVE_CI_CROSSES_ZERO"
    elif obs > 0 and ci_lo > 0:
        verdict = "PARTIAL_BELOW_0.15_THRESHOLD"
    else:
        verdict = "NOT_CONFIRMED"

    return {
        "low_band": low_band,
        "high_band": high_band,
        "n_low": len(low),
        "n_high": len(high),
        "alpha_low": round(a_low, 4),
        "alpha_high": round(a_high, 4),
        "delta_alpha_high_minus_low": round(obs, 4),
        "delta_ci95": [round(ci_lo, 4), round(ci_hi, 4)],
        "boot_prob_delta_ge_0_15": round(p_ge_threshold, 4),
        "perm_p_one_sided_high_gt_low": round(p_one, 4),
        "perm_p_two_sided": round(p_two, 4),
        "threshold": SGH5_DROP_THRESHOLD,
        "verdict": verdict,
    }


def overall_summary(items: list[dict], seed: int) -> dict:
    kappa, p_bar = q34.fleiss_kappa(items)
    alpha = q34.krippendorff_alpha(items)
    rng = random.Random(seed)
    a_ci = q34.bootstrap_ci(items, lambda s: (q34.krippendorff_alpha(s),), rng, n_boot=N_BOOT)
    rng_k = random.Random(seed)
    k_ci = q34.bootstrap_ci(items, q34.fleiss_kappa, rng_k, n_boot=N_BOOT)
    return {
        "n_items": len(items),
        "n_unique_whitney_no": len({it["whitney_no"] for it in items}),
        "n_categories": len({it[c] for it in items for c in q34.CODERS}) if items else 0,
        "fleiss_kappa": round(kappa, 4) if kappa is not None else None,
        "fleiss_kappa_ci95": list(k_ci),
        "krippendorff_alpha": round(alpha, 4) if alpha is not None else None,
        "krippendorff_alpha_ci95": list(a_ci),
        "observed_agreement_p_bar": round(p_bar, 4) if p_bar is not None else None,
    }


from q34_sgh5b_report import render_sgh5b_report as render_report  # noqa: E402

def main() -> None:
    if not WR_DCS_FREQ.exists():
        print(f"ERROR: sibling dataset missing: {WR_DCS_FREQ}", file=sys.stderr)
        print("Refusing to overwrite the committed JSON without its DCS-2026 sections.", file=sys.stderr)
        sys.exit(2)

    cw_rows = q34.load_rows()
    vd_rows = load_vdcs_rows()
    wr_entries, wr_meta = load_wr_entries()

    raw_order = ["unattested", "1", "2", "3", "4", "5"]
    pooled_order = ["unattested", "1-2_low", "3_uncommon", "4_common", "5_very_common"]

    primary: dict[str, dict] = {}
    for gran in ("letter", "full"):
        items, meta = build_joined_items(cw_rows, vd_rows, wr_entries, gran)
        # Preserve exact Q3.4 pin check: 844 complete items
        assert meta["n_items"] == 844, f"expected 844 complete items, got {meta['n_items']}"
        primary[gran] = {
            "meta": meta,
            "overall": overall_summary(items, SEED),
            "dcs2021_raw": compute_band_stats(items, "dcs2021_band_raw", raw_order, SEED),
            "dcs2021_pooled": compute_band_stats(items, "dcs2021_band_pooled", pooled_order, SEED + 17),
            "contrasts_dcs2021_pooled": [
                compare_high_vs_low(items, "dcs2021_band_pooled", "1-2_low", "5_very_common", SEED + 1),
                compare_high_vs_low(items, "dcs2021_band_pooled", "unattested", "5_very_common", SEED + 2),
                compare_high_vs_low(items, "dcs2021_band_pooled", "3_uncommon", "5_very_common", SEED + 3),
            ],
        }

    # Sensitivity checks (letter granularity)
    sensitivities = []
    items_dedup, meta_dedup = build_joined_items(cw_rows, vd_rows, wr_entries, "letter", dedup_whitney_no=True)
    sensitivities.append({
        "name": "dedup_whitney_no",
        "meta": meta_dedup,
        "overall": overall_summary(items_dedup, SEED + 201),
        "contrast_high_minus_low": compare_high_vs_low(items_dedup, "dcs2021_band_pooled", "1-2_low", "5_very_common", SEED + 201),
    })

    dcs2026_q_letter = None
    c_q4_q1 = None
    c_q4_un = None
    if wr_entries is not None:
        items_matched, meta_matched = build_joined_items(
            cw_rows, vd_rows, wr_entries, "letter", dedup_whitney_no=True, only_matched_status=True
        )
        sensitivities.append({
            "name": "dedup_and_dcs_status_matched",
            "meta": meta_matched,
            "overall": overall_summary(items_matched, SEED + 301),
            "contrast_high_minus_low": compare_high_vs_low(items_matched, "dcs2021_band_pooled", "1-2_low", "5_very_common", SEED + 301),
        })
        items_letter, _ = build_joined_items(cw_rows, vd_rows, wr_entries, "letter")
        q_order = ["unattested", "Q1_lowest", "Q2_low_mid", "Q3_high_mid", "Q4_highest"]
        dcs2026_q_letter = compute_band_stats(items_letter, "dcs2026_quartile", q_order, SEED + 401)
        c_q4_q1 = compare_high_vs_low(items_letter, "dcs2026_quartile", "Q1_lowest", "Q4_highest", SEED + 402)
        c_q4_un = compare_high_vs_low(items_letter, "dcs2026_quartile", "unattested", "Q4_highest", SEED + 403)

    result = {
        "hypothesis": "SG-H5b",
        "roadmap_item": "S2 / Q3.4",
        "seed": SEED,
        "n_bootstrap": N_BOOT,
        "n_permutation": N_PERM,
        "sgh5_drop_threshold": SGH5_DROP_THRESHOLD,
        "metric_signature": "NFKC+subdigits->ASCII | alpha=Krippendorff-nominal | kappa=Fleiss-k3 | coders=1975/1978(sub)/2026",
        "inputs": {
            "morphoclass_crosswalk": {
                "path": str(q34.CROSSWALK.relative_to(ROOT)).replace("\\", "/"),
                "sha256_lf": sha256_lf(q34.CROSSWALK),
            },
            "vdcs_crosswalk": {
                "path": str(VDCS_CROSSWALK.relative_to(ROOT)).replace("\\", "/"),
                "sha256_lf": sha256_lf(VDCS_CROSSWALK),
            },
            "whitneyroots_dcs_freq": {
                "present": wr_entries is not None,
                "path": "WhitneyRoots/src/dcs_freq.json" if wr_entries is not None else None,
                "sha256_lf": sha256_lf(WR_DCS_FREQ) if wr_entries is not None else None,
                "metadata": wr_meta,
            },
        },
        "primary_letter": primary["letter"],
        "primary_full": primary["full"],
        "sensitivities_letter": sensitivities,
        "dcs2026_quartiles_letter": dcs2026_q_letter,
        "contrast_dcs2026_q4_minus_q1_letter": c_q4_q1,
        "contrast_dcs2026_q4_minus_unattested_letter": c_q4_un,
    }

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_REPORT.write_text(render_report(result), encoding="utf-8")

    c_main = primary["letter"]["contrasts_dcs2021_pooled"][0]
    print(
        f"[SG-H5b letter] 5_very_common({c_main['alpha_high']}) - 1-2_low({c_main['alpha_low']}) "
        f"= {c_main['delta_alpha_high_minus_low']:+.4f} {c_main['delta_ci95']} "
        f"perm_p={c_main['perm_p_one_sided_high_gt_low']} -> {c_main['verdict']}",
        file=sys.stderr,
    )
    print(f"wrote {OUT_JSON}", file=sys.stderr)
    print(f"wrote {OUT_REPORT}", file=sys.stderr)


if __name__ == "__main__":
    main()
