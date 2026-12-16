#!/usr/bin/env python3
"""Grammar Lab source coverage census.

Reads the committed public bundle and counts, per topic, in how many of the
ten digitized grammars (the books of the SanskritGrammar site) the topic has
an anchor. Emits the living report `reports/GRAMMAR_LAB_SOURCE_COVERAGE.md`;
`--check` verifies the committed report is current (the date header is the
only volatile line and is normalized before comparison).

Usage:
    python scripts/grammar_lab_source_coverage.py            # print
    python scripts/grammar_lab_source_coverage.py --emit    # write the report
    python scripts/grammar_lab_source_coverage.py --check   # freshness gate

Exit codes: 0 = ok/fresh, 1 = stale, 2 = unclassified anchor type (fail-closed).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BUNDLE = REPO / "data" / "grammar_lab" / "export" / "grammar_lab.json"
REPORT = REPO / "reports" / "GRAMMAR_LAB_SOURCE_COVERAGE.md"

# The ten digitized grammars of the site, in the order of the relations map
# (grammar-relations-map.mdx). anchor_type -> owning book comes from the Type-D
# ID grammar (TYPED_LINK_ID_GRAMMAR.md §2/§3).
BOOKS = [
    ("Apte", "Apte 1885", {"apte"}),
    ("Whitney", "Whitney 1889", {"whitney-sec"}),
    ("Knauer", "Knauer 1908", {"knauer-fraza"}),
    ("Bühler", "Bühler 1923", {"buhler-lesson", "buhler-topic"}),
    ("Z-1975", "Zalizniak 1975", {"zalizniak-1975"}),
    ("Z-1978", "Zalizniak 1978", {"zalizniak-1978-sec"}),
    ("Kochergina", "Kochergina 1998", {"kochergina-lesson"}),
    ("Z-2004", "Zalizniak 2004", {"zalizniak-2004"}),
    ("Gasūns", "Gasūns 2014", {"dhatu"}),
    ("Talmud", "Talmud 2026", {"talmud"}),
]
# Anchors that are not one of the ten books and are censused separately.
SUPPLEMENTARY = {
    "whitney-root": "Whitney root roster (WhitneyRoots)",
    "root": "bare SLP1 root (no book)",
    "speyer": "Speyer 1886 (syntax, outside the ten)",
    "gra": "Grassmann RV dictionary",
    "sutra": "Pāṇini Aṣṭādhyāyī",
    "frish": "Friš, Vocabulary to the Sanskrit Reader (1956, Cologne FRI)",
}
BOOK_BY_TYPE = {t: i for i, (_s, _f, ts) in enumerate(BOOKS) for t in ts}
DATE_LINE = re.compile(r"^_Created: .*_$", re.MULTILINE)


def load_bundle(path: Path = BUNDLE) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def classify(bundle: dict) -> tuple[list[list[int]], Counter]:
    """Return the topic x book matrix and the supplementary anchor census."""
    matrix: list[list[int]] = []
    supp: Counter = Counter()
    for topic in bundle["topics"]:
        row = [0] * len(BOOKS)
        for edge in topic["sources"]:
            at = edge["anchor_type"]
            idx = BOOK_BY_TYPE.get(at)
            if idx is not None:
                row[idx] = 1
            elif at in SUPPLEMENTARY:
                supp[at] += 1
            else:
                raise SystemExit(
                    f"unclassified anchor_type {at!r} in {topic['id']} — add it "
                    "to BOOKS or SUPPLEMENTARY (fail-closed census)"
                )
        matrix.append(row)
    return matrix, supp


def render(bundle: dict, matrix: list[list[int]], supp: Counter,
           date: str = "12-12-2026") -> str:
    topics = sorted(bundle["topics"], key=lambda t: t["id"])
    counts = [sum(row) for row in matrix]
    dist = Counter(counts)
    total = len(topics)
    lines: list[str] = [
        "# Grammar Lab source coverage",
        "",
        f"_Created: {date} · Last updated: {date}_",
        "",
        "Одна нейтральная тема → десять оцифрованных грамматик: у какой книги есть "
        "якорь в каждой теме Grammar Lab. Генерируется "
        "[`scripts/grammar_lab_source_coverage.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/grammar_lab_source_coverage.py) "
        "из [`grammar_lab.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/export/grammar_lab.json); "
        "`--check` сверяет этот файл. Не редактировать руками.",
        "",
        "## Сводка",
        "",
        f"- Опубликованных тем: **{total}**; книг: **{len(BOOKS)}**.",
        "- Распределение по числу книг с якорем: "
        + " · ".join(f"{k} кн. × {v}" for k, v in sorted(dist.items())) + ".",
        "- Тем без единого якоря из десяти: "
        + (", ".join(t["id"] for t, c in zip(topics, counts) if c == 0) or "нет") + ".",
        "- Книги без единой темы: "
        + (", ".join(full for (short, full, _t), n in
                     zip(BOOKS, [sum(r[i] for r in matrix) for i in range(len(BOOKS))])
                     if n == 0) or "нет") + ".",
        "",
        "## Матрица тема × книга",
        "",
        "| Тема | " + " | ".join(short for short, _f, _t in BOOKS) + " | Книг |",
        "|---|" + "---|" * len(BOOKS) + "---:|",
    ]
    for topic, row, n in zip(topics, matrix, counts):
        slug = topic["id"].split(":", 2)[-1]
        cells = " | ".join("✓" if v else "·" for v in row)
        lines.append(f"| `{slug}` | {cells} | {n} |")
    lines += [
        "",
        "## Покрытие по книгам",
        "",
        "| Книга | Тем с якорем | Доля |",
        "|---|---:|---:|",
    ]
    for i, (short, full, _types) in enumerate(BOOKS):
        n = sum(row[i] for row in matrix)
        lines.append(f"| {full} | {n} | {n}/{total} |")
    lines += [
        "",
        "## Примечания",
        "",
        "- `whitney-root` — корневой ростер WhitneyRoots, не отдельная книга: "
        f"{supp.get('whitney-root', 0)} рёбер вне матрицы.",
        "- `root:<slp1>` — голый корень без книги: "
        f"{supp.get('root', 0)} рёбер.",
    ]
    for at, count in sorted(supp.items()):
        if at in ("whitney-root", "root"):
            continue
        lines.append(f"- `{at}` ({SUPPLEMENTARY[at]}): {count} рёбер.")
    lines += [
        "- Speyer 1886 знает тот же Type-D префикс, но в темах не используется "
        "и в десятку книг сайта не входит.",
        "",
        "_к.ф.н. М.Ю. Гасунс_",
        "",
    ]
    return "\n".join(lines)


def _normalized(text: str) -> str:
    return DATE_LINE.sub("_Created: <date>_", text)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--emit", action="store_true", help="write the report file")
    ap.add_argument("--check", action="store_true",
                    help="verify the committed report is current")
    ap.add_argument("--date", default="12-12-2026",
                    help="header date DD-MM-YYYY (normalized away by --check)")
    args = ap.parse_args()

    bundle = load_bundle()
    matrix, supp = classify(bundle)
    text = render(bundle, matrix, supp, args.date)

    if args.check:
        if not REPORT.exists():
            raise SystemExit(f"--check: committed report not found: {REPORT}")
        if _normalized(REPORT.read_text(encoding="utf-8")) != _normalized(text):
            raise SystemExit(
                f"--check: STALE {REPORT}\n"
                "regenerate: python scripts/grammar_lab_source_coverage.py --emit"
            )
        print(f"coverage report fresh: {REPORT}")
        return 0
    if args.emit:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {REPORT}")
        return 0
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
