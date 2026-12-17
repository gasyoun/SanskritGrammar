"""F12 is topic-level exception evidence, never a vote inferred from a link."""
import sys
import unittest
from collections import defaultdict
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_lesson_concordance as blc  # noqa: E402
import export_grammar_concordance as egc  # noqa: E402


class TestF12(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(blc.TOPICS, encoding="utf-8") as fh:
            cls.lesson = yaml.safe_load(fh)["lessons"]["XXXI"]
        cls.by_anchor = defaultdict(list)
        for row in blc.load_rows():
            if row["anchor_id"].startswith("buhler-topic:XXXI."):
                cls.by_anchor[row["anchor_id"]].append(row)

    def test_six_rows_four_comparisons(self):
        compared = blc.validate_f12({"XXXI": self.lesson}, self.by_anchor)
        self.assertEqual(compared, {
            ("buhler-topic:XXXI.numeral-syntax", "apte"),  # §§18 + 104, one voice
            ("buhler-topic:XXXI.numeral-adverbs", "apte"),
            ("buhler-topic:XXXI.cardinal-numerals", "zalizniak-2004"),
            ("buhler-topic:XXXI.numeral-declension", "zalizniak-2004"),
        })
        ordinal = next(t for t in self.lesson["topics"] if t["key"] == "ordinal-numerals")
        self.assertTrue(ordinal["exceptions"]["apte"].startswith("КОНТЕКСТ [apte:19@496]"))

    def test_lesson_and_club_keep_two_distinct_zalizniaks(self):
        lesson = next(l for l in egc.build()["lessons"] if l["lesson"] == "XXXI")
        self.assertEqual(len(lesson["topics"]), 6)
        for source, target in zip(self.lesson["topics"], lesson["topics"]):
            exc = source["exceptions"]
            self.assertEqual(target["exceptions"], exc)
            self.assertEqual(len(list(blc.exception_lines(exc))), 6)
            self.assertNotEqual(exc["zalizniak-1978"], exc["zalizniak-2004"])
            self.assertNotIn("zalizniak-1975", exc)

    def test_unreviewed_link_is_not_a_verdict(self):
        # Neutral fixture: an existing link is not enough, even in an opted-in lesson.
        exc = {"verdict": "BASELINE", "apte": "НЕ ПРОВЕРЕНО — ожидает сверки",
               "zalizniak-2004": "НЕПРИМЕНИМО — вне цели"}
        lesson = {"topics": [{"key": "test", "exceptions": exc}]}
        rows = {"buhler-topic:I.test": [{"target_locus": "apte:18"}]}
        self.assertEqual(blc.validate_f12({"I": lesson}, rows), set())
        self.assertEqual(exc["verdict"], "BASELINE")
        del exc["apte"]
        with self.assertRaisesRegex(ValueError, "missing cell"):
            blc.validate_f12({"I": lesson}, rows)

    def test_duplicate_or_wrong_topic_link_is_rejected(self):
        aid = "buhler-topic:XXXI.numeral-syntax"
        for mutation in ("duplicate", "wrong topic", "wrong type"):
            with self.subTest(mutation=mutation):
                rows = deepcopy(self.by_anchor)
                row = next(r for r in rows[aid] if r["target_locus"] == "apte:104")
                if mutation == "duplicate":
                    rows[aid].append(dict(row))
                elif mutation == "wrong topic":
                    row["anchor_id"] = "buhler-topic:XXXI.ordinal-numerals"
                else:
                    row["link_type"] = "lexical"
                with self.assertRaisesRegex(ValueError, "expected one typed link"):
                    blc.validate_f12({"XXXI": self.lesson}, rows)

    def test_wrong_section_or_phrase_fails_even_if_link_exists(self):
        real = blc.f12_source_lines
        for record in (("19", real("apte")[464][1]), ("18", "unrelated sentence")):
            def changed(who):
                lines = real(who)
                if who == "apte":
                    lines[464] = record
                return lines

            with patch.object(blc, "f12_source_lines", changed):
                with self.assertRaisesRegex(ValueError, "source drift at apte:18@464"):
                    blc.validate_f12({"XXXI": self.lesson}, self.by_anchor)

    def test_legacy_four_do_not_gain_columns(self):
        exc = {who: "original" for who in blc.BASE_WITNESSES}
        topic = {"key": "test", "exceptions": exc}
        self.assertEqual(blc.validate_f12({"I": {"topics": [topic]}}, {}), set())
        self.assertEqual(list(blc.exception_lines(exc)), [
            f"- **{who}**: original" for who in ("buhler", "whitney", "zalizniak-1978", "kochergina")
        ])
