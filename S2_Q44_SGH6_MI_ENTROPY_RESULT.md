# S2 / Q4.4 uplift — SG-H6: Mutual Information, Entropy & Scheme Adjudication

_Created: 26-12-2026 · Generator: [`scripts/q44_sgh6_mi_entropy.py`](scripts/q44_sgh6_mi_entropy.py)_

Tests **SG-H6** ([`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)): on the SG-H5 disagreement subset (and across the full attested crosswalk), measure **MI(scheme; DCS behavior)** (Williams et al., ACL 2020, `2020.acl-main.597`), **Miller–Madow bias-corrected MI** (Miller 1955 — essential because schemes differ in `|C|`!), **scheme entropy / conditional entropy** (Cotterell et al., TACL 2019, `10.1162/tacl_a_00271`), and **bootstrap winner stability** (SG-H6 threshold: **≥ 80%** of resamples).

## Provenance & Metric Signature

- **Crosswalk:** `TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv` (SHA-256 LF: `4478217933384b6c…`)
- **DCS-2026 behavior source (read-only):** `WhitneyRoots/src/dcs_freq.json` (SHA-256 LF: `14c7f06c67692ddb…`)
- **Seed / resamples:** `seed=20261226`, `n_boot=2000`, `n_perm=1000`.
- **Important:** `z_series` (2026) carries 115 `/z/` `0`-variant bug codes; **letter granularity** removes that cardinality confound, AND Miller–Madow corrects residual `|C|` differences.

## 1. Primary Target — `present_stem_dominant` (letter granularity)

### Subset `all_complete` (n = 578, H(Y) = 1.9508 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.1508 | 1.8274 | 0.1234 | **0.0860** [0.0702, 0.1541] | 0.0441 | 0.0010 | 41.9% |
| **1978** | 7 | 2.2657 | 1.8290 | 0.1217 | **0.0768** [0.0649, 0.1497] | 0.0394 | 0.0010 | 15.9% |
| **2026** | 7 | 2.3987 | 1.8238 | 0.1269 | **0.0820** [0.0677, 0.1558] | 0.0420 | 0.0010 | 42.2% |

Winner (`MI_MM`): **`1975`** (win share **41.9%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0092 [-0.014, 0.0215] · `1975_minus_2026`: +0.0040 [-0.0294, 0.0287] · `1978_minus_2026`: -0.0052 [-0.0307, 0.0225].

### Subset `disagreement_letter` (n = 101, H(Y) = 1.5464 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 5 | 1.3781 | 1.3814 | 0.1650 | **0.0000** [0.0, 0.2142] | 0.0000 | 1.0000 | 2.4% |
| **1978** | 7 | 1.9374 | 1.2299 | 0.3165 | **0.0594** [0.0123, 0.3627] | 0.0384 | 0.0190 | 69.7% |
| **2026** | 7 | 2.1737 | 1.2810 | 0.2654 | **0.0083** [0.0057, 0.2658] | 0.0054 | 0.1449 | 27.9% |

Winner (`MI_MM`): **`1978`** (win share **69.7%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: -0.0594 [-0.2501, 0.0297] · `1975_minus_2026`: -0.0083 [-0.1805, 0.0572] · `1978_minus_2026`: +0.0511 [-0.1064, 0.2086].

### Subset `disagreement_full` (n = 150, H(Y) = 1.888 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.1677 | 1.5788 | 0.3092 | **0.1649** [0.1258, 0.4046] | 0.0873 | 0.0010 | 57.7% |
| **1978** | 7 | 2.3671 | 1.5905 | 0.2975 | **0.1244** [0.1107, 0.3789] | 0.0659 | 0.0010 | 29.8% |
| **2026** | 7 | 2.4738 | 1.6036 | 0.2843 | **0.1112** [0.0828, 0.3378] | 0.0589 | 0.0030 | 12.5% |

Winner (`MI_MM`): **`1975`** (win share **57.7%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0405 [-0.0723, 0.1113] · `1975_minus_2026`: +0.0537 [-0.0609, 0.166] · `1978_minus_2026`: +0.0132 [-0.0782, 0.1499].

### Subset `dedup_matched` (n = 378, H(Y) = 1.7451 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.1298 | 1.6333 | 0.1117 | **0.0545** [0.0429, 0.1507] | 0.0312 | 0.0010 | 54.0% |
| **1978** | 7 | 2.2842 | 1.6361 | 0.1090 | **0.0403** [0.0353, 0.1463] | 0.0231 | 0.0100 | 21.9% |
| **2026** | 7 | 2.4025 | 1.6311 | 0.1140 | **0.0453** [0.0372, 0.1418] | 0.0259 | 0.0060 | 24.1% |

Winner (`MI_MM`): **`1975`** (win share **54.0%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0142 [-0.0215, 0.0297] · `1975_minus_2026`: +0.0092 [-0.0255, 0.043] · `1978_minus_2026`: -0.0050 [-0.0283, 0.0331].

## 2. Primary Target — `present_stem_dominant` (full granularity)

### Subset `all_complete` (n = 578, H(Y) = 1.9508 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 9 | 2.8400 | 1.7514 | 0.1994 | **0.1395** [0.129, 0.2414] | 0.0715 | 0.0010 | 43.5% |
| **1978** | 13 | 3.0341 | 1.7382 | 0.2126 | **0.1227** [0.118, 0.2361] | 0.0629 | 0.0010 | 13.5% |
| **2026** | 18 | 3.5115 | 1.7068 | 0.2439 | **0.1166** [0.123, 0.248] | 0.0598 | 0.0010 | 43.0% |

Winner (`MI_MM`): **`1975`** (win share **43.5%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0168 [-0.0191, 0.0342] · `1975_minus_2026`: +0.0229 [-0.0424, 0.0427] · `1978_minus_2026`: +0.0061 [-0.0516, 0.0365].

### Subset `disagreement_letter` (n = 101, H(Y) = 1.5464 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 7 | 1.9398 | 1.2453 | 0.3011 | **0.0440** [0.0075, 0.3315] | 0.0285 | 0.0220 | 41.4% |
| **1978** | 10 | 2.6255 | 1.1399 | 0.4065 | **0.0208** [0.0002, 0.3709] | 0.0134 | 0.0190 | 53.9% |
| **2026** | 16 | 3.3290 | 1.0298 | 0.5166 | **0.0000** [0.0, 0.2841] | 0.0000 | 1.0000 | 4.7% |

Winner (`MI_MM`): **`1975`** (win share **41.4%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0232 [-0.1642, 0.1111] · `1975_minus_2026`: +0.0440 [-0.0832, 0.2237] · `1978_minus_2026`: +0.0208 [-0.0475, 0.2344].

### Subset `disagreement_full` (n = 150, H(Y) = 1.888 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 9 | 2.6677 | 1.4750 | 0.4129 | **0.1821** [0.1608, 0.4696] | 0.0964 | 0.0010 | 48.5% |
| **1978** | 13 | 3.1313 | 1.4027 | 0.4853 | **0.1390** [0.1374, 0.4635] | 0.0736 | 0.0010 | 32.1% |
| **2026** | 18 | 3.7437 | 1.3101 | 0.5779 | **0.0873** [0.1015, 0.4447] | 0.0463 | 0.0010 | 19.4% |

Winner (`MI_MM`): **`1975`** (win share **48.5%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0431 [-0.0961, 0.1138] · `1975_minus_2026`: +0.0948 [-0.0892, 0.1778] · `1978_minus_2026`: +0.0517 [-0.1031, 0.1666].

### Subset `dedup_matched` (n = 378, H(Y) = 1.7451 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 9 | 2.7998 | 1.5822 | 0.1628 | **0.0712** [0.0738, 0.2015] | 0.0408 | 0.0010 | 36.4% |
| **1978** | 13 | 3.0693 | 1.5484 | 0.1966 | **0.0592** [0.0669, 0.2046] | 0.0339 | 0.0010 | 24.8% |
| **2026** | 18 | 3.4527 | 1.4981 | 0.2470 | **0.0523** [0.0664, 0.2118] | 0.0300 | 0.0020 | 38.8% |

Winner (`MI_MM`): **`1975`** (win share **36.4%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0120 [-0.0405, 0.0383] · `1975_minus_2026`: +0.0189 [-0.0486, 0.0427] · `1978_minus_2026`: +0.0069 [-0.0457, 0.0386].

## 3. Secondary Target — `grammar_class_single` (letter granularity)

### Subset `all_complete` (n = 662, H(Y) = 2.2716 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.1044 | 2.0499 | 0.2217 | **0.1782** [0.1572, 0.2727] | 0.0784 | 0.0010 | 93.0% |
| **1978** | 7 | 2.2485 | 2.0604 | 0.2112 | **0.1589** [0.142, 0.2522] | 0.0700 | 0.0010 | 6.4% |
| **2026** | 7 | 2.4037 | 2.0858 | 0.1858 | **0.1335** [0.1219, 0.2221] | 0.0588 | 0.0010 | 0.5% |

Winner (`MI_MM`): **`1975`** (win share **93.0%**, ≥80% stability gate: **PASS**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0193 [-0.006, 0.0415] · `1975_minus_2026`: +0.0447 [0.0085, 0.0793] · `1978_minus_2026`: +0.0254 [-0.0048, 0.0555].

### Subset `disagreement_letter` (n = 124, H(Y) = 1.4493 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 5 | 1.2745 | 1.2458 | 0.2036 | **0.0174** [0.0, 0.2499] | 0.0120 | 0.0190 | 40.6% |
| **1978** | 7 | 1.9426 | 1.1871 | 0.2622 | **0.0000** [0.0, 0.2599] | 0.0000 | 1.0000 | 40.5% |
| **2026** | 7 | 2.0924 | 1.2101 | 0.2392 | **0.0000** [0.0, 0.2271] | 0.0000 | 1.0000 | 19.0% |

Winner (`MI_MM`): **`1975`** (win share **40.6%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0174 [-0.1346, 0.1221] · `1975_minus_2026`: +0.0174 [-0.084, 0.1136] · `1978_minus_2026`: +0.0000 [-0.107, 0.146].

### Subset `disagreement_full` (n = 174, H(Y) = 1.9432 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.0795 | 1.5585 | 0.3848 | **0.2189** [0.1857, 0.4823] | 0.1127 | 0.0010 | 92.0% |
| **1978** | 7 | 2.3912 | 1.6013 | 0.3420 | **0.1430** [0.1319, 0.3985] | 0.0736 | 0.0010 | 7.2% |
| **2026** | 7 | 2.4216 | 1.6696 | 0.2736 | **0.0747** [0.0726, 0.3177] | 0.0384 | 0.0150 | 0.8% |

Winner (`MI_MM`): **`1975`** (win share **92.0%**, ≥80% stability gate: **PASS**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0759 [-0.0301, 0.1681] · `1975_minus_2026`: +0.1442 [0.0205, 0.2666] · `1978_minus_2026`: +0.0683 [-0.0435, 0.1878].

### Subset `dedup_matched` (n = 513, H(Y) = 2.1431 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.0728 | 1.9409 | 0.2022 | **0.1459** [0.1272, 0.2546] | 0.0681 | 0.0010 | 87.9% |
| **1978** | 7 | 2.2410 | 1.9484 | 0.1947 | **0.1272** [0.1145, 0.2299] | 0.0593 | 0.0010 | 10.9% |
| **2026** | 7 | 2.3923 | 1.9733 | 0.1698 | **0.1023** [0.0932, 0.2017] | 0.0477 | 0.0010 | 1.1% |

Winner (`MI_MM`): **`1975`** (win share **87.9%**, ≥80% stability gate: **PASS**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0187 [-0.0103, 0.0455] · `1975_minus_2026`: +0.0436 [0.0036, 0.0824] · `1978_minus_2026`: +0.0249 [-0.0057, 0.0564].

## 4. Tertiary Heuristic — `set_anit_surface_proxy` (letter, truncated `top_forms`+`ppp`!)

### Subset `all_complete` (n = 274, H(Y) = 1.1707 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.0709 | 1.0704 | 0.1002 | **0.0739** [0.0444, 0.1629] | 0.0631 | 0.0010 | 78.8% |
| **1978** | 7 | 2.1948 | 1.1102 | 0.0605 | **0.0289** [0.0129, 0.1144] | 0.0247 | 0.0310 | 0.1% |
| **2026** | 7 | 2.3391 | 1.0788 | 0.0918 | **0.0602** [0.0327, 0.1444] | 0.0515 | 0.0010 | 21.0% |

Winner (`MI_MM`): **`1975`** (win share **78.8%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0450 [0.0147, 0.0702] · `1975_minus_2026`: +0.0137 [-0.0179, 0.05] · `1978_minus_2026`: -0.0313 [-0.0642, 0.0074].

### Subset `disagreement_letter` (n = 49, H(Y) = 0.8669 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 5 | 1.5736 | 0.7180 | 0.1489 | **0.0312** [0.0, 0.2656] | 0.0360 | 0.1598 | 43.7% |
| **1978** | 7 | 2.0929 | 0.6827 | 0.1842 | **0.0075** [0.0, 0.257] | 0.0087 | 0.2328 | 29.2% |
| **2026** | 6 | 2.2397 | 0.7265 | 0.1404 | **0.0000** [0.0, 0.2462] | 0.0000 | 1.0000 | 27.1% |

Winner (`MI_MM`): **`1975`** (win share **43.7%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0237 [-0.13, 0.1459] · `1975_minus_2026`: +0.0312 [-0.1586, 0.1952] · `1978_minus_2026`: +0.0075 [-0.1444, 0.1508].

### Subset `disagreement_full` (n = 67, H(Y) = 1.1197 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.1778 | 0.7880 | 0.3317 | **0.2240** [0.1239, 0.4965] | 0.2001 | 0.0010 | 89.5% |
| **1978** | 7 | 2.4120 | 0.9470 | 0.1727 | **0.0435** [0.0, 0.2953] | 0.0389 | 0.1978 | 0.6% |
| **2026** | 7 | 2.5013 | 0.8828 | 0.2369 | **0.1077** [0.0354, 0.3708] | 0.0962 | 0.0280 | 9.9% |

Winner (`MI_MM`): **`1975`** (win share **89.5%**, ≥80% stability gate: **PASS**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.1805 [0.0375, 0.3073] · `1975_minus_2026`: +0.1163 [-0.0475, 0.2759] · `1978_minus_2026`: -0.0642 [-0.2079, 0.0864].

### Subset `dedup_matched` (n = 188, H(Y) = 1.066 bits)

| Scheme | k_x | H(X) | H(Y\|X) | MI | MI_MM (95% boot CI) | U_MM | perm p | Boot win% |
|---|--:|--:|--:|--:|---|--:|--:|--:|
| **1975** | 6 | 2.0169 | 0.9985 | 0.0674 | **0.0291** [0.0106, 0.1335] | 0.0273 | 0.0739 | 63.6% |
| **1978** | 7 | 2.1994 | 1.0363 | 0.0296 | **0.0000** [0.0, 0.0788] | 0.0000 | 1.0000 | 0.6% |
| **2026** | 7 | 2.3681 | 0.9974 | 0.0686 | **0.0225** [0.0069, 0.1186] | 0.0211 | 0.1169 | 35.8% |

Winner (`MI_MM`): **`1975`** (win share **63.6%**, ≥80% stability gate: **FAIL — ambiguous / CIs overlap**).

Pairwise `ΔMI_MM`: `1975_minus_1978`: +0.0291 [0.0017, 0.0793] · `1975_minus_2026`: +0.0066 [-0.028, 0.0444] · `1978_minus_2026`: -0.0225 [-0.0761, 0.0055].

## 5. Auxiliary Morphoclass Attributes vs `set_anit_surface_proxy` (sanity check)

| Feature | n | k_x | MI | MI_MM | U_MM |
|---|--:|--:|--:|--:|--:|
| `z_set` | 185 | 3 | 0.3423 | 0.3267 | 0.3079 |
| `set_derived` | 153 | 2 | 0.4409 | 0.4315 | 0.3996 |
| `openness_1978` | 188 | 2 | 0.1680 | 0.1603 | 0.1504 |
| `polnoizm_1978` | 188 | 3 | 0.0637 | 0.0483 | 0.0454 |

## Caveats & Honest Limits

1. **Coder substitution:** 1978 (`ryad_1978`) substitutes for Gasūns 2014 (no independent classification).
2. **Truncated surface proxy:** `set_anit_surface_proxy` inspects ONLY `top_forms` + `ppp` in `dcs_freq.json`, NOT a full DCS paradigm dump; treat as diagnostic, never as authoritative seṭ/aniṭ adjudication.
3. **Homonym pooling:** `all_complete` includes `homonym_shared` DCS lemmas; `dedup_matched` restricts to unique `whitney_no` with `dcs_status == 'matched'`.
4. **Miller–Madow conservatism:** with small `n` (especially on `disagreement_letter`), the `(k_x−1)(k_y−1)/(2 n ln 2)` penalty can drive `MI_MM` to 0 — this is the intended defense against high-cardinality overfitting.
5. **Channel label:** `expert×expert` schemes vs corpus summary statistics (zero fabricated human labels).

## Raw numbers

[`TolchelnikovTalmud_2026/data/q44_sgh6_mi_entropy.json`](TolchelnikovTalmud_2026/data/q44_sgh6_mi_entropy.json).

_Dr. Mārcis Gasūns_
