"""GitHub Markdown navigation only. No corpus, publication or acceptance job."""
import unittest

from buhler_crosslinks import (
    anchor, lesson_link, resolve, reverse_index_md, scan, source_link,
)
from ru_concordance_render import render_lesson


def example(ru=(), ext=()):
    return {
        "lesson": "XXXI", "title": "Числительные", "mdx_locus": "строка 4331",
        "claims": [], "topic_count": 1, "lemma_count": 0,
        "rule_inventory": [{
            "key": "numerals", "title": "Числительные", "buhler_locus": "§ 1",
            "verdict": "HOLD", "ru": list(ru), "ext": list(ext), "deltas": [], "notes": "",
        }],
        "ext_loci": {"whitney-sec": [r["locus"] for r in ext]} if ext else {},
        "corpus_layer": [], "sentences": 0, "sentence_ids": [], "matches_per_book": {},
        "reuse_clusters": [], "provenance": {}, "best_containment": 0,
    }


class TestBuhlerCrosslinks(unittest.TestCase):
    def test_heading_not_earlier_prose(self):
        lines = ["см. § 42", "#### § 42. Сандхи {#s42}", "ср. § 42"]
        self.assertEqual(scan("zalizniak-1978-sec", lines), {"42": 2})
        self.assertEqual(scan("frish", ["<L>23<pc>034<k1>a", "<L>24<pc>034<k1>b"]), {"pc-34": 1})
        with self.assertRaises(ValueError):
            scan("knauer-fraza", ["## Nr. 8", "## Nr. 8"])

    def test_nonexistent_or_broken_is_never_a_link(self):
        for key in ("unknown:1", "whitney-sec:9999", "whitney-sec:20-5", "frish:pc-0"):
            self.assertNotIn("](", source_link(key))
        self.assertNotIn("](", source_link("apte:19", status="BROKEN"))

    def test_range_and_unnumbered_books(self):
        self.assertRegex(resolve("whitney-sec:475-476")[0], r"/[a-f0-9]{40}/WhitneyGrammar_1889/06_Numerals\.mdx\?plain=1#L13-L17$")
        self.assertIn("plain=1#L251", source_link("zalizniak-2004:chislitelnye"))
        self.assertIn("%20", source_link("zalizniak-1975:pos-2"))
        self.assertIn("plain=1#L111", source_link("zalizniak-1975:pos-2"))
        self.assertIn("Chapter_III#218", source_link("whitney-sec:218-219"))

    def test_large_dictionary_does_not_open_suppressed_github_preview(self):
        link = source_link("frish:pc-34")
        self.assertIn("raw.githubusercontent.com", link)
        self.assertIn("fri.txt#:~:text=%3Cpc%3E034%3Ck1%3E", link)

    def test_both_directions_and_status_preservation(self):
        key = "zalizniak-2004:chislitelnye"
        lessons = ["I", "II", "III", "IV", "V", "VI", "XXXI"]
        row = dict(locus=key, label="Конспект", status="UNKNOWN", confidence=0.9,
                   lessons=lessons, spot="Числительные")
        ext = dict(row, locus="whitney-sec:526", label="Уитни", status="EXTERNAL")
        reverse = {key: lessons}
        reader, evidence = render_lesson(example([row, row], [ext]), reverse)
        self.assertIn("⚠️ unknown | 0.9", reader)
        self.assertIn("HOLD", reader)
        self.assertEqual(reader.count(f'name="{anchor(key)}"'), 1)
        self.assertIn(source_link(key), reader)
        self.assertIn(source_link(key), evidence)
        self.assertIn(source_link(ext["locus"]), evidence)
        self.assertIn("](RU_CONCORDANCE_XXXI_EVIDENCE.md)", reader)
        self.assertIn("](RU_CONCORDANCE_XXXI.md)", evidence)
        self.assertIn("BOOK_TO_BUHLER.md#" + anchor(key), reader)
        index = reverse_index_md(reverse, lessons)
        for lesson in lessons:
            self.assertIn(lesson_link(lesson, key), index)
        self.assertIn("таблица целиком", source_link("talmud:morphoclass-crosswalk-1975-2014-2026"))

    def test_zero_links_is_explicit(self):
        reader, _ = render_lesson(example(), {})
        self.assertIn("В реестре пока нет связей", reader)
        self.assertNotIn('name="xref-', reader)
