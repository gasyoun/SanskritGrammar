"""Markdown table renderer for A64 ACL-uplift metrics."""

from __future__ import annotations

THRESHOLD = 0.70

CODEBOOK_EXAMPLES = {
    "rāja-sevaka",
    "pīta-ambara",
    "rāma-kṛṣṇau",
    "yathā-śakti",
    "ā-janma-śuddha",
    "grāma-gata",
    "dhānya-artha",
    "yūpa-dāru",
    "caura-bhaya",
    "akṣa-śauṇḍa",
    "tuṅga-vṛkṣa",
    "megha-śyāma",
    "pañca-gava",
    "a-brāhmaṇa",
    "pra-ācārya",
    "puras-kāra",
    "kumbha-kāra",
    "prameha-jit",
    "vane-cara",
}

METRIC_SIGNATURE = {
    "unicode_normalization": "NFC",
    "label_script": "ASCII (no IAST diacritics: 'tatpurusa', 'tat-sasthi', 'karmadharaya', 'nan')",
    "source_text_script": "IAST (DCS unsandhied + sentence context)",
    "task_unit": "2-member compounds reconstructed from DCS feat_case='Cpd' + inflected head",
    "codebook": "codebook_leitan.md (Leitan / Pāṇinian-Mahābhāṣya arrangement)",
    "bootstrap_ci": "percentile 95% CI, B=5000, seed=20261226 (pin check uses B=2000, seed=20260715)",
    "cluster_unit": "DCS work prefix extracted from locus column",
    "kill_gate_threshold": THRESHOLD,
    "gate_band_rule": "CLEAR if ci95_lo >= 0.70; BOUNDARY_DEMOTE if point >= 0.70 > ci95_lo; FAIL if point < 0.70",
}

SECTION_E_CANARY = "SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train"


def render_tables_md(m: dict) -> str:
    lines = [
        "# A64 ACL-Uplift Computed Tables",
        "",
        "_Generated deterministically by `scripts/a64_acl_uplift.py` — do not hand-edit._",
        "",
        f"- **Canary:** `{m['canary']}`",
        f"- **Frozen pin parity:** `{m['frozen_pin_verification']['matches_frozen_pin']}`",
        f"- **Scorer audit clean:** `{m['scorer_audit']['all_clean']}`",
        f"- **Sample clustering:** {m['sample_clustering']['n_items']} items / {m['sample_clustering']['n_unique_sentences']} unique sentences / {m['sample_clustering']['n_unique_works']} unique DCS works",
        "",
        "## Pairwise agreement matrix (model×model)",
        "",
        "| Pair / Tier | Channel | n (works) | Agree (Wilson 95% CI) | Maj. Base | Cohen κ (item CI95) | Work-clustered CI95 | Gwet AC1 | BP-κ (K) | Kripp. α | Gate Band (item / clust.) |",
        "|---|---|---:|---|---:|---|---|---:|---:|---:|---|",
    ]
    labels = {
        "AB_within_family_coarse": ("A×B coarse", "within-family"),
        "AC_cross_family_coarse": ("A×C coarse", "cross-family"),
        "BC_cross_family_coarse": ("B×C coarse", "cross-family"),
        "AB_within_family_fine": ("A×B fine", "within-family"),
        "AC_cross_family_fine": ("A×C fine", "cross-family"),
        "BC_cross_family_fine": ("B×C fine", "cross-family"),
    }
    for key in [
        "AB_within_family_coarse",
        "AC_cross_family_coarse",
        "BC_cross_family_coarse",
        "AB_within_family_fine",
        "AC_cross_family_fine",
        "BC_cross_family_fine",
    ]:
        if key not in m["pairwise"]:
            continue
        p = m["pairwise"][key]
        nm, ch = labels[key]
        maj = f"{max(p['majority_class_x']['share'], p['majority_class_y']['share']):.3f}"
        lines.append(
            f"| {nm} | {ch} | {p['n']} ({p['n_works']}) | {p['agree']}/{p['n']} = {p['observed_agreement']:.4f} "
            f"[{p['observed_agreement_wilson_ci95'][0]:.4f}, {p['observed_agreement_wilson_ci95'][1]:.4f}] | "
            f"{maj} | **{p['cohen_kappa']:.4f}** [{p['cohen_kappa_ci95_item'][0]:.4f}, {p['cohen_kappa_ci95_item'][1]:.4f}] | "
            f"[{p['cohen_kappa_ci95_work_clustered'][0]:.4f}, {p['cohen_kappa_ci95_work_clustered'][1]:.4f}] | "
            f"{p['gwets_ac1']:.4f} | {p['brennan_prediger_kappa']:.4f} ({p['brennan_prediger_K']}) | "
            f"{p['krippendorff_alpha']:.4f} | `{p['gate_band_item_ci']}` / `{p['gate_band_work_clustered_ci']}` |"
        )

    if m["three_way"]:
        lines.extend([
            "",
            "## Three-way agreement (Opus 4.8 × Sonnet 5 × DeepSeek V4 Pro)",
            "",
            "| Tier | n (works) | Unanimous 3/3 (Wilson CI95) | ≥2/3 Maj. | Fleiss κ (item CI95) | Kripp. α (item CI95) | Work-clust. α CI95 | Mean H (bits) | Gate (α) |",
            "|---|---:|---|---:|---|---|---|---:|---|",
        ])
        for key, label in [
            ("coarse_all_120", "Coarse (all items)"),
            ("fine_unanimous_tatpurusa", "Fine (3/3 tatpuruṣa)"),
        ]:
            t = m["three_way"][key]
            lines.append(
                f"| {label} | {t['n']} ({t['n_works']}) | {t['unanimous_3_of_3']}/{t['n']} = {t['unanimous_rate']:.4f} "
                f"[{t['unanimous_wilson_ci95'][0]:.4f}, {t['unanimous_wilson_ci95'][1]:.4f}] | "
                f"{t['majority_at_least_2_of_3']}/{t['n']} | "
                f"**{t['fleiss_kappa']:.4f}** [{t['fleiss_kappa_ci95_item'][0]:.4f}, {t['fleiss_kappa_ci95_item'][1]:.4f}] | "
                f"**{t['krippendorff_alpha']:.4f}** [{t['krippendorff_alpha_ci95_item'][0]:.4f}, {t['krippendorff_alpha_ci95_item'][1]:.4f}] | "
                f"[{t['krippendorff_alpha_ci95_work_clustered'][0]:.4f}, {t['krippendorff_alpha_ci95_work_clustered'][1]:.4f}] | "
                f"{t['mean_item_entropy_bits']:.4f} | `{t['gate_band_item_ci_alpha']}` / `{t['gate_band_work_clustered_ci_alpha']}` |"
            )

    lines.extend([
        "",
        "## Sensitivity slices (reported beside, never replacing, full denominator)",
        "",
        "| Slice | n | Agree | Cohen κ / Kripp. α | CI95 (item) | Gate Band |",
        "|---|---:|---:|---:|---|---|",
    ])
    s = m["sensitivity_slices"]
    for sk, label in [
        ("AB_coarse_excl_leak", "A×B coarse excl. codebook example (prameha-jit)"),
        ("AB_fine_excl_leak", "A×B fine excl. codebook example"),
        ("AB_coarse_excl_tva", "A×B coarse excl. 4 DCS -tva suffix items"),
        ("AB_fine_excl_tva", "A×B fine excl. 4 DCS -tva suffix items"),
        ("AB_fine_excl_both", "A×B fine excl. both"),
        ("AC_fine_excl_tva", "A×C fine excl. 4 DCS -tva suffix items"),
        ("BC_fine_excl_tva", "B×C fine excl. 4 DCS -tva suffix items"),
        ("ABC_fine_excl_tva", "A×B×C fine excl. 4 DCS -tva (α)"),
        ("ABC_fine_excl_both", "A×B×C fine excl. both (α)"),
    ]:
        if sk not in s:
            continue
        row = s[sk]
        stat = row.get("cohen_kappa", row.get("krippendorff_alpha"))
        agr = row.get("agree", row.get("unanimous"))
        lines.append(
            f"| {label} | {row['n']} | {agr}/{row['n']} | {stat:.4f} | [{row['ci95_item'][0]:.4f}, {row['ci95_item'][1]:.4f}] | `{row['gate_band']}` |"
        )

    lines.extend([
        "",
        "## Statistical power & MDE (α = 0.05, 80% power, vs. κ₀ = 0.70)",
        "",
        "| Pair / Tier | n | SE (item) | SE (work-clust.) | MDE 1-sided (item / clust.) | Power vs 0.70 (1-sided) | Approx. n for 80% power |",
        "|---|---:|---:|---:|---|---:|---:|",
    ])
    for key in ["AB_within_family_coarse", "AC_cross_family_coarse", "BC_cross_family_coarse", "AB_within_family_fine", "AC_cross_family_fine", "BC_cross_family_fine"]:
        if key not in m["pairwise"]:
            continue
        pm = m["pairwise"][key]["power_mde"]
        p = m["pairwise"][key]
        nreq = str(pm["approx_n_for_80pct_power_at_observed_kappa"]) if pm["approx_n_for_80pct_power_at_observed_kappa"] is not None else "n/a (κ≤0.70)"
        lines.append(
            f"| {labels[key][0]} | {pm['n']} | {p['cohen_kappa_se_item']:.4f} | {p['cohen_kappa_se_work_clustered']:.4f} | "
            f"{pm['mde_1sided_a05_p80_item']:.4f} / {pm['mde_1sided_a05_p80_work_clustered']:.4f} | "
            f"{pm['power_1sided_vs_070_item']:.3f} / {pm['power_1sided_vs_070_work_clustered']:.3f} | {nreq} |"
        )

    if m["pass_c_calibration_vs_ab_consensus"]:
        cal = m["pass_c_calibration_vs_ab_consensus"]
        lines.extend([
            "",
            "## Pass C confidence calibration (model×model proxy vs. A∩B consensus — NOT human gold)",
            "",
            f"- n (A∩B exact consensus): **{cal['n_ab_consensus']}**",
            f"- Mean self-reported confidence: **{cal['mean_self_reported_confidence']:.4f}**",
            f"- Coarse agreement rate: **{cal['coarse_agreement_rate']:.4f}** (10-bin ECE = **{cal['ece_10bin_coarse']:.4f}**)",
            f"- Exact Tier-1+Tier-2 agreement rate: **{cal['exact_tier1_tier2_agreement_rate']:.4f}** (10-bin ECE = **{cal['ece_10bin_exact_tier1_tier2']:.4f}**)",
            "",
            "| Min. conf. | Coverage | Coarse agr. | Exact T1+T2 agr. |",
            "|---:|---:|---:|---:|",
        ])
        for c in cal["abstention_curve"]:
            lines.append(
                f"| ≥ {c['min_conf']:.2f} | {c['coverage_n']}/{cal['n_ab_consensus']} ({c['coverage_rate']:.3f}) | "
                f"{c['coarse_agreement'] if c['coarse_agreement'] is not None else 'n/a'} | "
                f"{c['exact_tier1_tier2_agreement'] if c['exact_tier1_tier2_agreement'] is not None else 'n/a'} |"
            )

    lines.append("")
    return "\n".join(lines)


