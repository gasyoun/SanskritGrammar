"""Tests for scripts/extract_sentences.py script-crossing normalization (Z63).

Pins the invariant that matching normalizes Devanagari and IAST to the SAME
key, so a sentence set in different scripts can pair (Bühler Devanagari vs
Knauer Latin). The ṁ (U+1E41) run-boundary defect is tracked separately in
GTD: fixing it re-extracts sentences and shifts every id-keyed artifact.
"""
import extract_sentences as es


def test_normalize_maps_devanagari_and_iast_to_the_same_key():
    deva = es.normalize_for_match("रामः पठति", "deva")
    iast = es.normalize_for_match("rāmaḥ paṭhati", "iast")
    assert deva == iast == "rāmaḥpaṭhati"


def test_normalize_strips_iast_punctuation_and_space():
    assert es.normalize_for_match("a b-c.d", "iast") == "abcd"


def test_normalize_deva_drops_danda_and_whitespace():
    # danda stays out of the comparison key; IAST transliteration keeps letters only.
    assert es.normalize_for_match("रामः पठति।", "deva") == "rāmaḥpaṭhati"
