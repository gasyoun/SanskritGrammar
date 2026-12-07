"""Characterization tests for build_errata's pure helpers + the load_book merge.

load_book is the load-bearing bit: it dedupes errata entries, unions their
`found_by` credits, keeps the earliest `date_added`, and sorts by page then
line-ref. These tests pin that behavior against a synthetic errata.yml fixture.
"""
import datetime
from pathlib import Path

import pytest

import build_errata as be


class TestSmallHelpers:
    def test_ddmmyyyy(self):
        assert be.ddmmyyyy(datetime.date(2026, 7, 13)) == "13-07-2026"

    def test_as_list(self):
        assert be.as_list(None) == []
        assert be.as_list("x") == ["x"]
        assert be.as_list([1, 2]) == [1, 2]

    def test_md_cell_escapes_pipes_and_newlines(self):
        assert be.md_cell("a|b\nc") == r"a\|b c"
        assert be.md_cell(None) == ""

    def test_dedup_key_stringifies_and_strips(self):
        e = {"page": 5, "line": " 8 сн. ", "read": "x", "instead": "y"}
        assert be.dedup_key(e) == ("5", "8 сн.", "x", "y", "erratum", "print", "")

    def test_dedup_key_tier_disambiguates_same_page_line_text(self):
        e1 = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y"}
        e2 = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y", "tier": "retraction"}
        assert be.dedup_key(e1) != be.dedup_key(e2)

    def test_dedup_key_kind_disambiguates(self):
        e1 = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y"}
        e2 = {**e1, "kind": "digitization"}
        assert be.dedup_key(e1) != be.dedup_key(e2)

    def test_dedup_key_locus_disambiguates_two_digitization_rows(self):
        """Two digitization fixes share an empty (page, line) and can share the
        same read/instead — only `locus` tells them apart. Without it they merged
        into one row (the занятие-30 / занятие-5 collision, H1795)."""
        base = {"page": "", "line": "", "read": "II.", "instead": "II",
                "kind": "digitization"}
        a = {**base, "locus": "file.mdx:7789"}
        b = {**base, "locus": "file.mdx:1113"}
        assert be.dedup_key(a) != be.dedup_key(b)


class TestChecksum:
    def test_deterministic_over_content_fields(self):
        e = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y"}
        assert be.checksum(e) == be.checksum(dict(e))

    def test_changes_when_content_changes(self):
        e1 = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y"}
        e2 = {"page": 5, "line": "8 сн.", "read": "x2", "instead": "y"}
        assert be.checksum(e1) != be.checksum(e2)

    def test_absent_locus_leaves_existing_checksums_untouched(self):
        """`locus` joins the payload only when set, so every print-errata row
        already published keeps its checksum byte-for-byte."""
        e = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y"}
        assert be.checksum(e) == be.checksum({**e, "locus": ""})
        assert be.checksum(e) == be.checksum({**e, "locus": None})

    def test_locus_distinguishes_otherwise_identical_rows(self):
        e = {"page": "", "line": "", "read": "II.", "instead": "II"}
        assert be.checksum({**e, "locus": "a:1"}) != be.checksum({**e, "locus": "b:2"})

    def test_length(self):
        e = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y"}
        assert len(be.checksum(e)) == be.CHECKSUM_LEN


class TestBookSlugYear:
    def test_splits_camelcase_and_trailing_year(self):
        assert be.book_slug_year("BuhlerLeitfaden_1923") == ("buhler-leitfaden", "1923")

    def test_single_word_name(self):
        assert be.book_slug_year("GasunsDhatu_2014") == ("gasuns-dhatu", "2014")

    def test_no_trailing_year_falls_back(self):
        assert be.book_slug_year("NoYearHere") == ("noyearhere", "")


class TestAssignTiers:
    def _entry(self, **kw):
        base = {"page": 5, "line": "8 сн.", "read": "x", "instead": "y",
                "found_by": [], "date_added": "2026-01-01", "fixed_in": None, "note": None,
                "tier": "erratum", "revises": None, "reason": None}
        base.update(kw)
        return base

    def test_erratum_gets_fresh_sequential_id_per_page(self):
        entries = [self._entry(page=5, line="8 сн."), self._entry(page=5, line="9 сн."),
                   self._entry(page=6, line="1 св.")]
        be.assign_tiers(entries, "TestBook_2020")
        assert [e["id"] for e in entries] == [
            "test-book-2020.5.1", "test-book-2020.5.2", "test-book-2020.6.1"]

    def test_checksum_and_date_populated(self):
        entries = [self._entry()]
        be.assign_tiers(entries, "TestBook_2020")
        assert entries[0]["checksum"] == be.checksum(entries[0])
        assert entries[0]["date"] == "2026-01-01"

    def test_revision_id_gains_v2_suffix(self):
        base = self._entry(page=5, line="8 сн.")
        be.assign_tiers([base], "TestBook_2020")  # look up the base id first, as an editor would
        rev = self._entry(page=5, line="9 сн.", tier="revision", revises=base["id"])
        be.assign_tiers([base, rev], "TestBook_2020")
        assert rev["id"] == f"{base['id']}.v2"

    def test_revision_chain_increments_version(self):
        base = self._entry(page=5, line="8 сн.")
        be.assign_tiers([base], "TestBook_2020")
        rev1 = self._entry(page=5, line="9 сн.", tier="revision", revises=base["id"])
        rev2 = self._entry(page=5, line="10 сн.", tier="revision", revises=base["id"])
        entries = [base, rev1, rev2]
        be.assign_tiers(entries, "TestBook_2020")
        assert rev1["id"] == f"{base['id']}.v2"
        assert rev2["id"] == f"{base['id']}.v3"

    def test_revision_without_revises_exits(self):
        entries = [self._entry(tier="revision")]
        with pytest.raises(SystemExit):
            be.assign_tiers(entries, "TestBook_2020")

    def test_revision_with_unknown_revises_exits(self):
        entries = [self._entry(tier="revision", revises="nope-2020.1.1")]
        with pytest.raises(SystemExit):
            be.assign_tiers(entries, "TestBook_2020")

    def test_retraction_without_reason_exits(self):
        entries = [self._entry(tier="retraction")]
        with pytest.raises(SystemExit):
            be.assign_tiers(entries, "TestBook_2020")

    def test_retraction_with_reason_gets_fresh_id(self):
        entries = [self._entry(tier="retraction", reason="withdrawn")]
        be.assign_tiers(entries, "TestBook_2020")
        assert entries[0]["id"] == "test-book-2020.5.1"

    def test_unknown_tier_exits(self):
        entries = [self._entry(tier="nonsense")]
        with pytest.raises(SystemExit):
            be.assign_tiers(entries, "TestBook_2020")


class TestLineSortKey:
    def test_from_top_sorts_before_from_bottom(self):
        # 'св.' (from top) -> group 0; 'сн.' (from bottom) -> group 1.
        assert be.line_sort_key("13 св.")[0] == 0
        assert be.line_sort_key("8 сн.")[0] == 1

    def test_uses_first_number(self):
        assert be.line_sort_key("14, 12 сн.") == (1, 14)

    def test_empty_and_none_are_zero_from_bottom(self):
        assert be.line_sort_key("") == (1, 0)
        assert be.line_sort_key(None) == (1, 0)

    def test_lesson_locator_sorts_by_lesson_then_line(self):
        # A per-lesson row ('Урок XXX / mdx line 4207') is its own kind: lesson in
        # Roman order first, then the mdx line, so rows read in book order instead
        # of clustering every 'Урок …' row under page 0.
        assert be.line_sort_key("Урок XXX / mdx line 4207") == (0, 30, 4207)
        assert be.line_sort_key("Урок XXXI / mdx line 4457") == (0, 31, 4457)
        assert be.line_sort_key("Урок V / mdx line 900") == (0, 5, 900)
        # lesson rows before page rows, and both keys start with an int so the
        # tuple comparison never mixes int with str
        assert be.line_sort_key("Урок I / mdx line 10") < be.line_sort_key("1 сн.")


class TestLoadBook:
    def _write(self, tmp_path, body):
        p = tmp_path / "errata.yml"
        p.write_text(body, encoding="utf-8")
        return p

    def test_duplicate_entries_merge(self, tmp_path):
        yml = (
            "work: TestBook\n"
            "entries:\n"
            '  - {page: 5, line: "8 сн.", read: "x", instead: "y", found_by: MG, date_added: "2026-01-02"}\n'
            '  - {page: 5, line: "8 сн.", read: "x", instead: "y", found_by: AB, date_added: "2026-01-01"}\n'
        )
        work, entries = be.load_book(self._write(tmp_path, yml))
        assert work == "TestBook"
        assert len(entries) == 1
        e = entries[0]
        # found_by unioned in first-seen order; earliest date_added wins.
        assert e["found_by"] == ["MG", "AB"]
        assert e["date_added"] == "2026-01-01"

    def test_entries_sorted_by_page(self, tmp_path):
        yml = (
            "work: TestBook\n"
            "entries:\n"
            '  - {page: 5, line: "8 сн.", read: "x", instead: "y", found_by: MG}\n'
            '  - {page: 3, line: "2 св.", read: "p", instead: "q", found_by: CD}\n'
        )
        _, entries = be.load_book(self._write(tmp_path, yml))
        assert [e["page"] for e in entries] == [3, 5]

    def test_empty_file_yields_no_entries(self, tmp_path):
        work, entries = be.load_book(self._write(tmp_path, ""))
        # work defaults to the yml's parent dir name; entries empty.
        assert entries == []


class TestChangelogVersions:
    def test_maps_version_to_date(self, tmp_path):
        cl = tmp_path / "CHANGELOG.md"
        cl.write_text("## [1.2.0] - 2026-03-01\n## [1.1.0] - 2026-02-01\n## [Unreleased]\n", encoding="utf-8")
        vs = be.changelog_versions(cl)
        assert vs["1.2.0"] == "2026-03-01"
        assert vs["1.1.0"] == "2026-02-01"
        assert vs["Unreleased"] == ""

    def test_missing_file_returns_empty(self, tmp_path):
        assert be.changelog_versions(tmp_path / "nope.md") == {}


class TestSutraCitations:
    """A row that argues from `panini` must name a sūtra that exists.

    Regression for the 02-12-2026 pass, which cited P.3.2.187 for `kt` (that
    sūtra is ñītaḥ ktaḥ) and 3.1.96 for two different rules, because nothing
    checked the numbers.
    """

    IDX = {"3.1.96": "तव्यत्तव्यानीयरः", "3.1.124": "ऋहलोर्ण्यत्",
           "8.2.31": "हो ढः", "8.4.1": "रषाभ्यां नो णः समानपदे"}

    def _e(self, ev):
        return [{"page": 0, "line": "Урок XXX / mdx line 4263", "evidence": ev}]

    def test_real_sutras_pass(self):
        n = be.validate_sutra_citations(
            self._e(["panini: 3.1.124 и 8.2.31, ср. P.8.4.1"]), "T", self.IDX)
        assert n == 3

    def test_nonexistent_sutra_exits(self):
        with pytest.raises(SystemExit):
            be.validate_sutra_citations(self._e(["panini: см. 3.1.999"]), "T", self.IDX)

    def test_impossible_pada_is_not_a_citation(self):
        # 3.9.99 is not sūtra-shaped at all (pāda 9 does not exist), so it is
        # prose, not a citation — it must not trip the validator.
        assert be.validate_sutra_citations(self._e(["3.9.99"]), "T", self.IDX) == 0

    def test_missing_graph_skips_check(self):
        assert be.validate_sutra_citations(self._e(["3.1.999"]), "T", {}) == 0

    def test_evidence_order_labels_frames_it_does_not_rank_them(self):
        # `panini` sorts first only because a Bühler row is argued in the
        # generative frame; that is a display label, not a rank. The two frames
        # answer different questions and never meet, so relative position must
        # not be read as precedence: both sources stay present and no source is
        # dropped, and the order is a permutation-free total listing.
        assert be.EVIDENCE_ORDER[0] == "panini"
        assert "whitney" in be.EVIDENCE_ORDER
        assert len(set(be.EVIDENCE_ORDER)) == len(be.EVIDENCE_ORDER)
        # The rendered note in the builder must say so in words, not just ordering.
        src = Path(be.__file__).read_text(encoding="utf-8")
        assert "Rank them and you lose whichever" in src


def test_disputed_predicate_matches_build_claims():
    """The errata page says 'N rows there' — N must equal the section it links to."""
    import build_claims as bc
    assert be.DISPUTED_FACT_VERDICTS == bc.DISPUTED_FACT_VERDICTS
    assert be.DISPUTED_PEDAGOGY_VERDICTS == bc.DISPUTED_PEDAGOGY_VERDICTS


# --- Rendered-page link safety ------------------------------------------------
# The site runs `onBrokenLinks: 'throw'`, and only `*.mdx` becomes a route
# (src/discovery.mjs). A relative link from a generated ERRATA.mdx to
# `claims.yml` or `CLAIMS_VERIFIED.md` therefore resolves to a URL no route
# serves and fails `npm run build`. That shipped once (929dc55): the pointer
# paragraph was unconditional, so the three books with `errata.yml` but no
# `claims.yml` (GasunsDhatu_2014, KnauerFrazy_1908, TolchelnikovTalmud_2026)
# linked to files that do not exist there. `npm run test:site` + `typecheck`
# passed, and CI never builds the site for a docs-only change — so the breakage
# was green in CI and red on every local build. These tests pin the two halves
# of the fix: the paragraph is conditional, and its targets are absolute.

_ROW = {"page": 0, "line": "1 св.", "read": "a", "instead": "b", "tier": "erratum",
        "found_by": ["test"], "id": "t.0.1", "date_added": "2026-01-01",
        "checksum": "000000000000"}


def _render(book_dir):
    md, *_ = be.render_book("T", [_ROW], {}, book_dir)
    return md


def test_claims_pointer_absent_when_book_has_no_claims_register():
    """A book with errata but no claims.yml must not link to one."""
    md = _render("GasunsDhatu_2014")
    assert "Disputed assertions" not in md
    assert "](claims.yml)" not in md
    assert "](CLAIMS_VERIFIED.md)" not in md


def test_claims_pointer_present_and_absolute_when_register_exists():
    """A book that has both files links to them, and to GitHub — not in-site."""
    md = _render("BuhlerLeitfaden_1923")
    assert "Disputed assertions" in md
    assert "](claims.yml)" not in md
    assert "](CLAIMS_VERIFIED.md)" not in md
    assert "(https://github.com/gasyoun/SanskritGrammar/blob/main/" in md


def test_no_relative_link_to_a_claims_file():
    """Guard the class, not just today's two offenders.

    A relative link to `claims.yml` / `CLAIMS_VERIFIED.md` is always wrong:
    neither is a route, and neither is served from the book dir. (`errata.yml`
    is emitted for every book and is left alone; it is a separate question from
    the bug this pins.) Every book with an errata.yml must either link to its
    claims register via an absolute URL or not link to one at all.
    """
    import re
    offenders = []
    for book in sorted(p.parent.name for p in be.ROOT.glob("*/errata.yml")):
        md = _render(book)
        for target in re.findall(r"\]\(([^)\s]+)\)", md):
            if target.startswith(("http://", "https://", "#")):
                continue
            if target.endswith(("claims.yml", "CLAIMS_VERIFIED.md")):
                offenders.append(f"{book}: {target}")
    assert not offenders, (
        "relative link to a claims file would fail onBrokenLinks: 'throw': "
        + ", ".join(offenders))
