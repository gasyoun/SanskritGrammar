"""Tests for the MW audit's stage 2 — verify_mw_claims_dcs.py (mw_verify) and build_mw_claims.py
(mw_register), H6058. The verdict rules are tested on synthetic evidence, so no corpus is
needed; the one test that opens the DCS snapshot skips when it is not on this box. The build
test proves the committed claims.yml and report are what the generator writes from the
committed verdict table.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "MonierWilliams_1899"
for p in (BOOK,):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import mw_verify  # noqa: E402
from mw_verify import probes as P  # noqa: E402
from mw_verify import verdicts as V  # noqa: E402
from mw_verify.periods import period_of  # noqa: E402

import json  # noqa: E402

PREREG = json.loads((BOOK / "data/mw_preregistration.json").read_text(encoding="utf-8"))
T = PREREG["thresholds"]


# ---- row layout of db.TOKEN_SQL: (lemma, upos, feat_case, prev_case, feat_gender, feat_number,
#      feat_verbform, feat_voice, feat_tense, feat_mood, feat_person, tail10, text, has_trees)
def row(case=None, prev=None, gender=None, number=None, verbform=None, voice=None, mood=None, person=None,
        tail="", text="Rāmāyaṇa"):
    return ("x", "NOUN", case, prev, gender, number, verbform, voice, None, mood, person, tail, text, 0)


# ---- probes
def test_gender_and_number_shares():
    ev = P.ev_gender([row(gender="Masc"), row(gender="Masc"), row(gender="Neut"), row()])
    assert ev["n"] == 3 and ev["shares"] == {"m": 0.6667, "n": 0.3333}
    assert P.ev_number([row(number="Plur")] * 3 + [row(number="Sing")])["shares"] == {"pl": 0.75, "sg": 0.25}


def test_position_internal_final_free():
    rows = [row(case="Cpd"), row(case="Cpd"), row(case="Nom", prev="Cpd"), row(case="Acc", prev="Nom"), row()]
    ev = P.ev_position(rows, "final-member")
    assert ev["n"] == 4 and ev["counts"] == {"internal": 2, "final": 1, "free": 1} and ev["share"] == 0.25
    assert P.ev_position(rows, "in-compound")["share"] == 0.75


@pytest.mark.parametrize("tail,mood,person,voice", [
    ("bharati", "Ind", 3, "P"), ("bharanti", "Ind", 3, "P"), ("bharasi", "Imp", 2, "P"),
    ("bharate", "Ind", 3, "Ā"), ("bharante", "Ind", 3, "Ā"), ("bharase", "Imp", 2, "Ā"), ("bharāmhe", "Ind", 1, "Ā"),
    ("abravīt", "Impf", 3, None), ("bhavati", "Ind", None, None), ("bharati", "Ind", 3, "P"),
])
def test_voice_classifier(tail, mood, person, voice):
    r = list(row())
    r[9], r[10], r[11], r[6] = mood, person, tail, None
    assert P.voice_of(tuple(r)) == voice


def test_causative_stems_follow_the_dcs_lemmas():
    assert "bodhay" in P.caus_stems("budh") and "kāray" in P.caus_stems("kṛ") and "gamay" in P.caus_stems("gam")
    assert P.caus_stems("pā") == ["pāyay", "pāpay"] and P.caus_stems("jñā") == ["jñāyay", "jñāpay"]
    assert "nāyay" in P.caus_stems("nī") and P.caus_stems("cyu") == ["cyāvay"] and P.caus_stems("") == []
    assert P.I_ROOT.search("ji") and not P.I_ROOT.search("budh")  # -aya- is the class-1 present of an i-root


def test_grammar_tags_and_periods():
    assert P.grammar_tags([(1, "kṛ", "2. Ā.", ""), (2, "kṛ", "1.P.,10.P.", ""), (3, "kṛ", "Desid. P.", "")]) == \
        ({1, 2, 10}, {"Desid"})
    assert period_of("Ṛgveda") == "veda" and period_of("Śatapathabrāhmaṇa") == "veda"
    assert period_of("Baudhāyanaśrautasūtra") == "sutra" and period_of("Mahābhārata") == "epic"
    assert period_of("Bhāgavatapurāṇa") == "purāṇa" and period_of("Kāvyādarśa") == "classical"


def test_restrict_kind_reads_the_scope_after_the_match():
    def claim(m, after, w="in"):
        return {"m": m, "quote": "… " + m + " " + after, "w": w}
    assert P.restrict_kind(claim("only in", "the classical language only in pl., āpas) water")) == ("number", "Plur")
    assert P.restrict_kind(claim("only in", "MBh.) n. a pearl")) == ("text", "Mahābhārata")
    assert P.restrict_kind(claim("only in", "Abl. aṃhos anxiety")) == ("case", "abl")
    assert P.restrict_kind(claim("only in", "3. pl. pf. niniduḥ"))[0] == "non_corpus"  # a past tense: Д1
    assert P.restrict_kind(claim("only in", "pr. p. stāyat")) == ("part", None)
    assert P.restrict_kind(claim("always followed", "by ha", "followed")) == ("next", "ha")
    assert P.restrict_kind(claim("always preceded", "by ha", "preceded")) == ("prev", "ha")


# ---- verdict rules (synthetic evidence, pre-registered thresholds)
def test_gen_rule():
    c = {"g": ["m"], "variants": [], "m": "m"}
    ok = {"n": 100, "shares": {"m": 0.97, "f": 0.03}}
    over = {"n": 100, "shares": {"m": 0.85, "f": 0.15}}
    bad = {"n": 100, "shares": {"m": 0.70, "f": 0.30}}
    assert V.v_gen(c, ok, T["GEN"], 20)["verdict_fact"] == "TRUE"
    assert V.v_gen(c, over, T["GEN"], 20)["verdict_fact"] == "OVERSTATED"
    assert V.v_gen(c, bad, T["GEN"], 20)["verdict_fact"] == "FALSE"
    assert V.v_gen(c, {"n": 5, "shares": {"m": 1.0}}, T["GEN"], 20)["reason"] == "below-exposure"
    assert V.v_gen({"g": ["f", "m", "n"], "variants": [], "m": "mfn."}, {"n": 60, "shares": {"m": 1.0}}, T["GEN"], 20)["verdict_fact"] == "TRUE"


def test_voice_rule_single_both_and_qualifiers():
    def c(voice, q=None):
        return {"voice": voice, "q": q, "m": voice + "."}
    ev = {"n": 50, "shares": {"P": 0.9, "Ā": 0.1}}
    assert V.v_voice(c("P"), ev, T["VOICE"], 10, False)["verdict_fact"] == "TRUE"
    assert V.v_voice(c("Ā"), ev, T["VOICE"], 10, False)["verdict_fact"] == "FALSE"
    assert V.v_voice(c("Ā"), ev, T["VOICE"], 10, True)["verdict_fact"] == "TRUE"       # both claimed: ≥ 10 %
    assert V.v_voice(c("P", "rarely"), {"n": 50, "shares": {"P": 0.45, "Ā": 0.55}}, T["VOICE"], 10, False)["verdict_fact"] == "FALSE"
    assert V.v_voice(c("P", "rarely"), {"n": 50, "shares": {"P": 0.05, "Ā": 0.95}}, T["VOICE"], 10, False)["verdict_fact"] == "TRUE"
    assert V.v_voice(c("P", "also"), {"n": 50, "shares": {"P": 0.08, "Ā": 0.92}}, T["VOICE"], 10, False)["verdict_fact"] == "TRUE"


def test_position_government_and_morph_rules():
    c = {"pos": "final-member", "q": None, "m": "ifc."}
    assert V.v_position(c, {"n": 100, "share": 0.6, "counts": {}}, T["POSITION"], 10, True)["verdict_fact"] == "TRUE"
    assert V.v_position(c, {"n": 100, "share": 0.3, "counts": {}}, T["POSITION"], 10, True)["verdict_fact"] == "OVERSTATED"
    assert V.v_position(c, {"n": 100, "share": 0.1, "counts": {}}, T["POSITION"], 10, True)["verdict_fact"] == "FALSE"
    assert V.v_position({"pos": "final-member", "q": "always", "m": "always ifc."},
                        {"n": 100, "share": 0.6, "counts": {}}, T["POSITION"], 10, True)["verdict_fact"] == "OVERSTATED"
    g = {"cases": ["acc"], "comp": False, "m": "(acc.)"}
    gov = lambda acc: {"n_dep": 20, "governors": 50, "shares": {"acc": acc, "instr": 1 - acc}, "counts": {}}  # noqa: E731
    assert V.v_gov(g, gov(0.6), T["GOV"], 10, True)["verdict_fact"] == "TRUE"
    assert V.v_gov(g, gov(0.3), T["GOV"], 10, True)["verdict_fact"] == "OVERSTATED"
    assert V.v_gov(g, gov(0.1), T["GOV"], 10, True)["verdict_fact"] == "FALSE"
    assert V.v_gov({"cases": [], "comp": True, "m": "(comp.)"}, gov(0.5), T["GOV"], 10, True)["reason"] == "no-relation"
    assert V.v_gov({"cases": ["acc", "instr"], "comp": False, "m": "(acc. or instr.)"},
                   {"n_dep": 20, "governors": 50, "shares": {"acc": 0.3, "instr": 0.3, "loc": 0.4}, "counts": {}},
                   T["GOV"], 10, True)["verdict_fact"] == "TRUE"
    m = {"m": "loc. pl. of"}
    assert V.v_morph(m, {"n": 100, "hit": 95, "untagged": 0, "share": 0.95, "target": ["case", ["loc"], "Plur"],
                         "analyses": {}}, T["MORPH"], 3)["verdict_fact"] == "TRUE"
    assert V.v_morph(m, {"n": 100, "hit": 0, "untagged": 90, "tagged_share": 0.9, "share": 0.0,
                         "target": ["case", ["loc"], "Plur"], "analyses": {}}, T["MORPH"], 3)["reason"] == "untagged"


def test_deriv_fem_and_untestable_pedagogy():
    found = True
    caus = lambda tokens, n: {"dcs_classes": [], "dcs_tags": [], "n": n, "pass_tokens": 0, "aya_tokens": 0,  # noqa: E731
                              "aya_usable": True, "caus_lemmas": ["x"] if tokens else [], "caus_tokens": tokens}
    assert V.v_deriv({"d": "Caus"}, caus(5, 10), T["DERIV"], 30, found)["verdict_fact"] == "TRUE"
    assert V.v_deriv({"d": "Caus"}, caus(1, 40), T["DERIV"], 30, found)["verdict_fact"] == "OVERSTATED"
    assert V.v_deriv({"d": "Caus"}, caus(0, 40), T["DERIV"], 30, found)["verdict_fact"] == "FALSE"
    assert V.v_deriv({"d": "Caus"}, caus(0, 20), T["DERIV"], 30, found)["reason"] == "below-exposure"
    assert V.v_deriv({"d": "Desid"}, {"dcs_tags": []}, T["DERIV"], 30, found)["reason"] == "known-defect-d2"
    fem = lambda t, base: {"fem_lemmas": [], "fem_lemma_count": 1 if t else 0, "fem_tokens": t, "base_n": base,  # noqa: E731
                           "suffix": "ā", "compound": False}
    c = {"fem": "ā", "ifc": False}
    assert V.v_fem(c, fem(5, 50), T["FEM"], 20, True)["verdict_fact"] == "TRUE"
    assert V.v_fem(c, fem(1, 50), T["FEM"], 20, True)["verdict_fact"] == "OVERSTATED"
    assert V.v_fem(c, fem(0, 50), T["FEM"], 20, True)["verdict_fact"] == "FALSE"
    assert V.v_fem(c, fem(0, 10), T["FEM"], 20, True)["reason"] == "below-exposure"
    u = V.v_cite({"ref": "viii, 2, 1"}, True)
    assert u["verdict_fact"] == "UNTESTABLE" and u["verdict_pedagogy"] == "JUSTIFIED" and "well-formed" in u["number"]
    assert V.untestable("lemma-not-in-dcs")["verdict_pedagogy"] == "JUSTIFIED"
    assert mw_verify.cite_well_formed("viii, 2, 1") and mw_verify.cite_well_formed("vi, 4, 63")
    assert not mw_verify.cite_well_formed("xi, 2, 1") and not mw_verify.cite_well_formed("v, 21") and not mw_verify.cite_well_formed(None)


def test_period_rule_and_the_literal_reading_flag():
    c = {"period": "ep", "form": "˚te", "_claimed": ["epic"], "m": "ep. also ˚te"}
    ev = {"kind": "ending", "value": "te", "by_class": {"epic": 60, "veda": 20, "classical": 20}, "n": 100}
    assert V.v_period(c, ev, T["PERIOD"], 1)["verdict_fact"] == "TRUE"
    thin = dict(ev, by_class={"epic": 10, "veda": 90}, n=100)
    out = V.v_period(c, thin, T["PERIOD"], 1)
    assert out["verdict_fact"] == "OVERSTATED" and out["attested_in_claimed_class"] is True
    gone = dict(ev, by_class={"veda": 100}, n=100)
    assert V.v_period(c, gone, T["PERIOD"], 1)["verdict_fact"] == "FALSE"
    assert V.v_period({"period": "Ved", "label": "pf", "_claimed": ["veda"], "m": "Ved. pf."},
                      {"kind": "defect", "value": None, "by_class": {}, "n": 0}, T["PERIOD"], 1)["reason"] == "known-defect-d1"


# ---- the pin gate and the generated artefacts
def test_check_pin_refuses_a_foreign_snapshot(tmp_path):
    import sqlite3  # noqa: PLC0415
    from mw_verify import db  # noqa: PLC0415
    p = tmp_path / "foreign.sqlite"
    con = sqlite3.connect(p)
    con.execute("create table provenance (key text primary key, value text)")
    con.executemany("insert into provenance values (?, ?)",
                    [("source_commit", "deadbeef"), ("n_texts", "270"), ("n_tokens", "5688416")])
    con.commit()
    con.close()
    with pytest.raises(SystemExit, match="not the pre-registered pin"):
        db.check_pin(sqlite3.connect(f"file:{p}?mode=ro", uri=True), PREREG["corpus"]["pin"], PREREG["corpus"]["expected"])


def test_register_and_report_are_what_the_generator_writes():
    import mw_register  # noqa: PLC0415
    assert mw_register.main(["--check"]) == 0
    text = (BOOK / "claims.yml").read_text(encoding="utf-8")
    assert text.startswith("# claims.yml") and "@generated" in text and "do not edit" in text
    assert (BOOK / "REPORT_MW_GRAMMAR_CLAIMS_AUDIT_2026.md").stat().st_size < 20_000


def test_sample_is_reproducible_from_the_source():
    """Byte-identical sample from the harvester — needs the MW source clone; skips without it."""
    import os  # noqa: PLC0415
    src = os.environ.get("MW_TXT") or Path.home() / "Documents/GitHub/csl-orig/v02/mw/mw.txt"
    if not Path(src).is_file():
        pytest.skip("MW source clone not on this box")
    from mw_claims import run_frame  # noqa: PLC0415
    alloc = json.loads((BOOK / "data/mw_sample_alloc.json").read_text(encoding="utf-8"))
    summary, res, _ex = run_frame(Path(src), alloc, 6058, 0, None, None)
    got = {c["id"]: c for claims in res.values() for c in claims}
    lines = {c["id"]: c for c in map(json.loads, (BOOK / "data/mw_claim_sample.jsonl").read_text(
        encoding="utf-8").splitlines()[1:])}
    assert got == lines and summary["families"] == json.loads(
        (BOOK / "data/mw_claim_frame_counts.json").read_text(encoding="utf-8"))["families"]


# ---- H8708: the Whitney witness is committed data, reproducible in CI (no WhitneyRoots clone)

def test_whitney_table_carries_provenance():
    doc = json.loads((BOOK / "data" / "whitney_root_classes.json").read_text(encoding="utf-8"))
    assert "do not edit" in doc["@generated"] and "generate_whitney_root_classes.py" in doc["@generated"]
    prov = doc["provenance"]
    assert prov["source_repo"] == "gasyoun/WhitneyRoots" and prov["source_license"] == "Apache-2.0"
    assert len(prov["source_commit"]) == 40 and len(prov["source_file_sha256"]) == 64
    assert prov["source_rows"] > 0 and "class_uncertain" in prov["rule"]


def test_whitney_classes_read_the_table_without_a_clone(monkeypatch):
    """With WHITNEY_ROOTS unset the witness reads the committed table — never the home clone."""
    from mw_verify import cli as W  # noqa: PLC0415
    monkeypatch.delenv("WHITNEY_ROOTS", raising=False)
    monkeypatch.setenv("HOME", "/nonexistent-h8708-no-clone")
    w = W.whitney_classes()
    doc = json.loads((BOOK / "data" / "whitney_root_classes.json").read_text(encoding="utf-8"))
    assert w == {root: set(v) for root, v in doc["roots"].items()}
    assert all(isinstance(x, int) for v in w.values() for x in v)


def test_whitney_regeneration_override(monkeypatch):
    """WHITNEY_ROOTS stays the override: a missing clone path yields None, as before."""
    from mw_verify import cli as W  # noqa: PLC0415
    monkeypatch.setenv("WHITNEY_ROOTS", "/nonexistent-h8708/crosswalk/roots.csv")
    assert W.whitney_classes() is None


def test_whitney_generator_reproduces_the_committed_table(tmp_path, monkeypatch):
    """Byte-identical regeneration from the local WhitneyRoots clone; skips without it."""
    import subprocess  # noqa: PLC0415
    monkeypatch.delenv("WHITNEY_ROOTS", raising=False)
    src = Path.home() / "Documents/GitHub/WhitneyRoots/crosswalk/roots.csv"
    if not src.is_file():
        pytest.skip("WhitneyRoots clone not on this box")
    out = tmp_path / "regen.json"
    subprocess.run([sys.executable, str(BOOK / "generate_whitney_root_classes.py"),
                    "--roots", str(src), "--out", str(out)], check=True, capture_output=True)
    assert out.read_bytes() == (BOOK / "data" / "whitney_root_classes.json").read_bytes()
