"""Tests for the GOV window probe (mw_verify.window, verdicts.v_gov_window — H8710). The probe runs
on a small SQLite fixture with the DCS schema; no corpus is needed. What is checked: the window
itself (distance, the headword's own tokens, the compound marker), the class baseline and the
excess, the pre-registered rule, the seeded sample and the validation that decides whether the
window reading may rule.
"""
import json
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "MonierWilliams_1899"
if str(BOOK) not in sys.path:
    sys.path.insert(0, str(BOOK))

from mw_verify import window as W  # noqa: E402
from mw_verify import verdicts as V  # noqa: E402
from mw_verify.adjkey import article_key  # noqa: E402

PREREG = json.loads((BOOK / "data/mw_preregistration.json").read_text(encoding="utf-8"))
REGISTERED = json.loads((BOOK / "data/mw_preregistration_gov_window.json").read_text(encoding="utf-8"))
WG = PREREG["gov_window"]
TH = WG["thresholds"]
(FORM, LEMMA, UPOS, CASE) = range(4)  # a fixture token is (form, lemma, upos, case)


def make_db(path, texts, sentences):
    """texts: [name]; sentences: {name: [[(form, lemma, upos, case), …], …]}."""
    con = sqlite3.connect(path)
    con.executescript("""
        create table lemma (lemma_id integer primary key, lemma text, grammar text, preverbs text);
        create table text (text_id integer primary key, name text, has_dependencies integer default 0);
        create table chapter (chapter_id integer primary key, text_id integer);
        create table sentence (id integer primary key autoincrement, sent_id text, chapter_id integer,
                               sent_counter text, sent_subcounter text, text_sandhied text);
        create table token (id integer primary key autoincrement, sentence_id integer, idx integer, form text,
                            lemma text, lemma_id integer, upos text, head integer, deprel text, m_unsandhied text,
                            feat_case text, feat_gender text, feat_number text, feat_verbform text, feat_voice text,
                            feat_tense text, feat_mood text, feat_person text);
    """)
    lemmas, sid = {}, 0
    for i, name in enumerate(texts, 1):
        con.execute("insert into text values (?, ?, 0)", (i, name))
        con.execute("insert into chapter values (?, ?)", (i, i))
        for toks in sentences.get(name, []):
            sid += 1
            con.execute("insert into sentence (sent_id, chapter_id, text_sandhied) values (?, ?, ?)",
                        (f"s{sid}", i, " ".join(t[FORM] for t in toks)))
            for idx, t in enumerate(toks, 1):
                if t[LEMMA] not in lemmas:
                    lemmas[t[LEMMA]] = len(lemmas) + 1
                    con.execute("insert into lemma values (?, ?, '', '')", (lemmas[t[LEMMA]], t[LEMMA]))
                con.execute("insert into token (sentence_id, idx, form, lemma, lemma_id, upos, m_unsandhied, feat_case) "
                            "values (?, ?, ?, ?, ?, ?, ?, ?)", (sid, idx, t[FORM], t[LEMMA], lemmas[t[LEMMA]], t[UPOS],
                                                                t[FORM], t[CASE]))
    con.commit()
    return con


@pytest.fixture
def con(tmp_path):
    # sentence 1, thirteen tokens: the window of the head at idx 6 reaches idx 1–11 at N = 5
    long = [(f"w{i}", f"l{i}", "NOUN", "Acc") for i in range(1, 14)]
    long[5] = ("gacchati", "gam", "VERB", None)
    long[8] = ("rāja", "rājan", "NOUN", "Cpd")            # a compound marker is not a case
    long[9] = ("puruṣaḥ", "puruṣa", "NOUN", "Nom")
    long[10] = ("gacchan", "gam", "VERB", None)           # a token of the headword lemma: never its own dependent
    # sentence 2, two tokens of a noun headword: each window leaves the other out
    wood = [("vanam", "vana", "NOUN", "Acc"), ("rāmasya", "rāma", "NOUN", "Gen"), ("vane", "vana", "NOUN", "Loc")]
    c = make_db(tmp_path / "dcs.sqlite", ["Mahābhārata", "Ṛgveda"], {"Mahābhārata": [long, wood], "Ṛgveda": [
        [("agne", "agni", "NOUN", "Voc"), ("raṇāya", "raṇa", "NOUN", "Dat")]]})
    yield c
    c.close()


def test_window_distance_and_what_is_counted(con):
    assert W.counts(con, ["gam"], 5) == [("Mahābhārata", "Acc", 11), ("Mahābhārata", "Nom", 2)]
    assert W.counts(con, ["gam"], 4)[0][2] == 10          # idx 1 lies at distance 5: in at N = 5, out at N = 4
    assert W.counts(con, ["gam"], 1) == [("Mahābhārata", "Acc", 3), ("Mahābhārata", "Nom", 1)]
    assert W.counts(con, ["vana"], 5) == [("Mahābhārata", "Gen", 2)]   # rāmasya in both windows; vana never
    assert W.counts(con, ["agni"], 5) == [("Ṛgveda", "Dat", 1)]


def test_baseline_per_class_and_the_excess(con):
    base = W.baselines(con)
    assert base["epic"] == {"acc": 0.7692, "gen": 0.0769, "loc": 0.0769, "nom": 0.0769} and base["veda"] == {"dat": 0.5, "voc": 0.5}
    epic = {"Mahābhārata": "epic", "Ṛgveda": "veda"}
    ev = W.evidence([("Mahābhārata", "Acc", 3), ("Mahābhārata", "Nom", 1)], ["acc"], base, epic, 5, 7)
    assert ev["n"] == 4 and ev["tokens"] == 7 and ev["union"] == {
        "hit": 3, "share": 0.75, "baseline": 0.7692, "excess": -0.0832, "significant": False}
    mix = W.evidence([("Mahābhārata", "Acc", 3), ("Ṛgveda", "Dat", 1)], ["dat"], base, epic, 5, 7)
    assert mix["union"]["baseline"] == 0.125 and mix["union"]["excess"] == 0.1429   # the mix of the claim's windows
    assert W.evidence([], ["dat"], base, epic, 5, 0)["union"] is None


def ev(excess, sig=True, n=400, each=None):
    case = {"share": 0.4, "baseline": 0.2, "excess": excess, "significant": sig}
    return {"window": 5, "tokens": 90, "n": n, "union": dict(case), "each": each or {"acc": case}}


def test_the_window_rule_on_synthetic_evidence():
    one = {"cases": ["acc"], "m": "(acc.)"}
    assert V.v_gov_window(one, ev(0.3), TH, 100, False)["reason"] == "lemma-not-in-dcs"
    assert V.v_gov_window({"cases": [], "m": "(comp.)"}, ev(0.3), TH, 100, True)["reason"] == "no-relation"
    assert V.v_gov_window(one, ev(0.3, n=99), TH, 100, True)["reason"] == "below-exposure"
    assert V.v_gov_window(one, ev(0.3, sig=False), TH, 100, True)["verdict_fact"] == "FALSE"
    assert V.v_gov_window(one, ev(0.03), TH, 100, True)["verdict_fact"] == "FALSE"
    assert V.v_gov_window(one, ev(0.07), TH, 100, True)["verdict_fact"] == "OVERSTATED"
    assert V.v_gov_window(one, ev(0.2), TH, 100, True)["verdict_fact"] == "TRUE"
    two = {"cases": ["acc", "dat"], "m": "(acc. or dat.)"}
    thin = {"acc": {"share": 0.4, "baseline": 0.2, "excess": 0.25, "significant": True},
            "dat": {"share": 0.05, "baseline": 0.04, "excess": 0.01, "significant": True}}
    assert V.v_gov_window(two, ev(0.2, each=thin), TH, 100, True)["verdict_fact"] == "OVERSTATED"   # dat is thin
    assert V.v_gov_window(two, ev(0.2), TH, 100, True)["verdict_fact"] == "TRUE"
    assert "excess 25.0 %" in V.v_gov_window(one, ev(0.25), TH, 100, True)["number"]


def test_preregistration_of_the_window_is_what_the_code_reads():
    assert WG["window"] == 5 and WG["exposure_min"] == 100 and TH == {"true": 0.10, "over": 0.05, "alt_each_min": 0.02}
    assert WG["validation"] == {"seed": 8710, "false_max": 0.10, "min_hits": 30, "file": "data/mw_gov_window_validation.json"}
    text = {k: v for k, v in REGISTERED.items() if k != "_comment"}  # the block as committed before the first run
    assert text["window"] == WG["window"] and text["thresholds"] == TH and text["rule"] == WG["rule"]
    assert text["exposure_min"] == WG["exposure_min"] and all(text["validation"][k] == v for k, v in WG["validation"].items())
    assert text["validation"]["sample"].startswith("hits of a claim are ordered by key") and text["expected"] and text["period_gap"]
    for name in ("mw_preregistration.json", "mw_preregistration_gov_window.json"):
        assert (BOOK / "data" / name).stat().st_size < 20_000


def gov(i, lemmas, cases, verdict="TRUE"):
    return {"id": f"MW-GOV-{i}", "family": "GOV", "lemma": lemmas[0], "dcs_lemmas": lemmas,
            "ev": {"n_dep": 4}, "tree": {"verdict_fact": "UNTESTABLE", "reason": "below-exposure", "number": "t", "note": ""},
            "window": {"verdict_fact": verdict, "reason": None, "number": "w", "n": 300, "cases": cases},
            "verdict_fact": "UNTESTABLE", "verdict_pedagogy": "JUSTIFIED", "reason": "below-exposure", "number": "t"}


def test_the_seeded_sample_and_the_validation_that_rules(con, tmp_path):
    small = dict(WG, validation=dict(WG["validation"], min_hits=3))
    rs = [gov(1, ["gam"], ["acc"]), gov(2, ["vana"], ["gen"]), gov(3, ["agni"], ["nom"], "UNTESTABLE")]
    got = W.sample(con, rs, small)
    assert len(got) == 4 and [h["claim"] for h in got] == ["MW-GOV-1", "MW-GOV-1", "MW-GOV-2", "MW-GOV-2"]
    keys = sorted(W.key(1, i, 8710) for i in (1, 2, 3, 4, 5, 7, 7, 8, 8, 12, 13))   # every hit of sentence 1 …
    assert sorted(W.key(1, h["hit_idx"], 8710) for h in got[:2]) == keys[:2]         # … the two smallest are drawn
    assert {k: got[0][k] for k in ("claim", "lemma", "case", "sentence_id", "text")} == {
        "claim": "MW-GOV-1", "lemma": "gam", "case": "acc", "sentence_id": 1, "text": "Mahābhārata"}
    f = tmp_path / "val.json"
    assert W.validation(rs, small, got, f)["accepted"] is False       # no file: nothing was read
    hits = [dict(h, verdict=True, reason="") for h in got]
    f.write_text(json.dumps({"_generated": W.GENERATED, "hits": hits, **W.tally(hits)}), encoding="utf-8")
    val = W.validation(rs, small, got, f)
    assert val["accepted"] and (val["n"], val["false"], val["false_share"]) == (4, 0, 0.0)
    hits[1].update(verdict=False, reason="an argument of another verb")
    f.write_text(json.dumps({"hits": hits, **W.tally(hits)}), encoding="utf-8")
    assert W.validation(rs, small, got, f)["accepted"] is False       # one false in four is above 10 %
    lenient = dict(small, validation=dict(small["validation"], false_max=0.30))
    assert W.validation(rs, lenient, got, f)["accepted"]
    f.write_text(json.dumps(W.skeleton([dict(h, claim="MW-GOV-9") for h in got], f)), encoding="utf-8")
    assert W.validation(rs, lenient, got, f)["accepted"] is False     # a file from another sample rules nothing
    f.write_text(json.dumps({"hits": [dict(h, verdict=None) for h in hits], "n": 4, "false": 1, "false_share": 0.25}),
                 encoding="utf-8")
    assert W.validation(rs, lenient, got, f)["tally_fresh"] is False  # unread hits cannot be accepted
    kept = W.skeleton(got, tmp_path / "new.json")
    assert all(h["verdict"] is None and h["reason"] == "" for h in kept["hits"]) and kept["n"] == 0


def test_promotion_and_the_two_readings_side_by_side():
    rs = [gov(1, ["gam"], ["acc"]), gov(2, ["vana"], ["gen"], "FALSE"), gov(3, ["agni"], ["nom"], "UNTESTABLE")]
    W.promote(rs, official=False)
    assert [r["verdict_fact"] for r in rs] == ["UNTESTABLE"] * 3 and rs[0]["n"] == 4    # the trees still rule
    s = W.summary(rs, {"accepted": False}, WG)
    assert s["status"] == "draft" and s["window_size"] == 5 and s["tree"]["judged"] == 0 and s["window"] == {
        "judged": 2, "counts": {"TRUE": 1, "OVERSTATED": 0, "FALSE": 1, "UNTESTABLE": 1},
        "untestable_reasons": {None: 1}} and s["gained"] == 2 and s["conflict"] == 0
    W.promote(rs, official=True)
    assert [(r["verdict_fact"], r["verdict_pedagogy"], r["number"], r["n"]) for r in rs] == [
        ("TRUE", "JUSTIFIED", "w", 300), ("FALSE", "MISLEADING", "w", 300), ("UNTESTABLE", "JUSTIFIED", "w", 300)]


def test_period_marked_government_claims_read_by_class(con):
    row = {"id": "MW-PERIOD-1", "lemma": "gam", "L": "29881", "pc": "171,1", "line": 105696, "m": "Class. acc.",
           "quote": "…to go (Ved. with dat. or voc.; Class. acc. or comp.)"}
    adj = {article_key(row): {"probe_gap": "x"}}
    classes = {"Mahābhārata": "epic", "Ṛgveda": "veda"}
    gap = W.period_gap(con, [row, dict(row, id="MW-PERIOD-2", lemma="lopas", line=105697)], adj,
                       WG, W.baselines(con), classes)   # the second row's own article key misses the dict
    assert len(gap) == 1 and gap[0]["verdict_fact"] == "UNTESTABLE"   # both classes are far below the exposure of 100
    assert [(r["class"], r["cases"]) for r in gap[0]["classes"]] == [("veda", ["dat", "voc"]), ("classical", ["acc"])]
    rs = [{"id": "MW-PERIOD-1", "family": "PERIOD", "verdict_fact": "UNTESTABLE", "reason": "probe-gap", "harvest_fp": False}]
    gap[0]["verdict_fact"] = "OVERSTATED"
    W.promote_gap(rs, gap, official=False)
    assert rs[0]["reason"] == "probe-gap" and rs[0]["window_period"] is gap[0]   # a draft only shows the reading …
    W.promote_gap(rs, gap, official=True)
    assert rs[0]["verdict_fact"] == "OVERSTATED" and rs[0]["reason"] is None   # … a validated reading rules
    assert W.summary(rs + [gov(1, ["gam"], ["acc"])], {"accepted": False}, WG)["period_probe_gap"] == [
        {"id": "MW-PERIOD-1", "lemma": "gam", "verdict_fact": "OVERSTATED", "classes": gap[0]["classes"]}]


def test_show_prints_a_sentence_token_by_token(con):
    text = W.show(con, 1, 6)
    assert "[1] Mahābhārata" in text and "<< HIT" in text.splitlines()[7] and "  6 gacchati" in text.splitlines()[7]
    assert W.show(con, 999) == "sentence 999: not in the snapshot"


def test_validation_file_is_book_relative(tmp_path):
    """H8717 — the committed table must not pin the worktree that first wrote it."""
    default = BOOK / "data/mw_gov_window_validation.json"
    assert W.validation_file(default) == "data/mw_gov_window_validation.json"
    assert W.validation_file(str(default)) == "data/mw_gov_window_validation.json"
    assert W.validation_file(None) is None
    assert W.validation_file(tmp_path / "val.json") == "val.json"   # outside the book: bare name, never a machine path
    stats = json.loads((BOOK / "data/mw_claim_stats.json").read_text(encoding="utf-8"))
    assert stats["summary"]["gov_window"]["validation"]["file"] == "data/mw_gov_window_validation.json"
