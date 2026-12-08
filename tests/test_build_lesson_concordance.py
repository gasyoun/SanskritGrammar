"""Characterization tests for build_lesson_concordance's new helpers (F3–F5).

Pins three things that are easy to break silently:

* ``sec_label`` — a single § must read «§ 164», not «§§ 164». The double-§
  leaked into every single-section locus before 02-12-2026 and is invisible in
  a browser, so only a test keeps it fixed.
* ``validate_anchors`` — an anchor whose ``first_words`` does not sit on its
  declared line must fail the build. The failure mode it guards against is a
  dead ``#:~:text=`` link that silently lands the reader at the top of the
  book instead of the section.
* ``locus_page`` for the three prefixes that gained backlinks — ``whitney-sec``
  must resolve to ``whitney-<roman>`` (the key build_whitney.py writes into the
  chapter page), and ``zalizniak-1975`` / ``zalizniak-2004`` / ``apte`` must
  resolve to their own page keys rather than ``None``.
"""
import pytest

import build_lesson_concordance as blc


class TestSecLabel:
    def test_single_section_gets_one_section_sign(self):
        assert blc.sec_label("164") == "§ 164"

    def test_range_gets_double_section_sign_and_en_dash(self):
        assert blc.sec_label("968-972") == "§§ 968–972"

    def test_range_is_not_rendered_with_hyphen(self):
        assert "-" not in blc.sec_label("962-965")


class TestLocusPage:
    @pytest.mark.parametrize(
        "sec,expected",
        [
            ("968", "whitney-XIII"),
            ("962", "whitney-XIII"),
            ("951", "whitney-XIII"),
            ("950", "whitney-XII"),
            ("1", "whitney-I"),
            ("18", "whitney-I"),
            ("19", "whitney-II"),
            ("98", "whitney-III"),
        ],
    )
    def test_whitney_section_maps_to_chapter_page(self, sec, expected):
        assert blc.locus_page("whitney-sec", sec) == expected

    def test_whitney_range_uses_the_lower_bound(self):
        assert blc.locus_page("whitney-sec", "968-972") == "whitney-XIII"

    def test_chapter_boundary_sections_do_not_bleed(self):
        """The gerundive §962–965 must not fall into Chapter XII's tail."""
        for sec in ("962", "963", "964", "965"):
            assert blc.locus_page("whitney-sec", sec) == "whitney-XIII"

    def test_zalizniak_prefixes_are_their_own_pages(self):
        assert blc.locus_page("zalizniak-1975", "pos-2") == "zalizniak-1975"
        assert blc.locus_page("zalizniak-2004", "infinitiv") == "zalizniak-2004"

    def test_apte_is_its_own_page(self):
        assert blc.locus_page("apte", "172") == "apte"


class TestValidateAnchors:
    """The validator must refuse a registry whose line numbers drifted."""

    @staticmethod
    def _write(tmp_path, lines, rows):
        mdx = tmp_path / "book.mdx"
        mdx.write_text("\n".join(lines), encoding="utf-8")
        tsv = tmp_path / "ANCHORS.tsv"
        tsv.write_text(
            "id\tline\tfirst_words\ttitle_ru\tkind\n"
            + "".join(f"{r}\n" for r in rows),
            encoding="utf-8",
        )
        return mdx, tsv

    def _registry(self, tmp_path, mdx, tsv):
        return {
            "probe": {
                "tsv": str(tsv),
                "mdx": str(mdx),
                "page": "Probe/book",
            }
        }

    def test_matching_line_passes(self, tmp_path, monkeypatch):
        mdx, tsv = self._write(
            tmp_path,
            ["# Title", "", "Some words here", "More words"],
            ["a\t3\tSome words here\tЗаголовок\tsection"],
        )
        monkeypatch.setattr(blc, "ANCHOR_REGISTRIES", self._registry(tmp_path, mdx, tsv))
        monkeypatch.setattr(blc, "_ANCHORS", None)
        assert blc.validate_anchors() == 1

    def test_drifted_line_fails_the_build(self, tmp_path, monkeypatch):
        mdx, tsv = self._write(
            tmp_path,
            ["# Title", "", "Some words here", "More words"],
            # anchor claims line 4 but the phrase sits on line 3
            ["a\t4\tSome words here\tЗаголовок\tsection"],
        )
        monkeypatch.setattr(blc, "ANCHOR_REGISTRIES", self._registry(tmp_path, mdx, tsv))
        monkeypatch.setattr(blc, "_ANCHORS", None)
        with pytest.raises(SystemExit) as exc:
            blc.validate_anchors()
        assert "ANCHOR-FAIL" in str(exc.value.code)

    def test_markdown_wrappers_do_not_hide_the_phrase(self, tmp_path, monkeypatch):
        """The mdx line carries <u>/*/` noise; the registry stores the bare phrase."""
        mdx, tsv = self._write(
            tmp_path,
            ["# Title", "", "**Some <u>words</u> here**"],
            ["a\t3\tSome words here\tЗаголовок\tsection"],
        )
        monkeypatch.setattr(blc, "ANCHOR_REGISTRIES", self._registry(tmp_path, mdx, tsv))
        monkeypatch.setattr(blc, "_ANCHORS", None)
        assert blc.validate_anchors() == 1

    def test_duplicate_id_is_refused(self, tmp_path, monkeypatch):
        mdx, tsv = self._write(
            tmp_path,
            ["# Title", "", "Some words here", "Some words here"],
            [
                "a\t3\tSome words here\tЗаголовок\tsection",
                "a\t4\tSome words here\tДругой\tsection",
            ],
        )
        monkeypatch.setattr(blc, "ANCHOR_REGISTRIES", self._registry(tmp_path, mdx, tsv))
        monkeypatch.setattr(blc, "_ANCHORS", None)
        with pytest.raises(SystemExit) as exc:
            blc.load_anchors()
        assert "ANCHOR-FAIL" in str(exc.value.code)
