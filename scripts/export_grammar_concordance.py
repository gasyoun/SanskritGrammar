#!/usr/bin/env python3
"""Canonical generator for the Systema club grammar_concordance.json (H9062).

LessonConcordance/topics.yml (all 48 lessons — topics, spots, exceptions,
notes, and the lemma layer root/gloss/z1975/z1978/crosswalk) is the single
source of truth; Systema-Sanscriticum resources/data/grammar_concordance.json
is a generated projection. This kills the hand-sync drift class that fired
twice before H9062 (XXXI gaps wording, gerundive notes / apte-z2004 spots
found stale in the shipped JSON at mint time).

Projection rules (fixed contract, enforced by tests/test_concordance_export.py):
  - lesson dict: {lesson, title, mdx, claims, topics} — YAML's
    reuse_clusters/corpus_layer stay catalog-side and are NOT exported;
  - topic dict: key, title, buhler_locus; YAML topic_claims renamed to
    claims; spots/exceptions verbatim (document order preserved);
  - notes exported only when truthy (two shipped topics carried "" noise —
    the regenerated file drops the key instead);
  - lemmas exported when the YAML topic carries a lemma layer (46 lessons);
    the key sits after notes — additive, older club blades ignore it.

Usage:
    python scripts/export_grammar_concordance.py \
        --out /path/to/Systema-Sanscriticum/resources/data/grammar_concordance.json

    python scripts/export_grammar_concordance.py --check --out ...  # byte-compare, exit 1 on drift
"""
import argparse
import json
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = os.path.join(ROOT, "LessonConcordance", "topics.yml")


def build():
    with open(TOPICS, encoding="utf-8") as fh:
        doc = yaml.safe_load(fh)
    lessons = []
    for rn, lesson in doc["lessons"].items():
        topics = []
        for t in lesson.get("topics") or []:
            jt = {
                "key": t["key"],
                "title": t["title"],
                "buhler_locus": t["buhler_locus"],
                "claims": t.get("topic_claims") or [],
                "spots": t.get("spots") or {},
                "exceptions": t.get("exceptions") or {},
            }
            if t.get("notes"):
                jt["notes"] = t["notes"]
            if t.get("lemmas"):
                jt["lemmas"] = t["lemmas"]
            topics.append(jt)
        lessons.append({
            "lesson": rn,
            "title": lesson["title"],
            "mdx": lesson["mdx"],
            "claims": lesson.get("claims") or [],
            "topics": topics,
        })
    return {
        "version": doc.get("version", 1),
        "hypothesis": doc["hypothesis"],
        "lessons": lessons,
    }


def payload() -> str:
    return json.dumps(build(), ensure_ascii=False, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True,
                    help="path to Systema-Sanscriticum grammar_concordance.json")
    ap.add_argument("--check", action="store_true",
                    help="byte-compare the built export against --out, no write")
    args = ap.parse_args()

    data = payload()
    if args.check:
        with open(args.out, encoding="utf-8", newline="") as fh:
            current = fh.read()
        if current != data:
            sys.exit(f"DRIFT: {args.out} differs from topics.yml-derived export")
        built = build()
        n_lem = sum(1 for l in built["lessons"] for t in l["topics"]
                    if "lemmas" in t)
        print(f"byte-parity OK ({len(built['lessons'])} lessons, "
              f"{n_lem} topics carry the lemma layer)")
        return
    # newline="\n": the shipped bytes must not depend on the OS that ran the
    # build (same CRLF lesson as H1768's pedagogy export).
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(data)
    built = build()
    print(f"wrote {args.out} ({len(built['lessons'])} lessons)")


if __name__ == "__main__":
    main()
