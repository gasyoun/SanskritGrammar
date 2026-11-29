"""Tests for MonierWilliams_1899/harvest_mw_claims.py — stage 1 of H6058 (the MW claim frame).

The fixture is ten records copied verbatim from csl-orig/v02/mw/mw.txt (Monier-Williams, A
Sanskrit-English Dictionary, 1899 — public domain; CDSL markup, SLP1). They were chosen to
carry one or two families each; the expected extractions below were read off the articles by
eye before the test was written.
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
HARVESTER = ROOT / "MonierWilliams_1899" / "harvest_mw_claims.py"
BOOK = ROOT / "MonierWilliams_1899"
FIXTURE = ROOT / "tests" / "fixtures" / "mw" / "mw_sample_records.txt"


def _load():
    if str(BOOK) not in sys.path:
        sys.path.insert(0, str(BOOK))
    try:
        import mw_claims  # noqa: PLC0415
    except SystemExit as e:  # no SLP1 → IAST converter on this box
        pytest.skip(str(e))
    return mw_claims


@pytest.fixture(scope="module")
def h():
    return _load()


@pytest.fixture(scope="module")
def claims(h):
    """{L: [claims]} for the fixture records."""
    out = {}
    for rec in h.records(FIXTURE):
        out[rec["L"]] = h.extract(rec)[0]
    return out


def _fam(claims, L, fam):
    return [c for c in claims[L] if c["family"] == fam]


def test_records_parse_headers_and_verbs(h):
    recs = list(h.records(FIXTURE))
    assert len(recs) == 10
    by = {r["k1"]: r for r in recs}
    assert [r["line"] for r in recs] == sorted(r["line"] for r in recs)
    assert by["saMgF"]["pc"] == "1129,1" and by["saMgF"]["L"] == "228563"
    assert by["aMS"]["lemma"] == "aṃś" and by["kuYjara"]["lemma"] == "kuñjara"
    assert by["triMSat"]["lemma"] == "triṃśat" and by["gozu"]["lemma"] == "goṣu"
    # verb articles: the head 'saṃ- √ 1. gṝ' gives root + preverb; bare roots come from 'cl. N'
    assert by["saMgF"]["verb"] == ("gṝ", ["saṃ"])
    assert by["anupaS"]["preverbs"] == ["anu"]
    assert by["aMS"]["root"] == "aṃś" and by["pat"]["root"] == "pat"
    assert by["palARqu"]["verb"] is None and by["gozu"]["verb"] is None


def test_gen_is_the_union_of_lex_labels_and_info_layer(claims):
    assert [c["g"] for c in _fam(claims, "9", "GEN")] == []            # a verb article carries none
    assert _fam(claims, "165", "GEN")[0]["g"] == ["f", "m", "n"]       # 'mfn.'
    assert _fam(claims, "120178", "GEN")[0]["variants"] == [["rarely", "n"]]   # 'm. (rarely n.)'
    assert _fam(claims, "120178", "GEN")[0]["src"] == "lex+info"
    assert _fam(claims, "14537", "GEN")[0]["fem"] == "ā"               # 'n. (ifc. f(ā).)'
    assert _fam(claims, "67783", "GEN") == []                          # '(loc. pl. of go)'
    assert _fam(claims, "88531", "GEN")[0]["g"] == ["f"]


def test_class_voice_and_dedup_inside_one_article(claims):
    assert [c["cls"] for c in _fam(claims, "9", "CLASS")] == [10]
    assert [c["cls"] for c in _fam(claims, "114697", "CLASS")] == [4]
    voices = {(c["voice"], c["q"]) for c in _fam(claims, "9", "VOICE")}
    assert voices == {("P", None), ("Ā", "rarely")}                    # 'also occasionally Ā.'
    # 'P. Ā. -gṛhṇāti … (P.) to praise … (Ā. -girate)': each voice is stated once
    assert {(c["voice"], c["q"]) for c in _fam(claims, "228563", "VOICE")} == {("P", None), ("Ā", None)}


def test_gov_alternation_and_double_accusative(claims):
    gov = lambda L: sorted(((tuple(c["cases"]), c["w"]) for c in _fam(claims, L, "GOV")), key=repr)  # noqa: E731
    assert (("acc", "instr"), None) in gov("114697")                   # '(acc. or instr.)'
    assert (("loc",), None) in gov("114697") and (("dat",), None) in gov("114697")
    assert (("acc",), "two") in gov("228563")                           # '(two acc.)'
    assert (("dat",), None) in gov("228563")                           # capitalised '(Dat.)'


def test_position_fem_cite_morph_number(claims):
    assert [(c["pos"], c["q"]) for c in _fam(claims, "14537", "POSITION")] == [("final-member", None)]
    assert [(c["fem"], c["ifc"]) for c in _fam(claims, "14537", "FEM")] == [("ā", True)]
    assert [(c["au"], c["ref"]) for c in _fam(claims, "88531", "CITE")] == [("Pāṇ", "v, 1, 59")]
    assert [c["num"] for c in _fam(claims, "88531", "NUMBER")] == ["pl"]  # '(pl. MBh. …)'
    assert [c["cases"] for c in _fam(claims, "67783", "MORPH")] == [["loc"]]   # '(loc. pl. of go)'
    assert _fam(claims, "67783", "MORPH")[0]["n"] == "pl"


def test_converts_through_a_canonical_table(h):
    assert h.from_slp1("aMSayati") == "aṃśayati"
    assert h.from_slp1("a-tIkzRa") == "a-tīkṣṇa"
    assert h.from_slp1("saM-√ gF") == "saṃ-√ gṝ"


def test_two_converters_agree(h):
    """The sibling sanskrit-util clone and indic-transliteration are the same table."""
    other = None
    if h.CONVERTER.startswith("indic"):
        try:
            sys.path.insert(0, str(ROOT.parent / "sanskrit-util/py"))
            import sanskrit_util  # noqa: PLC0415
            other = sanskrit_util.from_slp1
        except ImportError:
            pytest.skip("sanskrit-util sibling clone not present")
    else:
        from indic_transliteration import sanscript  # noqa: PLC0415
        other = lambda s: sanscript.transliterate(s, sanscript.SLP1, sanscript.IAST)  # noqa: E731
    strings = ["aMSayati", "a-tIkzRa", "kf", "DF", "YAma", "wIkzRa", "qfqRa", "SRgAla", "vaMSa",
               "gacCati", "BUmi", "mfd", "sUrya", "nIlakaRWa", "oM", "aH", "k\\sva/s", "iRiWyam"]
    for s in strings:
        assert h.from_slp1(s) == other(s), s


def test_sample_is_seeded_and_marked_generated(tmp_path):
    alloc = tmp_path / "alloc.json"
    alloc.write_text(json.dumps({"GEN": 2, "VOICE": 1, "GOV": 2}), encoding="utf-8")
    outs = []
    for i in range(2):
        out = tmp_path / f"sample{i}.jsonl"
        subprocess.run([sys.executable, str(HARVESTER), "--alloc", str(alloc), "--sample", str(out)],
                       env={"MW_TXT": str(FIXTURE), "PATH": "", "SANSKRIT_UTIL_PY": str(ROOT.parent / "sanskrit-util/py")},
                       check=True, capture_output=True)
        outs.append(out.read_text(encoding="utf-8"))
    assert outs[0] == outs[1]
    lines = outs[0].splitlines()
    head = json.loads(lines[0])
    assert head["_generated"].startswith("@generated") and head["seed"] == 6058
    body = [json.loads(x) for x in lines[1:]]
    assert len(body) == 5 and all(c["quote"] for c in body)
    assert sum(c["family"] == "GEN" for c in body) == 2 and sum(c["family"] == "GOV" for c in body) == 2


def test_wilson(h):
    assert h.wilson(0, 0) is None
    lo, hi = h.wilson(50, 100)
    assert 40.3 < lo < 40.5 and 59.5 < hi < 59.7
    lo, hi = h.wilson(1, 5)
    assert lo < 5 < hi
