#!/usr/bin/env python3
"""Build-time book anchors for the rendered Bühler lessons (H9064).

Grill 15-12-2026 verdicts: Q3 — build-time injection over the BUILT site,
the source mdx is never touched; Q8 — scope = rendered lessons only
(public I–V); Q6/D4 — ANCHORS.tsv is an on-demand registry with an honest
page-level fallback: a lesson without a registry row gets no injection.

What it does
  1. Parses BuhlerLeitfaden_1923/Buhler_Unicode.mdx lesson headings and
     the per-topic mdx line ranges already curated in topics.yml
     (buhler_locus «… (mdx 127–151)»), and (re)generates
     BuhlerLeitfaden_1923/ANCHORS.tsv — deterministic, byte-stable.
  2. Walks the Docusaurus build output (build/**/Buhler_Unicode/index.html)
     and, right after each rendered lesson heading of lessons I–V, injects
     a small chip linking to the public lesson concordance
     (catalog#:~:text=<lesson heading> — the same Text-Fragment pattern the
     LessonBacklinks panels already use). Idempotent: a second run is a
     no-op (marker class is checked first).

Usage:
    npm run build          # docusaurus build → postbuild hook
    python3 scripts/inject_book_anchors.py --build-dir build [--check]
"""
import argparse
import glob
import html
import io
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "BuhlerLeitfaden_1923", "Buhler_Unicode.mdx")
TOPICS = os.path.join(ROOT, "LessonConcordance", "topics.yml")
ANCHORS = os.path.join(ROOT, "BuhlerLeitfaden_1923", "ANCHORS.tsv")

# Q8 scope: the lessons the public catalog actually renders.
RENDERED_LESSONS = ["I", "II", "III", "IV", "V"]
CATALOG_URL = "/SanskritGrammar/grammars/LessonConcordance/catalog"
CHIP_CLASS = "buhler-concordance-chip"

HEADING_RE = re.compile(r"^## УРОК ([IVXLC]+)\.\s*(.+)$")
MDX_RANGE_RE = re.compile(r"(?:mdx|строки)\s*(\d+)[–—-](\d+)")


def book_lessons():
    """[(roman, heading_text, line_no)] in document order."""
    out = []
    with io.open(BOOK, encoding="utf-8", newline="") as fh:
        for no, line in enumerate(fh, 1):
            m = HEADING_RE.match(line.rstrip("\n"))
            if m:
                out.append((m.group(1), m.group(2).strip(), no))
    return out


def topic_ranges():
    """[(lesson, topic_key, first_line, last_line)] parsed from topics.yml.

    Dependency-free line parser (the npm postbuild environment has no
    pyyaml): topics.yml is a controlled format — lesson headings sit at
    exactly two spaces, topic blocks start with `- key:`, and the mdx range
    lives in the buhler_locus string.
    """
    out = []
    lesson = None
    topic = None
    loc_re = re.compile(r"buhler_locus:.*?(?:mdx|строки)\s*(\d+)[–—-](\d+)")
    with io.open(TOPICS, encoding="utf-8", newline="") as fh:
        for line in fh:
            m = re.match(r"^  ([IVXLC]+):\s*$", line)
            if m:
                lesson = m.group(1)
                topic = None
                continue
            km = re.match(r"^\s*-\s*key:\s*(\S+)\s*$", line)
            if km and lesson in RENDERED_LESSONS:
                topic = km.group(1)
                continue
            if topic is None or lesson not in RENDERED_LESSONS:
                continue
            lm = loc_re.search(line)
            if lm:
                out.append((lesson, topic, int(lm.group(1)), int(lm.group(2))))
                topic = None
    return out


def _first_words(lines, start_line):
    """First non-empty line's text at/after 1-based start_line (locator aid)."""
    for no in range(start_line, min(start_line + 5, len(lines) + 1)):
        text = lines[no - 1].strip() if no <= len(lines) else ""
        if text:
            return text[:60]
    return ""


def build_anchors_tsv():
    """Deterministic ANCHORS.tsv: lesson headings + topic mdx ranges."""
    rows = []
    with io.open(BOOK, encoding="utf-8", newline="") as fh:
        lines = fh.readlines()
    for rn, heading, no in book_lessons():
        if rn not in RENDERED_LESSONS:
            continue
        rows.append({
            "id": f"lesson-{rn.lower()}",
            "line": no,
            "first_words": _first_words(lines, no + 1),
            "title_ru": heading[:80],
            "kind": "lesson-heading",
            "lesson": rn,
            "topic_key": "",
            "mdx_range": f"{no}-{no}",
        })
    for rn, key, a, b in topic_ranges():
        rows.append({
            "id": f"lesson-{rn.lower()}.{key}",
            "line": a,
            "first_words": _first_words(lines, a),
            "title_ru": "",
            "kind": "topic-range",
            "lesson": rn,
            "topic_key": key,
            "mdx_range": f"{a}-{b}",
        })
    rows.sort(key=lambda r: (int(r["line"]), r["id"]))
    cols = ["id", "line", "first_words", "title_ru", "kind", "lesson",
            "topic_key", "mdx_range"]
    out = ["\t".join(cols)]
    for r in rows:
        out.append("\t".join(str(r[c]) for c in cols))
    return "\n".join(out) + "\n"


def chip_html(heading_text):
    frag = urllib.parse.quote(html.unescape(heading_text), safe="")
    return (
        f'<a class="{CHIP_CLASS}" '
        f'href="{CATALOG_URL}#:~:text={frag}" '
        f'style="display:inline-block;margin-left:8px;vertical-align:middle;'
        f'font-size:0.72em;padding:1px 8px;border:1px solid #6366f1;'
        f'border-radius:999px;color:#4338ca;text-decoration:none;white-space:nowrap;" '
        f'title="Открыть поурочный конкорданс этого урока">конкорданс урока →</a>'
    )


def inject_into_html(page_html):
    """Inject chips after rendered lesson headings of lessons I–V."""
    modified = page_html
    count = 0
    for rn, heading, _no in book_lessons():
        if rn not in RENDERED_LESSONS:
            continue
        # The rendered heading keeps the text; Docusaurus adds an internal
        # <a> inside the heading element, so match through tags to </hN>.
        pattern = re.compile(
            r"(УРОК\s+" + re.escape(rn) + r"\..{0,600}?</h\d>)",
            re.DOTALL,
        )
        m = pattern.search(modified)
        if not m:
            continue
        if CHIP_CLASS in modified[m.start(1):m.end(1) + 400]:
            continue
        insert_at = m.end(1)
        modified = modified[:insert_at] + chip_html(heading) + modified[insert_at:]
        count += 1
    return modified, count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build-dir", default="build")
    ap.add_argument("--check", action="store_true",
                    help="verify ANCHORS.tsv is current and chips are injected")
    args = ap.parse_args()

    tsv = build_anchors_tsv()
    if args.check:
        with io.open(ANCHORS, encoding="utf-8", newline="") as fh:
            if fh.read() != tsv:
                sys.exit("DRIFT: BuhlerLeitfaden_1923/ANCHORS.tsv is stale — re-run without --check")

    pages = sorted(glob.glob(os.path.join(args.build_dir, "**", "Buhler_Unicode", "index.html"),
                             recursive=True))
    if not pages:
        if args.check:
            sys.exit(f"no built Buhler_Unicode/index.html under {args.build_dir}")
        with io.open(ANCHORS, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(tsv)
        print(f"ANCHORS.tsv written: {len(tsv.splitlines()) - 1} rows "
              f"(no built page under {args.build_dir}; injection skipped)")
        return
    total = 0
    for path in pages:
        with io.open(path, encoding="utf-8", newline="") as fh:
            page = fh.read()
        if args.check:
            for rn in RENDERED_LESSONS:
                if f"УРОК {rn}." in page and CHIP_CLASS not in page:
                    sys.exit(f"DRIFT: chips missing in {path} (run the injection)")
            continue
        page, n = inject_into_html(page)
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(page)
        total += n
        print(f"inject_book_anchors: {os.path.relpath(path, args.build_dir)}: +{n} chip(s)")
    if not args.check:
        with io.open(ANCHORS, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(tsv)
        print(f"ANCHORS.tsv written: {len(tsv.splitlines()) - 1} rows")
    print(f"done ({'check' if args.check else 'injected'}, lessons: {', '.join(RENDERED_LESSONS)})")


if __name__ == "__main__":
    main()
