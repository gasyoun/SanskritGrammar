#!/usr/bin/env python3
"""Extract Sanskrit sentences (both Devanagari and IAST) from five grammar
.mdx sources (Buhler 1923, Knauer 1908, Kochergina 1998, Apte 1885, Whitney
1889) and find cross-book matches.

First-pass tool for the Buhler/Knauer/Kochergina exercise-sentence
concordance (H311), extended to Apte + Whitney (roadmap Q4.3). Each
extracted sentence keeps a `script` tag ("deva"/"iast") recording which
script it was originally set in. Matching normalizes BOTH pools to IAST
(Devanagari is transliterated before comparison), so the same sentence can
match across scripts (Bühler set in Devanagari vs Knauer in Latin) as well
as within one; a cross-script pair is tagged `script: "cross"` in matches.json.

Apte 1885 is lesson-structured like Buhler/Knauer/Kochergina and is
extracted the same way. Whitney 1889 is a reference grammar, not a graded
exercise book: eighteen of its nineteen chapter files contain isolated
paradigm forms rather than connected sentences (grep for danda/period runs
confirms this — only `19_Appendix.mdx` carries continuous prose). Its
contribution to the pool is therefore the two connected passages in that
appendix (the Hitopadesa jackal fable, section A; the Rig-Veda X.125 hymn,
section B) rather than per-lesson exercises — extracted via
`extract_whitney_appendix()`, IAST only (the appendix's Devanagari setting
of the hymn has a corrupted conjunct-rendering in the source .mdx and is
skipped to avoid seeding garbage into the pool).

Usage:
    python scripts/extract_sentences.py extract   # writes data/sentences.json
    python scripts/extract_sentences.py match      # writes data/matches.json
"""
import hashlib
import json
import os
import re
import sys
from difflib import SequenceMatcher

from indic_transliteration import sanscript

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "scripts", "data")
os.makedirs(DATA_DIR, exist_ok=True)

BOOKS = {
    "buhler": {
        "label": "Bühler 1923",
        "year": 1878,  # historical first edition; this file is the 1923 reprint proxy
        "edition_year": 1923,  # the edition this .mdx is actually transcribed from — used in `id`
        "path": os.path.join(ROOT, "BuhlerLeitfaden_1923", "Buhler_Unicode.mdx"),
        "lesson_re": re.compile(r"^#{1,2}\s*УРОК\s+([IVXL]+)\b", re.MULTILINE),
    },
    "knauer": {
        "label": "Knauer 1908",
        "year": 1908,
        "edition_year": 1908,
        "path": os.path.join(ROOT, "KnauerFrazy_1908", "Frazy-Knauer-03.05.2023.mdx"),
        "lesson_re": re.compile(r"^#{1,2}\s*Nr\.\s*(\d+)\s*\(([^)]*)\)\.?\s*$", re.MULTILINE),
    },
    "kochergina": {
        "label": "Kochergina 1998",
        "year": 1998,
        "edition_year": 1998,
        "path": os.path.join(ROOT, "KocherginaUchebnik_1998", "Kochergina_unicode.mdx"),
        "lesson_re": re.compile(r"^#{0,2}\s*Занятие\s+([IVXL]+)\b", re.MULTILINE),
    },
    "apte": {
        "label": "Apte 1885",
        "year": 1885,
        "edition_year": 1885,
        "path": os.path.join(ROOT, "ApteSyntax_1885", "Apte-unicode.mdx"),
        "lesson_re": re.compile(r"^#{1,2}\s*\**\s*Урок\s+(\d+)\.?\s*\**\s*$", re.MULTILINE),
    },
}

WHITNEY_APPENDIX_PATH = os.path.join(ROOT, "WhitneyGrammar_1889", "19_Appendix.mdx")
WHITNEY_LABEL = "Whitney 1889"
WHITNEY_YEAR = 1889
WHITNEY_EDITION_YEAR = 1889

DEVANAGARI_RUN = re.compile(r"[ऀ-ॿ][ऀ-ॿ\s]*[ऀ-ॿ]")
FOOTNOTE_MARK = re.compile(r"\^\d+\^|\[\^\d+\]")
DEVA_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")

# IAST diacritics — a run of Latin text must contain at least one of these to
# count as Sanskrit (filters out plain English/German glosses, "Nr.", "УРОК",
# footnote Latin abbreviations, etc.)
# H9050 (GTD ZE9): ṁ (U+1E41, anusvāra dot ABOVE, used by Knauer 1908 Latin
# setting and Whitney's appendix) joins ṃ (U+1E43, dot below, Bühler 1923).
# Missing ṁ truncated every IAST run at each anusvāra, so cross-book pairs
# whose Latin witness spells anusvāra as ṁ (Bühler–Knauer 30-6 / 30-9) could
# never form a candidate sentence.
IAST_DIACRITIC = re.compile(r"[āīūṛṝḷḹṃṁḥśṣñṅṭḍṇṅçġ]", re.IGNORECASE)
# A run of extended-Latin characters (letters, IAST diacritics, apostrophe/
# hyphen for sandhi elision, digits for verse numbers).
LATIN_RUN = re.compile(r"[A-Za-zĀ-ſāīūṛṝḷḹṃṁḥśṣñṅṭḍṇçġ][A-Za-zĀ-ſāīūṛṝḷḹṃṁḥśṣñṅṭḍṇçġ'’\-\.\s]*[A-Za-zĀ-ſāīūṛṝḷḹṃṁḥśṣñṅṭḍṇçġ]")
IAST_ITEM_SPLIT = re.compile(r"\s*---\s*|\s*—\s*|\n+")
IAST_ITEM_MARKER = re.compile(r"^\d+[\\)\.]\s*|^[IVXL]+[\\)\.]\s*")
# Leading grammar-note abbreviations ("impf. отъ ...", "opt. med. ...") — not
# exercise sentences, strip the run entirely if it starts with one.
GRAMMAR_NOTE_START = re.compile(
    r"^(impf|imper|opt|pass|fut|med|caus|pf|pr|pp|sg|pl|du|Ā|P|V|U)\.?\s",
)


def strip_footnotes(text):
    return FOOTNOTE_MARK.sub("", text)


def lesson_spans(text, lesson_re):
    """Return [(lesson_id, start, end), ...] slicing text by lesson headers."""
    matches = list(lesson_re.finditer(text))
    spans = []
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        lesson_id = m.group(1)
        spans.append((lesson_id, start, end))
    if not matches:
        spans.append(("_", 0, len(text)))
    return spans


def split_devanagari_sentences(chunk):
    """Pull Devanagari runs out of a chunk of mdx text, split on danda/double-danda."""
    chunk = strip_footnotes(chunk)
    sentences = []
    for run in DEVANAGARI_RUN.findall(chunk):
        for piece in re.split(r"[।॥]", run):
            piece = piece.translate(DEVA_DIGITS).strip()
            piece = re.sub(r"\s+", " ", piece)
            # Drop bare lesson-number markers, single vocab words, digit noise.
            if len(piece) < 6 or piece.isdigit() or len(piece.split()) < 2:
                continue
            sentences.append(piece)
    return sentences


def split_iast_sentences(chunk):
    """Pull IAST (diacritic Latin) sentence-like runs out of a chunk of mdx text."""
    chunk = strip_footnotes(chunk)
    sentences = []
    for run in LATIN_RUN.findall(chunk):
        if not IAST_DIACRITIC.search(run):
            continue  # plain Latin (headings, English/German glosses) — skip
        for piece in IAST_ITEM_SPLIT.split(run):
            piece = IAST_ITEM_MARKER.sub("", piece).strip(" .\\")
            piece = re.sub(r"\s+", " ", piece)
            if len(piece) < 6 or not IAST_DIACRITIC.search(piece):
                continue
            if GRAMMAR_NOTE_START.match(piece):
                continue
            # Require at least two words — single transliterated terms
            # (vocab entries, grammar-example stems like "vad-ā-mi") are noise.
            if len(piece.split()) < 2:
                continue
            sentences.append(piece)
    return sentences


def extract_whitney_appendix():
    """Pull the two connected-prose passages out of Whitney's Appendix
    (section A: the Hitopadesa jackal fable; section B: the Rig-Veda X.125
    hymn, IAST transliteration only — see module docstring). Both are
    continuous Latin-script prose punctuated with periods/semicolons, not
    danda, so they need their own sentence splitter rather than
    `split_iast_sentences` (which splits on dashes/newlines for the
    lesson-book vocabulary-list style)."""
    with open(WHITNEY_APPENDIX_PATH, encoding="utf-8") as f:
        text = strip_footnotes(f.read())

    a_start = text.index("The Hunter, Deer, Boar, and Jackal.") + len(
        "The Hunter, Deer, Boar, and Jackal."
    )
    a_end = text.index("B. The following text is given in order to illustrate")
    fable = text[a_start:a_end]

    b_start = text.index("aháṁ rudrébhir vásubhiç carāmy")
    b_end = text.index("On the next page is given")
    hymn = text[b_start:b_end]

    sections = [("A", fable), ("B", hymn)]
    results = []
    for lesson_id, chunk in sections:
        chunk = re.sub(r"\s+", " ", chunk).strip()
        for piece in re.split(r"(?<=[.;])\s+", chunk):
            piece = re.sub(r"^\d+\.\s*", "", piece).strip(" .;")
            piece = re.sub(r"\s+", " ", piece)
            if len(piece) < 6 or not IAST_DIACRITIC.search(piece):
                continue
            if len(piece.split()) < 2:
                continue
            results.append((lesson_id, piece))
    return results


def sentence_hash(text, script):
    """Content hash (first 8 hex chars of sha256 over the match-normalized
    text) — the stable part of the id. Immune to extractor drift: adding a
    candidate upstream (e.g. the H9050 ṁ fix) can no longer shift ids of
    unrelated sentences, because ids are derived from content, not from
    enumeration order (GTD ZE9, 12-12-2026)."""
    norm = normalize_for_match(text, script)
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:8]


def sentence_id(book_id, edition_year, lesson_id, text, script, seen):
    """Stable per-item id, `<book>-<edition-year>.<lesson>.<hash8>`, mirroring
    the ACL `YEAR.VOLUME.NUMBER` id policy (https://aclanthology.org/info/ids/)
    — e.g. `buhler-1923.XIV.3f2a91c0` (roadmap B2; hash form since H9050).
    Collisions inside one lesson (practically impossible) extend the hash to
    12 hex chars."""
    digest = hashlib.sha256(
        normalize_for_match(text, script).encode("utf-8")
    ).hexdigest()
    base = f"{book_id}-{edition_year}.{lesson_id}.{digest[:8]}"
    while base in seen:
        base = f"{book_id}-{edition_year}.{lesson_id}.{digest[:12]}"
        break
    seen.add(base)
    return base


def positional_id(book_id, edition_year, lesson_id, idx):
    """Legacy enumeration id, `<book>-<year>.<lesson>.<n>` (pre-H9050 scheme).
    Kept as the `positional_id` field: prose written before H9050 (inventory,
    methodichka, adjudication) cites these, and the id-migration map resolves
    them to hash ids. NOT stable — any extractor change shifts them."""
    return f"{book_id}-{edition_year}.{lesson_id}.{idx}"


def extract():
    all_sentences = []
    for book_id, cfg in BOOKS.items():
        with open(cfg["path"], encoding="utf-8") as f:
            text = f.read()
        idx = 0
        seen = set()
        for lesson_id, start, end in lesson_spans(text, cfg["lesson_re"]):
            chunk = text[start:end]
            for sent in split_devanagari_sentences(chunk):
                idx += 1
                all_sentences.append({
                    "id": sentence_id(book_id, cfg["edition_year"], lesson_id, sent, "deva", seen),
                    "positional_id": positional_id(book_id, cfg["edition_year"], lesson_id, idx),
                    "book": book_id,
                    "book_label": cfg["label"],
                    "year": cfg["year"],
                    "lesson": lesson_id,
                    "script": "deva",
                    "text": sent,
                })
            for sent in split_iast_sentences(chunk):
                idx += 1
                all_sentences.append({
                    "id": sentence_id(book_id, cfg["edition_year"], lesson_id, sent, "iast", seen),
                    "positional_id": positional_id(book_id, cfg["edition_year"], lesson_id, idx),
                    "book": book_id,
                    "book_label": cfg["label"],
                    "year": cfg["year"],
                    "lesson": lesson_id,
                    "script": "iast",
                    "text": sent,
                })
        n_deva = sum(1 for s in all_sentences if s["book"] == book_id and s["script"] == "deva")
        n_iast = sum(1 for s in all_sentences if s["book"] == book_id and s["script"] == "iast")
        print(f"{book_id}: {n_deva} deva + {n_iast} iast sentence candidates", file=sys.stderr)

    idx = 0
    seen = set()
    for lesson_id, sent in extract_whitney_appendix():
        idx += 1
        all_sentences.append({
            "id": sentence_id("whitney", WHITNEY_EDITION_YEAR, lesson_id, sent, "iast", seen),
            "positional_id": positional_id("whitney", WHITNEY_EDITION_YEAR, lesson_id, idx),
            "book": "whitney",
            "book_label": WHITNEY_LABEL,
            "year": WHITNEY_YEAR,
            "lesson": lesson_id,
            "script": "iast",
            "text": sent,
        })
    print(f"whitney: 0 deva + {idx} iast sentence candidates", file=sys.stderr)

    out_path = os.path.join(DATA_DIR, "sentences.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_sentences, f, ensure_ascii=False, indent=2)
    print(f"wrote {out_path}", file=sys.stderr)


def to_iast(text, script):
    """Transliterate Devanagari to IAST for comparison; IAST passes through."""
    if script == "deva":
        return sanscript.transliterate(text, sanscript.DEVANAGARI, sanscript.IAST)
    return text


def normalize_for_match(text, script):
    text = re.sub(r"[‌‍]", "", text)  # ZWJ/ZWNJ noise from Word
    text = to_iast(text, script)
    text = text.lower()
    text = text.replace("’", "'")
    text = re.sub(r"['\-\.\|]", "", text)
    text = re.sub(r"\s+", "", text)
    return text


def match(threshold=0.82):
    with open(os.path.join(DATA_DIR, "sentences.json"), encoding="utf-8") as f:
        sentences = json.load(f)
    # Normalize once per sentence (both scripts to IAST) and group by book.
    by_book = {}
    for s in sentences:
        n = normalize_for_match(s["text"], s["script"])
        if len(n) < 6:
            continue
        by_book.setdefault(s["book"], []).append((s, n))

    book_ids = list(BOOKS.keys())
    book_pairs = [(book_ids[i], book_ids[j]) for i in range(len(book_ids)) for j in range(i + 1, len(book_ids))]

    results = []
    for a, b in book_pairs:
        for sa, na in by_book.get(a, []):
            for sb, nb in by_book.get(b, []):
                if abs(len(na) - len(nb)) > max(len(na), len(nb)) * 0.4:
                    continue
                ratio = SequenceMatcher(None, na, nb).ratio()
                if ratio >= threshold:
                    results.append({
                        "score": round(ratio, 3),
                        "exact": na == nb,
                        "script": sa["script"] if sa["script"] == sb["script"] else "cross",
                        "a": sa,
                        "b": sb,
                    })
    results.sort(key=lambda r: -r["score"])
    out_path = os.path.join(DATA_DIR, "matches.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    exact_n = sum(1 for r in results if r["exact"])
    print(f"{len(results)} candidate matches ({exact_n} exact) >= {threshold}", file=sys.stderr)
    print(f"wrote {out_path}", file=sys.stderr)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "extract"
    if cmd == "extract":
        extract()
    elif cmd == "match":
        match()
    else:
        print("usage: extract_sentences.py [extract|match]", file=sys.stderr)
        sys.exit(1)
