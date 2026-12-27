"""Supplemental Emeneau exercises: source-bound witnesses, not corpus frequency."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "emeneo_sandhi"
ED = DATA / "editorial"
WHITNEY = ROOT / "WhitneyGrammar_1889" / "03_Rules_of_Euphonic_Combination.mdx"


def _table(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def test_supplement_covers_exact_historical_missing_rules():
    missing = {int(row["rule"]) for row in _table(ED / "rules.tsv")
               if row["role"] == "не найдено"}
    cards = _table(ED / "supplemental-rules.tsv")
    assert {int(row["rule"]) for row in cards} == missing == {8,11,12,15,16,23,27,40,49,54}
    assert len(cards) == len(missing)
    assert [int(row["rule"]) for row in cards if row["status"] == "THEORETICAL_ONLY"] == [27]
    assert sum(row["status"] == "REFERENCE_EXAMPLE" for row in cards) == 9
    assert all(row["question"] and row["answer"] and row["step"] for row in cards)


def test_supplement_primary_witnesses_read_back():
    em = (DATA / "extracted" / "emeneo-sandhi-exercises-2019.txt").read_text(encoding="utf-8").splitlines()
    w = WHITNEY.read_text(encoding="utf-8").splitlines()
    for row in _table(ED / "supplemental-rules.tsv"):
        a = em[int(row["em_line"]) - 1]
        b = w[int(row["w_line"]) - 1]
        assert a.lstrip().startswith(row["rule"] + "."), row
        assert row["em_token"] in a, row
        assert row["w_token"] in b, row
        if row["status"] == "THEORETICAL_ONLY":
            assert "without occurrences" in a and "no occurrence" in b
