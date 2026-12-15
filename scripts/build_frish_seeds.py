#!/usr/bin/env python3
"""Seed `frish:pc-N` loci into the Bühler lesson concordance from the Friš vocabulary.

Convention (MG ruling 15-12-2026, GTD ZLN follow-up): the Friš witness address is the
PRINT PAGE of chrestomathy vol. I carried by every entry of the digitized Friš Reader
Vocabulary (`fri.txt`, Cologne, CC BY-SA 4.0 — BibliothecaSanscritica/FriVocabulary_1956/),
not a text number: `frish:pc-N[[-M]]`. The vocabulary is a page-exact reverse index into
the reader; the texts themselves are not digitized (plates, E_PUBLISH_MANIFEST.md).

Seeding rule — mechanical, no morphology:
  lesson lemma (topics.yml `lemmas[].root`, IAST) → SLP1 → exact match against the
  vocabulary key `<k1>`. Exact matches only become LINK rows (the lemma IS the vocabulary
  key — zero morphological inference); prefix candidates (root + vowel boundary) are
  recorded in the evidence file as `prefix` and NOT linked (the namucī-for-nam class of
  false witnesses). Each link row is self-evidencing: the evidence file carries the
  vocabulary's own form and Russian gloss for every page.

Outputs:
  scripts/data/frish_vocab_seeds.tsv   — evidence layer, ALL matches (exact + prefix)
  LessonConcordance/typed_link_buhler_lessons.tsv — link layer, exact rows appended
      idempotently (existing (anchor_id, target_locus) pairs are never duplicated).

    python3 scripts/build_frish_seeds.py            # rebuild seeds + merge link rows
    python3 scripts/build_frish_seeds.py --check    # verify both in sync
"""
import csv
import hashlib
import os
import re
import sys
from collections import OrderedDict, defaultdict

import yaml

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRI = os.path.join(ROOT, "BibliothecaSanscritica", "FriVocabulary_1956", "fri.txt")
TOPICS = os.path.join(ROOT, "LessonConcordance", "topics.yml")
TSV = os.path.join(ROOT, "LessonConcordance", "typed_link_buhler_lessons.tsv")
SEEDS = os.path.join(ROOT, "scripts", "data", "frish_vocab_seeds.tsv")
DATE = "15-12-2026"
SOURCE_DATASET = "SanskritGrammar/LessonConcordance/typed_link_buhler_lessons.tsv"

# FRI fri.txt sha256 at onboarding (15-12-2026); --check fails on any drift.
FRI_SHA256 = "0a0d5204104f9e2293b1fcc167cadd5308d245a47f27d7a7d620aa226e28e7f3"

IAST2SLP1 = {
    "ā": "A", "ī": "I", "ū": "U", "ṛ": "f", "ṝ": "F", "ḷ": "x", "ḹ": "X",
    "ṅ": "G", "ñ": "J", "ṭ": "q", "ḍ": "Q", "ṇ": "R", "ś": "S", "ṣ": "z",
    "ḥ": "H", "ṃ": "M", "ṉ": "N", "l̥": "x", "ai": "E", "au": "O",
}
# boundary after a prefix match must be vowel or y-glide (naś→naśyati), never a
# consonant that spells a different word (pat→patra is NOT the root pat)
BOUNDARY = set("aAiIuUfFxXeEoOy")


def slp1(s):
    out, i = [], 0
    while i < len(s):
        if s[i : i + 2] in IAST2SLP1:
            out.append(IAST2SLP1[s[i : i + 2]])
            i += 2
        elif s[i] in IAST2SLP1:
            out.append(IAST2SLP1[s[i]])
            i += 1
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def load_vocab():
    entries = []
    cur = None
    with open(FRI, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            m = re.match(r"<L>\d+<pc>(\d+)(?:-(\d+))?<k1>([^<]+)<k2>([^<]+)", line)
            if m:
                lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
                cur = {"k1": m.group(3), "pages": list(range(lo, hi + 1)), "gloss": ""}
                entries.append(cur)
                continue
            if cur is not None:
                g = re.search(r'<lang n="russian">([^<]*)</lang>', line)
                if g and not cur["gloss"]:
                    cur["gloss"] = g.group(1)
                if line == "<LEND>":
                    cur = None
    return entries


def lemma_list():
    doc = yaml.safe_load(open(TOPICS, encoding="utf-8"))["lessons"]
    out = []
    for lesson, lb in doc.items():
        for t in lb.get("topics", []):
            for lm in t.get("lemmas") or []:
                root = lm.get("root") or ""
                if root:
                    out.append((lesson, t["key"], root, lm.get("gloss") or ""))
    return out


def locus_of(pages):
    return f"frish:pc-{pages[0]}" if len(pages) == 1 else f"frish:pc-{pages[0]}-{pages[-1]}"


def compute():
    """→ (seed_rows, link_rows, stats). seed_rows: all matches; link_rows: exact only."""
    entries = load_vocab()
    by_k1 = defaultdict(list)
    for e in entries:
        by_k1[e["k1"]].append(e)
    seed_rows, link_support = [], defaultdict(int)
    n_exact = n_prefix = 0
    for lesson, key, root, lemmagloss in lemma_list():
        k = slp1(root)
        if k in by_k1:
            n_exact += 1
            for e in by_k1[k]:
                seed_rows.append(
                    {
                        "lesson": lesson,
                        "topic_key": key,
                        "lemma_root": root,
                        "lemma_gloss": lemmagloss,
                        "match_type": "exact",
                        "fri_k1": e["k1"],
                        "fri_pages": ",".join(str(p) for p in e["pages"]),
                        "gloss_ru": e["gloss"],
                        "target_locus": locus_of(e["pages"]),
                    }
                )
                link_support[(f"buhler-topic:{lesson}.{key}", locus_of(e["pages"]))] += 1
        elif len(k) >= 3:
            pf = [
                e
                for k1, es in by_k1.items()
                if k1.startswith(k) and k1[len(k)] in BOUNDARY
                for e in es
            ]
            if pf:
                n_prefix += 1
                for e in pf:
                    seed_rows.append(
                        {
                            "lesson": lesson,
                            "topic_key": key,
                            "lemma_root": root,
                            "lemma_gloss": lemmagloss,
                            "match_type": "prefix",
                            "fri_k1": e["k1"],
                            "fri_pages": ",".join(str(p) for p in e["pages"]),
                            "gloss_ru": e["gloss"],
                            "target_locus": locus_of(e["pages"]),
                        }
                    )
    link_rows = [
        (aid, locus, cnt)
        for (aid, locus), cnt in sorted(link_support.items())
    ]
    stats = {"lemmas": sum(1 for _ in lemma_list()), "exact": n_exact, "prefix": n_prefix,
             "vocab_entries": len(entries)}
    return seed_rows, link_rows, stats


SEED_FIELDS = [
    "lesson", "topic_key", "lemma_root", "lemma_gloss", "match_type",
    "fri_k1", "fri_pages", "gloss_ru", "target_locus",
]


def write_seeds(seed_rows):
    with open(SEEDS, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=SEED_FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(seed_rows)


def merge_link_rows(link_rows):
    """Append exact-match rows to the curated TSV; never duplicate an existing pair."""
    with open(TSV, encoding="utf-8", newline="") as fh:
        existing = list(csv.DictReader(fh, delimiter="\t"))
        header = list(existing[0].keys()) if existing else None
    have = {(r["anchor_id"], r["target_locus"]) for r in existing}
    added = 0
    with open(TSV, "a", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, delimiter="\t", lineterminator="\n")
        for aid, locus, cnt in link_rows:
            if (aid, locus) in have:
                continue
            w.writerow(
                {
                    "anchor_type": "buhler-topic",
                    "anchor_id": aid,
                    "anchor_key_slp1": "",
                    "target_locus": locus,
                    "link_type": "thematic",
                    "source_dataset": SOURCE_DATASET,
                    "match_method": "frish-vocab",
                    "confidence": "0.85",
                    "evidence_count": cnt,
                    "date": DATE,
                }
            )
            added += 1
    return added


def main(argv):
    check = "--check" in argv
    sha = hashlib.sha256(open(FRI, "rb").read()).hexdigest()
    if sha != FRI_SHA256:
        print(f"FAIL: fri.txt drifted (sha256 {sha[:16]}…, ожидается {FRI_SHA256[:16]}…)", file=sys.stderr)
        return 1
    seed_rows, link_rows, stats = compute()
    fails = []
    if check:
        expected = StringIO = __import__("io").StringIO()
        w = csv.DictWriter(StringIO, fieldnames=SEED_FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(seed_rows)
        if open(SEEDS, encoding="utf-8").read() != StringIO.getvalue():
            fails.append("scripts/data/frish_vocab_seeds.tsv не в синхроне с fri.txt + topics.yml")
        with open(TSV, encoding="utf-8", newline="") as fh:
            existing = {(r["anchor_id"], r["target_locus"], r["match_method"], r["evidence_count"])
                        for r in csv.DictReader(fh, delimiter="\t")}
        for aid, locus, cnt in link_rows:
            if (aid, locus, "frish-vocab", str(cnt)) not in existing:
                fails.append(f"в TSV нет строки {aid} → {locus} (frish-vocab ×{cnt})")
    else:
        write_seeds(seed_rows)
        added = merge_link_rows(link_rows)
        print(f"seeds: {len(seed_rows)} строк → scripts/data/frish_vocab_seeds.tsv · link rows added: {added}")
    print(
        f"vocab {stats['vocab_entries']} статей · лемм {stats['lemmas']} · exact {stats['exact']} · "
        f"prefix-only {stats['prefix']} · link-пар {len(link_rows)}"
    )
    if fails:
        for f in fails:
            print("FAIL:", f, file=sys.stderr)
        return 1
    print("PASS" + (" (check: in sync)" if check else " (written)"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
