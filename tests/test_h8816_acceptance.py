from __future__ import annotations
import copy,json,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import h8816_acceptance as h

def test_inventory_and_denominators():
    rows=h.inventory()
    assert len(rows)==124
    for lesson,expected in {"XVIII":(6,13,13),"XXX":(6,11,11),"XXXI":(5,9,10)}.items():
        x=[r for r in rows if r["lesson"]==lesson]
        assert (sum(r["kind"]=="rule" for r in x),sum(r["direction"]=="SA-RU" for r in x),sum(r["direction"]=="RU-SA" for r in x))==expected
    assert len({r["id"] for r in rows})==len(rows)
    assert h.lint(rows,h.seed(rows))==[]

def test_duplicate_and_gap():
    r=h.inventory(); ledger=h.seed(r)
    assert any("duplicate" in e for e in h.lint(r,ledger+[ledger[0]]))
    assert any("missing" in e for e in h.lint(r,ledger[1:]))

def test_unsupported_and_fixed_exclusion():
    r=h.inventory(); ledger=h.seed(r)
    a=next(x for x in ledger if x["status"]=="unsearched")
    a.update(status="supported",reason="model says yes",reviewed=True)
    assert any("receipt" in e for e in h.lint(r,ledger))
    b=next(x for x in ledger if x["status"]=="excluded"); b["status"]="unsearched"
    assert any("fixed exclusion" in e for e in h.lint(r,ledger))

def test_source_class_and_quote(tmp_path):
    r=h.inventory(); ledger=h.seed(r)
    a=next(x for x in ledger if x["stream"]=="whitney" and x["status"]=="unsearched")
    path=tmp_path/"KnauerFrazy_1908"/"fake.mdx"; path.parent.mkdir();path.write_text("exact",encoding="utf8")
    a.update(status="proposed",reason="candidate",evidence=[dict(path="KnauerFrazy_1908/fake.mdx",line=1,excerpt="not exact!",relation="whitney")])
    errors=h.lint(r,ledger,tmp_path)
    assert any("source class" in e for e in errors)
    assert any("excerpt mismatch" in e for e in errors)

def test_receipt_binds_evidence(tmp_path):
    r=h.inventory(); ledger=h.seed(r)
    a=next(x for x in ledger if x["stream"]=="whitney" and x["status"]=="unsearched")
    file=tmp_path/"WhitneyGrammar_1889"/"test.mdx";file.parent.mkdir();file.write_text("valid source",encoding="utf8")
    a.update(status="supported",reason="reviewed",reviewed=True,evidence=[dict(path="WhitneyGrammar_1889/test.mdx",line=1,excerpt="valid source",relation="whitney")])
    reviews={a["item_id"]+"|whitney":dict(reviewer="Sol verification fixture",verdict="PASS",evidence_sha256=h.sha(h.dump(a["evidence"]).encode()))}
    assert h.lint(r,ledger,tmp_path,reviews)==[]
    a["evidence"][0]["excerpt"]="valid"
    assert any("receipt" in e for e in h.lint(r,ledger,tmp_path,reviews))

def test_immutable_snapshot(tmp_path):
    m={};texts={}; canonical=tmp_path/"canonical";canonical.mkdir()
    for root in ("kf","Sru","tap","dfS"):
        for d in ("mw","apte","pwg"):
            key=f"{root}|{d}_ru";head="kar" if (root,d)==("kf","pwg") else root
            page=canonical/(head+".html");page.write_bytes(head.encode());texts[key]="тест "+key
            m[key]={"head":head,"page_sha256":h.sha(page.read_bytes()),"sha256":h.sha(texts[key].encode())}
    manifest=tmp_path/"reference.json"; manifest.write_text(h.dump(m),encoding="utf8"); pin=h.sha(manifest.read_bytes())
    cache=tmp_path/"verified_ru.json";cache.write_text(h.dump(texts),encoding="utf8")
    assert h.preflight(manifest,tmp_path,pin)==[]
    (canonical/"kf.html").unlink()
    errors=h.preflight(manifest,tmp_path,pin); assert len(errors)==2 and all("kf|" in e for e in errors)
    (canonical/"kf.html").write_bytes(b"changed");assert len(h.preflight(manifest,tmp_path,pin))==2
    (canonical/"kf.html").write_bytes(b"kf")
    texts["kf|mw_ru"]="changed";del texts["dfS|pwg_ru"];cache.write_text(h.dump(texts),encoding="utf8")
    assert len(h.preflight(manifest,tmp_path,pin))==2
    assert h.sha(manifest.read_bytes())==pin
    manifest.write_text("{}")
    with pytest.raises(ValueError,match="immutable"):h.preflight(manifest,tmp_path,pin)

def test_source_drift(tmp_path):
    src=tmp_path/h.SOURCE;src.parent.mkdir();src.write_bytes(b"wrong")
    with pytest.raises(ValueError,match="pinned edition"): h.inventory(tmp_path)

def test_discretionary_exclusion_needs_review():
    rows=h.inventory(); ledger=h.seed(rows); a=next(r for r in ledger if r["status"]=="unsearched")
    a.update(status="excluded",reason="model decided irrelevant")
    assert any("discretionary exclusion" in e for e in h.lint(rows,ledger))

def test_selected_surface_anchors():
    selected=h.selected_rows()
    assert len(selected)==6
    assert [x["id"] for x in selected if x["id"].startswith("XXXI.")]==["XXXI.lex.1","XXXI.lex.2"]

def test_xxxi_witness_regression():
    import re,unicodedata
    root=h.ROOT
    def norm(s):
        return "".join(x for x in unicodedata.normalize("NFC",re.sub(r"\^\d+\^","",s).replace("\u00ad","")) if not x.isspace())
    b=(root/h.SOURCE).read_text(encoding="utf8").splitlines()
    kn=(root/"KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx").read_text(encoding="utf8").splitlines()
    ko=(root/"KocherginaUchebnik_1998/Kochergina_unicode.mdx").read_text(encoding="utf8").splitlines()
    sa=[x.strip() for x in re.split("[।॥]",b[4574]) if x.strip()]
    for i in (6,8): assert norm(sa[i-1]) in norm(kn[73])
    assert norm(sa[6]) not in norm(kn[73])
    assert norm(sa[6]).replace("राज्ञो","रज्ञो") in norm(kn[73])
    for i in (2,3,4): assert norm(sa[i-1]) in norm("".join(ko[8346:8354]))
    assert norm(sa[0]) not in norm(kn[73])  # supplied witness only; not whole-book absence

def test_xxx_witness_regression():
    import re,unicodedata
    root=h.ROOT
    def norm(s): return "".join(c for c in unicodedata.normalize("NFC",re.sub(r"\^\d+\^","",s).replace("\u00ad","")) if not c.isspace())
    b=(root/h.SOURCE).read_text(encoding="utf8").splitlines()
    kn=(root/"KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx").read_text(encoding="utf8").splitlines()
    ko=(root/"KocherginaUchebnik_1998/Kochergina_unicode.mdx").read_text(encoding="utf8").splitlines()
    sa=[x.strip() for x in re.split("[।॥]",b[4326]) if x.strip()]
    for i in (4,7,11): assert norm(sa[i-1]) in norm(kn[162])
    assert norm(sa[0]) not in norm(kn[162])
    assert norm(sa[0]).replace("च्छ","छ") in norm(kn[162])
    assert norm(sa[7]) not in norm(kn[154])
    assert norm(sa[7]).replace("माेक्तव्य","मोक्तव्य") in norm(kn[154])
    assert norm(sa[0]) in norm(ko[5746])
    assert norm(sa[3]) not in norm(ko[5746])

def test_apte_real_headers_not_inline_references():
    import re
    from ru_concordance_data import ANCHOR_FILES
    rel,pat=ANCHOR_FILES["apte"]
    src=(h.ROOT/rel).read_text(encoding="utf8")
    for num in ("155","172","180"):
        assert re.search(pat.format(tail=num),src,re.M)
        assert not re.search(pat.format(tail=num),"cross-reference § "+num+".",re.M)
        assert not re.search(pat.format(tail=num),"**§ "+num+"9**",re.M)

def test_precise_pilot_return():
    import csv
    p=h.ROOT/"LessonConcordance/occurrence_roundtrip/occurrences.tsv"
    with p.open(encoding="utf8") as f: row=next(r for r in csv.DictReader(f,delimiter="\t") if r["occurrence_id"]=="taptum-c0045")
    assert row["source_url"].endswith("Buhler_Unicode.mdx#L4327")
    assert "तप्तुं" in (h.ROOT/h.SOURCE).read_text(encoding="utf8").splitlines()[4326]

def test_check_accepts_expanded_coverage_but_keeps_holds(tmp_path, monkeypatch, capsys):
    source = tmp_path / h.SOURCE
    source.parent.mkdir(parents=True)
    source.write_bytes((h.ROOT / h.SOURCE).read_bytes())
    (tmp_path / h.REPORT).mkdir(parents=True)
    coverage = tmp_path / "LessonConcordance/reports/ru_concordance_coverage.json"
    coverage.parent.mkdir(parents=True)
    args = ["--root", str(tmp_path)]
    monkeypatch.setattr(sys, "argv", ["h8816_acceptance.py", "generate", *args])
    assert h.main() == 0
    capsys.readouterr()

    def check(rows):
        coverage.write_text(json.dumps({"coverage": rows}), encoding="utf-8")
        monkeypatch.setattr(sys, "argv", ["h8816_acceptance.py", "check", *args])
        assert h.main() == 2  # no scholarly acceptance from a fresh ledger
        return capsys.readouterr().out

    pilot = {lesson: {"broken": 0} for lesson in h.LESSONS}
    expanded = {**pilot, "I": {"broken": 0}}
    assert "HOLD: unresolved questions" in check(pilot)
    assert "HOLD: unresolved questions" in check(expanded)
    blocked = "HOLD: missing lesson coverage or broken concordance loci"
    for lesson in ("XVIII", "XXX", "XXXI"):
        assert blocked in check({k: v for k, v in expanded.items() if k != lesson})
        assert blocked in check({**expanded, lesson: {"broken": 1}})
    assert blocked in check({**expanded, "I": {"broken": 1}})
