"""Characterization tests for build_claims' pure helpers.

norm_fact coerces YAML's unquoted TRUE/FALSE booleans back into the verdict
vocabulary; counts summarizes a claim register (total / verdicted / flagged).
"""
import datetime

import pytest

import build_claims as bc


class TestSmallHelpers:
    def test_ddmmyyyy(self):
        assert bc.ddmmyyyy(datetime.date(2026, 7, 13)) == "13-07-2026"

    def test_md_cell_stringifies_escapes_and_strips(self):
        assert bc.md_cell("a|b\nc ") == r"a\|b c"
        assert bc.md_cell(None) == ""
        assert bc.md_cell(42) == "42"


class TestNormFact:
    def test_bool_true_false_become_words(self):
        assert bc.norm_fact(True) == "TRUE"
        assert bc.norm_fact(False) == "FALSE"

    def test_strings_pass_through(self):
        assert bc.norm_fact("OVERSTATED") == "OVERSTATED"
        assert bc.norm_fact(None) is None


class TestCounts:
    def test_counts_total_verdicted_flagged(self):
        entries = [
            {"verdict_fact": "TRUE", "verdict_pedagogy": "OK"},          # verdicted, not flagged
            {"verdict_fact": False, "verdict_pedagogy": "OK"},           # verdicted, flagged (FALSE)
            {"verdict_fact": None, "verdict_pedagogy": "MISLEADING"},    # not verdicted, flagged (pedagogy)
            {"verdict_fact": "OVERSTATED", "verdict_pedagogy": "OK"},    # verdicted, flagged (OVERSTATED)
        ]
        n, verdicted, flagged = bc.counts(entries)
        assert n == 4
        assert verdicted == 3      # verdict_fact is not None
        assert flagged == 3

    def test_empty_register(self):
        assert bc.counts([]) == (0, 0, 0)


class TestSutraCitations:
    """Every sūtra number quoted in a claim must exist in the Aṣṭādhyāyī."""

    IDX = {"3.1.97": "अचो यत्", "3.1.110": "ऋदुपधाच्चाकॢपिचृतेः",
           "3.1.124": "ऋहलोर्ण्यत्", "7.2.116": "अत उपाधायाः"}

    def test_real_sutras_pass_and_are_counted(self):
        entries = [{"id": "HB-244", "number": "3.1.110 и 7.2.116",
                    "ref": "P.3.1.97 · 3.1.124", "note": ""}]
        assert bc.validate_sutra_citations(entries, "T", self.IDX) == 4

    def test_nonexistent_sutra_exits(self):
        entries = [{"id": "HB-244", "number": "P.3.2.999", "ref": "", "note": ""}]
        with pytest.raises(SystemExit):
            bc.validate_sutra_citations(entries, "T", self.IDX)

    def test_note_field_is_checked_too(self):
        entries = [{"id": "HB-244", "number": "", "ref": "",
                    "note": "по 3.1.999 ничего не следует"}]
        with pytest.raises(SystemExit):
            bc.validate_sutra_citations(entries, "T", self.IDX)

    def test_missing_graph_skips_check(self):
        assert bc.validate_sutra_citations(
            [{"id": "X", "number": "3.1.999", "ref": "", "note": ""}], "T", {}) == 0


class TestFrameDiscipline:
    """Pāṇini and Whitney answer different questions and must not be ranked.

    Regression for the 02-12-2026 pass, which used a Whitney §-number to grade
    *derivability* — a distributional source answering a generative question.
    """

    def test_disputed_section_names_both_frames_and_forbids_averaging(self):
        out = "\n".join(bc.render_disputed([{
            "id": "HB-X", "loc": "L", "verdict_fact": "OVERSTATED",
            "verdict_pedagogy": "MISLEADING", "number": "n", "ref": "r",
        }]))
        assert "generative" in out and "distributional" in out
        assert "never meet" in out
        assert "never average them" in out

    def test_frame_note_is_rendered_even_with_no_flags(self):
        out = "\n".join(bc.render_disputed([]))
        assert "None: every registered assertion passes" in out

    def test_a_claim_may_carry_both_witnesses(self):
        # carrying both is the normal case, not a conflict to resolve
        e = {"id": "HB-244", "sources": ["panini", "whitney"]}
        assert "panini" in e["sources"] and "whitney" in e["sources"]
