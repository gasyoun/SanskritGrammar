"""H4486 — Emeneo sandhi-exercises → sandhi-drills gold enrich (offline)."""
import csv
import re
from collections import Counter
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BUILDER = REPO / "scripts" / "build_emeneo_sandhi_drills.py"
TSV = REPO / "data" / "emeneo_sandhi" / "emeneo_sandhi_drills.tsv"
COLS = ["id", "type", "rule", "category", "lesson", "difficulty",
        "question", "answer", "choices", "context"]


def _rows():
    with TSV.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def test_parity_gate_passes():
    """The engine reproduces every pamphlet worked example (rules 41-71)."""
    out = subprocess.run([sys.executable, str(BUILDER), "--check"],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr


def test_at_least_50_drills():
    assert TSV.exists()
    rows = _rows()
    assert len(rows) >= 50, f"only {len(rows)} drills"


def test_gold_format_columns_and_unique_ids():
    header = TSV.read_text(encoding="utf-8").split("\n")[0].split("\t")
    assert header == COLS
    rows = _rows()
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids)), "duplicate drill ids"
    assert ids == sorted(ids), "ids not ordered"


def test_types_and_categories_valid():
    rows = _rows()
    assert {r["type"] for r in rows} <= {"join", "identify"}
    assert {r["category"] for r in rows} <= {
        "vowel coalescence", "visarga", "anusvāra / nasal", "consonant",
        "unchanged junction",
    }


def test_choices_are_4way_mcq():
    for r in _rows():
        choices = r["choices"].split(" | ")
        assert len(choices) == len(set(choices)) == 4, r["id"]
        assert choices[0] == r["answer"], r["id"]


def test_no_duplicate_question_answer():
    """Gold must not carry literal duplicate drills (pamphlet repeats junctions)."""
    seen, dups = set(), []
    for r in _rows():
        key = (r["question"], r["answer"])
        if key in seen:
            dups.append(r["id"])
        seen.add(key)
    assert not dups, f"duplicate drills: {dups}"


def test_engine_s_final_and_e_final_paths():
    """H4486 verifier round 2: junction classes the printed parity examples
    never exercise (all printed rule-59 examples are visarga-final, so the
    -s-final branch shipped broken and parity stayed 37/37). Derivations:
    rules 57+59 (s -> homorganic sibilant), 57+58 (-is/-us + vowel -> -ir/-ur),
    47 (-e -> -a before a non-a vowel, without a second coalescence)."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("build_emeneo", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    cases = [
        (("puruṣas", "ca"), "puruṣaś ca"),
        (("tatas", "ca"), "tataś ca"),
        (("pṛṣṭas", "ca"), "pṛṣṭaś ca"),
        (("itas", "tatas"), "itas tatas"),  # s before dental t stays s
        (("paraśubhis", "akṛntan"), "paraśubhir akṛntan"),
        (("araṇye", "ṛṣiḥ"), "araṇya ṛṣiḥ"),
        (("vane", "iha"), "vana iha"),
        (("tasmāi", "atra"), "tasmā atra"),
        (("sas", "rājā"), "sa rājā"),
        (("eṣas", "rājā"), "eṣa rājā"),
        (("śiśus", "roditi"), "śiśū roditi"),
    ]
    for (w1, w2), expected in cases:
        joined, _rule, _changed = mod.junction(w1, w2)
        assert joined == expected, f"{w1} + {w2}: {joined!r} != {expected!r}"


def test_context_carries_provenance():
    for r in _rows():
        assert "Emeneau&vanNooten 2nd ed." in r["context"], r["id"]


EDITORIAL = TSV.parent / "editorial"


def _read_table(path):
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    assert rows and all(None not in row and None not in row.values() for row in rows), path
    return rows


def _groups():
    return [row for path in sorted(EDITORIAL.glob("groups-*.tsv"))
            for row in _read_table(path)]


def _numbers(label):
    numbers = []
    for part in label.replace("–", "-").split(","):
        ends = list(map(int, part.split("-")))
        numbers.extend(range(ends[0], ends[-1] + 1))
    return numbers


def test_editorial_inventory():
    groups = _groups()
    assert [int(r["group_id"]) for r in groups] == list(range(1, 537))
    assert {int(r["exercise"]) for r in groups} == set(range(1, 30))
    assert all(r["prompt"] and r["ru_key"] for r in groups)
    rules = _read_table(EDITORIAL / "rules.tsv")
    assert [int(r["rule"]) for r in rules] == list(range(1, 72))
    assert Counter(r["role"] for r in rules) == {
        "самостоятельное": 39, "вспомогательное": 21, "не найдено": 10, "контроль": 1,
    }
    for name, size in [("findings", 38), ("cards", 7)]:
        records = _read_table(EDITORIAL / (name + ".tsv"))
        assert len(records) == len({r["id"] for r in records}) == size


def test_crosswalk_covers_each_drill_once():
    groups = {r["group_id"]: r for r in _groups() if 11 <= int(r["exercise"]) <= 14}
    links = _read_table(EDITORIAL / "crosswalk.tsv")
    assert len(links) == len(groups) == 57
    assert {r["group_id"] for r in links} == set(groups)
    drills = {r["id"]: r for r in _rows()}
    source = (TSV.parent / "extracted" / "emeneo-sandhi-exercises-2019.txt").read_text(
        encoding="utf-8").splitlines()
    seen = []
    basis = Counter()
    for row in links:
        group = groups[row["group_id"]]
        for key in ("exercise", "ru_items", "items_1968"):
            assert row[key] == group[key], row
        line = source[int(row["line_2019"]) - 1]
        label = row["label_2019"]
        if label == "?":
            assert row["group_id"] == "241" and row["basis"] == "stems"
            assert line.startswith(". tat- + chāyā") and group["ru_items"] == "1"
        else:
            assert line.split(".", 1)[0].replace(" ", "") == label, row
            assert _numbers(label) == _numbers(group["items_1968"]), row
            same = _numbers(label) == _numbers(group["ru_items"])
            assert row["basis"] == ("same" if same else "renumbered")
        if not row["drill_ids"]:
            assert row["note"]
            continue
        for did in row["drill_ids"].split(","):
            ctx = drills[did]["context"]
            m = re.search(r"Ex\.(\d+) item ([\d,-]+)", ctx)
            assert m and m.groups() == (row["exercise"], "1" if label == "?" else label), did
            seen.append(did)
            basis[row["basis"]] += 1
    assert len(seen) == len(set(seen)) == len(drills) == 97
    assert set(seen) == set(drills)
    assert basis == {"same": 52, "renumbered": 44, "stems": 1}


def test_readings_are_scoped_to_source_and_group():
    groups = {r["group_id"]: r for r in _groups()}
    links = {r["group_id"]: r for r in _read_table(EDITORIAL / "crosswalk.tsv")}
    readings = _read_table(EDITORIAL / "readings.tsv")
    assert {r["group_id"] for r in readings} == {"219", "230", "238", "251", "253"}
    source = (TSV.parent / "extracted" / "emeneo-sandhi-exercises-2019.txt").read_text(
        encoding="utf-8").splitlines()
    drills = {r["id"]: r for r in _rows()}
    for r in readings:
        group = r["group_id"]
        link = links[group]
        assert all(r[k] == link[k] for k in ("exercise", "label_2019"))
        assert r["extracted"] in source[int(link["line_2019"]) - 1]
        assert r["editorial"] in groups[group]["prompt"].split()
        changed = [drills[did] for did in link["drill_ids"].split(",")
                   if r["editorial"] in drills[did]["question"]]
        assert changed and all("editorial group " + group in d["context"] for d in changed)


def test_editorial_regressions():
    drills = {r["id"]: r for r in _rows()}
    for number, rule, answer in [
        (12, "E47", "araṇya ṛṣiḥ"), (21, "E57+E59", "puruṣaś ca"),
        (28, "E55", "devā rocante"), (29, "E56", "śiśū roditi"),
        (34, "E57+E58", "cakṣur nyamiṣat"), (42, "E52", "sa rājā"),
        (51, "E45", "bravīmy upāyam"), (52, "E60", "upāyaṃ cintayet"),
        (67, "E-none", "iti. sas"), (70, "E67", "sthānāc caliṣyati"),
        (75, "E-none", "kadā cit"), (89, "E67", "tacchāyā"),
    ]:
        row = drills[f"ESD-{number:04d}"]
        assert (row["rule"], row["answer"]) == (rule, answer), row
    assert "editorial group 241" in drills["ESD-0089"]["context"]


def test_curated_distractors_replace_reversals_and_bind_locus():
    records = _read_table(EDITORIAL / "distractors.tsv")
    drills = {r["id"]: r for r in _rows()}
    links = {did: row["group_id"] for row in _read_table(EDITORIAL / "crosswalk.tsv")
             for did in row["drill_ids"].split(",") if did}
    assert len(records) == len({r["drill_id"] for r in records}) == 18
    assert Counter(drills[r["drill_id"]]["type"] for r in records) == {"identify": 17, "join": 1}
    for row in records:
        d = drills[row["drill_id"]]
        assert (d["answer"], d["rule"], links[d["id"]]) == (
            row["answer"], row["rule"], row["group_id"]), row
        assert d["choices"].split(" | ")[1] == row["distractor"], row
        assert all(row[k] for k in ("error_code", "contrast_source", "whitney_sections", "reason_ru")), row
    for d in drills.values():
        assert d["answer"][::-1] not in d["choices"].split(" | ")[1:], d["id"]
    assert drills["ESD-0078"]["answer"] == "itas tatas"
    assert drills["ESD-0078"]["choices"].split(" | ")[1] == "itaḥ tatas"
    assert drills["ESD-0067"]["answer"] == "iti. sas"
    assert "ESD-0067" not in {r["drill_id"] for r in records}


def test_curated_distractors_fail_closed_for_unknown_or_stale_loci():
    import importlib.util
    import pytest

    spec = importlib.util.spec_from_file_location("build_emeneo", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    records = mod.editorial_distractors()
    row = records["ESD-0005"]
    answer = row["answer"]
    with pytest.raises(ValueError, match="Missing or stale"):
        mod._distractors(answer, answer, "ESD-NEW", row["rule"], records)
    with pytest.raises(ValueError, match="Missing or stale"):
        mod._distractors(answer, answer, "ESD-0005", "E44", records)
    with pytest.raises(ValueError, match="no longer describes"):
        mod._distractors(answer, "other surface", "ESD-0005", row["rule"], records)
    bad = {**records, "ESD-0005": {**row, "distractor": answer[::-1]}}
    with pytest.raises(ValueError, match="Invalid curated"):
        mod._distractors(answer, answer, "ESD-0005", row["rule"], bad)


def test_restored_compound_loci_use_append_only_ids():
    drills = {r["id"]: r for r in _rows()}
    links = {row["group_id"]: row for row in _read_table(EDITORIAL / "crosswalk.tsv")}
    for did, group, rule, answer in [
        ("ESD-0096", "208", "E43", "jñāneśa"),
        ("ESD-0097", "243", "E67+E71", "taḍḍiṇḍima"),
        ("ESD-0098", "244", "E68", "vidyullekhā"),
    ]:
        assert (drills[did]["rule"], drills[did]["answer"]) == (rule, answer)
        assert links[group]["drill_ids"] == did
        assert "editorial group " + group in drills[did]["context"]
    assert all(not links[group]["drill_ids"] for group in ("214", "215", "246"))
    assert drills["ESD-0095"]["answer"] == "vāgīśa"
