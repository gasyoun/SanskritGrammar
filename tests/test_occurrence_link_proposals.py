"""Proposal-level tests for occurrences -> MW entry (PR 4, #1342).

These links are candidates only. Native MW verification is skipped without the
csl-orig sibling clone, exactly like the H8814 native check.
"""
from __future__ import annotations

import copy
import hashlib
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import audit_occurrence_links as aol  # noqa: E402
import build_occurrence_link_proposals as b  # noqa: E402


def test_proposals_gate_is_current():
    assert b.main(["--check"]) == 0


def test_24_samples_have_one_candidate_proposal_each():
    header, rows = aol.read_tsv(b.LINKS)
    assert header == b.LINK_COLUMNS
    assert len(rows) == 24
    assert len({r["sample_id"] for r in rows}) == 24
    assert len({r["candidate_id"] for r in rows}) == 24
    sample_ids = {r["sample_id"] for r in aol.read_tsv(b.SAMPLES)[1]}
    assert {r["sample_id"] for r in rows} == sample_ids
    assert {r["status"] for r in rows} == {"candidate"}
    assert {r["verifier"] for r in rows} == {"UNKNOWN"}


def test_no_proposal_is_confirmed_and_counts_are_honest():
    _header, rows = aol.read_tsv(b.LINKS)
    assert all(r["status"] != "confirmed" for r in rows)
    assert len({r["mw_L"] for r in rows}) == 9
    assert len({r["mw_headword_slp1"] for r in rows}) == 9
    assert sum(r["relation_kind"] == "exception" for r in rows) == 2
    assert {r["lemma_iast"] for r in rows if r["relation_kind"] == "exception"} == {"pūray"}
    assert sum(r["lemma_iast"] == "pūray" for r in rows) == 2


def test_known_homonym_targets_not_the_neighbour():
    _header, rows = aol.read_tsv(b.LINKS)
    k = next(r for r in rows if r["lemma_iast"] == "kāray")
    assert k["mw_L"] == "54148" and k["mw_hom"] == "1"
    assert k["mw_L"] not in {"54683", "54684"}
    d = next(r for r in rows if r["lemma_iast"] == "dā" and r["lesson"] == "XXX")
    assert d["mw_L"] == "91212" and d["mw_hom"] == "1"


def test_proposal_basis_codes_are_valid_for_a_candidate():
    _header, rows = aol.read_tsv(b.LINKS)
    for row in rows:
        link = {"link_id": "lk-" + "0" * 12, "basis": row["basis"],
                "status": row["status"], "link_type": "occurrence_to_mw_entry"}
        aol.assert_link_basis(link)


def test_summary_source_hashes_match_current_files():
    _h, _rows = aol.read_tsv(b.LINKS)
    import json

    summary = json.loads(b.SUMMARY.read_text(encoding="utf-8"))
    assert summary["proposals"] == 24 and summary["confirmed"] == 0 and summary["status"] == "candidate"
    assert summary["sample_sha256"] == hashlib.sha256(b.SAMPLES.read_bytes()).hexdigest()
    assert summary["targets_sha256"] == hashlib.sha256(b.TARGETS.read_bytes()).hexdigest()


def test_native_mw_targets_are_verified_when_csl_orig_present():
    native = REPO.parent / "csl-orig" / "v02" / "mw" / "mw.txt"
    if not native.exists():
        pytest.skip("csl-orig sibling clone not present")
    targets = b.read_targets()
    b.verify_targets(targets, native)
    wrong = copy.deepcopy(targets)
    for t in wrong:
        if t["lemma_iast"] == "kāray":
            t["mw_L"], t["mw_hom"] = "54683", "2"
    with pytest.raises(ValueError, match="homonym|headword|pc"):
        b.verify_targets(wrong, native)
