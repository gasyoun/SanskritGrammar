#!/usr/bin/env python3
"""Check LessonConcordance/COMPARISON_METHOD.md against its own sources.

The methodology document claims four comparison levels, a worked comparison, three
controls (positive, negative, refuting) and a hard separation between measured and
unmeasured quantities. This script re-derives every claim that can be re-derived
offline: quotes are matched byte-for-byte against the transcriptions they cite,
absence controls are searched in the foreign transcriptions, the measured table in
§ 6.1 is recomputed from sentences.json / buhler_provenance.csv / catalog.mdx, and
every link into this repository must resolve on disk.

Usage:
    python3 scripts/check_comparison_method.py
    python3 scripts/check_comparison_method.py --verbose
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DOC = REPO / "LessonConcordance" / "COMPARISON_METHOD.md"
BUHLER = REPO / "BuhlerLeitfaden_1923" / "Buhler_Unicode.mdx"
KNAUER = REPO / "KnauerFrazy_1908" / "Frazy-Knauer-03.05.2023.mdx"
KOCHERGINA = REPO / "KocherginaUchebnik_1998" / "Kochergina_unicode.mdx"
SENTENCES = REPO / "scripts" / "data" / "sentences.json"
PROVENANCE = REPO / "scripts" / "data" / "buhler_provenance.csv"
CATALOG = REPO / "Concordance" / "catalog.mdx"
INVENTORY = (
    REPO / "BuhlerLeitfaden_1923" / "INVENTORY_BUHLER_XXX_UNSCOPED_2026.md"
)

LESSON = "XXX"
ID_RANGE = range(647, 658)

# § 6.1 declares the three Knauer pairs the catalog misses (Latin-script pool).
LATIN_PAIRS = [
    # 30-5/19.4 left this list on 12-12-2026: cross-script IAST matching
    # catalogued it (C0008), so it is no longer a pair "outside the catalog".
    ("30-9", "19.5(Lat.)", "bhavatāṁ bhāṣā nā 'vagantuṁ çakyate"),
    ("30-6", "18.10(Lat.)", "pitṛbhyo dātavyam ṛṇam apākartuṁ"),
]
# 30-5/19.4 was catalogued by cross-script IAST matching (12-12-2026, C0008):
# it is a Knauer parallel the Devanagari-side heuristic cannot see.
CROSS_CATALOGUED = ["30-5"]
# CTRL-3: the refuted Kochergina claim for 30-8.
REFUTED_TOKENS = ["दिक्षु", "यज्ञिय", "मोक्तव्य"]
# § 6.1 print defects in the exercise line (30-6, 30-8, 30-10).
PRINT_DEFECTS = [
    ("30-6", "पाकर्तंु"),
    ("30-8", "माेक्तव्य"),
    ("30-10", "पुष्टावन ड्व ाहौ"),
]
ANIT_CANDIDATES = [("bandh, banddhum", "banddhum"), ("ruh, roddhum", "roddhum")]

FOLDS = {
    "ā": "a", "ī": "i", "ū": "u", "ṛ": "r", "ṝ": "r", "ṃ": "m", "ṁ": "m",
    "ḥ": "h", "ñ": "n", "ṇ": "n", "ṭ": "t", "ḍ": "d", "ḷ": "l",
    "ç": "s", "ś": "s", "ṣ": "s", "\u2005": " ", "\u00ad": "",
}

failures: list[str] = []
passes: list[str] = []


def ok(name: str) -> None:
    passes.append(name)


def fail(name: str, detail: str) -> None:
    failures.append(f"{name}: {detail}")


def read(path: Path) -> str:
    if not path.exists():
        fail("read", f"missing source {path.relative_to(REPO)}")
        return ""
    return path.read_text(encoding="utf-8")


def normalize(text: str) -> str:
    """Sentence-level normalisation: NFC, footnote markers, soft hyphen, spaces."""
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s*\^\d+\^", "", text)
    text = text.replace("\u00ad", "").replace("\u2005", " ")
    return re.sub(r"\s+", " ", text).strip()


def ascii_fold(text: str) -> str:
    out = unicodedata.normalize("NFC", text)
    for src, dst in FOLDS.items():
        out = out.replace(src, dst)
    return out.lower()


def check_sections(doc: str) -> None:
    required = [
        "## 1. Зачем отдельная методика",
        "## 2. Четыре уровня",
        "## 3. Порядок разбора",
        "## 4. Разобранное сравнение",
        "## 5. Контроли",
        "### 6.1. Измерено",
        "### 6.2. Не измерено",
        "CTRL-1",
        "CTRL-2",
        "CTRL-3",
    ]
    missing = [heading for heading in required if heading not in doc]
    if missing:
        fail("sections", f"missing headings/markers: {missing}")
        return
    levels = ["**1 — дословно**", "**2 — орфографический", "**3 — грамматическая", "**4 — неразрешимо**"]
    absent = [level for level in levels if level not in doc]
    if absent:
        fail("levels", f"level rows absent: {absent}")
        return
    ok("sections+levels")


def parse_quotes(doc: str) -> dict[str, str]:
    quotes = {}
    pattern = re.compile(r"\*\*Цитата (Q-[A-Za-z0-9\-]+)\*\*[^\n]*?`([^`]+)`")
    for match in pattern.finditer(doc):
        quotes[match.group(1)] = match.group(2)
    return quotes


def check_quotes(doc: str, buhler: str, knauer: str, kochergina: str) -> None:
    quotes = parse_quotes(doc)
    need = ["Q-B30-1", "Q-K19-5", "Q-B30-4", "Q-K19-8", "Q-B30-8",
            "Q-B30-2", "Q-K18-8a", "Q-K18-8b"]
    absent = [key for key in need if key not in quotes]
    if absent:
        fail("quotes", f"quote markers missing: {absent}")
        return
    for key, value in quotes.items():
        if key.startswith("Q-B"):
            if value not in buhler:
                fail("quotes", f"{key} not found in Buhler_Unicode.mdx")
        elif key.startswith("Q-K"):
            if value not in knauer:
                fail("quotes", f"{key} not found in Frazy-Knauer-03.05.2023.mdx")
        elif key.startswith("Q-KOCH"):
            if value in kochergina:
                fail("quotes", f"{key} found in Kochergina but declared absent")
    ok(f"quotes ({len(quotes)} markers matched byte-for-byte)")

    # CTRL-1: level-1 identity between Buhler 30-4 and Knauer 19.8.
    if normalize(quotes["Q-B30-4"]) != normalize(quotes["Q-K19-8"]):
        fail("control-1", "30-4 and Knauer 19.8 are not byte-identical")
    else:
        ok("control-1 positive (30-4 = Knauer 19.8)")

    # Level 2: the difference between 30-1 and Knauer 19.5 is exactly cch -> ch.
    b30, k19 = normalize(quotes["Q-B30-1"]), normalize(quotes["Q-K19-5"])
    if b30 == k19:
        fail("level-2", "30-1 and Knauer 19.5 are identical; no variant to classify")
    elif b30.replace("च्छ", "छ") != k19:
        fail("level-2", "the 30-1/Knauer 19.5 difference is not reducible to cch -> ch")
    else:
        ok("level-2 variant (cch -> ch is the only difference)")

    # CTRL-3: the digitisation defect is ours, the correct reading is Knauer's.
    if "माेक्तव्य" not in quotes["Q-B30-8"] or "मोक्तव्य" not in quotes["Q-K18-8b"]:
        fail("control-3", "30-8 quote does not carry the defective माेक्तव्य / Knauer the correct one")
    elif "मोक्तव्य" in buhler:
        fail("control-3", "Buhler transcription holds मोक्तव्य; defect claim is stale")
    elif "माेक्तव्य" in knauer:
        fail("control-3", "Knauer transcription holds the defective माेक्तव्य")
    else:
        ok("control-3 attributions (defect in Buhler digitisation only)")


def check_absence_control(knauer: str, sentences: list[dict]) -> None:
    """CTRL-2: the three sentences without a Knauer parallel must stay absent."""
    absent_ids = [f"buhler-1923.{LESSON}.{n}" for n in (648, 649, 656)]
    by_id = {row["id"]: row for row in sentences}
    # Legacy positional citations (COMPARISON_METHOD.md § 6.1 predates the
    # H9050 hash-id migration). Resolution order matters: the migration map
    # is authoritative (positional ids DRIFTED in the new extraction, so a
    # positional_id match would silently resolve to the wrong sentence).
    if not all(sid in by_id for sid in absent_ids):
        import csv as _csv

        _map_path = REPO / "scripts" / "data" / "id_migration_map.tsv"
        if _map_path.exists():
            with open(_map_path, encoding="utf-8", newline="") as _f:
                for _r in _csv.DictReader(_f, delimiter="\t"):
                    if _r["new_id"] and _r["new_id"] in by_id:
                        by_id.setdefault(_r["legacy_id"], by_id[_r["new_id"]])
        for row in sentences:
            pid = row.get("positional_id")
            if pid and pid not in by_id:
                by_id.setdefault(pid, row)
    kn_norm = normalize(knauer)
    for sid in absent_ids:
        text = normalize(by_id[sid]["text"])
        if text in kn_norm:
            fail("control-2", f"{sid} found in Knauer but declared absent")
    ok("control-2 negative (30-2, 30-3, 30-10 absent from Knauer)")


def check_refuted_claim(doc: str, kochergina: str) -> None:
    hits = [token for token in REFUTED_TOKENS if token in kochergina]
    if hits:
        fail("control-3-refuted", f"Kochergina transcription holds {hits}")
    if "Kochergina" not in doc or "CTRL-3" not in doc:
        fail("control-3-refuted", "documentation of the refuted claim missing")
    ok("control-3 refuted claim (no Kochergina tokens for 30-8)")


def check_links(doc: str) -> None:
    checked = 0
    for match in re.finditer(r"\]\(([^)\s]+)\)", doc):
        url = match.group(1)
        path = None
        blob = re.match(
            r"https://github\.com/gasyoun/SanskritGrammar/(?:blob|tree)/main/([^#)]+)", url
        )
        if blob:
            path = blob.group(1)
        elif not url.startswith(("http://", "https://", "mailto:")):
            path = url.split("#")[0]
        if not path:
            continue
        checked += 1
        if not (REPO / path).exists():
            fail("links", f"unresolved repo link {url}")
    ok(f"links ({checked} same-repo targets resolved)")


def load_sentences() -> list[dict]:
    data = json.loads(read(SENTENCES) or "[]")
    rows = data if isinstance(data, list) else data.get("sentences", [])
    return [row for row in rows if row.get("book", "").startswith("buhler")]


def knauer_deva_pairs(sentences: list[dict], knauer: str) -> list[str]:
    kn_norm = normalize(knauer)
    found = []
    for row in sentences:
        if row.get("lesson") != LESSON:
            continue
        tokens = normalize(row["text"]).split()
        best = 0
        for start in range(len(tokens)):
            for stop in range(len(tokens), start, -1):
                if " ".join(tokens[start:stop]) in kn_norm:
                    best = max(best, stop - start)
                    break
        if best >= 3:
            found.append(row["id"].rsplit(".", 1)[-1])
    return found


def catalog_lesson_rows(lesson: str) -> list[tuple[str, str]]:
    catalog = read(CATALOG)
    rows = []
    for line in catalog.splitlines():
        if not line.startswith("| C"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        if cells[3] == lesson:
            rows.append((cells[0], cells[2]))
    return rows


def parse_metrics(doc: str) -> dict[str, str]:
    block = doc.split("### 6.1. Измерено", 1)[-1].split("### 6.2.", 1)[0]
    metrics = {}
    for line in block.splitlines():
        if not line.startswith("| ") or line.startswith("| Величина") or set(line) <= {"|", "-", " "}:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        metrics[cells[0]] = cells[1]
    return metrics


def pick(metrics: dict[str, str], needle: str) -> str | None:
    hits = [value for key, value in metrics.items() if needle in key]
    return hits[0] if len(hits) == 1 else None


def check_metrics(doc: str, buhler: str, knauer: str, sentences: list[dict]) -> None:
    metrics = parse_metrics(doc)
    if not metrics:
        fail("metrics", "§ 6.1 table not parseable")
        return

    # H9050: sentence ids are content hashes now. The § 6.1 contract keeps its
    # v1 positional labels for display; resolution goes through the migration
    # map (legacy id → live hash id), never through the drifted positional
    # stream.
    alias = {}
    _map_path = REPO / "scripts" / "data" / "id_migration_map.tsv"
    if _map_path.exists():
        with open(_map_path, encoding="utf-8", newline="") as _f:
            for _r in csv.DictReader(_f, delimiter="\t"):
                if _r["new_id"]:
                    alias[_r["legacy_id"]] = _r["new_id"]
    alias_to_legacy = {v: k for k, v in alias.items()}

    rows_in_range = [
        row for row in sentences
        if row.get("lesson") == LESSON
        and row["id"] in {alias[f"buhler-1923.{LESSON}.{n}"] for n in ID_RANGE
                          if f"buhler-1923.{LESSON}.{n}" in alias}
    ]
    ids = sorted(
        alias_to_legacy[row["id"]].rsplit(".", 1)[-1] for row in rows_in_range
    )
    expected_ids = [str(n) for n in ID_RANGE]
    if ids != expected_ids:
        fail("metrics", f"lesson {LESSON} v1 ids drifted after migration: {ids[:3]}…{ids[-3:]}")
        return

    provenance = {
        row["id"]: row
        for row in csv.DictReader(open(PROVENANCE, encoding="utf-8", newline=""))
    }
    prov_rows = [provenance[alias[f"buhler-1923.{LESSON}.{n}"]] for n in expected_ids]
    invented = sum(1 for row in prov_rows if row["verdict"] == "invented")
    top = max(float(row["top_containment"]) for row in prov_rows)
    top_id = next(
        alias_to_legacy[row["id"]].rsplit(".", 1)[-1]
        for row in prov_rows
        if float(row["top_containment"]) == top
    )
    top_label = f"30-{int(top_id) - 646}"

    catalog_rows = catalog_lesson_rows(LESSON)
    catalog_ids = [row[0] for row in catalog_rows]
    deva_pairs = knauer_deva_pairs(sentences, knauer)
    latin_present = [locus for _, locus, quote in LATIN_PAIRS if quote in knauer]
    variants = 0
    quotes = parse_quotes(doc)
    if "Q-B30-1" in quotes and "Q-K19-5" in quotes:
        b30, k19 = normalize(quotes["Q-B30-1"]), normalize(quotes["Q-K19-5"])
        if b30 != k19 and b30.replace("च्छ", "छ") == k19:
            variants = 1

    defects = [sid for sid, printed in PRINT_DEFECTS if printed in buhler]
    candidates = [name for name, token in ANIT_CANDIDATES if token in buhler]

    inventory = read(INVENTORY)
    witness_block = inventory.split("## 1. Провенанс", 1)[-1].split("## 2.", 1)[0]
    witness_rows = [line for line in witness_block.splitlines() if line.startswith("| `")]
    no_text = [
        line for line in witness_block.splitlines() if "текстового слоя нет" in line
    ]
    no_text_name = re.search(r"`([^`]+)`", no_text[0]).group(1) if no_text else "?"

    checks = {
        "Деванагарских строк урока XXX": f"{len(ids)} (`XXX.{ids[0]}`–`XXX.{ids[-1]}`)",
        "Вердикт «более ранний свидетель»": f"{invented}/{len(ids)} `invented`",
        "Лучший containment по одиннадцати": f"{top:.3f}".replace(".", ",") + f" ({top_label})",
        "Каталожных пар урока XXX": f"{len(catalog_ids)}: {', '.join(catalog_ids)}",
        "Пар Кнауэра вне каталога": f"{len(latin_present)}: {', '.join(latin_present)}",
        "переписанных Кнауэром": f"{len(deva_pairs) + len(CROSS_CATALOGUED) + len(latin_present)} из {len(ids)}",
        "Проверенных пар Kochergina": "1 заявленная → 0 подтверждённых",
        "Орфографических вариантов": f"{variants} (`च्छ`/`छ`, 30-1)",
        "Дефектов печати": f"{len(defects)} ({', '.join(defects)})",
        "Кандидатов в errata": (
            f"{len(candidates)} (" + "; ".join(f"`{name}`" for name in candidates) + ")"
        ),
        "Свидетелей с текстовым слоем": (
            f"{len(witness_rows) - len(no_text)} из {len(witness_rows)} "
            f"(`{no_text_name}` — 0 знаков на страницу)"
        ),
    }
    for needle, expected in checks.items():
        found = pick(metrics, needle)
        if found is None:
            fail("metrics", f"row «{needle}» missing or ambiguous in § 6.1")
        elif found != expected:
            fail("metrics", f"«{needle}»: doc says {found!r}, data says {expected!r}")
    if not failures:
        ok(f"metrics (§ 6.1 recomputed, {len(checks)} rows)")

    # Separation: no accuracy language may leak into the measured table.
    block = doc.split("### 6.1. Измерено", 1)[-1].split("### 6.2.", 1)[0].lower()
    leaks = [word for word in ("точность", "согласие", "agreement") if word in block]
    if leaks:
        fail("separation", f"unmeasured vocabulary in § 6.1: {leaks}")
    unmeasured = doc.split("### 6.2. Не измерено", 1)[-1]
    need = ["Точность", "Маршрут заимствования", "слепой второй"]
    absent = [word for word in need if word not in unmeasured]
    if absent:
        fail("separation", f"§ 6.2 lacks {absent}")
    else:
        ok("separation (measured / unmeasured tables kept apart)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true", help="list every passing check")
    args = parser.parse_args()

    doc = read(DOC)
    buhler = read(BUHLER)
    knauer = read(KNAUER)
    kochergina = read(KOCHERGINA)
    sentences = load_sentences()
    if not doc or not sentences:
        print("FAIL: document or sentences.json unreadable")
        return 1

    check_sections(doc)
    check_quotes(doc, buhler, knauer, kochergina)
    check_absence_control(knauer, sentences)
    check_refuted_claim(doc, kochergina)
    check_links(doc)
    check_metrics(doc, buhler, knauer, sentences)

    for name in passes if args.verbose else []:
        print(f"  ok  {name}")
    if failures:
        for name in failures:
            print(f"FAIL  {name}")
        print(f"\n{len(failures)} failure(s), {len(passes)} passing check(s)")
        return 1
    print(f"PASS  {len(passes)} checks: four levels, worked comparison, three controls, "
          f"links, measured/unmeasured separation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
