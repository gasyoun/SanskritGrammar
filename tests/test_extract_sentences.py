"""Tests for scripts/extract_sentences.py script-crossing normalization (Z63).

Pins two invariants:
  * matching normalizes Devanagari and IAST to the SAME key (so a sentence set
    in different scripts can pair), and
  * ṁ (U+1E41) is part of the Latin run inventory — dropping it truncated IAST
    sentences at every anunāsika ("bhavatāṁ bhāṣā nā 'vagantuṁ çakyate" lost
    both ends), which kept three Bühler–Knauer parallels out of the catalog.
"""
import extract_sentences as es


def test_normalize_maps_devanagari_and_iast_to_the_same_key():
    deva = es.normalize_for_match("रामः पठति", "deva")
    iast = es.normalize_for_match("rāmaḥ paṭhati", "iast")
    assert deva == iast == "rāmaḥpaṭhati"


def test_normalize_strips_iast_punctuation_and_space():
    assert es.normalize_for_match("a b-c.d", "iast") == "abcd"


def test_iast_split_keeps_full_sentence_across_anusika_m():
    pieces = es.split_iast_sentences("bhavatāṁ bhāṣā nā 'vagantuṁ çakyate")
    assert "bhavatāṁ bhāṣā nā 'vagantuṁ çakyate" in pieces


def test_iast_split_keeps_trailing_word_after_anusika_m():
    # 30-6: the run used to end at "apākartu" and lose "… brāhmaṇaḥ putraṁ janayet".
    pieces = es.split_iast_sentences("pitṛbhyo dātavyam ṛṇam apākartuṁ brāhmaṇaḥ putraṁ janayet")
    assert any(p.endswith("janayet") for p in pieces), pieces
