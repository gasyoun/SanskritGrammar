"""Tests for the frozen #1342 PR2 sample (XVIII + XXX, 12 + 12)."""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import audit_occurrence_links as aol  # noqa: E402
import select_occurrence_sample as sos  # noqa: E402


def _read(name):
    header, rows = aol.read_tsv(sos.SAMPLING / name)
    return header, rows


def test_sample_gate_is_current_and_passes():
    assert sos.main(["--check"]) == 0


def test_twenty_four_rows_twelve_per_lesson_no_duplicates():
    header, rows = _read("sample_ids.tsv")
    assert header == sos.SAMPLE_COLUMNS
    assert len(rows) == 24
    assert Counter(row["lesson"] for row in rows) == {"XVIII": 12, "XXX": 12}
    assert len({row["sample_id"] for row in rows}) == 24
    assert len({row["candidate_id"] for row in rows}) == 24


def test_round_robin_passes_are_5_5_2_for_both_lessons():
    rows = _read("sample_ids.tsv")[1]
    for lesson in ("XVIII", "XXX"):
        assert Counter(row["pass"] for row in rows if row["lesson"] == lesson) == \
            {"1": 5, "2": 5, "3": 2}
        first = [r for r in rows if r["lesson"] == lesson and r["pass"] == "1"]
        assert len({r["lemma_iast"] for r in first}) == 5


def test_every_selected_id_is_an_open_candidate_from_the_pool():
    candidates = {c["candidate_id"]: c for c in aol.read_tsv(sos.CANDIDATES)[1]}
    rows = _read("sample_ids.tsv")[1]
    for row in rows:
        cand = candidates[row["candidate_id"]]
        assert cand["selection_state"] == "open"
        assert cand["lesson"] == row["lesson"]
        assert cand["lemma_iast"] == row["lemma_iast"]
        assert cand["token_iast"] == row["token_iast"]
        assert cand["locus"] == row["locus"]


def test_controls_are_not_in_the_24():
    rows = _read("sample_ids.tsv")[1]
    assert "karaya-xviii" not in {r["candidate_id"] for r in rows}
    assert "taptum-c0045" not in {r["candidate_id"] for r in rows}
    assert all(r["candidate_id"].startswith("occ-") for r in rows)


def test_exclusions_cover_everything_not_selected_in_the_pilot_frame():
    candidates = [c for c in aol.read_tsv(sos.CANDIDATES)[1] if c["lesson"] in ("XVIII", "XXX")]
    selected = {r["candidate_id"] for r in _read("sample_ids.tsv")[1]}
    exclusions = _read("exclusions.tsv")[1]
    assert len(exclusions) == 56
    assert len(selected) + len(exclusions) == len(candidates) == 80
    assert not selected & {e["candidate_id"] for e in exclusions}
    assert Counter(e["exclusion_class"] for e in exclusions) == \
        {"control_repeat": 1, "invalid_locus": 1, "not_selected_quota": 54}
    assert {e["candidate_id"] for e in exclusions} | selected == \
        {c["candidate_id"] for c in candidates}


def test_xviii_remaining_states_and_no_duplicates():
    candidates = [c for c in aol.read_tsv(sos.CANDIDATES)[1] if c["lesson"] == "XVIII"]
    assert len(candidates) == 40
    assert len({c["candidate_id"] for c in candidates}) == 40
    assert Counter(c["selection_state"] for c in candidates) == \
        {"open": 38, "control_repeat": 1, "invalid_locus": 1}


def test_xxx_has_its_five_hb_justified_lemmas():
    lemmas = [r["lemma_iast"] for r in aol.read_tsv(sos.LEMMAS)[1] if r["lesson"] == "XXX"]
    assert lemmas == ["dā", "gam", "dṛś", "bhū", "grah"]
    text = (sos.SAMPLING / "PREREGISTRATION.md").read_text(encoding="utf-8")
    for hb in ("HB-235", "HB-236", "HB-237", "HB-238", "HB-240"):
        assert hb in text
    for row in _read("sample_ids.tsv")[1]:
        if row["lesson"] == "XXX":
            assert row["candidate_id"] in text


def test_preregistration_is_frozen_and_lists_all_ids():
    text = (sos.SAMPLING / "PREREGISTRATION.md").read_text(encoding="utf-8")
    for row in _read("sample_ids.tsv")[1]:
        assert row["sample_id"] in text and row["candidate_id"] in text
    assert "не заменяется" in text
