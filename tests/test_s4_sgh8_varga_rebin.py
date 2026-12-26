"""Tests for S4 / SG-H8 uplift — varga-share re-binning robustness check."""
import json

import s4_sgh8_varga_rebin as h8


def test_contingency_metrics_independence_and_perfect():
    ind = [[100, 100], [100, 100]]
    m = h8.contingency_metrics(ind)
    assert m["chi2"] == 0.0
    assert m["cramers_v"] == 0.0
    assert m["v_lt_0_10"] is True

    perf = [[100, 0], [0, 100]]
    m2 = h8.contingency_metrics(perf)
    assert abs(m2["cramers_v"] - 1.0) < 1e-4
    assert abs(m2["theil_u_varga_given_epoch"] - 1.0) < 1e-4
    assert m2["v_lt_0_10"] is False


def test_rebin_preserves_grand_total():
    mat = [[1, 2, 3], [4, 5, 6]]
    sub = h8.rebin(mat, [[0], [1]], [[0, 1], [2]])
    assert sub == [[3, 3], [9, 6]]
    assert sum(sum(r) for r in sub) == 21


def test_committed_sgh8_matches_fresh_run(tmp_path, monkeypatch):
    monkeypatch.setattr(h8, "OUT_JSON", tmp_path / "out.json")
    monkeypatch.setattr(h8, "OUT_REPORT", tmp_path / "out.md")
    h8.main()
    fresh = json.loads((tmp_path / "out.json").read_text(encoding="utf-8"))
    committed = json.loads(
        (h8.REV_DIR / "s4_sgh8_varga_rebin.json").read_text(encoding="utf-8")
    )
    assert fresh == committed
    assert fresh["pin_check"]["recomputed_cramers_v"] == 0.0372
    assert fresh["summary"]["n_total"] == 30
