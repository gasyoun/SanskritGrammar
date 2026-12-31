"""Contract tests for the #1342 occurrence_links layer (PR1).

The H8814 two-occurrence pilot stays the frozen control: its validator and its
exactly-two counts are reused here, never loosened. These tests pin the new
candidate/link contract, the derived 48-lesson coverage and its negative cases.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import audit_occurrence_links as aol  # noqa: E402


@pytest.fixture(scope="module")
def state():
    return aol.build()


def test_committed_tables_are_current_and_audit_passes():
    assert aol.main(["--check"]) == 0


def test_coverage_is_one_row_per_lesson_in_roman_order(state):
    coverage = state["coverage"]
    assert len(coverage) == 48
    assert [row["lesson"] for row in coverage] == state["order"]
    assert [aol.roman_to_int(row["lesson"]) for row in coverage] == list(range(1, 49))
    assert sum(int(row["topics"]) for row in coverage) == 233
    assert sum(int(row["claims"]) for row in coverage) == 406
    assert sum(int(row["textbook_examples"]) for row in coverage) == 1412


def test_summary_separates_candidates_unique_tokens_links_and_routes(state):
    summary = state["summary"]
    assert summary["candidates"] == len(state["candidates"]) == 264
    assert summary["unique_tokens"] == 156
    assert summary["eligible_candidates"] == 260
    assert summary["eligible_unique_tokens"] == 152
    assert summary["confirmed_links"] == 0
    assert summary["full_routes"] == 0
    assert summary["control_links"] == 2


def test_h8814_control_counts_are_unchanged():
    assert aol.h8814_control_ok().startswith("H8814 control OK: 2 selected entries, 2 occurrences")


def test_h8814_controls_are_referenced_by_id_without_copying_text(state):
    links = state["links"]
    assert len(links) == 2
    assert {link["from_id"] for link in links} == {"occ:karaya-xviii", "occ:taptum-c0045"}
    assert {link["to_id"] for link in links} == {"mw:54148", "mw:82608"}
    assert all(link["scope"] == "control" for link in links)
    assert "sentence_iast" not in aol.columns("links.tsv")


def test_wrong_homonym_is_rejected(state):
    links = copy.deepcopy(state["links"])
    row = next(link for link in links if link["from_id"] == "occ:karaya-xviii")
    row["to_id"] = "mw:54683"
    row["link_id"] = aol.make_link_id(row["scope"], row["link_type"], row["from_id"], row["to_id"])
    with pytest.raises(ValueError, match="homonym"):
        aol.validate_links(links, state["candidates"], state["occurrences"],
                           state["entries"], aol.input_hashes(), set(state["lessons"]))


@pytest.mark.parametrize("basis", ["topic", "frequency", "topic;frequency"])
def test_topic_or_frequency_alone_is_not_a_confirmed_basis(basis):
    link = {"link_id": "lk-" + "0" * 12, "basis": basis,
            "status": "confirmed", "link_type": "occurrence_to_mw_entry"}
    with pytest.raises(ValueError, match="basis"):
        aol.assert_link_basis(link)


def test_confirmed_mw_entry_basis_needs_homonym_and_locus():
    link = {"link_id": "lk-" + "0" * 12, "basis": "form;locus",
            "status": "confirmed", "link_type": "occurrence_to_mw_entry"}
    with pytest.raises(ValueError, match="homonym"):
        aol.assert_link_basis(link)
    good = dict(link, basis="form;locus;homonym")
    aol.assert_link_basis(good)


def test_changed_source_hash_is_rejected(state):
    link = copy.deepcopy(state["links"][0])
    link["source_sha256"] = "0" * 64
    with pytest.raises(ValueError, match="source"):
        aol.assert_link_source(link, aol.input_hashes())


def test_duplicate_candidate_id_is_rejected(state):
    rows = list(state["candidates"]) + [dict(state["candidates"][0])]
    with pytest.raises(ValueError, match="duplicate candidate_id"):
        aol.validate_candidates(rows, set(state["lessons"]))


def test_same_token_at_different_loci_stays_distinct(state):
    rows = [c for c in state["candidates"]
            if c["lesson"] == "XVIII" and c["token_iast"] == "kārayet"]
    assert len(rows) == 5
    assert len({row["candidate_id"] for row in rows}) == 5
    assert len({row["locus"] for row in rows}) == 5


def test_exclusions_are_measured_and_visible(state):
    candidates = state["candidates"]
    assert sum(c["selection_state"] == "control_repeat" for c in candidates) == 1
    assert sum(c["selection_state"] == "invalid_locus" for c in candidates) == 3
    assert sum(c["selection_state"] == "open" for c in candidates) == 260
    coverage = {row["lesson"]: row for row in state["coverage"]}
    assert coverage["XVIII"]["dcs_candidates"] == 40
    assert coverage["XVIII"]["eligible_candidates"] == 38
    assert coverage["XVIII"]["control_links"] == 1
    assert coverage["XXX"]["dcs_candidates"] == 40
    assert coverage["XXX"]["eligible_candidates"] == 40
    assert coverage["XXX"]["unique_tokens"] == 9
    assert coverage["XXX"]["control_links"] == 1
    assert coverage["XXXI"]["dcs_candidates"] == 44
    assert coverage["XXXIV"]["dcs_candidates"] == 32


def test_layer_slice_counts_after_pr2_xxx_lemma_addition():
    # pre-PR2 snapshot was XXX 0/0/0; PR2 adds 5 lemmas and 40 candidate rows only.
    counts = aol.slice_counts()
    assert counts["XVIII"] == {"lemmas_selected": 5, "example_candidates": 40, "corpus_layer": 5}
    assert counts["XXX"] == {"lemmas_selected": 5, "example_candidates": 40, "corpus_layer": 0}
