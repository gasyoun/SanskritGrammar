#!/usr/bin/env python3
"""Freeze the 24-occurrence #1342 sample (PR 2) and its exclusion log.

Rule (pre-registered in sampling/PREREGISTRATION.md): per lesson, lemmas follow
the lemmas_selected.tsv row order; inside a lemma candidates sort by
(work, natural locus, position, candidate_id); take one per lemma per pass,
round-robin, until 12 per lesson. Both H8814 controls stay outside the 24.

    python3 scripts/select_occurrence_sample.py            # write
    python3 scripts/select_occurrence_sample.py --check    # read-only gate
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(REPO / "scripts"))
import audit_occurrence_links as aol  # noqa: E402

BASE = REPO / "LessonConcordance" / "occurrence_links"
SAMPLING = BASE / "sampling"
LEMMAS = REPO / "BuhlerLeitfaden_1923" / "corpus_layer" / "lemmas_selected.tsv"
CANDIDATES = BASE / "candidates.tsv"
LESSONS = ("XVIII", "XXX")
QUOTA = 12
SAMPLE_COLUMNS = ["sample_id", "lesson", "pass", "lemma_rank", "candidate_id",
                  "lemma_iast", "token_iast", "work", "locus", "token_position", "char_start"]
EXCLUSION_COLUMNS = ["lesson", "candidate_id", "lemma_iast", "token_iast", "work",
                     "locus", "exclusion_class", "detail"]
SUMMARY_NAME = "sampling_summary.json"


def _write_tsv(columns: list[str], rows: list[dict]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: row.get(key, "") for key in columns})
    return buf.getvalue()


def _natural(text: str) -> str:
    return re.sub(r"\d+", lambda m: m.group(0).zfill(6), text.strip().lower())


def locus_key(locus: str) -> tuple:
    return tuple(_natural(part) for part in locus.split(","))


def position_key(candidate: dict) -> int:
    for field in ("token_position", "char_start"):
        if candidate[field].isdigit():
            return int(candidate[field])
    return 10 ** 9


def sort_key(candidate: dict) -> tuple:
    return (candidate["work"], locus_key(candidate["locus"]),
            position_key(candidate), candidate["candidate_id"])


def lemmas_in_order(lesson: str) -> list[str]:
    rows = aol.read_tsv(LEMMAS)[1]
    order = []
    for row in rows:
        if row["lesson"] == lesson and row["lemma_iast"] not in order:
            order.append(row["lemma_iast"])
    return order


def make_sample(candidates: list[dict], lesson: str) -> list[dict]:
    lemma_order = lemmas_in_order(lesson)
    eligible = [c for c in candidates if c["lesson"] == lesson and c["selection_state"] == "open"]
    unknown = {c["lemma_iast"] for c in eligible} - set(lemma_order)
    if unknown:
        raise ValueError(f"{lesson}: candidate lemmas not in lemmas_selected: {sorted(unknown)}")
    queues = {lemma: sorted((c for c in eligible if c["lemma_iast"] == lemma), key=sort_key)
              for lemma in lemma_order}
    chosen, pass_no = [], 1
    while len(chosen) < QUOTA:
        took = False
        for lemma in lemma_order:
            if queues[lemma] and len(chosen) < QUOTA:
                cand = queues[lemma].pop(0)
                chosen.append({
                    "sample_id": f"S1342-{lesson}-{len(chosen) + 1:02d}",
                    "lesson": lesson, "pass": str(pass_no),
                    "lemma_rank": str(lemma_order.index(lemma) + 1),
                    "candidate_id": cand["candidate_id"], "lemma_iast": cand["lemma_iast"],
                    "token_iast": cand["token_iast"], "work": cand["work"],
                    "locus": cand["locus"], "token_position": cand["token_position"],
                    "char_start": cand["char_start"],
                })
                took = True
        if not took:
            break
        pass_no += 1
    if len(chosen) != QUOTA:
        raise ValueError(f"{lesson}: shortfall — only {len(chosen)} of {QUOTA} could be drawn")
    return chosen


def exclusions_for(candidates: list[dict], lesson: str, chosen: list[dict]) -> list[dict]:
    chosen_ids = {row["candidate_id"] for row in chosen}
    out = []
    for cand in candidates:
        if cand["lesson"] != lesson or cand["candidate_id"] in chosen_ids:
            continue
        state = cand["selection_state"]
        if state == "control_repeat":
            detail = "same locus+token as H8814 control karaya-xviii; controls stay outside the 24"
        elif state == "invalid_locus":
            detail = f"invalid DCS locus (None): {cand['locus']!r}"
        elif state == "open":
            detail = "eligible; quota reached in an earlier round-robin pass"
            state = "not_selected_quota"
        else:
            detail = "unrecognised selection_state"
        out.append({"lesson": lesson, "candidate_id": cand["candidate_id"],
                    "lemma_iast": cand["lemma_iast"], "token_iast": cand["token_iast"],
                    "work": cand["work"], "locus": cand["locus"],
                    "exclusion_class": state, "detail": detail})
    return out


def build() -> dict:
    candidates = aol.read_tsv(CANDIDATES)[1]
    if aol.read_tsv(CANDIDATES)[0] != aol.columns("candidates.tsv"):
        raise ValueError("candidates.tsv header drift; run audit_occurrence_links.py first")
    samples = {}
    for lesson in LESSONS:
        samples[lesson] = make_sample(candidates, lesson)
    chosen = [row for lesson in LESSONS for row in samples[lesson]]
    exclusions = []
    for lesson in LESSONS:
        exclusions.extend(exclusions_for(candidates, lesson, samples[lesson]))
    for row in exclusions:
        row["_key"] = (0 if row["lesson"] == LESSONS[0] else 1,
                       0 if row["exclusion_class"] != "not_selected_quota" else 1,
                       row["exclusion_class"], row["candidate_id"])
    exclusions.sort(key=lambda r: r["_key"])
    for row in exclusions:
        del row["_key"]

    pool = ["XVIII", "XXX"]
    counts = {lesson: {"pool": sum(1 for c in candidates if c["lesson"] == lesson),
                       "eligible": sum(1 for c in candidates if c["lesson"] == lesson
                                       and c["selection_state"] == "open"),
                       "selected": len(samples[lesson])} for lesson in pool}
    for lesson in pool:
        counts[lesson]["excluded"] = counts[lesson]["pool"] - counts[lesson]["selected"]
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/select_occurrence_sample.py",
        "selection_rule": ("lemma order = lemmas_selected.tsv row order; within lemma sort by "
                           "(work, natural locus, position, candidate_id); round-robin one per "
                           "lemma per pass until quota 12 per lesson; exclusions are not replaced"),
        "quota_per_lesson": QUOTA,
        "lessons": counts,
        "total_selected": len(chosen),
        "exclusions_by_class": dict(sorted(Counter(e["exclusion_class"] for e in exclusions).items())),
        "candidate_pool_sha256": hashlib.sha256(CANDIDATES.read_bytes()).hexdigest(),
        "controls_excluded_ids": ["karaya-xviii", "taptum-c0045"],
    }
    return {
        "sample": chosen, "exclusions": exclusions, "summary": summary,
        "outputs": {
            "sample_ids.tsv": _write_tsv(SAMPLE_COLUMNS, chosen),
            "exclusions.tsv": _write_tsv(EXCLUSION_COLUMNS, exclusions),
            SUMMARY_NAME: json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    state = build()
    errors = []
    for name, text in state["outputs"].items():
        path = SAMPLING / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                errors.append(f"STALE: {path.relative_to(REPO)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    print(f"selected {state['summary']['total_selected']} · exclusions "
          f"{state['summary']['exclusions_by_class']}")
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS" + (" (check: in sync)" if args.check else " (written)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
