"""Tests for MonierWilliams_1899/harvest_mw_claims.py — stage 1 of H6058 (the MW claim frame).

The fixture is ten records copied verbatim from csl-orig/v02/mw/mw.txt (Monier-Williams, A
Sanskrit-English Dictionary, 1899 — public domain; CDSL markup, SLP1). They were chosen to
carry one or two families each; the expected extractions below were read off the articles by
eye before the test was written.
"""
import json
import random
import subprocess
import sys
from collections import Counter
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


# ---- H8709: the RESTRICT pattern, v2 ----------------------------------------------------------------
# Two fixtures copied verbatim from the source: the three articles adjudicated harvest_fp in H6058
# (source lines 149863, 344602, 364408) and fifteen articles that show what the pattern keeps and
# what it lets go. The expectations were read off the articles before the tests were written.

FP_FIXTURE = ROOT / "tests" / "fixtures" / "mw" / "mw_restrict_false_positives.txt"
PATTERN_FIXTURE = ROOT / "tests" / "fixtures" / "mw" / "mw_restrict_pattern_records.txt"


def _claims_of(h, path):
    """{L: [claims]} for the records of a fixture file."""
    return {rec["L"]: h.extract(rec)[0] for rec in h.records(path)}


def test_restrict_v2_drops_the_three_false_positives_and_touches_no_other_family(h):
    claims = _claims_of(h, FP_FIXTURE)
    assert sorted(claims) == ["102769", "108659", "42894.40"]
    assert not [c for cs in claims.values() for c in cs if c["family"] == "RESTRICT"]
    # the other families read as before the pattern changed (the committed harvester's output)
    assert claims["42894.40"] == [] and claims["102769"] == []
    assert [(c["family"], c["m"]) for c in claims["108659"]] == [
        ("CLASS", "cl. 1."), ("VOICE", "P."), ("DERIV", "Desid."), ("PERIOD", "ep. also ˚te")]


def test_restrict_v2_keeps_usage_statements_and_drops_translations(h):
    """What stays is a restriction of the headword's use; what goes is a translation of a phrase or a
    gloss, or a restriction predicated of a named Sanskrit form."""
    got = {L: [c["m"] for c in cs if c["family"] == "RESTRICT"] for L, cs in _claims_of(h, PATTERN_FIXTURE).items()}
    assert got == {
        "127": ["only in"],            # (only in Abl. aṃho/s) — a case, written in abbreviation
        "50602": ["only in"],          # only in comp.
        "50905.2": ["only in"],        # ku occurs only in the lengthened form
        "62110": ["only in"],          # the simple verb occurs only in Pass. and Caus.
        "74138": ["only in"],          # only in ˚tnāyita — a Sanskrit span is a scope
        "87400": ["always preceded"],  # always preceded by ha
        "168656": ["only in"],         # (only in MBh.)
        "172311": ["only in"],         # only in the weak cases
        "235925": ["only in"],         # -ā-√ īr, only in 3. pl. pf. — after a comma the subject is the article
        "237064": ["only in"],         # (only in) Pass. — the scope follows the closing bracket
        "10133.6": [],                 # na kadācid api, never at any time — a translation
        "10337": [],                   # ind. never before, AV. x, 8, 33 — a translation, its scope a citation
        "20353": [],                   # rarely ās [only in RV. x] — predicated of the form ās
        "49385": [],                   # kāle kāle, always in time — a translation
        "102777": [],                  # the eating only at n˚ — a gloss; n˚ abbreviates the headword
    }


def test_sanskrit_flags_mark_the_sanskrit_spans(h):
    """The source keeps Sanskrit in <s> spans; the flags rebuild the labelled text beside them."""
    recs = {r["L"]: r for r in h.records(FP_FIXTURE)}
    kad, nind = recs["42894.40"], recs["108659"]
    flags = h.sanskrit_flags(kad)
    assert len(flags) == len(kad["ctx"])
    at = kad["ctx"].index("na kadā cana")
    assert set(flags[at:at + 12]) - {" "} == {"S"} and set(flags[at + 12:]) == {" "}  # the gloss is English
    f = h.sanskrit_flags(nind)
    assert f[nind["ctx"].index("nid only in"):][:3] == "SSS"
    trigger = h.families.RESTRICT.search(nind["ctx"], nind["ctx"].index("the form"))
    assert trigger and h.restrict_is_about_headword(nind["ctx"], f, trigger) is False
    # a scope is read in the trigger's own segment only
    assert h.restrict_scope_window("never at any time, RV.; AV. &c.", len("never at")) == " any time"
    assert h.restrict_scope_window("only in f. inī, and at the end of a Śloka), Mn.", len("only in")) == \
        " f. inī, and at the end of a Śloka"


def test_own_stream_leaves_the_other_families_where_the_first_frame_drew_them(h, tmp_path):
    """RESTRICT draws from its own stream and the shared stream is paced by the first frame's RESTRICT
    draws: the other families' samples equal what the first algorithm drew; RESTRICT's is its own."""
    alloc = {"GEN": 2, "VOICE": 2, "POSITION": 1, "NUMBER": 1, "RESTRICT": 2}
    src = tmp_path / "mw.txt"
    src.write_text(FP_FIXTURE.read_text(encoding="utf-8") + PATTERN_FIXTURE.read_text(encoding="utf-8"),
                   encoding="utf-8")
    _summary, res, _examples = h.run_frame(src, alloc)

    def v1_restrict(rec):  # the first frame's rule, from its frozen pieces
        ctx, seen, out = rec["ctx"], set(), []
        for m in h.families.RESTRICT.finditer(ctx):
            if h.in_quote(ctx, m.start()):
                continue
            if m.group("w") not in ("followed", "preceded") and \
                    not h.families.RESTRICT_SCOPE_V1.search(ctx[m.end():m.end() + 45]):
                continue
            if m.group(0).strip() not in seen:
                seen.add(m.group(0).strip())
                out.append(m)
        return out

    rng, seq = random.Random(6058), Counter()
    ref = {f: [] for f in alloc}
    for rec in h.records(src):
        claims = h.extract(rec)[0]
        # RESTRICT came last in an article, and only the first frame's claims drew on the shared stream
        stream = [(c["family"], c["L"], c["m"]) for c in claims if c["family"] != "RESTRICT"] + \
                 [("RESTRICT", rec["L"], m.group(0).strip()) for m in v1_restrict(rec)]
        for fam, L, m in stream:
            seq[fam] += 1
            if fam not in alloc:
                continue
            r, item = ref[fam], (f"MW-{fam}-{seq[fam]}", (L, m))
            if len(r) < alloc[fam]:
                r.append(item)
            else:
                j = rng.randrange(seq[fam])
                if j < alloc[fam]:
                    r[j] = item
    for fam in ("GEN", "VOICE", "POSITION", "NUMBER"):
        assert [(c["id"], (c["L"], c["m"])) for c in res[fam]] == ref[fam], fam
    rng_r, n, rr = random.Random(6060), 0, []  # Algorithm R over RESTRICT's own claims, own stream
    for rec in h.records(src):
        for c in (c for c in h.extract(rec)[0] if c["family"] == "RESTRICT"):
            n += 1
            if len(rr) < alloc["RESTRICT"]:
                rr.append((f"MW-RESTRICT-{n}", (c["L"], c["m"])))
            else:
                j = rng_r.randrange(n)
                if j < alloc["RESTRICT"]:
                    rr[j] = (f"MW-RESTRICT-{n}", (c["L"], c["m"]))
    assert [(c["id"], (c["L"], c["m"])) for c in res["RESTRICT"]] == rr


def test_adjudication_is_on_article_keys_and_covers_the_restrict_sample():
    """Every record is addressed by its article key <L>|<pc>|<line>|<m> (H8712) — the four fields
    of exactly one sample claim, and no two sample claims share a key; a record is one of the
    three kinds; the re-drawn RESTRICT sample is read claim by claim."""
    if str(BOOK) not in sys.path:
        sys.path.insert(0, str(BOOK))
    from mw_verify.adjkey import article_key  # noqa: PLC0415

    book = ROOT / "MonierWilliams_1899" / "data"
    adj = json.loads((book / "mw_sample_adjudication.json").read_text(encoding="utf-8"))
    sample = [json.loads(x) for x in (book / "mw_claim_sample.jsonl").read_text(encoding="utf-8").splitlines()[1:]]
    keys = [article_key(c) for c in sample]
    assert len(set(keys)) == len(keys)  # a resample that ever takes both claims of a pair needs an ordinal suffix
    by_key = dict(zip(keys, sample))
    records = {k: v for k, v in adj.items() if not k.startswith("_")}
    kinds = {"harvest_fp", "probe_gap", "lemma"}
    for k, v in records.items():
        assert k in by_key and set(v) <= kinds | {"_why"} and len(kinds & set(v)) == 1, k
    readings = {k: v for k, v in adj["_readings"].items() if k != "_comment"}
    restrict = [c for c in sample if c["family"] == "RESTRICT"]
    assert set(readings) == {article_key(c) for c in restrict}
    for c in restrict:
        k = article_key(c)
        r = readings[k]
        assert r["id"] == c["id"] and r["reading"] and r["flag"] in ("none", *kinds)
        assert (k in records) == (r["flag"] != "none")
        if r["flag"] != "none":
            assert r["flag"] in records[k]
    assert not {"42894.40", "102769", "108659"} & {c["L"] for c in restrict}  # the three named articles
    flagged = sum(r["flag"] == "harvest_fp" for r in readings.values())
    assert flagged / len(restrict) <= 0.10  # rule П4: the harvester's false-positive share of the family

