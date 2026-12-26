"""Tests for Q4.1 / Q4.2 ACL uplift — Wilson CIs, F0.5, McNemar, clustered SE, MDE."""
import json

import q41_q42_acl_uplift as u


def test_wilson_ci_known_bounds():
    lo, hi = u.wilson_ci(0, 10)
    assert lo == 0.0 and 0.2 < hi < 0.35
    lo2, hi2 = u.wilson_ci(10, 10)
    assert 0.65 < lo2 < 0.8 and hi2 == 1.0
    assert u.wilson_ci(0, 0) == (None, None)


def test_f_beta_weights_precision_for_f05():
    p, r = 0.9, 0.5
    assert u.f_beta(p, r, 0.5) > u.f_beta(p, r, 1.0)
    assert abs(u.f_beta(0.8, 0.8, 0.5) - 0.8) < 1e-9
    assert u.f_beta(0.0, 0.0, 0.5) == 0.0


def test_exact_mcnemar_symmetry_and_zero_discordant():
    assert u.exact_mcnemar(0, 0)["p_exact_two_sided"] == 1.0
    r1 = u.exact_mcnemar(10, 0)
    r2 = u.exact_mcnemar(0, 10)
    assert r1["p_exact_two_sided"] == r2["p_exact_two_sided"]
    assert abs(r1["p_exact_two_sided"] - 2.0 * (0.5 ** 10)) < 1e-6


def test_mde_and_sample_size_monotonic():
    assert u.mde_one_prop(0.5, 200) < u.mde_one_prop(0.5, 50)
    assert u.required_n_per_arm(0.6, 0.15) < u.required_n_per_arm(0.6, 0.10)


def test_committed_q41_q42_uplift_matches_fresh(tmp_path, monkeypatch):
    monkeypatch.setattr(u, "OUT_JSON", tmp_path / "out.json")
    monkeypatch.setattr(u, "OUT_REPORT", tmp_path / "out.md")
    u.main()
    fresh = json.loads((tmp_path / "out.json").read_text(encoding="utf-8"))
    committed = json.loads(
        (u.ROOT / "scripts" / "data" / "q41_q42_acl_uplift.json").read_text(encoding="utf-8")
    )
    assert fresh == committed
