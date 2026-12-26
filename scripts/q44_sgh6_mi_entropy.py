#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Q4.4 / SG-H6 uplift — Mutual Information, Miller-Madow correction, entropy,
and bootstrap winner stability across the three morphoclass schemes.

Hypothesis (docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md, SG-H6):
  "On the disagreement subset from SG-H5, mutual information between scheme label
  and corpus-attested inflectional behavior (present-system stem distribution;
  set/anit-relevant forms) is highest for one scheme, and the ranking is stable
  under bootstrap (same winner in >= 80% of resamples). Which scheme wins is
  deliberately *not* predicted -- the decision procedure is the contribution."

Methods (verified citations):
  - MI between class label and form/behavior: Williams et al. 2020, ACL
    (2020.acl-main.597).
  - Scheme-complexity companion via entropy: Cotterell et al. 2019, TACL
    (10.1162/tacl_a_00271).
  - Finite-sample bias correction: Miller 1955 (Miller-Madow asymptotic correction,
    essential because the three schemes have different category counts |C|!).

Inputs:
  - TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv
  - data/whitney_dcs_vidyut_crosswalk.csv
  - ../WhitneyRoots/src/dcs_freq.json (read-only derived DCS-2026 CoNLL-U summary;
    never re-derived)

Outputs:
  - TolchelnikovTalmud_2026/data/q44_sgh6_mi_entropy.json
  - S2_Q44_SGH6_MI_ENTROPY_RESULT.md

Run: python scripts/q44_sgh6_mi_entropy.py
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import q34_three_scheme_agreement as q34  # noqa: E402

VDCS_CROSSWALK = ROOT / "data" / "whitney_dcs_vidyut_crosswalk.csv"
WR_DCS_FREQ = ROOT.parent / "WhitneyRoots" / "src" / "dcs_freq.json"
OUT_JSON = ROOT / "TolchelnikovTalmud_2026" / "data" / "q44_sgh6_mi_entropy.json"
OUT_REPORT = ROOT / "S2_Q44_SGH6_MI_ENTROPY_RESULT.md"

SEED = 20261226
N_BOOT = 2000
N_PERM = 1000
WINNER_STABILITY_THRESHOLD = 0.80

# Transparent, conservative surface markers for set/anit behavioral proxy on
# truncated top_forms / ppp lists (explicitly labeled heuristic!).
_SET_RE = re.compile(r"(iṣy|itv[āa]|itum|ituṃ|itā|it[aāḥṃm]$|itena|itasya|itāni)")
_ANIT_RE = re.compile(r"(?<!i)(syat|syām|syant|tv[āa]|tum$|tuṃ$)")


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def shannon_entropy(labels: list[str]) -> float:
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c > 0)


def mi_and_entropy(xs: list[str], ys: list[str]) -> dict:
    """Plug-in entropy, conditional entropy, MI, Miller-Madow MI, Theil's U."""
    n = len(xs)
    assert n == len(ys)
    if n == 0:
        return {
            "n": 0, "k_x": 0, "k_y": 0, "h_x": 0.0, "h_y": 0.0, "h_y_given_x": 0.0,
            "mi_bits": 0.0, "mi_mm_bits": 0.0, "u_y_given_x": 0.0, "u_mm_y_given_x": 0.0,
        }
    cx = Counter(xs)
    cy = Counter(ys)
    cxy = Counter(zip(xs, ys))
    hx = -sum((c / n) * math.log2(c / n) for c in cx.values())
    hy = -sum((c / n) * math.log2(c / n) for c in cy.values())
    hxy = -sum((c / n) * math.log2(c / n) for c in cxy.values())
    mi = max(0.0, hx + hy - hxy)
    # Miller-Madow correction for MI: subtract E[bias(I)] = ((|X|-1)(|Y|-1)) / (2 n ln 2)
    # Note: strictly uses observed cardinalities (upper-bound check on high-k schemes).
    kx, ky = len(cx), len(cy)
    mm_penalty = ((kx - 1) * (ky - 1)) / (2.0 * n * math.log(2.0))
    mi_mm = max(0.0, mi - mm_penalty)
    u = mi / hy if hy > 0 else 0.0
    u_mm = mi_mm / hy if hy > 0 else 0.0
    return {
        "n": n,
        "k_x": kx,
        "k_y": ky,
        "h_x": round(hx, 4),
        "h_y": round(hy, 4),
        "h_y_given_x": round(max(0.0, hxy - hx), 4),
        "mi_bits": round(mi, 4),
        "mi_mm_penalty_bits": round(mm_penalty, 4),
        "mi_mm_bits": round(mi_mm, 4),
        "u_y_given_x": round(u, 4),
        "u_mm_y_given_x": round(u_mm, 4),
    }


def _mi_mm_raw(xs: list[str], ys: list[str]) -> float:
    n = len(xs)
    if n == 0:
        return 0.0
    cx = Counter(xs)
    cy = Counter(ys)
    cxy = Counter(zip(xs, ys))
    hx = -sum((c / n) * math.log2(c / n) for c in cx.values())
    hy = -sum((c / n) * math.log2(c / n) for c in cy.values())
    hxy = -sum((c / n) * math.log2(c / n) for c in cxy.values())
    mi = hx + hy - hxy
    penalty = ((len(cx) - 1) * (len(cy) - 1)) / (2.0 * n * math.log(2.0))
    return max(0.0, mi - penalty)


def infer_set_anit_proxy(entry: dict) -> str | None:
    """Heuristic surface-form proxy from truncated `top_forms` + `ppp`."""
    forms: list[tuple[str, int]] = []
    for item in entry.get("top_forms") or []:
        if isinstance(item, dict) and item.get("form"):
            forms.append((item["form"].lower(), int(item.get("n", 1))))
    for p in entry.get("ppp") or []:
        if isinstance(p, dict) and p.get("form"):
            forms.append((p["form"].lower(), int(p.get("n", 1))))
        elif isinstance(p, str):
            forms.append((p.lower(), 1))
    set_n = 0
    anit_n = 0
    for f, c in forms:
        if _SET_RE.search(f):
            set_n += c
        elif _ANIT_RE.search(f):
            anit_n += c
    if set_n == 0 and anit_n == 0:
        return None
    if set_n > 0 and anit_n > 0:
        return "mixed_vet_proxy"
    return "set_proxy" if set_n > 0 else "anit_proxy"


def build_records(cw_rows: list[dict], wr_entries: dict) -> list[dict]:
    records = []
    for cw in cw_rows:
        wno = cw["whitney_no"]
        entry = wr_entries.get(wno)
        if not entry:
            continue
        parsed_full = {}
        parsed_letter = {}
        any_missing = False
        any_uncertain = False
        for coder in q34.CODERS:
            code, unc = q34.normalize(cw[q34.COLUMN_OF[coder]])
            if code is None:
                any_missing = True
                continue
            if unc:
                any_uncertain = True
            parsed_full[coder] = code
            parsed_letter[coder] = q34.series_letter(code)
        if any_missing or any_uncertain:
            continue

        ps = (entry.get("present_stem_signal") or {}).get("dominant")
        if ps in (None, "", "?"):
            ps = None
        gc = entry.get("grammar_class") or []
        gc_single = gc[0] if len(gc) == 1 else None
        set_proxy = infer_set_anit_proxy(entry)

        records.append({
            "whitney_no": wno,
            "root": cw["root"],
            "dcs_status": entry.get("dcs_status", "unknown"),
            "dcs_total": int(entry.get("total", 0)),
            "full": parsed_full,
            "letter": parsed_letter,
            "aux": {
                "z_set": cw.get("z_set") or None,
                "set_derived": cw.get("set_derived") or None,
                "openness_1978": cw.get("openness_1978") or None,
                "polnoizm_1978": cw.get("polnoizm_1978") or None,
            },
            "targets": {
                "present_stem_dominant": ps,
                "grammar_class_single": gc_single,
                "set_anit_surface_proxy": set_proxy,
            },
            "disagree_letter": len(set(parsed_letter.values())) > 1,
            "disagree_full": len(set(parsed_full.values())) > 1,
        })
    return records


def evaluate_panel(
    records: list[dict],
    granularity: str,
    target_key: str,
    seed: int = SEED,
    n_boot: int = N_BOOT,
    n_perm: int = N_PERM,
) -> dict:
    sub = [r for r in records if r["targets"][target_key] is not None]
    if not sub:
        return {"granularity": granularity, "target": target_key, "n": 0}
    ys = [r["targets"][target_key] for r in sub]
    scheme_stats = {}
    for idx, coder in enumerate(q34.CODERS):
        xs = [r[granularity][coder] for r in sub]
        st = mi_and_entropy(xs, ys)
        # Permutation null p-value for plug-in MI
        rng_p = random.Random(seed + 1000 + idx)
        perm_vals = []
        y_copy = list(ys)
        obs_mm = _mi_mm_raw(xs, ys)
        for _ in range(n_perm):
            rng_p.shuffle(y_copy)
            perm_vals.append(_mi_mm_raw(xs, y_copy))
        p_val = (sum(1 for v in perm_vals if v >= obs_mm - 1e-12) + 1) / (n_perm + 1)
        scheme_stats[coder] = {**st, "perm_p_mi_mm": round(p_val, 4)}

    # Bootstrap winner stability + pairwise deltas on Miller-Madow MI
    rng = random.Random(seed)
    wins = Counter()
    boot_mm: dict[str, list[float]] = {c: [] for c in q34.CODERS}
    m = len(sub)
    for _ in range(n_boot):
        idxs = [rng.randrange(m) for _ in range(m)]
        y_s = [ys[i] for i in idxs]
        scores = {}
        for c in q34.CODERS:
            x_s = [sub[i][granularity][c] for i in idxs]
            v = _mi_mm_raw(x_s, y_s)
            scores[c] = v
            boot_mm[c].append(v)
        winner = max(q34.CODERS, key=lambda c: scores[c])
        wins[winner] += 1

    for c in q34.CODERS:
        vals = sorted(boot_mm[c])
        scheme_stats[c]["mi_mm_ci95"] = [
            round(vals[int(0.025 * len(vals))], 4),
            round(vals[int(0.975 * len(vals)) - 1], 4),
        ]
        scheme_stats[c]["boot_win_share"] = round(wins[c] / n_boot, 4)

    top_scheme = max(q34.CODERS, key=lambda c: scheme_stats[c]["mi_mm_bits"])
    top_win_share = wins[top_scheme] / n_boot

    pairwise_delta = {}
    for i in range(len(q34.CODERS)):
        for j in range(i + 1, len(q34.CODERS)):
            a, b = q34.CODERS[i], q34.CODERS[j]
            diffs = sorted(boot_mm[a][k] - boot_mm[b][k] for k in range(n_boot))
            pairwise_delta[f"{a}_minus_{b}"] = {
                "point": round(scheme_stats[a]["mi_mm_bits"] - scheme_stats[b]["mi_mm_bits"], 4),
                "ci95": [round(diffs[int(0.025 * len(diffs))], 4), round(diffs[int(0.975 * len(diffs)) - 1], 4)],
            }

    return {
        "granularity": granularity,
        "target": target_key,
        "n": len(sub),
        "h_target_bits": round(shannon_entropy(ys), 4),
        "schemes": scheme_stats,
        "top_scheme_mi_mm": top_scheme,
        "top_win_share": round(top_win_share, 4),
        "stable_ge_80pct": top_win_share >= WINNER_STABILITY_THRESHOLD,
        "pairwise_mi_mm_delta": pairwise_delta,
    }


def evaluate_aux(records: list[dict], target_key: str) -> list[dict]:
    out = []
    for aux_key in ("z_set", "set_derived", "openness_1978", "polnoizm_1978"):
        sub = [r for r in records if r["aux"].get(aux_key) is not None and r["targets"][target_key] is not None]
        if not sub:
            continue
        xs = [r["aux"][aux_key] for r in sub]
        ys = [r["targets"][target_key] for r in sub]
        out.append({"feature": aux_key, "target": target_key, **mi_and_entropy(xs, ys)})
    return out


def dedup_by_whitney_no(records: list[dict], only_matched: bool = False) -> list[dict]:
    seen = set()
    out = []
    for r in records:
        if only_matched and r["dcs_status"] != "matched":
            continue
        if r["whitney_no"] in seen:
            continue
        seen.add(r["whitney_no"])
        out.append(r)
    return out


from q44_sgh6_report import render_sgh6_report as render_report  # noqa: E402

def main() -> None:
    if not WR_DCS_FREQ.exists():
        print(f"ERROR: sibling dataset missing: {WR_DCS_FREQ}", file=sys.stderr)
        sys.exit(2)

    cw_rows = q34.load_rows()
    wr_data = json.loads(WR_DCS_FREQ.read_text(encoding="utf-8"))
    wr_entries = wr_data.get("entries", {})

    records = build_records(cw_rows, wr_entries)
    subsets = {
        "all_complete": records,
        "disagreement_letter": [r for r in records if r["disagree_letter"]],
        "disagreement_full": [r for r in records if r["disagree_full"]],
        "dedup_matched": dedup_by_whitney_no(records, only_matched=True),
    }

    panels = {
        "letter_present_stem": {
            k: evaluate_panel(v, "letter", "present_stem_dominant", SEED + 10 * i)
            for i, (k, v) in enumerate(subsets.items())
        },
        "full_present_stem": {
            k: evaluate_panel(v, "full", "present_stem_dominant", SEED + 100 + 10 * i)
            for i, (k, v) in enumerate(subsets.items())
        },
        "letter_grammar_class": {
            k: evaluate_panel(v, "letter", "grammar_class_single", SEED + 200 + 10 * i)
            for i, (k, v) in enumerate(subsets.items())
        },
        "letter_set_anit_proxy": {
            k: evaluate_panel(v, "letter", "set_anit_surface_proxy", SEED + 300 + 10 * i)
            for i, (k, v) in enumerate(subsets.items())
        },
    }

    aux_set = evaluate_aux(dedup_by_whitney_no(records, only_matched=True), "set_anit_surface_proxy")

    result = {
        "hypothesis": "SG-H6",
        "roadmap_items": ["S2", "Q4.4"],
        "seed": SEED,
        "n_bootstrap": N_BOOT,
        "n_permutation": N_PERM,
        "winner_stability_threshold": WINNER_STABILITY_THRESHOLD,
        "metric_signature": "NFKC+subdigits->ASCII | Shannon H (bits) | MI + Miller-Madow (1955) | Theil U | bootstrap winner stability",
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
                "path": "WhitneyRoots/src/dcs_freq.json",
                "sha256_lf": sha256_lf(WR_DCS_FREQ),
                "metadata": wr_data.get("metadata", {}),
            },
        },
        "subset_counts": {k: len(v) for k, v in subsets.items()},
        "panels": panels,
        "aux_set_anit": aux_set,
    }

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_REPORT.write_text(render_report(result), encoding="utf-8")

    p_main = panels["letter_present_stem"]["disagreement_letter"]
    print(
        f"[SG-H6 letter/present_stem/disagree n={p_main['n']}] "
        f"top={p_main['top_scheme_mi_mm']} win={p_main['top_win_share']:.1%} "
        f"stable={p_main['stable_ge_80pct']}",
        file=sys.stderr,
    )
    print(f"wrote {OUT_JSON}", file=sys.stderr)
    print(f"wrote {OUT_REPORT}", file=sys.stderr)


if __name__ == "__main__":
    main()
