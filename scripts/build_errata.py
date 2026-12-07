#!/usr/bin/env python
"""Generate per-book ERRATA.mdx (and a root ERRATA.md index) from each book's errata.yml.

Design: `<Book>/errata.yml` is the hand-edited structured source; `<Book>/ERRATA.mdx`
is generated and must never be edited by hand — same "source + generate" pattern the
repo already uses for `.docx -> .mdx`. It is `.mdx` (not `.md`) so the existing
docusaurus.config.mjs/sidebars.mjs auto-discovery (any top-level dir containing an
`.mdx`) picks it up on the site with zero config edits.

What it does
------------
1. Finds every `<Book>/errata.yml` (or the one book passed as an argument).
2. De-duplicates entries: rows with the same (page, line, read, instead) are merged
   into one, unioning their `found_by` sources (an erratum reported by both the 1908
   print and the 2023 errata list becomes a single row citing both).
3. Sorts by page, then top-lines (св.) before bottom-lines (сн.), then line number.
4. Cross-references CHANGELOG.md: an entry with `fixed_in: vX.Y.Z` is rendered as
   "fixed" and the version is confirmed to exist in the changelog; changelog lines
   that mention a book + a correction keyword print a reminder to set `fixed_in`.
5. Assigns each entry a three-tier ACL-style correction record — `tier` (erratum /
   revision / retraction, per https://aclanthology.org/info/corrections/), a stable
   `id` (`YEAR.VOLUME.NUMBER`-style, per https://aclanthology.org/info/ids/), a
   `date`, and a content `checksum` — see `assign_tiers()`.
6. Writes `<Book>/ERRATA.mdx` and a root `ERRATA.md` index.

Two ways errata get INTO a book's errata.yml:
  A. transcribe a printed errata/opechatki sheet (e.g. Knauer's 1908 + 2011/2015/2023 sheets);
  B. **edition diff** — for a book with no printed errata sheet (e.g. Kochergina), compare two
     versions of the book's own text file over time. Every folder has an errata.yml, seeded
     empty, and future edits become errata by diffing old vs new. Run:
         python scripts/build_errata.py diff <Book> <old-git-ref> [<new-git-ref>]
     which writes <Book>/errata.candidates.yml (read=new text, instead=old text, tagged with
     the diff + today's date) for a human to review and fold into errata.yml.

Usage:
    python scripts/build_errata.py                         # regenerate all books
    python scripts/build_errata.py KnauerFrazy_1908        # regenerate one book
    python scripts/build_errata.py diff KocherginaUchebnik_1998 HEAD~1   # edition-diff candidates
"""

import sys
import re
import json
import difflib
import datetime
import hashlib
import subprocess
from pathlib import Path

import yaml

from blob_links import absolutize, BLOB_BASE

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TODAY = datetime.date.today()
# Fix-VERBS only, so a changelog line that merely *catalogues* errata ("25 errata
# added") does not trip the "did you set fixed_in?" reminder — only lines that say
# something was actually corrected in the digital source do.
CORRECTION_KEYWORDS = ("fixed", "corrected", "исправл")

# The ACL corrections model (https://aclanthology.org/info/corrections/): three
# tiers, append-only — an erratum is a note read alongside the original; a
# revision is a full replacement (its id gains a `.v2`/`.v3`/... suffix); a
# retraction withdraws an entry (watermarked, never deleted from errata.yml).
TIERS = ("erratum", "revision", "retraction")
DEFAULT_TIER = "erratum"

# `kind` is ORTHOGONAL to `tier`: tier says how strong the correction is (ACL
# model), kind says what is being corrected — the printed edition, or our own
# digitization of it. Both live in the same table so nothing is hidden, and the
# column exists so they can be filtered apart when the distinction matters
# (e.g. when reconciling against a physical copy: a `digitization` row says
# nothing about what the 1998 print shows).
KINDS = ("print", "digitization", "lemma")
DEFAULT_KIND = "print"
CHECKSUM_LEN = 12

# `confidence` says how sure we are that this is a defect at all, not how sure we
# are of the fix. The 1923/2008 text has no second witness in the repo, so most
# rows rest on the book's own sandhi and on parallel pairs printed beside them —
# that is strong but not the same as an outside edition. Ordered highest first.
CONFIDENCES = ("certain", "probable", "possible")
DEFAULT_CONFIDENCE = "certain"
CONFIDENCE_LABEL = {"certain": "● certain", "probable": "◐ probable",
                    "possible": "○ possible"}
# `evidence` — where the correction is argued from, so a reader can re-check it
# instead of trusting the row. Free text; rendered as a second line under the row.
#
# `panini` comes first — NOT because it beats `whitney`, but because the two answer
# questions that never meet, and the order records which one a row is answering.
#
#   panini  — GENERATIVE: is this form derivable, and by which sūtra? (what the
#             grammar licenses). Bühler teaches this, so it is the frame a Bühler
#             row is argued in.
#   whitney — DISTRIBUTIONAL: how often is the licensed form actually used, and is
#             it the one learners meet? (what the corpus shows).
#
# Both can be right about the same word and still not agree, because they are not
# about the same thing: Pāṇini's system is a generative description (anuvṛtti,
# adhikāra, paribhāṣā — the sūtra order IS the argument), Whitney's is a
# distributional one organised for the classroom. A Whitney §-number can never
# overturn a derivation (it is not about derivation), and a sūtra can never settle
# a frequency question (it is not about frequency). Rank them and you lose whichever
# you ranked second.
EVIDENCE_ORDER = ("panini", "inner-sandhi", "parallel-forms", "whitney", "konspekt",
                  "kochergina", "dhatu", "dict", "manual")

# Which claim verdicts count as "disputed" — the shared definition of the
# `## Disputed assertions` section in CLAIMS_VERIFIED.md. Duplicated in
# scripts/build_claims.py (same tuples); tests/test_build_errata.py asserts the
# two agree so the errata pointer can never drift from the section it points at.
DISPUTED_FACT_VERDICTS = ("OVERSTATED", "FALSE", "UNTESTABLE")
DISPUTED_PEDAGOGY_VERDICTS = ("MISLEADING", "RARE-AS-CENTRAL", "FREQUENCY-HIDDEN",
                              "ORDER-QUESTIONABLE")


def ddmmyyyy(d: datetime.date) -> str:
    return d.strftime("%d-%m-%Y")


def line_sort_key(line: str):
    """Sort key for a Russian line-ref like '8 сн.' / '13 св.' / '14, 12 сн.'.

    Base shape is (top, n): `св.` (from top) sorts before `сн.` (from bottom),
    then by the first number — that is the whole contract for ordinary rows.

    A per-lesson locator ('Урок XXX / mdx line 4207') is a *different kind* of
    row and must not interleave with those, so it is keyed on lesson-then-line.
    Both key shapes start with an int, so the first element doubles as the kind
    discriminator (lesson rows get 0, page rows 1) and Python's tuple comparison
    never needs to compare an int with a string.
    """
    m = re.match(r"\s*Урок\s+([IVXL]+)\b", line or "")
    if m:
        nums = re.findall(r"\d+", line or "")
        return (0, romanish(m.group(1)), int(nums[0]) if nums else 0)
    nums = re.findall(r"\d+", line or "")
    n = int(nums[0]) if nums else 0
    top = 0 if "св" in (line or "") else 1  # from-top (св.) before from-bottom (сн.)
    return (top, n)


def romanish(s: str) -> int:
    """Value of a Roman numeral string — enough for I..XLVIII (book lessons)."""
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    total, prev = 0, 0
    for ch in reversed(s.upper()):
        v = vals.get(ch, 0)
        total += -v if v < prev else v
        prev = max(prev, v)
    return total


def dedup_key(e: dict):
    # tier is part of the key so a retraction/revision of an erratum — which
    # naturally shares that erratum's (page, line, read, instead) — never merges
    # into the row it is correcting.
    # `locus` distinguishes digitization rows, which share an empty (page, line):
    # two different places in the file can carry the same read/instead pair.
    return (str(e.get("page", "")), str(e.get("line", "")).strip(),
            str(e.get("read", "")).strip(), str(e.get("instead", "")).strip(),
            e.get("tier") or DEFAULT_TIER, e.get("kind") or DEFAULT_KIND,
            str(e.get("locus") or "").strip())


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def checksum(e: dict) -> str:
    """Content fixity hash over the fields that define a correction — recomputed,
    never hand-authored. A yml entry whose text changes without its tier/id
    changing is exactly the case the ACL model calls a `revision`."""
    payload = "|".join([str(e.get("page", "")), e.get("line", ""),
                        e.get("read", ""), e.get("instead", "")])
    # `locus` joins the payload ONLY when set, so checksums of existing
    # print-errata rows (which have no locus) stay byte-identical.
    locus = str(e.get("locus") or "").strip()
    if locus:
        payload += "|" + locus
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:CHECKSUM_LEN]


def book_slug_year(book_dir: str):
    """'BuhlerLeitfaden_1923' -> ('buhler-leitfaden', '1923')."""
    name, sep, year = book_dir.rpartition("_")
    if not sep or not year.isdigit():
        return book_dir.lower(), ""
    slug = re.sub(r"(?<!^)(?=[A-Z])", "-", name).lower()
    return slug, year


SUTRA_GRAPH = ROOT / "data" / "panini_sutra_graph" / "graph.json"
_SUTRA_RE = re.compile(r"(?<![\d.])(?:P\.)?([1-8])\.([1-4])\.(\d{1,3})(?![\d.])")


def _sutra_index():
    """{ref: devanagari} for the Aṣṭādhyāyī, or {} if the graph isn't checked out.

    Used only to validate citations: a row that argues from `panini` and names a
    sūtra must name one that exists. Missing data is not an error (the graph is a
    large generated artefact), but a WRONG number is — the 02-12-2026 pass cited
    3.2.187 for `kt` when that sūtra is ñītaḥ ktaḥ, and 3.1.96 twice for two
    different rules, purely because nothing checked the numbers.
    """
    if not SUTRA_GRAPH.exists():
        return {}
    data = json.loads(SUTRA_GRAPH.read_text(encoding="utf-8"))
    return {n["ref"]: n.get("s", "") for n in data.get("nodes", [])}


def validate_sutra_citations(entries: list, book_dir: str, index: dict):
    """Fail the build when an evidence line cites a sūtra that does not exist."""
    if not index:
        return 0
    checked = 0
    for e in entries:
        for ev in e.get("evidence") or []:
            for m in _SUTRA_RE.finditer(ev):
                ref = f"{m.group(1)}.{m.group(2)}.{m.group(3)}"
                checked += 1
                if ref not in index:
                    sys.exit(
                        f"{book_dir}: SUTRA-FAIL — {ref} cited in the evidence of "
                        f"page {e.get('page')}, line {e.get('line')!r} does not exist "
                        f"in the Aṣṭādhyāyī ({SUTRA_GRAPH.relative_to(ROOT)})")
    return checked


def assign_tiers(entries: list, book_dir: str):
    """Assign each entry its ACL-style `tier`, `id`, `date`, `checksum`.

    id grammar: `<book-slug>-<edition-year>.<page>.<n>` (n = 1-based sequence
    within that page), mirroring the ACL `YEAR.VOLUME.NUMBER` id policy
    (https://aclanthology.org/info/ids/). erratum/retraction entries each get a
    fresh id; a `revision` entry does not — it inherits its `revises` target's id
    with a `.v2`/`.v3`/... suffix (the id "gains a version", per the corrections
    policy), so `revises` must name an id already assigned to another entry in
    this same book.
    """
    slug, year = book_slug_year(book_dir)
    page_seq: dict = {}
    revision_counts: dict = {}
    fresh, deferred = [], []
    for e in entries:
        e["tier"] = e.get("tier") or DEFAULT_TIER
        if e["tier"] not in TIERS:
            sys.exit(f"{book_dir}: unknown tier {e['tier']!r} (page {e.get('page')}, "
                      f"line {e.get('line')!r}) — must be one of {TIERS}")
        e["kind"] = e.get("kind") or DEFAULT_KIND
        if e["kind"] not in KINDS:
            sys.exit(f"{book_dir}: unknown kind {e['kind']!r} (page {e.get('page')}, "
                      f"line {e.get('line')!r}) — must be one of {KINDS}")
        e["confidence"] = e.get("confidence") or DEFAULT_CONFIDENCE
        if e["confidence"] not in CONFIDENCES:
            sys.exit(f"{book_dir}: unknown confidence {e['confidence']!r} "
                      f"(page {e.get('page')}, line {e.get('line')!r}) — "
                      f"must be one of {CONFIDENCES}")
        e["evidence"] = e.get("evidence") or []
        e["date"] = e.get("date_added", "")
        e["checksum"] = checksum(e)
        if e["tier"] == "retraction" and not e.get("reason"):
            sys.exit(f"{book_dir}: retraction (page {e.get('page')}, line {e.get('line')!r}) "
                      "needs a `reason`")
        (deferred if e["tier"] == "revision" else fresh).append(e)

    for e in fresh:
        # a row with no printed page (a digitization fix) would otherwise produce
        # an id with an empty segment — `…-1998..1`. Give it a named segment so
        # the id stays readable and says which sequence it belongs to.
        p = str(e.get("page", ""))
        if not p:
            p = "dig" if (e.get("kind") or DEFAULT_KIND) == "digitization" else "na"
        page_seq[p] = page_seq.get(p, 0) + 1
        e["id"] = f"{slug}-{year}.{p}.{page_seq[p]}" if year else f"{slug}.{p}.{page_seq[p]}"

    assigned_ids = {e["id"] for e in fresh}
    for e in deferred:
        base = e.get("revises")
        if not base:
            sys.exit(f"{book_dir}: revision (page {e.get('page')}, line {e.get('line')!r}) "
                      "needs a `revises: <id>` pointing at the entry it replaces")
        if base not in assigned_ids and base not in revision_counts:
            sys.exit(f"{book_dir}: revision `revises: {base}` does not match any "
                      "entry id in this book")
        revision_counts[base] = revision_counts.get(base, 1) + 1
        e["id"] = f"{base}.v{revision_counts[base]}"
        assigned_ids.add(e["id"])


def load_book(yml: Path):
    data = yaml.safe_load(yml.read_text(encoding="utf-8")) or {}
    work = data.get("work", yml.parent.name)
    raw = data.get("entries", []) or []

    merged: dict = {}
    for e in raw:
        k = dedup_key(e)
        if k in merged:
            # union found_by; keep earliest date_added; keep any fixed_in / note
            m = merged[k]
            for src in as_list(e.get("found_by")):
                if src not in m["found_by"]:
                    m["found_by"].append(src)
            d_new, d_old = str(e.get("date_added", "")), m["date_added"]
            if d_new and (not d_old or d_new < d_old):
                m["date_added"] = d_new
            m["fixed_in"] = m.get("fixed_in") or e.get("fixed_in")
            m["note"] = m.get("note") or e.get("note")
        else:
            merged[k] = {
                "page": e.get("page", ""),
                "line": str(e.get("line", "")).strip(),
                "read": str(e.get("read", "")).strip(),
                "instead": str(e.get("instead", "")).strip(),
                "found_by": as_list(e.get("found_by")),
                "date_added": str(e.get("date_added", "")).strip(),
                "fixed_in": e.get("fixed_in"),
                "note": e.get("note"),
                "tier": e.get("tier") or DEFAULT_TIER,
                "kind": e.get("kind") or DEFAULT_KIND,
                "confidence": e.get("confidence") or DEFAULT_CONFIDENCE,
                "evidence": as_list(e.get("evidence")),
                "locus": e.get("locus"),
                "revises": e.get("revises"),
                "reason": e.get("reason"),
            }

    def page_key(e):
        p = e["page"]
        try:
            return (0, int(p))
        except (TypeError, ValueError):
            return (1, str(p))

    entries = sorted(merged.values(),
                     key=lambda e: (page_key(e), line_sort_key(e["line"])))
    return work, entries


def changelog_versions(changelog: Path):
    """Map version string -> date string from CHANGELOG.md '## [x.y.z] - YYYY-MM-DD'."""
    if not changelog.exists():
        return {}
    out = {}
    for m in re.finditer(r"^##\s*\[([^\]]+)\]\s*(?:-\s*(\S+))?",
                         changelog.read_text(encoding="utf-8"), re.M):
        out[m.group(1)] = m.group(2) or ""
    return out


def changelog_hints(changelog: Path, book_dir: str = None):
    """Changelog lines with a correction keyword. If book_dir is given (root CHANGELOG.md,
    which covers all books), only lines that also mention that book qualify; a book's own
    CHANGELOG.md (book_dir=None) is already scoped, so any correction-keyword line counts."""
    if not changelog.exists():
        return []
    hits = []
    for ln in changelog.read_text(encoding="utf-8").splitlines():
        low = ln.lower()
        if ln.lstrip().startswith("#"):
            continue  # a "### Fixed" heading matches "fixed" but is structure, not a hint
        if not any(k in low for k in CORRECTION_KEYWORDS):
            continue
        if book_dir is not None and book_dir.lower() not in low:
            continue
        hits.append(ln.strip("- ").strip())
    return hits


def md_cell(s: str) -> str:
    s = (s or "").replace("|", "\\|").replace("\n", " ")
    return re.sub(r"([{}])", r"\\\1", s)  # MDX: an unescaped { or } starts an expression


TIER_LABEL = {"erratum": "erratum", "revision": "↻ revision", "retraction": "🚫 retraction"}
KIND_LABEL = {"print": "print", "digitization": "⚙ digitization",
              "lemma": "🔤 lemma"}


def render_book(work, entries, versions, book_dir):
    n = len(entries)
    fixed = sum(1 for e in entries if e.get("fixed_in"))
    openc = n - fixed
    tiers_present = sorted({e["tier"] for e in entries})
    kind_counts = {k: sum(1 for e in entries if (e.get("kind") or DEFAULT_KIND) == k)
                   for k in KINDS}
    kinds_present = [k for k in KINDS if kind_counts[k]]
    conf_counts = {c: sum(1 for e in entries
                          if (e.get("confidence") or DEFAULT_CONFIDENCE) == c)
                   for c in CONFIDENCES}
    conf_summary = " · ".join(f"{CONFIDENCE_LABEL[c]} {conf_counts[c]}"
                              for c in CONFIDENCES if conf_counts[c])
    # Pointer to the disputed-assertions subsection of CLAIMS_VERIFIED.md, counted
    # from claims.yml so the link says how many rows it leads to (and disappears
    # when there are none).
    #
    # The whole paragraph is emitted ONLY when the book has a claims register.
    # It used to be unconditional, which broke `npm run build` on all three books
    # that ship `errata.yml` but no `claims.yml` (GasunsDhatu_2014,
    # KnauerFrazy_1908, TolchelnikovTalmud_2026): the prose linked to files that
    # do not exist there. The site's `onBrokenLinks: 'throw'` then failed the
    # build — and it failed only *locally*, because CI never runs the site build
    # for a docs-only change, so 929dc55 shipped green and red at once.
    #
    # Link targets are page routes, never raw repo files: `claims.yml` and
    # `CLAIMS_VERIFIED.md` are not Docusaurus routes (only `*.mdx` is, see
    # src/discovery.mjs `include`), so a relative link to either resolves to a
    # URL no route serves. `CLAIMS_VERIFIED.mdx` does not exist either —
    # build_claims.py writes `.md`. Hence the two working targets below: the
    # repo-file links go to GitHub blobs (the same absolute-URL rule
    # scripts/blob_links.py applies to the generated `.md` files), and the
    # human-readable page is the per-book claims overlay, which is a real route
    # wherever a book has one.
    claims_link = ""
    claims_para = ""
    claims_yml = ROOT / book_dir / "claims.yml"
    claims_md = ROOT / book_dir / "CLAIMS_VERIFIED.md"
    if claims_yml.exists() and claims_md.exists():
        try:
            cdata = yaml.safe_load(claims_yml.read_text(encoding="utf-8")) or {}
            # Same predicate as build_claims.render_disputed — keep the two in
            # lockstep or this pointer undercounts (it missed UNTESTABLE and two
            # pedagogy flags before 02-12-2026).
            disputed = sum(1 for c in (cdata.get("entries") or [])
                           if str(c.get("verdict_fact")).upper()
                           in DISPUTED_FACT_VERDICTS
                           or c.get("verdict_pedagogy") in DISPUTED_PEDAGOGY_VERDICTS)
            if disputed:
                claims_link = f" — {disputed} rows there"
            claims_para = (
                f"**Disputed assertions** — places where a *rule* rather than a form is wrong — are "
                f"not rows here: they live in "
                f"[`claims.yml`]({BLOB_BASE}{book_dir}/claims.yml) and are listed under "
                f"*Disputed assertions* in "
                f"[`CLAIMS_VERIFIED.md`]({BLOB_BASE}{book_dir}/CLAIMS_VERIFIED.md)"
                f"{claims_link}. A form-level typo and a mis-stated rule need different "
                f"evidence and different repair, so they are kept in separate registers."
            )
        except Exception:  # a malformed claims.yml must not break the errata build
            claims_link = ""
            claims_para = ""
    header = [
        f"# Errata — {work}",
        "",
        "_Auto-generated from [`errata.yml`](errata.yml) by "
        "[`scripts/build_errata.py`](../scripts/build_errata.py). "
        "Do not edit this file by hand — edit `errata.yml` and re-run `npm run errata`._",
        "",
    ]
    if n == 0:
        body = [
            f"_Generated: {ddmmyyyy(TODAY)} · no errata recorded yet._",
            "",
            "No corrections have been catalogued for this book yet. Two ways to add them:",
            "",
            "- **A printed errata/opechatki sheet** — transcribe it into "
            "[`errata.yml`](errata.yml) (`/errata` skill, Phase 1).",
            "- **Edition diff** — when this book's text file changes, compare the old and new "
            "versions to surface corrections:",
            "  ```",
            f"  python scripts/build_errata.py diff {book_dir} <old-git-ref> [<new-git-ref>]",
            "  ```",
            "  Review the emitted `errata.candidates.yml` and fold real corrections into "
            "`errata.yml`.",
            "",
            f"_Auto-generated by [`scripts/build_errata.py`](../scripts/build_errata.py) "
            f"on {ddmmyyyy(TODAY)}._",
            "",
        ]
        return "\n".join(header + body), 0, 0, 0
    lines = header + [
        f"_Generated: {ddmmyyyy(TODAY)} · {n} errata "
        f"({openc} open · {fixed} fixed in the digital edition) · tiers: "
        f"{', '.join(TIER_LABEL[t] for t in tiers_present)} · kinds: "
        f"{', '.join(f'{KIND_LABEL[k]} {kind_counts[k]}' for k in kinds_present)} · "
        f"confidence: {conf_summary}_",
        "",
        "**Confidence** is a separate axis from kind: it says how sure we are that the "
        "passage is *defective at all* — **● certain** (the book's own rule or an adjacent "
        "example contradicts it), **◐ probable** (the form is unattested and the parallel "
        "case is attested, but no second witness of this passage exists), **○ possible** "
        "(a competing reading is equally admissible). Every row below carries its "
        "**evidence** line, so a reader can re-check the argument instead of trusting it.",
    ]
    # Omitted entirely for a book with no claims register (see claims_para above).
    # Spacing is emitted once, by whoever writes the last block: appending "" to
    # both the list above and this paragraph produced a doubled blank line.
    if claims_para:
        lines += ["", claims_para]
    lines += [
        "",
        "**Kind** separates two things that must not be conflated: a **print** row "
        "corrects the printed edition, a **⚙ digitization** row corrects our own "
        "extraction of it and says *nothing* about what the paper book shows — sort "
        "on this column before reconciling against a physical copy. A digitization "
        "row has no printed page; its **Line / locus** cell gives the file position "
        "instead. "
        "**read** = the correct form · **instead of** = what the corrected source showed. "
        "Line refs use the sources' Russian shorthand: `св.` = from the top "
        "(сверху), `сн.` = from the bottom (снизу). Each row carries a stable "
        "[id](https://aclanthology.org/info/ids/) and content checksum, per the "
        "[ACL three-tier corrections model](https://aclanthology.org/info/corrections/) "
        "— **erratum** (note alongside), **revision** (replacement, id gains `.v2`), "
        "**retraction** (withdrawn, never deleted).",
        "",
        "| # | ID | Tier | Kind | Confidence | Page | Line / locus | Read | Instead of | Found by | Added | Checksum | Status |",
        "|--:|--|--|--|--|--:|--|--|--|--|--|--|--|",
    ]
    for i, e in enumerate(entries, 1):
        fx = e.get("fixed_in")
        if fx:
            dt = versions.get(str(fx).lstrip("v"), versions.get(str(fx), ""))
            status = f"✓ fixed in {fx}" + (f" ({dt})" if dt else "")
        else:
            status = "open"
        found = md_cell("; ".join(e["found_by"]))
        tier = e["tier"]
        read_cell, instead_cell = md_cell(e["read"]), md_cell(e["instead"])
        if tier == "retraction":
            read_cell, instead_cell = f"~~{read_cell}~~", f"~~{instead_cell}~~"
            status = "🚫 **RETRACTED**"
        kind = e.get("kind") or DEFAULT_KIND
        # a digitization row has no printed page/line — it carries a `locus`
        # (file + line, docx paraId) instead, shown in the same column
        line_cell = md_cell(e["line"]) or md_cell(str(e.get("locus") or ""))
        row = (f"| {i} | `{md_cell(e['id'])}` | {TIER_LABEL[tier]} | {KIND_LABEL[kind]} | "
               f"{CONFIDENCE_LABEL.get(e.get('confidence') or DEFAULT_CONFIDENCE, '')} | "
               f"{md_cell(str(e['page']))} | "
               f"{line_cell} | {read_cell} | {instead_cell} | {found} | "
               f"{md_cell(e['date_added'])} | `{e['checksum']}` | {status} |")
        lines.append(row)
        ev = e.get("evidence") or []
        if ev:
            lines.append(f"| | | | | | | | | | | | | _evidence: {md_cell(' · '.join(ev))}_ |")
        if tier == "revision":
            lines.append(f"| | | | | | | | | | | | | _replaces `{md_cell(e['revises'])}`_ |")
        if tier == "retraction":
            lines.append(f"| | | | | | | | | | | | | _reason: {md_cell(str(e['reason']))}_ |")
        if e.get("note"):
            lines.append(f"| | | | | | | | | | | | | _{md_cell(str(e['note']))}_ |")

    hints = (changelog_hints(ROOT / book_dir / "CHANGELOG.md")
             + changelog_hints(ROOT / "CHANGELOG.md", book_dir))
    if hints:
        lines += ["", "> **CHANGELOG mentions a correction to this book** — if an "
                  "erratum below was fixed in the source, set its `fixed_in` in "
                  "`errata.yml`:"]
        lines += [f"> - {md_cell(h)}" for h in hints]

    lines += ["", f"_Auto-generated by [`scripts/build_errata.py`]"
              f"(../scripts/build_errata.py) on {ddmmyyyy(TODAY)}._", ""]
    return "\n".join(lines), n, openc, fixed


def render_index(rows):
    lines = [
        "# Errata index",
        "",
        "_Auto-generated by [`scripts/build_errata.py`](scripts/build_errata.py). "
        "Do not edit by hand._",
        "",
        f"_Generated: {ddmmyyyy(TODAY)}_",
        "",
        "Per-book errata lists — printed-page corrections gathered from the "
        "editions' own errata sheets and later readers, each row tagged with who "
        "found it and when it entered this list.",
        "",
        "| Book | Errata | Open | Fixed |",
        "|--|--:|--:|--:|",
    ]
    for book, n, openc, fixed in rows:
        lines.append(f"| [{book}]({book}/ERRATA.mdx) | {n} | {openc} | {fixed} |")
    lines += ["", f"_Auto-generated by [`scripts/build_errata.py`]"
              f"(scripts/build_errata.py) on {ddmmyyyy(TODAY)}._", ""]
    return "\n".join(lines)


def book_text_file(book_dir: str):
    """The book's canonical human-readable text file (the .mdx, else a .md), not ERRATA.mdx/.md."""
    d = ROOT / book_dir
    not_errata = lambda p: p.stem.upper() != "ERRATA"
    cands = sorted(filter(not_errata, d.glob("*.mdx"))) or \
        sorted(filter(not_errata, d.glob("*.md")))
    return cands[0] if cands else None


def git_show(ref: str, relpath: str):
    r = subprocess.run(["git", "show", f"{ref}:{relpath}"], cwd=ROOT,
                       capture_output=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def diff_candidates(book_dir: str, old_ref: str, new_ref: str = None):
    """Emit <Book>/errata.candidates.yml from a text diff of two editions of the book file."""
    f = book_text_file(book_dir)
    if not f:
        sys.exit(f"No .mdx/.md text file found in {book_dir} to diff.")
    rel = f.relative_to(ROOT).as_posix()
    old = git_show(old_ref, rel)
    if old is None:
        sys.exit(f"Could not read {rel} at {old_ref} (git show failed).")
    new = git_show(new_ref, rel) if new_ref else f.read_text(encoding="utf-8")
    if new is None:
        sys.exit(f"Could not read {rel} at {new_ref} (git show failed).")

    old_lines, new_lines = old.splitlines(), new.splitlines()
    sm = difflib.SequenceMatcher(a=old_lines, b=new_lines, autojunk=False)
    src = f"edition diff {old_ref}→{new_ref or 'working tree'}"
    cands = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "replace":
            continue  # pure insertions/deletions are structural, not typo corrections
        a, b = old_lines[i1:i2], new_lines[j1:j2]
        for k in range(max(len(a), len(b))):
            was = a[k].strip() if k < len(a) else ""
            now = b[k].strip() if k < len(b) else ""
            if was == now or not (was and now):
                continue
            cands.append({"page": "", "line": "", "read": now, "instead": was,
                          "found_by": src, "date_added": str(TODAY),
                          "note": "auto-detected edition change — review before folding in"})

    out = ROOT / book_dir / "errata.candidates.yml"
    payload = ("# AUTO-GENERATED candidate errata from an edition diff — REVIEW, do not ship as-is.\n"
               f"# Source: {src} · file: {rel} · {ddmmyyyy(TODAY)}\n"
               "# Move genuine corrections into errata.yml (add page/line), then delete this file.\n\n")
    if cands:
        payload += yaml.safe_dump({"candidates": cands}, allow_unicode=True,
                                  sort_keys=False, width=1000)
    else:
        payload += "candidates: []   # no line-level text replacements detected\n"
    out.write_text(payload, encoding="utf-8")
    print(f"  {book_dir}: {len(cands)} candidate erratum/errata from {src}")
    print(f"  -> {book_dir}/errata.candidates.yml  (review, then fold into errata.yml)")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "diff":
        if len(sys.argv) < 4:
            sys.exit("usage: build_errata.py diff <Book> <old-git-ref> [<new-git-ref>]")
        diff_candidates(sys.argv[2], sys.argv[3],
                        sys.argv[4] if len(sys.argv) > 4 else None)
        return

    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg:
        ymls = [ROOT / arg / "errata.yml"]
        if not ymls[0].exists():
            sys.exit(f"No errata.yml in {arg}")
    else:
        ymls = sorted(ROOT.glob("*/errata.yml"))
        if not ymls:
            sys.exit("No */errata.yml found.")

    root_versions = changelog_versions(ROOT / "CHANGELOG.md")
    sutra_index = _sutra_index()
    index_rows = []
    for yml in ymls:
        book_dir = yml.parent.name
        work, entries = load_book(yml)
        assign_tiers(entries, book_dir)
        validate_sutra_citations(entries, book_dir, sutra_index)
        # Each book's own CHANGELOG.md is authoritative for its fixed_in versions
        # (per-book release scheme, H318); fall back to the root CHANGELOG for any
        # fixed_in set before the split.
        versions = {**root_versions, **changelog_versions(ROOT / book_dir / "CHANGELOG.md")}
        md, n, openc, fixed = render_book(work, entries, versions, book_dir)
        old = yml.parent / "ERRATA.md"
        if old.exists():
            old.unlink()  # superseded by ERRATA.mdx (docs-site auto-discovery)
        (yml.parent / "ERRATA.mdx").write_text(md, encoding="utf-8", newline="\n")
        index_rows.append((book_dir, n, openc, fixed))
        print(f"  {book_dir}: {n} errata ({openc} open, {fixed} fixed) -> "
              f"{book_dir}/ERRATA.mdx")

    # Refresh the root index over every book that currently has an errata.yml.
    all_rows = []
    for yml in sorted(ROOT.glob("*/errata.yml")):
        work, entries = load_book(yml)
        fixed = sum(1 for e in entries if e.get("fixed_in"))
        all_rows.append((yml.parent.name, len(entries), len(entries) - fixed, fixed))
    (ROOT / "ERRATA.md").write_text(absolutize(render_index(all_rows)), encoding="utf-8", newline="\n")
    print(f"  index -> ERRATA.md ({len(all_rows)} book(s))")


if __name__ == "__main__":
    main()
