#!/usr/bin/env python3
"""Cluster the cross-book sentence matches from matches.json into a single
chronological concordance (Buhler 1878/1923 -> Knauer 1908 -> Kochergina 1998)
and emit scripts/data/catalog.json + scripts/data/catalog.csv.

Devanagari matches are the primary signal (all three books share Devanagari
unambiguously); IAST matches are included only when both sides have >=4 words,
since single-word/paradigm-table noise dominates below that (see H311). The
same noise floor applies to cross-script pairs (Devanagari vs IAST, matched
through IAST normalization), tagged `script: "cross"` in matches.json."""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "scripts", "data")

BOOK_YEAR = {"buhler": 1878, "knauer": 1908, "kochergina": 1998}
BOOK_LABEL = {
    "buhler": "Bühler (1878/1923)",
    "knauer": "Knauer (1908)",
    "kochergina": "Kochergina (1998)",
}


class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb


def in_catalog_scope(match):
    """The catalog carries the three chronology books (Bühler/Knauer/Kochergina).

    extract_sentences.py pools five books, so cross-script matching can pair
    apte/whitney sentences too; those pairs are outside this catalog's contract
    (a 5-book redesign is a separate follow-up) and are skipped here instead of
    crashing on a missing BOOK_YEAR key.
    """
    return match["a"]["book"] in BOOK_YEAR and match["b"]["book"] in BOOK_YEAR


def load_prev_catalog(path):
    """Read the previous catalog.csv for id preservation (H9050)."""
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


def preserve_catalog_ids(rows, prev_rows):
    """Pin existing C-ids onto their clusters (H9050 stable-id policy).

    C-ids are cited across repos (topics.yml, occurrences.tsv, REUSE_INDEX);
    positional renumbering on a changed match set would silently re-point
    every citation. A new cluster inherits the previous id of the old row whose
    canonical text it still contains (exemplar switches included); freed ids
    are never reused — new clusters continue from C<max+1> in sort order.
    """
    from extract_sentences import normalize_for_match

    def norm(t):
        # normalize with the deva path: transliterate Devanagari → IAST, then
        # case/punctuation-strip. Latin text passes through unchanged, so one
        # normalization serves both scripts (same rule the matcher uses).
        return normalize_for_match(t, "deva")

    pool = {}
    for p in prev_rows:
        pool[p["catalog_id"]] = norm(p["text"])
    member_norms = [{norm(t) for t in r["member_texts"]} for r in rows]
    inherited = {}
    for i, norms in enumerate(member_norms):
        hits = [cid for cid, norm in pool.items() if norm in norms]
        if hits:
            hits.sort()
            inherited[i] = hits[0]
            for extra in hits[1:]:
                del pool[extra]  # merged old rows: keep lowest id, free the rest
            del pool[hits[0]]
    used = set(inherited.values())
    max_id = max([int(cid[1:]) for cid in used] +
                 [int(p["catalog_id"][1:]) for p in prev_rows] + [0])
    next_new = max_id + 1
    for i, r in enumerate(rows):
        if i in inherited:
            r["catalog_id"] = inherited[i]
        else:
            r["catalog_id"] = f"C{next_new:04d}"
            next_new += 1
    return rows


def cluster_matches(matches):
    """Union-find clustering of pairwise matches into catalog rows (pure).

    IAST and cross-script matches are kept only when both sides have >=4 words
    (H311 noise floor). Devanagari is the primary signal. Returns rows sorted by
    (earliest_year, text) with catalog_id C0001… assigned.
    """
    uf = UnionFind()
    nodes = {}  # id -> sentence dict
    for m in matches:
        if not in_catalog_scope(m):
            continue
        if m["script"] in ("iast", "cross"):
            if len(m["a"]["text"].split()) < 4 or len(m["b"]["text"].split()) < 4:
                continue
        a, b = m["a"], m["b"]
        nodes[a["id"]] = a
        nodes[b["id"]] = b
        uf.union(a["id"], b["id"])

    clusters = {}
    for node_id in nodes:
        root = uf.find(node_id)
        clusters.setdefault(root, []).append(nodes[node_id])

    rows = []
    for members in clusters.values():
        by_book = {}
        for m in members:
            by_book.setdefault(m["book"], []).append(m)
        earliest_book = min(by_book, key=lambda b: BOOK_YEAR[b])
        # Prefer a Devanagari exemplar for display text; fall back to IAST.
        deva = [m for m in members if m["script"] == "deva"]
        exemplar = deva[0] if deva else members[0]
        rows.append({
            "earliest_book": earliest_book,
            "earliest_year": BOOK_YEAR[earliest_book],
            "text": exemplar["text"],
            "script": exemplar["script"],
            "member_texts": sorted({m["text"] for m in members}),
            "books": {
                book: sorted({f"{m['lesson']}" for m in ms})
                for book, ms in by_book.items()
            },
        })

    rows.sort(key=lambda r: (r["earliest_year"], r["text"]))
    for i, r in enumerate(rows, 1):
        r["catalog_id"] = f"C{i:04d}"
    return rows


def write_catalog(rows, data_dir=DATA_DIR):
    """Write catalog.json + catalog.csv under data_dir; return (json_path, csv_path)."""
    out_json = os.path.join(data_dir, "catalog.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)

    out_csv = os.path.join(data_dir, "catalog.csv")
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["catalog_id", "earliest_book", "earliest_year", "script", "text",
                    "buhler_lessons", "knauer_lessons", "kochergina_lessons"])
        for r in rows:
            w.writerow([
                r["catalog_id"], r["earliest_book"], r["earliest_year"], r["script"], r["text"],
                ";".join(r["books"].get("buhler", [])),
                ";".join(r["books"].get("knauer", [])),
                ";".join(r["books"].get("kochergina", [])),
            ])
    return out_json, out_csv


def main():
    with open(os.path.join(DATA_DIR, "matches.json"), encoding="utf-8") as f:
        matches = json.load(f)

    prev_rows = load_prev_catalog(os.path.join(DATA_DIR, "catalog.csv"))
    rows = preserve_catalog_ids(cluster_matches(matches), prev_rows)
    out_json, out_csv = write_catalog(rows)

    n_all3 = sum(1 for r in rows if len(r["books"]) == 3)
    n_bk = sum(1 for r in rows if set(r["books"]) == {"buhler", "knauer"})
    n_bko = sum(1 for r in rows if set(r["books"]) == {"buhler", "kochergina"})
    n_ko = sum(1 for r in rows if set(r["books"]) == {"knauer", "kochergina"})
    print(f"{len(rows)} clusters total: {n_all3} in all three, "
          f"{n_bk} Bühler+Knauer only, {n_bko} Bühler+Kochergina only, {n_ko} Knauer+Kochergina only",
          file=sys.stderr)
    print(f"wrote {out_json}", file=sys.stderr)
    print(f"wrote {out_csv}", file=sys.stderr)


if __name__ == "__main__":
    main()
