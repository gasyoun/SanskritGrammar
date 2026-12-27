#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""S4 / SG-H8 uplift — varga-share re-binning robustness check.

Hypothesis (docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md, SG-H8):
  "The already-computed association between varga category and text type is
  negligible (Cramer's V = 0.037) and will remain < 0.1 under any reasonable
  re-binning of the committed tables -- a stable negative result."

Pure stdlib Python; consumes only the committed `varga_shares.csv` (zero
external repo dependencies, runs in CI). Also computes Bergsma (2013)
bias-corrected Cramer's V, Cohen's w, Theil's U (NMI), max pairwise JSD (bits),
and max pairwise TVD for each re-binning.

Outputs:
  - GasunsDhatu_2014/revision-2026/s4_sgh8_varga_rebin.json
  - GasunsDhatu_2014/revision-2026/S4_SGH8_VARGA_REBIN_RESULT.md

Run: python scripts/s4_sgh8_varga_rebin.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
REV_DIR = ROOT / "GasunsDhatu_2014" / "revision-2026"
SRC_CSV = REV_DIR / "varga_shares.csv"
OUT_JSON = REV_DIR / "s4_sgh8_varga_rebin.json"
OUT_REPORT = REV_DIR / "S4_SGH8_VARGA_REBIN_RESULT.md"

THRESHOLD_V = 0.10
EPOCHS = ["ведийский", "эпический", "классический", "средневековый", "поздний"]
VARGAS = [
    "кантхья (гуттуральные)",
    "талавья (палатальные)",
    "мурдханья (церебральные)",
    "дантья (дентальные)",
    "оштхья (лабиальные)",
]


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def load_table(path: Path = SRC_CSV) -> tuple[list[str], list[str], list[list[int]], float, float]:
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    header = rows[0]
    epoch_cols = [c.replace("_count", "") for c in header[1:6]]
    vargas = []
    matrix = []
    chi2_ref = None
    v_ref = None
    for r in rows[1:]:
        if not r:
            continue
        if r[0] == "ИТОГО":
            continue
        if r[0] == "chi2":
            chi2_ref = float(r[1])
            continue
        if r[0] == "cramers_v":
            v_ref = float(r[1])
            continue
        vargas.append(r[0])
        matrix.append([int(x) for x in r[1:6]])
    return vargas, epoch_cols, matrix, chi2_ref, v_ref


def contingency_metrics(matrix: list[list[int]]) -> dict:
    """Compute chi2, Cramer's V, Bergsma (2013) V~, Cohen's w, Theil U, TVD, JSD."""
    r = len(matrix)
    c = len(matrix[0])
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(matrix[i][j] for i in range(r)) for j in range(c)]
    n = sum(row_sums)
    if n == 0 or r < 2 or c < 2:
        return {"rows": r, "cols": c, "n": n, "chi2": 0.0, "cramers_v": 0.0}

    chi2 = 0.0
    for i in range(r):
        for j in range(c):
            exp = row_sums[i] * col_sums[j] / n
            if exp > 0:
                d = matrix[i][j] - exp
                chi2 += (d * d) / exp

    df = (r - 1) * (c - 1)
    k = min(r, c)
    phi2 = chi2 / n
    cramers_v = math.sqrt(phi2 / (k - 1))
    cohens_w = math.sqrt(phi2)

    # Bergsma (2013) bias-corrected Cramer's V
    phi2_corr = max(0.0, phi2 - ((r - 1) * (c - 1)) / (n - 1))
    r_corr = r - ((r - 1) ** 2) / (n - 1)
    c_corr = c - ((c - 1) ** 2) / (n - 1)
    denom_b = min(r_corr - 1, c_corr - 1)
    v_bergsma = math.sqrt(phi2_corr / denom_b) if denom_b > 0 else 0.0

    # Information-theoretic: I(varga; epoch) / H(varga) = Theil's U
    h_r = -sum((s / n) * math.log2(s / n) for s in row_sums if s > 0)
    h_c = -sum((s / n) * math.log2(s / n) for s in col_sums if s > 0)
    h_rc = -sum((matrix[i][j] / n) * math.log2(matrix[i][j] / n) for i in range(r) for j in range(c) if matrix[i][j] > 0)
    mi = max(0.0, h_r + h_c - h_rc)
    theil_u = mi / h_r if h_r > 0 else 0.0

    # Column-normalized distributions -> max pairwise TVD, JSD (bits), and max pp swing
    col_dists = [[matrix[i][j] / col_sums[j] for i in range(r)] for j in range(c)]
    max_tvd = 0.0
    max_jsd = 0.0
    for a in range(c):
        for b in range(a + 1, c):
            tvd = 0.5 * sum(abs(col_dists[a][i] - col_dists[b][i]) for i in range(r))
            m = [0.5 * (col_dists[a][i] + col_dists[b][i]) for i in range(r)]
            kl_a = sum(col_dists[a][i] * math.log2(col_dists[a][i] / m[i]) for i in range(r) if col_dists[a][i] > 0)
            kl_b = sum(col_dists[b][i] * math.log2(col_dists[b][i] / m[i]) for i in range(r) if col_dists[b][i] > 0)
            jsd = 0.5 * (kl_a + kl_b)
            if tvd > max_tvd:
                max_tvd = tvd
            if jsd > max_jsd:
                max_jsd = jsd

    max_pp_swing = max(
        (max(col_dists[j][i] for j in range(c)) - min(col_dists[j][i] for j in range(c))) * 100.0
        for i in range(r)
    )

    return {
        "rows": r,
        "cols": c,
        "df": df,
        "n": n,
        "chi2": round(chi2, 1),
        "cohens_w": round(cohens_w, 4),
        "cramers_v": round(cramers_v, 4),
        "cramers_v_bergsma2013": round(v_bergsma, 4),
        "mi_bits": round(mi, 6),
        "theil_u_varga_given_epoch": round(theil_u, 6),
        "max_pairwise_tvd": round(max_tvd, 4),
        "max_pairwise_jsd_bits": round(max_jsd, 6),
        "max_row_pp_swing": round(max_pp_swing, 2),
        "v_lt_0_10": cramers_v < THRESHOLD_V,
    }


def rebin(matrix: list[list[int]], row_groups: list[list[int]], col_groups: list[list[int]]) -> list[list[int]]:
    return [
        [sum(matrix[i][j] for i in rg for j in cg) for cg in col_groups]
        for rg in row_groups
    ]


def build_rebinnings(vargas: list[str], epochs: list[str], matrix: list[list[int]]) -> list[dict]:
    all_r = [[i] for i in range(len(vargas))]
    all_c = [[j] for j in range(len(epochs))]

    specs = [
        ("baseline", "Original 5×5 (varga × DCS epoch)", all_r, all_c),
        # Epoch collapses
        ("epoch_3era_A", "5×3: {Vedic} vs {Epic, Classical} vs {Medieval, Late}", all_r, [[0], [1, 2], [3, 4]]),
        ("epoch_3era_B", "5×3: {Vedic, Epic} vs {Classical} vs {Medieval, Late}", all_r, [[0, 1], [2], [3, 4]]),
        ("epoch_2era_vedic_post", "5×2: {Vedic} vs {Post-Vedic}", all_r, [[0], [1, 2, 3, 4]]),
        ("epoch_2era_early_late", "5×2: {Vedic, Epic} vs {Classical, Medieval, Late}", all_r, [[0, 1], [2, 3, 4]]),
        ("epoch_2era_pre_med", "5×2: {Vedic, Epic, Classical} vs {Medieval, Late}", all_r, [[0, 1, 2], [3, 4]]),
        ("epoch_drop_late", "5×4: drop slot 5 (поздний, small/heterogeneous)", all_r, [[0], [1], [2], [3]]),
        # Varga collapses
        ("varga_anterior_posterior", "2×5: {dental, labial} vs {velar, palatal, retroflex}", [[3, 4], [0, 1, 2]], all_c),
        ("varga_coronal_noncoronal", "2×5: {palatal, retroflex, dental} vs {velar, labial}", [[1, 2, 3], [0, 4]], all_c),
        ("varga_3way_place", "3×5: {velar} vs {palatal, retroflex} vs {dental, labial}", [[0], [1, 2], [3, 4]], all_c),
        ("varga_merge_retro_dental", "4×5: merge retroflex + dental (cerebralization control)", [[0], [1], [2, 3], [4]], all_c),
        ("varga_merge_velar_palatal", "4×5: merge velar + palatal (palatalization control)", [[0, 1], [2], [3], [4]], all_c),
        # Combined coarse
        ("coarse_2x2_vedic_antpost", "2×2: {Vedic/Post} × {Anterior/Posterior}", [[3, 4], [0, 1, 2]], [[0], [1, 2, 3, 4]]),
        ("coarse_2x2_vedic_coronal", "2×2: {Vedic/Post} × {Coronal/Non-coronal}", [[1, 2, 3], [0, 4]], [[0], [1, 2, 3, 4]]),
        ("coarse_3x3", "3×3: {velar | pal+retro | dent+lab} × 3-era", [[0], [1, 2], [3, 4]], [[0], [1, 2], [3, 4]]),
    ]

    # Leave-one-varga-out (tests whether a single varga drives V)
    for k in range(len(vargas)):
        short = vargas[k].split()[0]
        rg = [[i] for i in range(len(vargas)) if i != k]
        specs.append((f"lovo_drop_{short}", f"4×5: drop {short}", rg, all_c))

    # All 10 pairwise epoch contrasts (5×2)
    for a in range(len(epochs)):
        for b in range(a + 1, len(epochs)):
            specs.append((
                f"pair_{epochs[a]}_vs_{epochs[b]}",
                f"5×2 pairwise: {epochs[a]} vs {epochs[b]}",
                all_r,
                [[a], [b]],
            ))

    results = []
    for sid, label, rg, cg in specs:
        sub = rebin(matrix, rg, cg)
        results.append({"id": sid, "label": label, **contingency_metrics(sub)})
    return results


def render_report(res: dict) -> str:
    base = res["rebinnings"][0]
    lines = [
        "# S4 / SG-H8 uplift — Varga-share re-binning robustness check",
        "",
        "_Created: 26-12-2026 · Generator: [`scripts/s4_sgh8_varga_rebin.py`](scripts/s4_sgh8_varga_rebin.py)_",
        "",
        "Tests **SG-H8** ([`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)): "
        "\"The already-computed association between varga category and text type is negligible (Cramér's V = 0.037) "
        "and will remain **< 0.1** under any reasonable re-binning of the committed tables — a stable negative result.\"",
        "",
        "## Provenance & Pin Check",
        "",
        f"- **Source CSV:** `{res['input']['path']}` (SHA-256 LF: `{res['input']['sha256_lf'][:16]}…`, N = {base['n']:,} sparśa varṇas).",
        f"- **Baseline pin:** CSV `chi2 = {res['pin_check']['csv_chi2']}` (recomputed `{base['chi2']}`), "
        f"CSV `cramers_v = {res['pin_check']['csv_cramers_v']}` (recomputed `{base['cramers_v']}`).",
        f"- **Summary verdict:** **{res['summary']['n_lt_0_10']}/{res['summary']['n_total']}** re-binnings have `Cramér's V < 0.10` "
        f"(max `V` = **{res['summary']['max_v']:.4f}** at `{res['summary']['max_v_id']}`) → **SG-H8 {res['summary']['verdict']}**.",
        "",
        "## 1. Structural Re-binnings (epoch, varga, coarse, leave-one-varga-out)",
        "",
        "| Re-binning | Grid | df | χ² | Cramér's V | Bergsma Ṽ | Cohen's w | Theil U | max TVD | max pp | V < 0.10 |",
        "|---|---|--:|--:|--:|--:|--:|--:|--:|--:|:---:|",
    ]
    for r in res["rebinnings"]:
        if r["id"].startswith("pair_"):
            continue
        lines.append(
            f"| {r['label']} | {r['rows']}×{r['cols']} | {r['df']} | {r['chi2']:,.1f} | "
            f"**{r['cramers_v']:.4f}** | {r['cramers_v_bergsma2013']:.4f} | {r['cohens_w']:.4f} | "
            f"{r['theil_u_varga_given_epoch']:.5f} | {r['max_pairwise_tvd']:.4f} | {r['max_row_pp_swing']:.2f} | "
            f"{'✅' if r['v_lt_0_10'] else '❌'} |"
        )

    lines += [
        "",
        "## 2. All 10 Pairwise Epoch Contrasts (5×2)",
        "",
        "| Pair | n | χ² | Cramér's V | Bergsma Ṽ | max JSD (bits) | max pp | V < 0.10 |",
        "|---|--:|--:|--:|--:|--:|--:|:---:|",
    ]
    for r in res["rebinnings"]:
        if not r["id"].startswith("pair_"):
            continue
        lines.append(
            f"| {r['label'].replace('5×2 pairwise: ', '')} | {r['n']:,} | {r['chi2']:,.1f} | "
            f"**{r['cramers_v']:.4f}** | {r['cramers_v_bergsma2013']:.4f} | "
            f"{r['max_pairwise_jsd_bits']:.6f} | {r['max_row_pp_swing']:.2f} | {'✅' if r['v_lt_0_10'] else '❌'} |"
        )

    lines += [
        "",
        "## Reading & Caveats",
        "",
        "1. **Why χ² is huge yet V is tiny:** at N ≈ 9.94 million tokens, `χ² = N · w²` explodes on even slight shifts (`kaṇṭhya` moves from 8.85% Vedic to 14.85% Medieval, +6.00 pp; `dantya` from 51.51% to 46.60%, −4.91 pp). That is why the 2014 p-value table (defect L7) overstated significance.",
        "2. **Negative-result scope:** SG-H8 is a *diachronic sparśa-varga* check over DCS time slots 1–5; per `GasunsDhatu_2014/revision-2026/README.md`, slot 5 (`поздний`) is roughly medieval ~1000–1700 CE (`slot_era_map.csv`).",
        f"3. **Pairwise extreme & driver:** the single exception to `V < 0.10` is the extreme endpoint pair `ведийский vs средневековый` (`V = 0.1022`, `Bergsma Ṽ = 0.1022`, `JSD = 0.0075 bits`, `max pp = 6.00 pp`). All 20 structural re-binnings sit in `V ∈ [0.0224, 0.0611]`. Leave-one-varga-out shows `kaṇṭhya` drives **76.1%** of total `χ²` (dropping it lowers `χ²` from `54,890.5` to `13,144.2` and `V` from `0.0372` to `0.0224`).",
        "4. **Venue rule:** per roadmap §2 S4, this stays a robustness check + monograph exhibit (SG-V6), NOT a standalone ACL paper.",
        "",
        "## Raw numbers",
        "",
        "[`GasunsDhatu_2014/revision-2026/s4_sgh8_varga_rebin.json`](s4_sgh8_varga_rebin.json).",
        "",
        "_Dr. Mārcis Gasūns_",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    vargas, epochs, matrix, chi2_ref, v_ref = load_table()
    rebinnings = build_rebinnings(vargas, epochs, matrix)
    base = rebinnings[0]
    assert abs(base["chi2"] - chi2_ref) < 0.2, f"chi2 drift: {base['chi2']} vs {chi2_ref}"
    assert abs(base["cramers_v"] - v_ref) < 0.0002, f"V drift: {base['cramers_v']} vs {v_ref}"

    n_lt = sum(1 for r in rebinnings if r["v_lt_0_10"])
    max_row = max(rebinnings, key=lambda r: r["cramers_v"])
    min_row = min(rebinnings, key=lambda r: r["cramers_v"])
    all_pass = n_lt == len(rebinnings)

    result = {
        "hypothesis": "SG-H8",
        "roadmap_item": "S4",
        "threshold_cramers_v": THRESHOLD_V,
        "input": {
            "path": str(SRC_CSV.relative_to(ROOT)).replace("\\", "/"),
            "sha256_lf": sha256_lf(SRC_CSV),
        },
        "pin_check": {"csv_chi2": chi2_ref, "csv_cramers_v": v_ref, "recomputed_chi2": base["chi2"], "recomputed_cramers_v": base["cramers_v"]},
        "summary": {
            "n_total": len(rebinnings),
            "n_lt_0_10": n_lt,
            "min_v": min_row["cramers_v"],
            "min_v_id": min_row["id"],
            "max_v": max_row["cramers_v"],
            "max_v_id": max_row["id"],
            "verdict": "CONFIRMED" if all_pass else "PARTIAL_SEE_EXCEPTIONS",
        },
        "rebinnings": rebinnings,
    }

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_REPORT.write_text(render_report(result), encoding="utf-8")

    print(
        f"[SG-H8] {n_lt}/{len(rebinnings)} < 0.10 | max V={max_row['cramers_v']:.4f} ({max_row['id']}) "
        f"-> {result['summary']['verdict']}",
        file=sys.stderr,
    )
    print(f"wrote {OUT_JSON}", file=sys.stderr)
    print(f"wrote {OUT_REPORT}", file=sys.stderr)


if __name__ == "__main__":
    main()
