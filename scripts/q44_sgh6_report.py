"""Markdown report renderer for scripts/q44_sgh6_mi_entropy.py (SG-H6)."""

CODERS = ("1975", "1978", "2026")


def render_sgh6_report(res: dict) -> str:
    lines = [
        "# S2 / Q4.4 uplift — SG-H6: Mutual Information, Entropy & Scheme Adjudication",
        "",
        "_Created: 26-12-2026 · Generator: [`scripts/q44_sgh6_mi_entropy.py`](scripts/q44_sgh6_mi_entropy.py)_",
        "",
        "Tests **SG-H6** ([`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)): "
        "on the SG-H5 disagreement subset (and across the full attested crosswalk), measure **MI(scheme; DCS behavior)** "
        "(Williams et al., ACL 2020, `2020.acl-main.597`), **Miller–Madow bias-corrected MI** (Miller 1955 — essential "
        "because schemes differ in `|C|`!), **scheme entropy / conditional entropy** (Cotterell et al., TACL 2019, "
        "`10.1162/tacl_a_00271`), and **bootstrap winner stability** (SG-H6 threshold: **≥ 80%** of resamples).",
        "",
        "## Provenance & Metric Signature",
        "",
        f"- **Crosswalk:** `{res['inputs']['morphoclass_crosswalk']['path']}` (SHA-256 LF: `{res['inputs']['morphoclass_crosswalk']['sha256_lf'][:16]}…`)",
        f"- **DCS-2026 behavior source (read-only):** `{res['inputs']['whitneyroots_dcs_freq']['path']}` (SHA-256 LF: `{res['inputs']['whitneyroots_dcs_freq']['sha256_lf'][:16]}…`)",
        f"- **Seed / resamples:** `seed={res['seed']}`, `n_boot={res['n_bootstrap']}`, `n_perm={res['n_permutation']}`.",
        "- **Important:** `z_series` (2026) carries 115 `/z/` `0`-variant bug codes; **letter granularity** removes that cardinality confound, AND Miller–Madow corrects residual `|C|` differences.",
        "",
    ]

    for section_title, key in [
        ("1. Primary Target — `present_stem_dominant` (letter granularity)", "letter_present_stem"),
        ("2. Primary Target — `present_stem_dominant` (full granularity)", "full_present_stem"),
        ("3. Secondary Target — `grammar_class_single` (letter granularity)", "letter_grammar_class"),
        ("4. Tertiary Heuristic — `set_anit_surface_proxy` (letter, truncated `top_forms`+`ppp`!)", "letter_set_anit_proxy"),
    ]:
        lines += [f"## {section_title}", ""]
        for subset_name, panel in res["panels"][key].items():
            if panel["n"] == 0:
                lines += [f"### Subset `{subset_name}` — n = 0", ""]
                continue
            lines += [
                f"### Subset `{subset_name}` (n = {panel['n']}, H(Y) = {panel['h_target_bits']} bits)",
                "",
                "| Scheme | k_x | H(X) | H(Y\\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |",
                "|---|--:|--:|--:|--:|---|--:|--:|--:|",
            ]
            for c in CODERS:
                s = panel["schemes"][c]
                lines.append(
                    f"| **{c}** | {s['k_x']} | {s['h_x']:.4f} | {s['h_y_given_x']:.4f} | {s['mi_bits']:.4f} | "
                    f"**{s['mi_mm_bits']:.4f}** {s['mi_mm_ci95']} | {s['u_mm_y_given_x']:.4f} | "
                    f"{s['perm_p_mi_mm']:.4f} | {s['boot_win_share']:.1%} |"
                )
            lines += [
                "",
                f"Winner (`MI_MM`): **`{panel['top_scheme_mi_mm']}`** (win share **{panel['top_win_share']:.1%}**, "
                f"≥80% stability gate: **{'PASS' if panel['stable_ge_80pct'] else 'FAIL — ambiguous / CIs overlap'}**).",
                "",
            ]
            p_str = " · ".join(
                f"`{k}`: {v['point']:+.4f} {v['ci95']}"
                for k, v in panel["pairwise_mi_mm_delta"].items()
            )
            lines += [f"Pairwise `ΔMI_MM`: {p_str}.", ""]

    lines += [
        "## 5. Auxiliary Morphoclass Attributes vs `set_anit_surface_proxy` (sanity check)",
        "",
        "| Feature | n | k_x | MI | MI_MM | U_MM |",
        "|---|--:|--:|--:|--:|--:|",
    ]
    for row in res["aux_set_anit"]:
        lines.append(
            f"| `{row['feature']}` | {row['n']} | {row['k_x']} | {row['mi_bits']:.4f} | "
            f"{row['mi_mm_bits']:.4f} | {row['u_mm_y_given_x']:.4f} |"
        )

    lines += [
        "",
        "## Caveats & Honest Limits",
        "",
        "1. **Coder substitution:** 1978 (`ryad_1978`) substitutes for Gasūns 2014 (no independent classification).",
        "2. **Truncated surface proxy:** `set_anit_surface_proxy` inspects ONLY `top_forms` + `ppp` in `dcs_freq.json`, NOT a full DCS paradigm dump; treat as diagnostic, never as authoritative seṭ/aniṭ adjudication.",
        "3. **Homonym pooling:** `all_complete` includes `homonym_shared` DCS lemmas; `dedup_matched` restricts to unique `whitney_no` with `dcs_status == 'matched'`.",
        "4. **Miller–Madow conservatism:** with small `n` (especially on `disagreement_letter`), the `(k_x−1)(k_y−1)/(2 n ln 2)` penalty can drive `MI_MM` to 0 — this is the intended defense against high-cardinality overfitting.",
        "5. **Channel label:** `expert×expert` schemes vs corpus summary statistics (zero fabricated human labels).",
        "",
        "## Raw numbers",
        "",
        "[`TolchelnikovTalmud_2026/data/q44_sgh6_mi_entropy.json`](TolchelnikovTalmud_2026/data/q44_sgh6_mi_entropy.json).",
        "",
        "_Dr. Mārcis Gasūns_",
        "",
    ]
    return "\n".join(lines)
