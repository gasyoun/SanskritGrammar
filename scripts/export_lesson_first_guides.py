#!/usr/bin/env python3
"""Export the lesson-first guide layers (route:/gaps:) from LessonConcordance/
topics.yml into the Systema club-service JSON (H8849 phase 1/2 contract).

The output file is byte-identical to what phase 1 shipped in
Systema-Sanscriticum resources/data/lesson_first_guides.json; this script is
its canonical generator. The route/gaps strings are copied VERBATIM from
topics.yml — nothing is paraphrased, invented, or dropped (Z9V acceptance:
«ничего не выдумано»). Lessons whose topics.yml entry has neither route nor
gaps are not emitted; the concordance layer for all 48 lessons lives
separately in Systema grammar_concordance.json (Z9V phase 2: full materials
for 6–48 accrue there as lesson-first passes land, never here).

Usage:
    python scripts/export_lesson_first_guides.py \
        --out /path/to/Systema-Sanscriticum/resources/data/lesson_first_guides.json

    python scripts/export_lesson_first_guides.py --check \
        --out .../lesson_first_guides.json   # byte-compare, exit 1 on drift
"""
import argparse
import json
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = os.path.join(ROOT, "LessonConcordance", "topics.yml")

VERSION = 1
SOURCE = ("SanskritGrammar LessonConcordance/topics.yml @ origin/main 59083c79"
          " — route:/gaps: слои (F4) извлечены дословно; побайтовая сверка —"
          " scripts/export_lesson_first_guides.py --check (Z9V фаза 2, H8849)")
HYPOTHESIS = ("MG 01-10-2026: Bühler carries long exception lists; "
              "Zaliznyak-1978 does not; Whitney always does")


def build():
    with open(TOPICS, encoding="utf-8") as fh:
        topics_doc = yaml.safe_load(fh)
    lessons = {}
    for rn, lesson in topics_doc["lessons"].items():
        route = lesson.get("route") or []
        gaps = lesson.get("gaps") or []
        if not route and not gaps:
            continue
        lessons[rn] = {
            "title": lesson["title"],
            "route": route,
            "gaps": gaps,
        }
    return {
        "version": VERSION,
        "source": SOURCE,
        "hypothesis": HYPOTHESIS,
        "lessons": lessons,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--check", action="store_true",
                    help="byte-compare the built export against --out, no write")
    args = ap.parse_args()

    payload = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        with open(args.out, encoding="utf-8") as fh:
            current = fh.read()
        if current != payload:
            sys.exit(f"DRIFT: {args.out} differs from topics.yml-derived export")
        lessons = list(json.loads(payload)["lessons"])
        print(f"byte-parity OK ({len(lessons)} guided lessons: "
              f"{', '.join(lessons)})")
        return
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(payload)
    lessons = list(build()["lessons"])
    print(f"wrote {args.out} ({len(lessons)} guided lessons: {', '.join(lessons)})",
          file=sys.stderr)


if __name__ == "__main__":
    main()
