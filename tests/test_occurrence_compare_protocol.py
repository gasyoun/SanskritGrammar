"""Design-only tests for the acl-uplift headline-vs-context comparison protocol."""
from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import occurrence_compare_mde as mde  # noqa: E402

PROTOCOL = REPO / "LessonConcordance" / "occurrence_links" / "ACL_UPLIFT_PROTOCOL_2026-12-31.md"


def test_exact_mcnemar_small_values():
    assert mde.mcnemar_p(0, 0) == 1.0
    # b=10, c=0 -> two-sided exact p = 2 * 0.5**10
    assert abs(mde.mcnemar_p(10, 0) - 2 * 0.5 ** 10) < 1e-12
    assert mde.mcnemar_p(5, 5) == 1.0


def test_documented_mde_table_is_reproducible():
    assert mde.min_detectable(96, 0.20) == 0.14
    assert mde.min_detectable(192, 0.20) == 0.10
    assert mde.min_detectable(96, 0.30) == 0.17


def test_protocol_states_design_only_and_excludes_pilot_and_controls():
    text = PROTOCOL.read_text(encoding="utf-8")
    for anchor in ("NOT_RUN", "H8814", "24", "McNemar", "Wilson", "MDE",
                   "произведение", "производная цитата", "контроли", "не входят"):
        assert anchor in text
    assert "preregistered" in text.lower()
    assert "14" in text and "96" in text
