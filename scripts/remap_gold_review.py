#!/usr/bin/env python3
"""One-pass remap of the curated gold `matches_review.tsv` onto H9050 hash ids.

Reads the legacy→hash map (`scripts/data/id_migration_map.tsv`, built by
`build_id_migration_map.py`) and rewrites a_id/b_id in place:

    map survived                  -> new hash id,   status ok
    map survived-in-container     -> container id,  status remapped (score
                                     refreshed from the current matches.json
                                     when the pair still surfaces there)
    map vanished                  -> legacy id kept, status vanished
    id absent from map AND absent from the v1 sentences.json (a gold row that
    died in a pre-v1 refresh) -> text-container rescue against the current
    sentences.json; unique/shortest-unambiguous container only, else stale.

q41/q42 `load_gold()` skip rows whose a_status/b_status is vanished/stale.
Usage:  python scripts/remap_gold_review.py [--old-v1 /tmp/sentences_v1.json]
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_sentences import normalize_for_match  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOLD = os.path.join(ROOT, "scripts", "data", "matches_review.tsv")
MAP = os.path.join(ROOT, "scripts", "data", "id_migration_map.tsv")
MATCHES = os.path.join(ROOT, "scripts", "data", "matches.json")
SENTENCES = os.path.join(ROOT, "scripts", "data", "sentences.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old-v1", default=None,
                    help="pre-H9050 sentences.json snapshot (for the stale probe)")
    args = ap.parse_args()
    v1_ids = set()
    if args.old_v1 and os.path.exists(args.old_v1):
        with open(args.old_v1, encoding="utf-8") as f:
            v1_ids = {r["id"] for r in json.load(f)}

    with open(GOLD, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    id_map = {}
    with open(MAP, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            id_map[r["legacy_id"]] = r

    with open(SENTENCES, encoding="utf-8") as f:
        new = json.load(f)
    cont = defaultdict(list)
    for r in new:
        cont[(r["book"], r["lesson"])].append(r)
    cont_norm = {id(r): normalize_for_match(r["text"], r["script"]) for r in new}

    with open(MATCHES, encoding="utf-8") as f:
        matches = json.load(f)
    pair_score = {tuple(sorted((r["a"]["id"], r["b"]["id"]))): r["score"] for r in matches}

    def script_of(text):
        return "deva" if re.search(r"[\u0900-\u097F]", text) else "iast"

    def container(book, lesson, text):
        """Unique shortest container for a fragment in (book, lesson), else None."""
        if not book or not lesson:
            return None
        on = normalize_for_match(text, script_of(text))
        if not on:
            return None
        cands = [c for c in cont.get((book, lesson), [])
                 if script_of(c["text"]) == script_of(text) and on in cont_norm[id(c)]]
        if not cands:
            return None
        best = min(cands, key=lambda c: len(cont_norm[id(c)]))
        if [c for c in cands if cont_norm[id(c)] != cont_norm[id(best)]]:
            return None  # several distinct containers — ambiguous, stay stale
        return best["id"]

    stats = defaultdict(int)
    new_ids = {r["id"] for r in new}
    for r in rows:
        for side in ("a", "b"):
            sid, f = r[f"{side}_id"], f"{side}_status"
            # Legacy suffixes are all-digit, but a content hash may be all-digit
            # hex too (e.g. ...65290025). A side is legacy iff digit-suffixed
            # AND absent from the current hash-id space.
            legacy = sid.split(".")[-1].isdigit() and sid not in new_ids
            if not legacy:
                r[f] = "ok"
                stats[r[f]] += 1
                continue
            m = id_map.get(sid)
            if m and m["new_id"]:
                r[f"{side}_id"] = m["new_id"]
                r[f] = "remapped" if m["status"] == "survived-in-container" else "ok"
            elif m:
                r[f] = "vanished"
            elif sid in v1_ids:
                r[f] = "vanished"  # died in the v1→v2 migration, no container
            else:
                r[f] = "stale"  # pre-v1 death; text-container rescue below
            stats[r[f]] += 1
    # second pass: text-container rescue for stale rows using a_text/b_text
    for r in rows:
        for side in ("a", "b"):
            f = f"{side}_status"
            if r[f] != "stale":
                continue
            sid = r[f"{side}_id"]
            parts = sid.split(".")
            book = parts[0].split("-", 1)[0]
            lesson = parts[1] if len(parts) > 2 else ""
            text = r[f"{side}_text"]
            hit = container(book, lesson, text)
            if hit:
                r[f"{side}_id"] = hit
                r[f] = "remapped-text"
            stats["stale-final" if r[f] == "stale" else "remapped-text"] += 1
    # score refresh for remapped pairs that still surface
    for r in rows:
        if "remapped" in (r["a_status"], r["b_status"]):
            s = pair_score.get(tuple(sorted((r["a_id"], r["b_id"]))))
            if s is not None:
                r["score"] = str(s)

    with open(GOLD, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t",
                           lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("gold sides:", dict(stats), file=sys.stderr)


if __name__ == "__main__":
    main()
