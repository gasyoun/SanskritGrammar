"""Exact reference index for all 71 Emeneau rules (offline source anchors)."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "emeneo_sandhi"
W3 = ROOT / "WhitneyGrammar_1889" / "03_Rules_of_Euphonic_Combination.mdx"
W9 = ROOT / "WhitneyGrammar_1889" / "09_The_Present_System.mdx"


def _table(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def test_rule_concordance_covers_exact_71_ids_and_bounds():
    rows = _table(DATA / "editorial" / "rule-concordance.tsv")
    assert [int(x["rule"]) for x in rows] == list(range(1, 72))
    assert {x["status"] for x in rows} == {
        "DIRECT", "SUPPLEMENTED", "COMPARATIVE", "PARTIAL", "CITATION_CONFLICT"}
    assert {int(x["rule"]) for x in rows if x["status"] == "CITATION_CONFLICT"} == {21,42,56,59}
    assert all(x["scope_note"] for x in rows)
    for x in rows:
        p = x["panini_links"].split(";")
        assert all(re.fullmatch(r"[1-8]\.[1-4]\.\d+", i) for i in p)
        assert len(p) == len(x["panini_urls"].split(";"))
        assert len(x["whitney_verified"].split(";")) == len(x["whitney_urls"].split(";"))
    by_rule = {int(x["rule"]): x for x in rows}
    assert by_rule[42]["author_panini"] == "6.1.104"
    assert by_rule[42]["panini_links"] == "6.1.88"
    assert "6.3.111" in by_rule[56]["panini_links"] and "8.3.14" in by_rule[56]["panini_links"]


def test_rule_concordance_source_line_anchors():
    rows = _table(DATA / "editorial" / "rule-concordance.tsv")
    em = (DATA / "extracted" / "emeneo-sandhi-exercises-2019.txt").read_text(encoding="utf-8").splitlines()
    w = {"III": W3.read_text(encoding="utf-8").splitlines(),
         "IX": W9.read_text(encoding="utf-8").splitlines()}
    for x in rows:
        assert em[int(x["em_line"])-1].lstrip().startswith(x["rule"] + ".")
        for ref in x["whitney_verified"].split(";"):
            m = re.match(r"(\d+)[a-z]?@(III|IX):(\d+)", ref)
            assert m, ref
            n, ch, line = m.groups()
            source = w[ch][int(line)-1]
            if n == "218":
                assert "217. Final" in source and "misnumbered" in ref
            else:
                assert f"[**§{n}**]" in source
