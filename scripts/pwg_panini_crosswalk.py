#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PWG → Aṣṭādhyāyī (Pāṇini sūtra) crosswalk — cheap, high-value derivation layer.

The großes Petersburger Wörterbuch cites the Pāṇinian sūtra that licenses a form as
`P. a,b` (pāda) or `P. a,b,c` (adhyāya.pāda.sūtra). This extracts every reference and
builds both directions — headword ↔ sūtra — a rare corpus↔grammar index that is normally
expensive to assemble. One regex pass over the committed pwg.txt (read-only).

Emits (next to the input by default, or --out):
  pwg_panini_word2sutra.tsv   headword_slp1 · headword_iast · L_id · sutras(|-sep)
  pwg_panini_sutra2word.tsv   sutra · n_words · words_iast(|-sep, capped)
  pwg_panini_summary.json     counts + top-cited sūtras

Deterministic. Reusable for any consumer (pwg_ru translation, an Aṣṭādhyāyī interface,
derivation pedagogy). See also the compound-split and derivation layers from the same source.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

SLP1 = {'A': 'ā', 'I': 'ī', 'U': 'ū', 'f': 'ṛ', 'F': 'ṝ', 'x': 'ḷ', 'X': 'ḹ',
        'E': 'ai', 'O': 'au', 'M': 'ṃ', 'H': 'ḥ', 'K': 'kh', 'G': 'gh', 'N': 'ṅ',
        'C': 'ch', 'J': 'jh', 'Y': 'ñ', 'w': 'ṭ', 'W': 'ṭh', 'q': 'ḍ', 'Q': 'ḍh',
        'R': 'ṇ', 'T': 'th', 'D': 'dh', 'P': 'ph', 'B': 'bh', 'S': 'ś', 'z': 'ṣ',
        '~': 'm̐', '|': '', '@': ''}


def to_iast(s):
    return ''.join(SLP1.get(c, c) for c in s)


# Every `<ls>` (or `<ls n="...">`) citation tag, capturing the optional inherited
# abbreviation (`n=`) and the tag's own visible text separately — a citation's
# *source* is the abbreviation, never a bare number run in the prose around it.
LS_TAG = re.compile(r'<ls(?:\s+n="([^"]*)")?>([^<]*)</ls>')

# Anchored on the resolved abbreviation starting with "P." (Pāṇini) — never a
# `\bP\.` match anywhere in the running text, which also fires inside compound
# abbreviations like `BHĀG. P.` (Bhāgavata Purāṇa) because they merely CONTAIN
# "P." after a space. Same anchoring rule SanskritLexicography's ls_resolver.py
# LsPattern for Pāṇini uses (`^(P[.]) ...`), ported narrowly here rather than
# importing the full resolver. The `,?` after "P." tolerates the rare stray-comma
# range-continuation echo (`<ls n="P. , 5,4,">91</ls>`, i.e. "P.5.4.88—91").
PANINI = re.compile(r'^P\.\s*,?\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*(\d+))?')


def entries(path):
    L = hw = None
    buf, on = [], False
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        h = re.match(r'<L>(\d+).*?<k1>([^<]*)', ln)
        if h:
            if on and L:
                yield L, hw, '\n'.join(buf)
            L, hw = h.group(1), h.group(2)
            buf, on = [], True
            continue
        if on:
            if ln.startswith('<LEND>'):
                yield L, hw, '\n'.join(buf)
                on = False
            else:
                buf.append(ln)


# Canonical Aṣṭādhyāyī sūtra count per (adhyāya, pāda) — sums to 3,983 sūtras.
# Catches PWG OCR/numbering typos inside 1–8 × 1–4 bounds (e.g. P.2.3.12643,
# P.4.1.790, P.8.4.119) that the coarse adhyāya/pāda check alone passes.
MAX_SUTRA = {
    (1, 1): 75,  (1, 2): 73,  (1, 3): 93,  (1, 4): 110,
    (2, 1): 72,  (2, 2): 38,  (2, 3): 73,  (2, 4): 85,
    (3, 1): 150, (3, 2): 188, (3, 3): 176, (3, 4): 117,
    (4, 1): 178, (4, 2): 145, (4, 3): 168, (4, 4): 144,
    (5, 1): 136, (5, 2): 140, (5, 3): 119, (5, 4): 160,
    (6, 1): 223, (6, 2): 199, (6, 3): 139, (6, 4): 175,
    (7, 1): 103, (7, 2): 118, (7, 3): 120, (7, 4): 97,
    (8, 1): 74,  (8, 2): 108, (8, 3): 119, (8, 4): 68,
}


def sutra_key(a, b, c):
    """Sortable (adhyāya, pāda, sūtra|0) plus a display string."""
    return (int(a), int(b), int(c) if c else 0), (f"{a}.{b}.{c}" if c else f"{a}.{b}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pwg", default=None, help="path to pwg.txt")
    ap.add_argument("--out", default=None, help="output directory")
    args = ap.parse_args()
    here = Path(__file__).resolve()
    repo = here.parents[1]        # SanskritGrammar
    github = here.parents[2]      # GitHub/
    pwg = Path(args.pwg) if args.pwg else github / "csl-orig" / "v02" / "pwg" / "pwg.txt"
    if not pwg.exists():
        print(f"ERROR: pwg.txt not found: {pwg}", file=sys.stderr)
        return 1
    out = Path(args.out) if args.out else repo / "data" / "pwg_panini_crosswalk"
    out.mkdir(parents=True, exist_ok=True)

    word2sutra = {}          # headword_slp1 -> (L_id, sorted set of display sutras)
    sutra2word = defaultdict(set)
    sortkey = {}
    n_refs = full = partial = rejected = 0
    for L, hw, body in entries(pwg):
        found = set()
        for tag in LS_TAG.finditer(body):
            n_attr, visible = tag.groups()
            effective = ((n_attr or '') + ' ' + visible).lstrip()
            m = PANINI.match(effective)
            if not m:
                continue
            a, b, c = m.groups()
            a_i, b_i = int(a), int(b)
            max_c = MAX_SUTRA.get((a_i, b_i))
            if max_c is None or (c is not None and not (1 <= int(c) <= max_c)):
                rejected += 1
                continue
            n_refs += 1
            full += 1 if c else 0
            partial += 0 if c else 1
            sk, disp = sutra_key(a, b, c)
            sortkey[disp] = sk
            found.add(disp)
            sutra2word[disp].add(to_iast(hw))
        if found:
            prev = word2sutra.get(hw)
            merged = (prev[1] if prev else set()) | found
            word2sutra[hw] = (L, merged)

    # word → sūtra
    w2s = out / "pwg_panini_word2sutra.tsv"
    with w2s.open("w", encoding="utf-8", newline="") as f:
        f.write("headword_slp1\theadword_iast\tL_id\tn_sutras\tsutras\n")
        for hw in sorted(word2sutra):
            L, s = word2sutra[hw]
            ss = sorted(s, key=lambda d: sortkey[d])
            f.write(f"{hw}\t{to_iast(hw)}\t{L}\t{len(ss)}\t{'|'.join('P.'+x for x in ss)}\n")

    # sūtra → word
    s2w = out / "pwg_panini_sutra2word.tsv"
    with s2w.open("w", encoding="utf-8", newline="") as f:
        f.write("sutra\tn_words\twords_iast\n")
        for disp in sorted(sutra2word, key=lambda d: sortkey[d]):
            ws = sorted(sutra2word[disp])
            capped = ws[:50]
            more = f"|+{len(ws) - 50}" if len(ws) > 50 else ""
            f.write(f"P.{disp}\t{len(ws)}\t{'|'.join(capped)}{more}\n")

    top = sorted(sutra2word.items(), key=lambda kv: -len(kv[1]))[:25]
    summary = {
        "study": "PWG → Aṣṭādhyāyī (Pāṇini sūtra) crosswalk",
        "as_of": "2026-12-26",
        "source": "csl-orig/v02/pwg/pwg.txt (read-only)",
        "total_sutra_refs": n_refs,
        "full_abc_refs": full,
        "pada_only_refs": partial,
        "rejected_non_panini_or_out_of_range": rejected,
        "distinct_words": len(word2sutra),
        "distinct_sutras": len(sutra2word),
        "top_cited_sutras": [{"sutra": "P." + d, "n_words": len(w)} for d, w in top],
    }
    (out / "pwg_panini_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    print(f"sūtra refs {n_refs} (full {full} / pāda-only {partial}) · rejected {rejected}")
    print(f"distinct words {len(word2sutra)} · distinct sūtras {len(sutra2word)}")
    print(f"wrote {w2s.name}, {s2w.name}, pwg_panini_summary.json → {out}")
    for disp, (a, b, c) in sortkey.items():
        max_c = MAX_SUTRA.get((a, b))
        assert max_c is not None and (c == 0 or 1 <= c <= max_c), \
            f"structural assertion failed: P.{disp}"
    return 0


if __name__ == "__main__":
    sys.exit(main())
