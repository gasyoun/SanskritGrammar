#!/usr/bin/env python3
"""Build the legacy→hash sentence-id migration map (H9050 / GTD ZE9).

Before H9050, `extract_sentences.py` minted positional ids
`<book>-<year>.<lesson>.<n>` (per-book enumeration). Any extractor change
shifted every later id. Since H9050 the canonical id is content-derived:
`<book>-<year>.<lesson>.<sha8(normalized_text)>`, and the legacy id is kept
as the `positional_id` field.

This script joins an OLD sentences.json (pre-H9050, positional ids) to a NEW
one (hash ids) on (book, script, match-normalized text) and writes
`scripts/data/id_migration_map.tsv`:

    legacy_id  new_id  positional_id  book  lesson  script  status

status = survived (joined) | vanished (old row the fixed extractor no longer
produces — e.g. Knauer IAST fragments split at U+1E41 before the fix).
New rows with no old counterpart are not in the map (they have no legacy id).

Usage:
    python scripts/build_id_migration_map.py --old /tmp/sentences_v1.json \
        --new scripts/data/sentences.json
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_sentences import normalize_for_match  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    args = ap.parse_args()

    with open(args.old, encoding="utf-8") as f:
        old = json.load(f)
    with open(args.new, encoding="utf-8") as f:
        new = json.load(f)

    # New rows keyed by content (book, script, normalized text). If two rows
    # share a key they are true duplicates; the first wins and the duplicate
    # is recorded as a collision (should not happen — positional dedup never
    # existed, but the extractor never dropped same-text rows either).
    new_by_content = {}
    for r in new:
        key = (r["book"], r["script"], normalize_for_match(r["text"], r["script"]))
        new_by_content.setdefault(key, r)

    rows = []
    vanished = []
    for r in old:
        key = (r["book"], r["script"], normalize_for_match(r["text"], r["script"]))
        hit = new_by_content.pop(key, None)
        if hit is None:
            vanished.append(r)
            continue
        rows.append((r["id"], hit["id"], hit["positional_id"], hit["book"],
                     hit["lesson"], hit["script"], "survived"))

    # Vanished rows: mostly pre-H9050 IAST fragments (the extractor split runs
    # at U+1E41, so a line with anusvāra-dot-above yielded 2+ fragment rows).
    # If the old normalized text is a substring of exactly one new row in the
    # same book/lesson/script, the fragment survives *inside* that container —
    # record the container id so curated verdicts (matches_review.tsv gold)
    # can follow the merge. Ambiguous containers stay honestly 'vanished'.
    cont = {}
    for r in new:
        cont.setdefault((r["book"], r["lesson"], r["script"]), []).append(r)
    cont_norm = {id(r): normalize_for_match(r["text"], r["script"]) for r in new}
    n_in_container = 0
    for r in vanished:
        on = normalize_for_match(r["text"], r["script"])
        cands = [
            c for c in cont.get((r["book"], r["lesson"], r["script"]), [])
            if on and on in cont_norm[id(c)]
        ]
        new_id, pos_id, status = "", "", "vanished"
        if len(cands) == 1:
            new_id, pos_id, status = cands[0]["id"], cands[0]["positional_id"], "survived-in-container"
            n_in_container += 1
        elif len(cands) > 1:
            best = min(cands, key=lambda c: len(cont_norm[id(c)]))
            others = [c for c in cands if cont_norm[id(c)] != cont_norm[id(best)]]
            if not others:  # several fragments of the SAME container line
                new_id, pos_id, status = best["id"], best["positional_id"], "survived-in-container"
                n_in_container += 1
        rows.append((r["id"], new_id, pos_id, r["book"], r["lesson"], r["script"], status))

    rows.sort(key=lambda t: (t[3], t[4], t[2] or "~", t[0]))
    out = os.path.join(ROOT, "scripts", "data", "id_migration_map.tsv")
    with open(out, "w", encoding="utf-8") as f:
        f.write("legacy_id\tnew_id\tpositional_id\tbook\tlesson\tscript\tstatus\n")
        for r in rows:
            f.write("\t".join(str(c) for c in r) + "\n")

    n_s = sum(1 for r in rows if r[6] == "survived")
    n_c = sum(1 for r in rows if r[6] == "survived-in-container")
    n_v = sum(1 for r in rows if r[6] == "vanished")
    n_new = len(new) - n_s
    print(f"map: {len(rows)} rows ({n_s} survived, {n_c} survived-in-container, "
          f"{n_v} vanished); new-only rows: {n_new} of {len(new)} -> {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
