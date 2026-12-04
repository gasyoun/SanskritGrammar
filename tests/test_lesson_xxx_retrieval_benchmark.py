"""Tests for the H8795 Lesson XXX retrieval benchmark.

The benchmark must keep using the *actual* upstream matcher, so the first
block pins the shared constants and the prefilter parity with
``extract_sentences``. The rest pins the data contract that made the report
meaningful: five known Knauer pairs + one Kochergina pair, matcher top1/top3,
the strict exact baseline, and the six unlinked queries.
"""
from __future__ import annotations

import json
from difflib import SequenceMatcher
from pathlib import Path

import extract_sentences as es
import lesson_xxx_retrieval_benchmark as bench

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "data"
REPORT = ROOT / "reports" / "BUHLER_LESSON_XXX_RETRIEVAL_BENCHMARK_2026-12-04.md"


def test_matcher_constants_are_the_upstream_ones():
    assert es.MATCH_THRESHOLD == 0.82
    assert es.MAX_LENGTH_DIFF_RATIO == 0.4
    assert es.MIN_NORMALIZED_LEN == 6


def test_pair_match_score_matches_manual_prefilter_and_ratio():
    a = es.normalize_for_match("तीव्रं तपस्तप्तुं यतिर्वनाय प्रस्थितः", "deva")
    b = es.normalize_for_match("तीव्रं तपस्तप्तुं यतिर्वनाय प्रस्थितः", "deva")
    assert es.pair_match_score(a, b) == SequenceMatcher(None, a, b).ratio()
    # Too short -> upstream prefilter rejects.
    short = es.normalize_for_match("रामः", "deva")
    assert len(short) < es.MIN_NORMALIZED_LEN
    assert es.pair_match_score(short, short) is None
    # >40% length difference -> rejected.
    long_a = es.normalize_for_match("तीव्रं तपः", "deva")
    long_b = long_a + "ग" * 10
    assert abs(len(long_a) - len(long_b)) > max(len(long_a), len(long_b)) * es.MAX_LENGTH_DIFF_RATIO
    assert es.pair_match_score(long_a, long_b) is None


def test_known_links_are_derived_from_registry_not_hand_picked():
    sentences = json.loads((DATA / "sentences.json").read_text(encoding="utf-8"))
    matches = json.loads((DATA / "matches.json").read_text(encoding="utf-8"))
    queries = bench.select(sentences, "buhler", "XXX", "deva")
    query_ids = {q["id"] for q in queries}
    knauer = bench.derive_known_links(matches, query_ids, "knauer")
    koch = bench.derive_known_links(matches, query_ids, "kochergina")
    assert len(knauer) == 5
    assert len(koch) == 1
    assert {r["target_id"] for r in knauer} == {
        "knauer-1908.19.415",
        "knauer-1908.18.393",
        "knauer-1908.19.416",
        "knauer-1908.19.417",
        "knauer-1908.19.418",
    }
    assert koch[0]["target_id"] == "kochergina-1998.XXIII.564"


def test_rank_corpus_shares_rank_and_counts_ties():
    corpus = [
        {"id": "a", "text": "तीव्रं तपस्तप्तुं यतिर्वनाय प्रस्थितः"},
        {"id": "b", "text": "तीव्रं तपस्तप्तुं यतिर्वनाय प्रस्थितः"},
        {"id": "c", "text": "सर्वे पौराः कालिदासेन रचितं नाटकं द्रष्टुमागच्छन्"},
    ]
    ranked = bench.rank_corpus("तीव्रं तपस्तप्तुं यतिर्वनाय प्रस्थितः", corpus)
    assert ranked[0]["score"] == 1.0
    assert ranked[0]["rank"] == 1
    assert ranked[0]["tie_count"] == 2
    assert ranked[1]["rank"] == 1
    assert ranked[2]["rank"] == 3


def test_benchmark_metrics_and_six_unlinked_queries():
    report = bench.build_report(str(DATA))
    # Knauer: matcher top1/top3 5/5; strict exact baseline 3/5.
    assert "| Кнауэр 1908, 5 известных пар | 5 | 5/5 (100%) | 5/5 (100%) | 3/5 (60%) | 3/5 (60%) |" in report
    # Kochergina separately: 1/1.
    assert "| Кочергина 1998, 1 пара (отдельно) | 1 | 1/1 (100%) | 1/1 (100%) | 1/1 (100%) | 1/1 (100%) |" in report
    # The six without a catalogue link.
    for qid in ("648", "649", "651", "652", "655", "656"):
        assert f"`buhler-1923.XXX.{qid}`" in report
    assert "Шесть запросов без известной связи" in report
    assert "ниже порога" in report


def test_appendix_relabels_the_two_open_issues():
    report = bench.build_report(str(DATA))
    assert "**textual-witness**" in report
    assert "**grammatical**" in report
    # The textual issue is the छ/च्छ conjunct, the grammatical one is dorbhyām.
    assert "`द्रष्टुमागछन्`" in report or "द्रष्टुमागछन्" in report
    assert "dorbhyām" in report


def test_committed_report_is_reproducible():
    assert REPORT.exists(), f"missing committed report: {REPORT}"
    assert REPORT.read_text(encoding="utf-8") == bench.build_report(str(DATA))
