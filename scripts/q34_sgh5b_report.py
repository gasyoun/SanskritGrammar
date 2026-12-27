"""Markdown report renderer for scripts/q34_sgh5b_freq_bands.py (SG-H5b)."""


def render_sgh5b_report(res: dict) -> str:
    lines = [
        "# S2 / Q3.4 uplift — SG-H5b: DCS frequency-band Krippendorff's α",
        "",
        "_Created: 26-12-2026 · Generator: [`scripts/q34_sgh5b_freq_bands.py`](scripts/q34_sgh5b_freq_bands.py)_",
        "",
        "Tests **SG-H5** ([`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)): "
        "morphoclass agreement across Zaliznyak 1975 (`ryad_derived`), Zaliznyak 1978 (`ryad_1978`, substituted "
        "for Gasūns 2014 — see [`S2_MORPHOCLASS_THREE_SCHEME_AGREEMENT_RESULT.md`](S2_MORPHOCLASS_THREE_SCHEME_AGREEMENT_RESULT.md)), "
        "and Tolchelnikov 2026 (`z_series`) is high overall (`α > 0.7`) and drops by **≥ 0.15** in the lowest "
        "corpus-frequency band relative to the highest.",
        "",
        "## Provenance & Metric Signature",
        "",
        f"- **Crosswalk:** `{res['inputs']['morphoclass_crosswalk']['path']}` (SHA-256 LF: `{res['inputs']['morphoclass_crosswalk']['sha256_lf'][:16]}…`, 876 rows)",
        f"- **DCS-2021 bands (committed):** `{res['inputs']['vdcs_crosswalk']['path']}` (SHA-256 LF: `{res['inputs']['vdcs_crosswalk']['sha256_lf'][:16]}…`)",
        f"- **DCS-2026 counts (sibling optional):** {'present (`' + res['inputs']['whitneyroots_dcs_freq']['sha256_lf'][:16] + '…`)' if res['inputs']['whitneyroots_dcs_freq']['present'] else 'absent (skipped)'}",
        "- **Normalization:** NFKC + subscript digits `₀₁₂₃` → `0123`; trailing `?` uncertain excluded; letter-only collapses subindices (immune to the 115-row `/z/` `0`-variant bug).",
        f"- **Seed / resamples:** `seed={res['seed']}`, `n_boot={res['n_bootstrap']}`, `n_perm={res['n_permutation']}`.",
        f"- **Duplicate-root finding:** 876 crosswalk rows cover **{res['primary_letter']['meta']['n_unique_whitney_no']}** unique `whitney_no` values among the {res['primary_letter']['meta']['n_items']} complete triplets — deduplicated sensitivity check reported below.",
        "",
        "## 1. DCS-2021 Pooled Frequency Bands (primary, committed in-repo)",
        "",
    ]

    for label, block in [
        ("Letter granularity (immune to `/z/` 0-variant bug)", res["primary_letter"]),
        ("Full code granularity (carries `/z/` 0-variant caveat)", res["primary_full"]),
    ]:
        ov = block["overall"]
        lines += [
            f"### {label}",
            "",
            f"Overall: n={ov['n_items']} (unique roots={ov['n_unique_whitney_no']}), "
            f"α = **{ov['krippendorff_alpha']}** {ov['krippendorff_alpha_ci95']}, "
            f"κ = **{ov['fleiss_kappa']}** {ov['fleiss_kappa_ci95']}, "
            f"P̄ = {ov['observed_agreement_p_bar']}.",
            "",
            "| Band | n | k cats | Krippendorff α | 95% CI | Fleiss κ | 95% CI | All-3 disagree | `/z/` `0`-var share |",
            "|---|--:|--:|--:|---|--:|---|--:|--:|",
        ]
        for b in block["dcs2021_pooled"]["bands"]:
            if b["n"] == 0:
                lines.append(f"| `{b['band']}` | 0 | — | — | — | — | — | — | — |")
                continue
            lines.append(
                f"| `{b['band']}` | {b['n']} | {b['n_categories']} | **{b['krippendorff_alpha']}** | "
                f"{b['krippendorff_alpha_ci95']} | {b['fleiss_kappa']} | {b['fleiss_kappa_ci95']} | "
                f"{b['n_all_three_disagree']} | {b['z_zero_variant_share']:.1%} |"
            )
        lines += ["", "**SG-H5 contrasts (`Δα = α_high − α_low`, target ≥ 0.15):**", ""]
        lines += [
            "| Contrast | α_low (n) | α_high (n) | Δα | 95% boot CI | P(Δα ≥ 0.15) | perm p (1-s) | Verdict |",
            "|---|---|---|--:|---|--:|--:|---|",
        ]
        for c in block["contrasts_dcs2021_pooled"]:
            lines.append(
                f"| `{c['high_band']}` − `{c['low_band']}` | {c['alpha_low']} ({c['n_low']}) | "
                f"{c['alpha_high']} ({c['n_high']}) | **{c['delta_alpha_high_minus_low']:+.4f}** | "
                f"{c['delta_ci95']} | {c['boot_prob_delta_ge_0_15']:.3f} | "
                f"{c['perm_p_one_sided_high_gt_low']:.4f} | **{c['verdict']}** |"
            )
        lines.append("")

    if res.get("dcs2026_quartiles_letter"):
        q = res["dcs2026_quartiles_letter"]
        lines += [
            "## 2. DCS-2026 CoNLL-U Quartiles (sibling cross-check, letter granularity)",
            "",
            "| Quartile | n | Krippendorff α | 95% CI | Fleiss κ | All-3 disagree | `/z/` `0`-var share |",
            "|---|--:|--:|---|--:|--:|--:|",
        ]
        for b in q["bands"]:
            if b["n"] == 0:
                continue
            lines.append(
                f"| `{b['band']}` | {b['n']} | **{b['krippendorff_alpha']}** | "
                f"{b['krippendorff_alpha_ci95']} | {b['fleiss_kappa']} | "
                f"{b['n_all_three_disagree']} | {b['z_zero_variant_share']:.1%} |"
            )
        lines.append("")
        c = res["contrast_dcs2026_q4_minus_q1_letter"]
        c2 = res["contrast_dcs2026_q4_minus_unattested_letter"]
        lines += [
            f"- `Q4_highest − Q1_lowest` (letter): Δα = **{c['delta_alpha_high_minus_low']:+.4f}** "
            f"{c['delta_ci95']}, perm p(1-s) = {c['perm_p_one_sided_high_gt_low']:.4f} → **{c['verdict']}**",
            f"- `Q4_highest − unattested` (letter): Δα = **{c2['delta_alpha_high_minus_low']:+.4f}** "
            f"{c2['delta_ci95']}, perm p(1-s) = {c2['perm_p_one_sided_high_gt_low']:.4f} → **{c2['verdict']}**",
            "",
        ]

    lines += [
        "## 3. Sensitivity checks (deduplicated roots & non-homonym-shared DCS)",
        "",
        "| Subset (letter granularity) | n | α overall | α low (`1-2_low`) | α high (`5_very_common`) | Δα | 95% CI | Verdict |",
        "|---|--:|--:|--:|--:|--:|---|---|",
    ]
    for s in res["sensitivities_letter"]:
        c = s["contrast_high_minus_low"]
        lines.append(
            f"| {s['name']} | {s['overall']['n_items']} | {s['overall']['krippendorff_alpha']} | "
            f"{c['alpha_low']} ({c['n_low']}) | {c['alpha_high']} ({c['n_high']}) | "
            f"**{c['delta_alpha_high_minus_low']:+.4f}** | {c['delta_ci95']} | **{c['verdict']}** |"
        )

    lines += [
        "",
        "## 4. Raw DCS-2021 bands (unpooled, letter granularity — shows hapax sparsity)",
        "",
        "| Band | n | Krippendorff α | 95% CI | `/z/` `0`-var share |",
        "|---|--:|--:|---|--:|",
    ]
    for b in res["primary_letter"]["dcs2021_raw"]["bands"]:
        if b["n"] == 0:
            continue
        lines.append(
            f"| `{b['band']}` | {b['n']} | {b['krippendorff_alpha']} | "
            f"{b['krippendorff_alpha_ci95']} | {b['z_zero_variant_share']:.1%} |"
        )

    lines += [
        "",
        "## Caveats & Honest Limits",
        "",
        "1. **Coder substitution:** literal Zal./Gas./Tol. is uncomputable (Gasūns 2014 reuses Zaliznyak 1975); third coder is Zaliznyak 1978 (`ryad_1978`).",
        "2. **Duplicate `whitney_no` rows:** 107 Whitney numbers appear >1 time in the 876-row crosswalk; deduplicated sensitivity row confirms whether pooling alters the verdict.",
        "3. **Homonym-shared DCS counts:** in DCS-2026 CoNLL-U, `149` crosswalk rows have `dcs_status == 'homonym_shared'`; the `matched`-only sensitivity row removes them.",
        "4. **`/z/` `0`-variant bug:** 115 rows carry `I0/N0/R0/U0/M0`; full-code agreement is confounded if `/z/` bug frequency varies across DCS bands (reported above).",
        "5. **Channel label:** `expert×expert` historical schemes (rule-derived reproductions for 1975/1978, database encoding for 2026) — NOT human annotator trials.",
        "",
        "## Raw numbers",
        "",
        "[`TolchelnikovTalmud_2026/data/q34_sgh5b_freq_bands.json`](TolchelnikovTalmud_2026/data/q34_sgh5b_freq_bands.json).",
        "",
        "_Dr. Mārcis Gasūns_",
        "",
    ]
    return "\n".join(lines)
