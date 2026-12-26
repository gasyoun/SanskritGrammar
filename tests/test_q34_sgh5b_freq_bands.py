"""Tests for S2 / Q3.4 uplift — SG-H5b DCS frequency-band Krippendorff's alpha."""
import json

import q34_sgh5b_freq_bands as h5b


def test_pool_band_dcs2021():
    assert h5b.pool_band_dcs2021("") == "unattested"
    assert h5b.pool_band_dcs2021("1") == "1-2_low"
    assert h5b.pool_band_dcs2021("2") == "1-2_low"
    assert h5b.pool_band_dcs2021("3") == "3_uncommon"
    assert h5b.pool_band_dcs2021("4") == "4_common"
    assert h5b.pool_band_dcs2021("5") == "5_very_common"


def test_assign_quartiles_handles_unattested_and_ordered_counts():
    items = [{"dcs2026_total": c} for c in (0, 0, 1, 2, 10, 20, 100, 200)]
    h5b.assign_quartiles(items)
    assert items[0]["dcs2026_quartile"] == "unattested"
    assert items[1]["dcs2026_quartile"] == "unattested"
    assert items[2]["dcs2026_quartile"] == "Q1_lowest"
    assert items[-1]["dcs2026_quartile"] == "Q4_highest"


def test_compare_high_vs_low_detects_clear_gap():
    items = []
    # High band: perfect agreement
    for _ in range(30):
        items.append({"band": "high", "1975": "A", "1978": "A", "2026": "A"})
        items.append({"band": "high", "1975": "B", "1978": "B", "2026": "B"})
    # Low band: strong disagreement
    for i in range(60):
        items.append({"band": "low", "1975": "A", "1978": "B" if i % 2 else "A", "2026": "C" if i % 3 else "A"})
    res = h5b.compare_high_vs_low(items, "band", "low", "high", seed=42, n_boot=200, n_perm=200)
    assert res["alpha_high"] == 1.0
    assert res["delta_alpha_high_minus_low"] > 0.5
    assert res["verdict"] == "CONFIRMED"


def test_committed_sgh5b_json_and_report():
    assert h5b.OUT_JSON.exists()
    assert h5b.OUT_REPORT.exists()
    data = json.loads(h5b.OUT_JSON.read_text(encoding="utf-8"))
    assert data["hypothesis"] == "SG-H5b"
    assert data["primary_letter"]["meta"]["n_items"] == 844
    assert data["primary_full"]["meta"]["n_items"] == 844
    assert data["primary_letter"]["overall"]["krippendorff_alpha"] == 0.8179
    report = h5b.OUT_REPORT.read_text(encoding="utf-8")
    assert "SG-H5b" in report and "Coder substitution" in report
