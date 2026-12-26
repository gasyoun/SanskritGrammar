#!/usr/bin/env python3
"""Unit and regression tests for scripts/a64_acl_uplift.py."""

from __future__ import annotations

import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import a64_acl_uplift as mod


def test_cohen_kappa_analytical() -> None:
    pairs = [("a", "a")] * 4 + [("b", "b")] * 4 + [("a", "b")] * 1 + [("b", "a")] * 1
    assert math.isclose(mod.cohen_kappa(pairs), 0.6, abs_tol=1e-9)
    assert mod.cohen_kappa([("a", "a"), ("a", "a")]) == 1.0
    assert mod.cohen_kappa([]) is None


def test_fleiss_and_krippendorff_perfect_and_partial() -> None:
    perfect = [["a", "a", "a"], ["b", "b", "b"], ["c", "c", "c"]]
    assert math.isclose(mod.fleiss_kappa(perfect), 1.0, abs_tol=1e-9)
    assert math.isclose(mod.krippendorff_alpha_nominal(perfect), 1.0, abs_tol=1e-9)

    units = [
        ["a", "a", "b"],
        ["a", "a", "a"],
        ["b", "b", "b"],
        ["b", "a", "b"],
    ]
    fk = mod.fleiss_kappa(units)
    ka = mod.krippendorff_alpha_nominal(units)
    assert fk is not None and ka is not None
    # With N = n*m = 12, Krippendorff alpha satisfies: 1 - alpha = (1 - 1/N) * (1 - fleiss_kappa)
    assert math.isclose(1.0 - ka, (11.0 / 12.0) * (1.0 - fk), abs_tol=1e-9)


def test_gwets_ac1_prevalence_paradox() -> None:
    # Classic high-prevalence paradox: 95/100 agree, 90 both 'a', 5 both 'b', 5 split
    pairs = [("a", "a")] * 90 + [("b", "b")] * 5 + [("a", "b")] * 3 + [("b", "a")] * 2
    ck = mod.cohen_kappa(pairs)
    ac1 = mod.gwets_ac1(pairs)
    assert ck is not None and ac1 is not None
    assert ac1 > 0.90 and ck < 0.70


def test_wilson_ci95() -> None:
    lo, hi = mod.wilson_ci95(117, 120)
    assert 0.92 < lo < 0.95
    assert 0.985 < hi < 0.996
    assert mod.wilson_ci95(0, 0) == (0.0, 0.0)


def test_jsd_and_entropy() -> None:
    assert mod.jensen_shannon_divergence({"a": 5, "b": 5}, {"a": 5, "b": 5}) == 0.0
    assert math.isclose(mod.jensen_shannon_divergence({"a": 10}, {"b": 10}), 1.0, abs_tol=1e-9)
    assert math.isclose(mod.shannon_entropy_bits(["a", "a", "b"]), -(2 / 3) * math.log2(2 / 3) - (1 / 3) * math.log2(1 / 3), abs_tol=1e-9)


def test_gate_band_logic() -> None:
    assert mod.gate_band(0.9295, 0.8356) == "CLEAR"
    assert mod.gate_band(0.7201, 0.6017) == "BOUNDARY_DEMOTE"
    assert mod.gate_band(0.6800, 0.5500) == "FAIL"


def test_frozen_pins_and_scorer_audit() -> None:
    map_a = mod.load_pass_map(mod.PASS_A_PATH)
    map_b = mod.load_pass_map(mod.PASS_B_PATH)
    pin = mod.verify_frozen_pins(map_a, map_b)
    assert pin["matches_frozen_pin"] is True
    assert pin["recomputed_coarse"]["kappa"] == 0.9295
    assert pin["recomputed_fine"]["kappa"] == 0.7201
    sample_ids = sorted(set(map_a) & set(map_b), key=lambda x: (len(x), x))
    audit = mod.scorer_audit({"A": map_a, "B": map_b}, sample_ids)
    assert audit["all_clean"] is True
