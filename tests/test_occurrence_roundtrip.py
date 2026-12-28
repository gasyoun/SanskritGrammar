"""Tests for the occurrence -> MW-L entry -> source pilot (H8814).

The committed page is generated; these tests pin the data contract and the
round-trip anchors. The native csl-orig re-check runs when the sibling repo is
present and skips otherwise, so CI on a bare clone stays offline.
"""
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import check_occurrence_roundtrip as chk  # noqa: E402
from render_occurrence_roundtrip import render  # noqa: E402


def test_data_contract_and_round_trip_anchors():
    entries, occurrences, page = chk.load()
    chk.check_data(entries, occurrences)
    chk.check_page(page, entries, occurrences)


def test_generated_page_is_current():
    _entries, _occurrences, page = chk.load()
    assert render() == page, (
        "occurrence_roundtrip.mdx is stale; run "
        "python scripts/render_occurrence_roundtrip.py"
    )


def test_native_mw_identity_when_sibling_present():
    native = REPO.parent / "csl-orig" / "v02" / "mw" / "mw.txt"
    if not native.exists():
        pytest.skip("csl-orig sibling repo not present")
    entries, _occurrences, _page = chk.load()
    chk.check_native(entries, native)


def test_taptum_wrong_homonym_is_rejected():
    entries, occurrences, _page = chk.load()
    selected = next(entry for entry in entries if entry["mw_L"] == "82608")
    wrong = next(entry for entry in entries if entry["mw_L"] == "82606")
    selected["role"], wrong["role"] = wrong["role"], selected["role"]
    next(occ for occ in occurrences if occ["occurrence_id"] == "taptum-c0045")["mw_L"] = "82606"
    with pytest.raises(AssertionError, match="taptum must select MW L 82608"):
        chk.check_data(entries, occurrences)


def test_karaya_wrong_homonym_is_rejected():
    entries, occurrences, _page = chk.load()
    selected = next(entry for entry in entries if entry["mw_L"] == "54148")
    wrong = next(entry for entry in entries if entry["mw_L"] == "54683")
    selected["role"], wrong["role"] = wrong["role"], selected["role"]
    next(occ for occ in occurrences if occ["occurrence_id"] == "karaya-xviii")["mw_L"] = "54683"
    with pytest.raises(AssertionError, match="karaya must select MW L 54148"):
        chk.check_data(entries, occurrences)
