"""Tests for S2 / Q4.4 uplift — SG-H6 MI, Miller-Madow correction, entropy."""
import json
import math

import q44_sgh6_mi_entropy as h6


def test_shannon_entropy_exact():
    assert abs(h6.shannon_entropy(["a", "b"]) - 1.0) < 1e-9
    assert abs(h6.shannon_entropy(["a", "a", "a"]) - 0.0) < 1e-9
    assert abs(h6.shannon_entropy(["a", "b", "c", "d"]) - 2.0) < 1e-9


def test_mi_and_entropy_perfect_and_independent():
    xs = ["a", "a", "b", "b"] * 25
    ys = ["0", "0", "1", "1"] * 25
    st = h6.mi_and_entropy(xs, ys)
    assert abs(st["mi_bits"] - 1.0) < 1e-9
    assert abs(st["u_y_given_x"] - 1.0) < 1e-9
    assert st["mi_mm_bits"] < st["mi_bits"]
    assert abs(st["mi_mm_penalty_bits"] - 1.0 / (2 * 100 * math.log(2))) < 1e-4

    ind_x = ["a", "a", "b", "b"] * 25
    ind_y = ["0", "1", "0", "1"] * 25
    st2 = h6.mi_and_entropy(ind_x, ind_y)
    assert st2["mi_bits"] == 0.0
    assert st2["mi_mm_bits"] == 0.0


def test_infer_set_anit_proxy():
    assert h6.infer_set_anit_proxy({"top_forms": [{"form": "bhaviṣyati", "n": 10}], "ppp": []}) == "set_proxy"
    assert h6.infer_set_anit_proxy({"top_forms": [{"form": "dāsyāmi", "n": 10}], "ppp": []}) == "anit_proxy"
    assert h6.infer_set_anit_proxy({"top_forms": [{"form": "bhaviṣyati", "n": 5}, {"form": "bhūtvā", "n": 5}], "ppp": []}) == "mixed_vet_proxy"
    assert h6.infer_set_anit_proxy({"top_forms": [], "ppp": []}) is None


def test_committed_sgh6_json_and_report():
    assert h6.OUT_JSON.exists()
    assert h6.OUT_REPORT.exists()
    data = json.loads(h6.OUT_JSON.read_text(encoding="utf-8"))
    assert data["hypothesis"] == "SG-H6"
    assert data["winner_stability_threshold"] == 0.8
    assert "letter_present_stem" in data["panels"]
    report = h6.OUT_REPORT.read_text(encoding="utf-8")
    assert "SG-H6" in report and "Miller–Madow" in report
