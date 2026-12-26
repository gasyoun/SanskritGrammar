"""Contract tests for the Systema grammar_concordance export (H9062).

topics.yml is canonical; the club JSON is a projection. These tests pin the
projection rules so a future topics.yml edit cannot silently change the club
schema (and the --check byte gate stays meaningful).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import export_grammar_concordance as egc  # noqa: E402
import yaml  # noqa: E402


@pytest.fixture(scope="module")
def built():
    return egc.build()


def test_lessons_all_48_in_yaml_order(built):
    with open(egc.TOPICS, encoding="utf-8") as fh:
        doc = yaml.safe_load(fh)
    assert [l["lesson"] for l in built["lessons"]] == list(doc["lessons"])


def test_lesson_keys_projection(built):
    for lesson in built["lessons"]:
        assert list(lesson) == ["lesson", "title", "mdx", "claims", "topics"]
        assert isinstance(lesson["claims"], list)


def test_topic_key_projection_and_renames(built):
    for lesson in built["lessons"]:
        for t in lesson["topics"]:
            keys = list(t)
            assert keys[0] == "key" and keys[1] == "title"
            assert "buhler_locus" in keys
            assert "claims" in keys and "topic_claims" not in keys
            assert "spots" in keys and "exceptions" in keys
            # lemmas, when present, sit last (after notes when notes exist)
            if "lemmas" in keys:
                assert keys[-1] == "lemmas"


def test_notes_only_when_truthy(built):
    for lesson in built["lessons"]:
        for t in lesson["topics"]:
            if "notes" in t:
                assert t["notes"], "empty-string notes must be dropped"


def test_lemma_layer_shape(built):
    lessons_with_lemmas = [
        l["lesson"] for l in built["lessons"]
        if any("lemmas" in t for t in l["topics"])
    ]
    assert len(lessons_with_lemmas) >= 40  # 46 at H9062 mint time
    for lesson in built["lessons"]:
        for t in lesson["topics"]:
            for lem in t.get("lemmas", []):
                assert set(lem) == {"root", "gloss", "z1975", "z1978", "crosswalk"}
                assert lem["root"] and lem["gloss"]


def test_deterministic_bytes():
    assert egc.payload() == egc.payload()


def test_payload_roundtrip_and_trailing_newline():
    payload = egc.payload()
    assert payload.endswith("\n") and not payload.endswith("\n\n")
    assert json.loads(payload) == egc.build()


def test_yaml_ahead_spots_present(built):
    """The 6 curated spots the shipped club JSON was missing at mint time
    (H9062 drift evidence) must be in the projection from now on."""
    flat = {
        (l["lesson"], t["key"], locus)
        for l in built["lessons"] for t in l["topics"]
        for locus in (t.get("spots") or {})
    }
    for lesson, topic, locus in [
        ("XXX", "infinitive-tum", "apte:172"),
        ("XXX", "gerundive-inventory", "apte:155"),
        ("XXX", "lesson-roots", "apte:180"),
        ("XXXI", "cardinal-numerals", "zalizniak-2004:chislitelnye"),
        ("XXXI", "numeral-syntax", "apte:18"),
        ("XXXI", "numeral-adverbs", "apte:114"),
    ]:
        assert (lesson, topic, locus) in flat, (lesson, topic, locus)
