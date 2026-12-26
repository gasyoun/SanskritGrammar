# A64 ACL-Uplift Computed Tables

_Generated deterministically by `scripts/a64_acl_uplift.py` — do not hand-edit._

- **Canary:** `SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train`
- **Frozen pin parity:** `True`
- **Scorer audit clean:** `True`
- **Sample clustering:** 120 items / 120 unique sentences / 57 unique DCS works

## Pairwise agreement matrix (model×model)

| Pair / Tier | Channel | n (works) | Agree (Wilson 95% CI) | Maj. Base | Cohen κ (item CI95) | Work-clustered CI95 | Gwet AC1 | BP-κ (K) | Kripp. α | Gate Band (item / clust.) |
|---|---|---:|---|---:|---|---|---:|---:|---:|---|
| A×B coarse | within-family | 120 (57) | 117/120 = 0.9750 [0.9291, 0.9915] | 0.792 | **0.9295** [0.8373, 1.0000] | [0.8349, 1.0000] | 0.9717 | 0.9700 (6) | 0.9297 | `CLEAR` / `CLEAR` |
| A×C coarse | cross-family | 120 (57) | 112/120 = 0.9333 [0.8739, 0.9658] | 0.783 | **0.8174** [0.6812, 0.9266] | [0.6889, 0.9190] | 0.9266 | 0.9200 (6) | 0.8180 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |
| B×C coarse | cross-family | 120 (57) | 111/120 = 0.9250 [0.8636, 0.9600] | 0.792 | **0.7911** [0.6459, 0.9077] | [0.6489, 0.9081] | 0.9176 | 0.9100 (6) | 0.7918 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |
| A×B fine | within-family | 93 (47) | 73/93 = 0.7849 [0.6910, 0.8562] | 0.430 | **0.7201** [0.6091, 0.8189] | [0.6023, 0.8064] | 0.7650 | 0.7670 (13) | 0.7205 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |
| A×C fine | cross-family | 90 (45) | 78/90 = 0.8667 [0.7813, 0.9221] | 0.467 | **0.8173** [0.7137, 0.9082] | [0.6905, 0.8970] | 0.8549 | 0.8556 (13) | 0.8182 | `CLEAR` / `BOUNDARY_DEMOTE` |
| B×C fine | cross-family | 90 (45) | 73/90 = 0.8111 [0.7182, 0.8786] | 0.467 | **0.7476** [0.6344, 0.8516] | [0.6336, 0.8362] | 0.7941 | 0.7954 (13) | 0.7478 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |

## Three-way agreement (Opus 4.8 × Sonnet 5 × DeepSeek V4 Pro)

| Tier | n (works) | Unanimous 3/3 (Wilson CI95) | ≥2/3 Maj. | Fleiss κ (item CI95) | Kripp. α (item CI95) | Work-clust. α CI95 | Mean H (bits) | Gate (α) |
|---|---:|---|---:|---|---|---|---:|---|
| Coarse (all items) | 120 (57) | 110/120 = 0.9167 [0.8534, 0.9541] | 120/120 | **0.8454** [0.7415, 0.9274] | **0.8458** [0.7445, 0.9297] | [0.7413, 0.9286] | 0.0765 | `CLEAR` / `CLEAR` |
| Fine (3/3 tatpuruṣa) | 89 (44) | 67/89 = 0.7528 [0.6540, 0.8307] | 86/89 | **0.7633** [0.6696, 0.8473] | **0.7642** [0.6710, 0.8474] | [0.6586, 0.8339] | 0.2495 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |

## Sensitivity slices (reported beside, never replacing, full denominator)

| Slice | n | Agree | Cohen κ / Kripp. α | CI95 (item) | Gate Band |
|---|---:|---:|---:|---|---|
| A×B coarse excl. codebook example (prameha-jit) | 119 | 116/119 | 0.9293 | [0.8354, 1.0000] | `CLEAR` |
| A×B fine excl. codebook example | 92 | 72/92 | 0.7165 | [0.6059, 0.8200] | `BOUNDARY_DEMOTE` |
| A×B coarse excl. 4 DCS -tva suffix items | 116 | 113/116 | 0.9290 | [0.8332, 1.0000] | `CLEAR` |
| A×B fine excl. 4 DCS -tva suffix items | 89 | 72/89 | 0.7520 | [0.6412, 0.8501] | `BOUNDARY_DEMOTE` |
| A×B fine excl. both | 88 | 71/88 | 0.7487 | [0.6353, 0.8494] | `BOUNDARY_DEMOTE` |
| A×C fine excl. 4 DCS -tva suffix items | 86 | 76/86 | 0.8419 | [0.7427, 0.9245] | `CLEAR` |
| B×C fine excl. 4 DCS -tva suffix items | 86 | 70/86 | 0.7545 | [0.6402, 0.8570] | `BOUNDARY_DEMOTE` |
| A×B×C fine excl. 4 DCS -tva (α) | 85 | 66/85 | 0.7863 | [0.6981, 0.8658] | `BOUNDARY_DEMOTE` |
| A×B×C fine excl. both (α) | 84 | 65/84 | 0.7832 | [0.6920, 0.8628] | `BOUNDARY_DEMOTE` |

## Statistical power & MDE (α = 0.05, 80% power, vs. κ₀ = 0.70)

| Pair / Tier | n | SE (item) | SE (work-clust.) | MDE 1-sided (item / clust.) | Power vs 0.70 (1-sided) | Approx. n for 80% power |
|---|---:|---:|---:|---|---:|---:|
| A×B coarse | 120 | 0.0409 | 0.0411 | 0.1017 / 0.1022 | 1.000 / 1.000 | 24 |
| A×C coarse | 120 | 0.0628 | 0.0587 | 0.1562 / 0.1460 | 0.589 / 0.638 | 213 |
| B×C coarse | 120 | 0.0663 | 0.0663 | 0.1649 / 0.1649 | 0.393 / 0.393 | 394 |
| A×B fine | 93 | 0.0540 | 0.0515 | 0.1343 / 0.1281 | 0.102 / 0.105 | 4137 |
| A×C fine | 90 | 0.0496 | 0.0539 | 0.1233 / 0.1340 | 0.764 / 0.703 | 100 |
| B×C fine | 90 | 0.0548 | 0.0509 | 0.1363 / 0.1266 | 0.219 / 0.239 | 736 |

## Pass C confidence calibration (model×model proxy vs. A∩B consensus — NOT human gold)

- n (A∩B exact consensus): **97**
- Mean self-reported confidence: **0.9349**
- Coarse agreement rate: **0.9485** (10-bin ECE = **0.0228**)
- Exact Tier-1+Tier-2 agreement rate: **0.9072** (10-bin ECE = **0.0411**)

| Min. conf. | Coverage | Coarse agr. | Exact T1+T2 agr. |
|---:|---:|---:|---:|
| ≥ 0.00 | 97/97 (1.000) | 0.9485 | 0.9072 |
| ≥ 0.50 | 97/97 (1.000) | 0.9485 | 0.9072 |
| ≥ 0.70 | 97/97 (1.000) | 0.9485 | 0.9072 |
| ≥ 0.80 | 95/97 (0.979) | 0.9579 | 0.9263 |
| ≥ 0.90 | 91/97 (0.938) | 0.956 | 0.9231 |
| ≥ 0.95 | 70/97 (0.722) | 0.9714 | 0.9571 |
