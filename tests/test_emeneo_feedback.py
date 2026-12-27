"""Source-bound step feedback: preserve gold and diagnose only offered options."""
import csv
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "emeneo_sandhi"


def _items():
    return json.loads((DATA / "editorial" / "feedback.json").read_text(encoding="utf8"))


def test_feedback_is_current():
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_emeneo_sandhi_feedback.py"), "--check"],
                         capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stdout + out.stderr


def test_feedback_never_changes_gold_or_option_identity():
    with (DATA / "emeneo_sandhi_drills.tsv").open(encoding="utf8", newline="") as f:
        gold = list(csv.DictReader(f, delimiter="\t"))
    items = _items()
    assert len(items) == len(gold) == 97
    assert len({x["id"] for x in items}) == 97
    for x, g in zip(items, gold):
        assert (x["id"], x["rule"], x["question"], x["answer"], x["context"]) == (
            g["id"], g["rule"], g["question"], g["answer"], g["context"])
        assert x["choices"] == g["choices"].split(" | ")
        assert list(x["errors"]) == x["choices"][1:]
        assert len(x["steps"]) >= 3
        assert all(v["first_error"] and v["kind"] for v in x["errors"].values())


def test_feedback_distinguishes_evidence_from_assessment():
    byid = {r["id"]:r for r in _items()}
    assert byid["ESD-0067"]["grade_status"] == "PUNCTUATION"
    assert byid["ESD-0093"]["grade_status"] == "REVIEW_REQUIRED"
    assert "vāgghastavant" in " ".join(byid["ESD-0093"]["steps"])
    assert "совпадает" in " ".join(byid["ESD-0078"]["steps"])
    assert byid["ESD-0078"]["errors"]["itaḥ tatas"]["kind"] == "rule-error-hypothesis"
    assert byid["ESD-0078"]["errors"]["itas-tatas"]["kind"] == "notation-only"
    assert byid["ESD-0097"]["errors"]["taṭḍiṇḍima"]["kind"] == "rule-error-hypothesis"
    assert sum(r["grade_status"] == "SANDHI" for r in byid.values()) == 95
