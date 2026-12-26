# S2 / Q3.4 uplift — SG-H5b: DCS frequency-band Krippendorff's α

_Created: 26-12-2026 · Generator: [`scripts/q34_sgh5b_freq_bands.py`](scripts/q34_sgh5b_freq_bands.py)_

Tests **SG-H5** ([`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)): morphoclass agreement across Zaliznyak 1975 (`ryad_derived`), Zaliznyak 1978 (`ryad_1978`, substituted for Gasūns 2014 — see [`S2_MORPHOCLASS_THREE_SCHEME_AGREEMENT_RESULT.md`](S2_MORPHOCLASS_THREE_SCHEME_AGREEMENT_RESULT.md)), and Tolchelnikov 2026 (`z_series`) is high overall (`α > 0.7`) and drops by **≥ 0.15** in the lowest corpus-frequency band relative to the highest.

## Provenance & Metric Signature

- **Crosswalk:** `TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv` (SHA-256 LF: `4478217933384b6c…`, 876 rows)
- **DCS-2021 bands (committed):** `data/whitney_dcs_vidyut_crosswalk.csv` (SHA-256 LF: `69333943e777403e…`)
- **DCS-2026 counts (sibling optional):** present (`14c7f06c67692ddb…`)
- **Normalization:** NFKC + subscript digits `₀₁₂₃` → `0123`; trailing `?` uncertain excluded; letter-only collapses subindices (immune to the 115-row `/z/` `0`-variant bug).
- **Seed / resamples:** `seed=20261226`, `n_boot=2000`, `n_perm=2000`.
- **Duplicate-root finding:** 876 crosswalk rows cover **718** unique `whitney_no` values among the 844 complete triplets — deduplicated sensitivity check reported below.

## 1. DCS-2021 Pooled Frequency Bands (primary, committed in-repo)

### Letter granularity (immune to `/z/` 0-variant bug)

Overall: n=844 (unique roots=718), α = **0.8179** [0.7928, 0.8422], κ = **0.8178** [0.7928, 0.8421], P̄ = 0.861.

| Band | n | k cats | Krippendorff α | 95% CI | Fleiss κ | 95% CI | All-3 disagree | `/z/` `0`-var share |
|---|--:|--:|--:|---|--:|---|--:|--:|
| `unattested` | 146 | 7 | **0.6687** | [0.5937, 0.738] | 0.6679 | [0.5928, 0.7374] | 5 | 17.1% |
| `1-2_low` | 127 | 6 | **0.8123** | [0.7437, 0.8706] | 0.8118 | [0.743, 0.8703] | 0 | 14.2% |
| `3_uncommon` | 195 | 7 | **0.8332** | [0.7825, 0.8811] | 0.833 | [0.7821, 0.8809] | 1 | 9.2% |
| `4_common` | 214 | 7 | **0.8538** | [0.8101, 0.8989] | 0.8536 | [0.8098, 0.8988] | 4 | 8.4% |
| `5_very_common` | 162 | 6 | **0.8844** | [0.8332, 0.929] | 0.8842 | [0.8328, 0.9288] | 0 | 1.2% |

**SG-H5 contrasts (`Δα = α_high − α_low`, target ≥ 0.15):**

| Contrast | α_low (n) | α_high (n) | Δα | 95% boot CI | P(Δα ≥ 0.15) | perm p (1-s) | Verdict |
|---|---|---|--:|---|--:|--:|---|
| `5_very_common` − `1-2_low` | 0.8123 (127) | 0.8844 (162) | **+0.0721** | [-0.0072, 0.151] | 0.026 | 0.0365 | **NOT_CONFIRMED** |
| `5_very_common` − `unattested` | 0.6687 (146) | 0.8844 (162) | **+0.2157** | [0.1336, 0.3012] | 0.937 | 0.0005 | **CONFIRMED** |
| `5_very_common` − `3_uncommon` | 0.8332 (195) | 0.8844 (162) | **+0.0512** | [-0.0162, 0.1221] | 0.003 | 0.0740 | **NOT_CONFIRMED** |

### Full code granularity (carries `/z/` 0-variant caveat)

Overall: n=844 (unique roots=718), α = **0.7594** [0.7333, 0.7869], κ = **0.7593** [0.7332, 0.7868], P̄ = 0.7923.

| Band | n | k cats | Krippendorff α | 95% CI | Fleiss κ | 95% CI | All-3 disagree | `/z/` `0`-var share |
|---|--:|--:|--:|---|--:|---|--:|--:|
| `unattested` | 146 | 18 | **0.6486** | [0.578, 0.7176] | 0.6478 | [0.577, 0.717] | 14 | 17.1% |
| `1-2_low` | 127 | 14 | **0.7781** | [0.7014, 0.8457] | 0.7775 | [0.7006, 0.8453] | 13 | 14.2% |
| `3_uncommon` | 195 | 17 | **0.7655** | [0.7109, 0.8184] | 0.7651 | [0.7105, 0.818] | 13 | 9.2% |
| `4_common` | 214 | 17 | **0.7613** | [0.7098, 0.8105] | 0.7609 | [0.7094, 0.8102] | 14 | 8.4% |
| `5_very_common` | 162 | 14 | **0.8305** | [0.7748, 0.8769] | 0.8301 | [0.7744, 0.8766] | 2 | 1.2% |

**SG-H5 contrasts (`Δα = α_high − α_low`, target ≥ 0.15):**

| Contrast | α_low (n) | α_high (n) | Δα | 95% boot CI | P(Δα ≥ 0.15) | perm p (1-s) | Verdict |
|---|---|---|--:|---|--:|--:|---|
| `5_very_common` − `1-2_low` | 0.7781 (127) | 0.8305 (162) | **+0.0524** | [-0.0369, 0.1388] | 0.013 | 0.1169 | **NOT_CONFIRMED** |
| `5_very_common` − `unattested` | 0.6486 (146) | 0.8305 (162) | **+0.1818** | [0.1011, 0.2689] | 0.780 | 0.0005 | **CONFIRMED** |
| `5_very_common` − `3_uncommon` | 0.7655 (195) | 0.8305 (162) | **+0.0650** | [-0.0046, 0.1446] | 0.018 | 0.0510 | **NOT_CONFIRMED** |

## 2. DCS-2026 CoNLL-U Quartiles (sibling cross-check, letter granularity)

| Quartile | n | Krippendorff α | 95% CI | Fleiss κ | All-3 disagree | `/z/` `0`-var share |
|---|--:|--:|---|--:|--:|--:|
| `unattested` | 139 | **0.6705** | [0.5965, 0.7387] | 0.6697 | 5 | 15.8% |
| `Q1_lowest` | 178 | **0.8302** | [0.7765, 0.8768] | 0.8299 | 0 | 12.9% |
| `Q2_low_mid` | 175 | **0.8098** | [0.7534, 0.8616] | 0.8094 | 2 | 10.9% |
| `Q3_high_mid` | 176 | **0.8582** | [0.8058, 0.9045] | 0.8579 | 3 | 8.0% |
| `Q4_highest` | 176 | **0.8839** | [0.8354, 0.924] | 0.8837 | 0 | 1.7% |

- `Q4_highest − Q1_lowest` (letter): Δα = **+0.0537** [-0.0134, 0.1223], perm p(1-s) = 0.0540 → **NOT_CONFIRMED**
- `Q4_highest − unattested` (letter): Δα = **+0.2134** [0.1285, 0.3002], perm p(1-s) = 0.0005 → **CONFIRMED**

## 3. Sensitivity checks (deduplicated roots & non-homonym-shared DCS)

| Subset (letter granularity) | n | α overall | α low (`1-2_low`) | α high (`5_very_common`) | Δα | 95% CI | Verdict |
|---|--:|--:|--:|--:|--:|---|---|
| dedup_whitney_no | 717 | 0.8365 | 0.8171 (117) | 0.9502 (128) | **+0.1331** | [0.0616, 0.2118] | **PARTIAL_BELOW_0.15_THRESHOLD** |
| dedup_and_dcs_status_matched | 519 | 0.8317 | 0.8178 (106) | 0.9226 (69) | **+0.1048** | [0.015, 0.1942] | **PARTIAL_BELOW_0.15_THRESHOLD** |

## 4. Raw DCS-2021 bands (unpooled, letter granularity — shows hapax sparsity)

| Band | n | Krippendorff α | 95% CI | `/z/` `0`-var share |
|---|--:|--:|---|--:|
| `unattested` | 146 | 0.6687 | [0.5966, 0.7378] | 17.1% |
| `1` | 28 | 0.7375 | [0.5742, 0.8656] | 17.9% |
| `2` | 99 | 0.8329 | [0.7593, 0.9001] | 13.1% |
| `3` | 195 | 0.8332 | [0.7821, 0.8815] | 9.2% |
| `4` | 214 | 0.8538 | [0.8088, 0.8972] | 8.4% |
| `5` | 162 | 0.8844 | [0.8367, 0.9288] | 1.2% |

## Caveats & Honest Limits

1. **Coder substitution:** literal Zal./Gas./Tol. is uncomputable (Gasūns 2014 reuses Zaliznyak 1975); third coder is Zaliznyak 1978 (`ryad_1978`).
2. **Duplicate `whitney_no` rows:** 107 Whitney numbers appear >1 time in the 876-row crosswalk; deduplicated sensitivity row confirms whether pooling alters the verdict.
3. **Homonym-shared DCS counts:** in DCS-2026 CoNLL-U, `149` crosswalk rows have `dcs_status == 'homonym_shared'`; the `matched`-only sensitivity row removes them.
4. **`/z/` `0`-variant bug:** 115 rows carry `I0/N0/R0/U0/M0`; full-code agreement is confounded if `/z/` bug frequency varies across DCS bands (reported above).
5. **Channel label:** `expert×expert` historical schemes (rule-derived reproductions for 1975/1978, database encoding for 2026) — NOT human annotator trials.

## Raw numbers

[`TolchelnikovTalmud_2026/data/q34_sgh5b_freq_bands.json`](TolchelnikovTalmud_2026/data/q34_sgh5b_freq_bands.json).

_Dr. Mārcis Gasūns_
