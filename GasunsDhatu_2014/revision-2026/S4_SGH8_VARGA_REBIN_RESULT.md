# S4 / SG-H8 uplift — Varga-share re-binning robustness check

_Created: 26-12-2026 · Generator: [`scripts/s4_sgh8_varga_rebin.py`](scripts/s4_sgh8_varga_rebin.py)_

Tests **SG-H8** ([`docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md`](docs/SANSKRITGRAMMAR_RESEARCH_AGENDA.md)): "The already-computed association between varga category and text type is negligible (Cramér's V = 0.037) and will remain **< 0.1** under any reasonable re-binning of the committed tables — a stable negative result."

## Provenance & Pin Check

- **Source CSV:** `GasunsDhatu_2014/revision-2026/varga_shares.csv` (SHA-256 LF: `cacb5fd7032df607…`, N = 9,940,591 sparśa varṇas).
- **Baseline pin:** CSV `chi2 = 54890.5` (recomputed `54890.5`), CSV `cramers_v = 0.0372` (recomputed `0.0372`).
- **Summary verdict:** **29/30** re-binnings have `Cramér's V < 0.10` (max `V` = **0.1022** at `pair_ведийский_vs_средневековый`) → **SG-H8 PARTIAL_SEE_EXCEPTIONS**.

## 1. Structural Re-binnings (epoch, varga, coarse, leave-one-varga-out)

| Re-binning | Grid | df | χ² | Cramér's V | Bergsma Ṽ | Cohen's w | Theil U | max TVD | max pp | V < 0.10 |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|:---:|
| Original 5×5 (varga × DCS epoch) | 5×5 | 16 | 54,890.5 | **0.0372** | 0.0371 | 0.0743 | 0.00213 | 0.0766 | 6.00 | ✅ |
| 5×3: {Vedic} vs {Epic, Classical} vs {Medieval, Late} | 5×3 | 8 | 47,739.0 | **0.0490** | 0.0490 | 0.0693 | 0.00187 | 0.0736 | 5.78 | ✅ |
| 5×3: {Vedic, Epic} vs {Classical} vs {Medieval, Late} | 5×3 | 8 | 39,217.5 | **0.0444** | 0.0444 | 0.0628 | 0.00148 | 0.0516 | 4.13 | ✅ |
| 5×2: {Vedic} vs {Post-Vedic} | 5×2 | 4 | 36,930.5 | **0.0610** | 0.0609 | 0.0610 | 0.00148 | 0.0585 | 4.51 | ✅ |
| 5×2: {Vedic, Epic} vs {Classical, Medieval, Late} | 5×2 | 4 | 37,103.2 | **0.0611** | 0.0611 | 0.0611 | 0.00141 | 0.0451 | 3.68 | ✅ |
| 5×2: {Vedic, Epic, Classical} vs {Medieval, Late} | 5×2 | 4 | 22,497.2 | **0.0476** | 0.0476 | 0.0476 | 0.00083 | 0.0400 | 3.16 | ✅ |
| 5×4: drop slot 5 (поздний, small/heterogeneous) | 5×4 | 12 | 51,861.7 | **0.0432** | 0.0432 | 0.0749 | 0.00216 | 0.0766 | 6.00 | ✅ |
| 2×5: {dental, labial} vs {velar, palatal, retroflex} | 2×5 | 4 | 35,823.3 | **0.0600** | 0.0600 | 0.0600 | 0.00320 | 0.0766 | 7.66 | ✅ |
| 2×5: {palatal, retroflex, dental} vs {velar, labial} | 2×5 | 4 | 6,989.8 | **0.0265** | 0.0265 | 0.0265 | 0.00053 | 0.0351 | 3.51 | ✅ |
| 3×5: {velar} vs {palatal, retroflex} vs {dental, labial} | 3×5 | 8 | 48,811.9 | **0.0495** | 0.0495 | 0.0701 | 0.00334 | 0.0766 | 7.66 | ✅ |
| 4×5: merge retroflex + dental (cerebralization control) | 4×5 | 12 | 47,913.3 | **0.0401** | 0.0401 | 0.0694 | 0.00214 | 0.0643 | 6.00 | ✅ |
| 4×5: merge velar + palatal (palatalization control) | 4×5 | 12 | 38,718.1 | **0.0360** | 0.0360 | 0.0624 | 0.00168 | 0.0766 | 6.43 | ✅ |
| 2×2: {Vedic/Post} × {Anterior/Posterior} | 2×2 | 1 | 29,456.8 | **0.0544** | 0.0544 | 0.0544 | 0.00266 | 0.0585 | 5.85 | ✅ |
| 2×2: {Vedic/Post} × {Coronal/Non-coronal} | 2×2 | 1 | 6,423.3 | **0.0254** | 0.0254 | 0.0254 | 0.00049 | 0.0302 | 3.02 | ✅ |
| 3×3: {velar | pal+retro | dent+lab} × 3-era | 3×3 | 4 | 43,510.0 | **0.0468** | 0.0468 | 0.0662 | 0.00300 | 0.0736 | 7.36 | ✅ |
| 4×5: drop кантхья | 4×5 | 12 | 13,144.2 | **0.0224** | 0.0224 | 0.0388 | 0.00070 | 0.0296 | 2.96 | ✅ |
| 4×5: drop талавья | 4×5 | 12 | 51,582.0 | **0.0435** | 0.0435 | 0.0754 | 0.00259 | 0.0798 | 6.61 | ✅ |
| 4×5: drop мурдханья | 4×5 | 12 | 50,432.9 | **0.0422** | 0.0422 | 0.0731 | 0.00232 | 0.0706 | 6.48 | ✅ |
| 4×5: drop дантья | 4×5 | 12 | 41,925.9 | **0.0520** | 0.0520 | 0.0900 | 0.00337 | 0.1101 | 10.27 | ✅ |
| 4×5: drop оштхья | 4×5 | 12 | 49,353.5 | **0.0473** | 0.0473 | 0.0819 | 0.00337 | 0.0904 | 9.04 | ✅ |

## 2. All 10 Pairwise Epoch Contrasts (5×2)

| Pair | n | χ² | Cramér's V | Bergsma Ṽ | max JSD (bits) | max pp | V < 0.10 |
|---|--:|--:|--:|--:|--:|--:|:---:|
| ведийский vs эпический | 5,129,500 | 16,413.4 | **0.0566** | 0.0566 | 0.002419 | 4.20 | ✅ |
| ведийский vs классический | 4,374,410 | 29,720.1 | **0.0824** | 0.0824 | 0.004963 | 4.82 | ✅ |
| ведийский vs средневековый | 3,973,671 | 41,470.7 | **0.1022** | 0.1022 | 0.007532 | 6.00 | ❌ |
| ведийский vs поздний | 2,798,032 | 18,699.6 | **0.0818** | 0.0817 | 0.005968 | 5.20 | ✅ |
| эпический vs классический | 5,280,562 | 6,532.4 | **0.0352** | 0.0352 | 0.000906 | 2.02 | ✅ |
| эпический vs средневековый | 4,879,823 | 14,338.1 | **0.0542** | 0.0542 | 0.002211 | 3.19 | ✅ |
| эпический vs поздний | 3,704,184 | 5,538.3 | **0.0387** | 0.0387 | 0.001742 | 2.40 | ✅ |
| классический vs средневековый | 4,124,733 | 2,143.5 | **0.0228** | 0.0228 | 0.000378 | 1.45 | ✅ |
| классический vs поздний | 2,949,094 | 610.9 | **0.0144** | 0.0143 | 0.000208 | 1.00 | ✅ |
| средневековый vs поздний | 2,548,355 | 455.4 | **0.0134** | 0.0133 | 0.000165 | 0.79 | ✅ |

## Reading & Caveats

1. **Why χ² is huge yet V is tiny:** at N ≈ 9.94 million tokens, `χ² = N · w²` explodes on even slight shifts (`kaṇṭhya` moves from 8.85% Vedic to 14.85% Medieval, +6.00 pp; `dantya` from 51.51% to 46.60%, −4.91 pp). That is why the 2014 p-value table (defect L7) overstated significance.
2. **Negative-result scope:** SG-H8 is a *diachronic sparśa-varga* check over DCS time slots 1–5; per `GasunsDhatu_2014/revision-2026/README.md`, slot 5 (`поздний`) is roughly medieval ~1000–1700 CE (`slot_era_map.csv`).
3. **Pairwise extreme & driver:** the single exception to `V < 0.10` is the extreme endpoint pair `ведийский vs средневековый` (`V = 0.1022`, `Bergsma Ṽ = 0.1022`, `JSD = 0.0075 bits`, `max pp = 6.00 pp`). All 20 structural re-binnings sit in `V ∈ [0.0224, 0.0611]`. Leave-one-varga-out shows `kaṇṭhya` drives **76.1%** of total `χ²` (dropping it lowers `χ²` from `54,890.5` to `13,144.2` and `V` from `0.0372` to `0.0224`).
4. **Venue rule:** per roadmap §2 S4, this stays a robustness check + monograph exhibit (SG-V6), NOT a standalone ACL paper.

## Raw numbers

[`GasunsDhatu_2014/revision-2026/s4_sgh8_varga_rebin.json`](s4_sgh8_varga_rebin.json).

_Dr. Mārcis Gasūns_
