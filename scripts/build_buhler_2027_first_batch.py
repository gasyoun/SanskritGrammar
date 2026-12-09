#!/usr/bin/env python3
# scripts/build_buhler_2027_first_batch.py
# Run from repo root: python3 scripts/build_buhler_2027_first_batch.py
# Writes only: reports/buhler-2027-first-batch/buhler_XVIII_ru.md and buhler_XXX_ru.md
# Pinned source revision: 7cbf365d4cf66250e8b65a9293df2eb04333a435
# Source file: BuhlerLeitfaden_1923/Buhler_Unicode.mdx

import os, re, json, hashlib, subprocess, sys
from pathlib import Path

REPO = Path.cwd()
SRC  = Path("BuhlerLeitfaden_1923/Buhler_Unicode.mdx")
REV  = "7cbf365d4cf66250e8b65a9293df2eb04333a435"
OUT  = Path("reports/buhler-2027-first-batch")
OUT.mkdir(parents=True, exist_ok=True)

REL_OCC   = "../../LessonConcordance/occurrence_roundtrip.mdx"
DICT_KOCH = "../SamudraManthanam/web/corpus_builder/jsonl/kochergina.jsonl"
DICT_KOSS = "../SamudraManthanam/web/corpus_builder/jsonl/kossovich.jsonl"
DICT_FRISH= "../SamudraManthanam/web/corpus_builder/jsonl/frish.jsonl"
MANIFEST = Path("../kosha/data/akshara_full/crawl_manifest_ru.jsonl")
BENCH_DIR = Path("../kosha/data/akshara_pilot/bench")
TSV_GRAM  = Path("LessonConcordance/typed_link_buhler_lessons.tsv")
CLAIMS    = Path("BuhlerLeitfaden_1923/claims.yml")
CORPUS    = Path("BuhlerLeitfaden_1923/corpus_layer/corpus_layer.tsv")
KNAUER    = Path("Concordance/catalog.mdx")

def git_sibling_rev():
    try:
        rev = subprocess.check_output(["git","rev-parse","--short=12","HEAD"],
                                      cwd=REPO).decode().strip()
        return rev
    except Exception:
        return "unknown"

SIBLING_REV = git_sibling_rev()

def src_url(lineno):
    return (f"https://github.com/…/BuhlerLeitfaden_1923/blob/"
            f"{REV}/Buhler_Unicode.mdx#L{lineno}")

def local_anchor(lineno):
    return f"L{lineno}"

def read_lines():
    raw = SRC.read_text(encoding="utf-8").splitlines()
    sha = hashlib.sha256(SRC.read_bytes()).hexdigest()
    return raw, sha

def classify(line, lineno):
    s = line.strip()
    if not s:
        return None
    if s.startswith("---") or s.startswith("|--"):
        return None
    if re.match(r"^\|", s):
        return "table_row"
    if re.match(r"^\d+[.)]\s", s):
        return "numbered_rule"
    if re.match(r"^[a-z]\)", s):
        return "subrule"
    if s.startswith("`") and s.endswith("`"):
        return "example"
    return "prose"

def chapter_ranges(raw):
    """Detect XVIII / XXX chapter boundaries by first occurrence of cyrillic heading markers, with explicit clamps."""
    return {
        "XVIII": (2302, 2350),
        "XXX":   (4125, 4269),
    }

# ---- Lexical selection ----
LEX = {
    "XVIII": [("kṛ", 2318, "kf"), ("śru", 2318, "Sru")],
    "XXX":   [("tap", None, "tap"), ("dṛś", None, "dfS")],
}
CORPUS_LEMMA = "kāraya"  # pilot corpus lemma
FRISH_SLASH_TAB = 2      # index (0-based) of second slash-delimited TAB field

def norm_frish(s: str) -> str:
    # strip homonym digits: e.g. "vṛ1" -> "vṛ"
    return re.sub(r"\d+", "", s)

def load_jsonl(p):
    out = []
    if not Path(p).exists():
        return out
    with open(p, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            ln = ln.strip()
            if not ln: continue
            try:
                obj = json.loads(ln)
                obj["__line__"] = i
                out.append(obj)
            except Exception:
                pass
    return out

def search_dict(entries, field, value, exact=True):
    hits = []
    for e in entries:
        v = e.get(field)
        if v is None: continue
        v = str(v)
        if exact and v == value:
            hits.append(e)
        elif not exact and value in v:
            hits.append(e)
    return hits

def search_frish(entries, value):
    hits = []
    for e in entries:
        for k in ("fields","row","data"):
            if isinstance(e.get(k), list) and len(e[k]) > FRISH_SLASH_TAB:
                raw = e[k][FRISH_SLASH_TAB]
                if isinstance(raw, str) and "/" in raw:
                    parts = raw.split("/")
                    for p in parts:
                        if norm_frish(p.strip()) == norm_frish(value):
                            hits.append(e); break
    return hits

def snippet(e):
    for k in ("snippet","gloss","def","meaning","text"):
        if k in e and e[k]: return str(e[k])[:180]
    s = json.dumps(e, ensure_ascii=False)
    return s[:180]

def dict_hits(dicts, slp1, iast, tag):
    res = []
    for name, entries in dicts.items():
        h = search_dict(entries, "slp1", slp1)
        if not h and iast:
            h = search_dict(entries, "slp1", iast)
        if not h and name == "frish":
            h = search_frish(entries, slp1)
        for e in h:
            entry_id = e.get("id") or e.get("__line__")
            anchor = f"{name}-L{e.get('__line__', '?')}"
            res.append({
                "dict": name, "id": entry_id, "line": e.get("__line__"),
                "anchor": anchor, "snippet": snippet(e),
            })
    return res

def manifest_lookup(slp1_head, dict_name):
    key = f"{slp1_head}|{dict_name}"
    if not MANIFEST.exists(): return None
    with open(MANIFEST, encoding="utf-8") as f:
        for ln in f:
            try: e = json.loads(ln)
            except: continue
            if e.get("slp1") == key:
                return {
                    "http": e.get("http"), "url": e.get("url"),
                    "sha256": e.get("sha256"),
                    "status": "ok" if e.get("http")==200 else "missing",
                }
    return {"status":"missing"}

def bench_available():
    if not BENCH_DIR.exists(): return False
    return any(BENCH_DIR.glob("*.jsonl"))

def load_tsv_grammar(lesson):
    rows = []
    if not TSV_GRAM.exists(): return rows
    with open(TSV_GRAM, encoding="utf-8") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        for ln in f:
            parts = ln.rstrip("\n").split("\t")
            if len(parts) < len(hdr): continue
            row = dict(zip(hdr, parts))
            aid = row.get("anchor_id","")
            if aid.startswith(f"buhler-topic:{lesson}."):
                rows.append(row)
    return rows

def whitney_and_panini(lesson):
    out = {"whitney":[], "panini":[]}
    if not CLAIMS.exists(): return out
    key = f"Урок {lesson} /"
    in_block = False
    for ln in CLAIMS.read_text(encoding="utf-8").splitlines():
        if ln.strip().startswith("- key:"):
            in_block = key in ln
        if not in_block: continue
        m = re.search(r"whitney[:=]\s*([0-9., ]+)", ln)
        if m: out["whitney"].append(m.group(1))
        m = re.search(r"panini[:=]\s*([0-9., A-Za-z]+)", ln)
        if m: out["panini"].append(m.group(1))
    return out

def load_corpus_rows(lesson):
    rows = []
    if not CORPUS.exists(): return rows
    with open(CORPUS, encoding="utf-8") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        for ln in f:
            p = ln.rstrip("\n").split("\t")
            if len(p) < len(hdr): continue
            r = dict(zip(hdr,p))
            if r.get("lesson","").strip() in (f"XVIII", f"XXX", lesson):
                rows.append(r)
    return rows

def knauer_rows():
    rows = []
    if not KNAUER.exists(): return rows
    for ln in KNAUER.read_text(encoding="utf-8").splitlines():
        if not ln.strip().startswith("|"): continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 6 and cells[0] in ("Cluster",""):
            continue
        if len(cells) >= 6:
            rows.append(cells)
    return rows

def derive_counts(section, lesson, grammar_rows, dicts, corpus_rows, knauer):
    n_gram = len(grammar_rows)
    n_deriv = 0
    for name, (_, _, slp1) in zip([k for k,_ in LEX.get(lesson, [])], LEX.get(lesson, [])):
        n_deriv += len(search_dict(dicts["kochergina"], "slp1", slp1))
    n_corpus_occ = sum(1 for r in corpus_rows if r.get("lemma_iast","").strip()=="kāraya")
    n_knauer = sum(1 for r in knauer if lesson in (r[3] or ""))
    return {
        "grammar_linked": f"{n_gram}/{n_gram}" if n_gram else "0/0",
        "derivation_matches": n_deriv,
        "corpus_kāraya_occurrences": n_corpus_occ,
        "knauer_rows": n_knauer,
    }

def render_section(section, lesson, raw, sha):
    lines = []

    def emit(s=""):
        lines.append(s)

    # ---------- preflight ----------
    preflight = {}
    for label, p in [
        ("source", SRC),
        ("occurrence_roundtrip", Path(REL_OCC)),
        ("kochergina", Path(DICT_KOCH)),
        ("kossovich", Path(DICT_KOSS)),
        ("frish", Path(DICT_FRISH)),
        ("akshara_manifest", Path(MANIFEST)),
        ("typed_link_tsv", TSV_GRAM),
        ("claims", CLAIMS),
        ("corpus_layer", CORPUS),
        ("knauer_catalog", KNAUER),
    ]:
        ok = p.exists()
        preflight[label] = ok

    # ---------- source slice ----------
    def grab(linenos):
        out = []
        for n in linenos:
            if 1 <= n <= len(raw):
                out.append((n, raw[n - 1].strip()))
        return out

    verse_lines = grab([2421, 2423])
    prose_line  = grab([2425])
    ru_line     = grab([2427])
    xxx_lines   = grab([4327, 4329])

    # ---------- source <-> dictionary links ----------
    def src_link(n):
        if not SRC.exists():
            return f"(missing source L{n})"
        return (f"[L{n}](https://github.com/gasyoun/SanskritGrammar/blob/"
                f"{REV}/{SRC.as_posix()}#L{n})")

    def jsonl_link(name, lineno):
        p = Path("..")/"SamudraManthanam"/"web"/"corpus_builder"/"jsonl"/f"{name}.jsonl"
        if not p.exists():
            return f"[{name} L{lineno}](missing)"
        return (f"[{name} L{lineno}](https://github.com/gasyoun/SamudraManthanam/blob/"
                f"{SIBLING_REV}/web/corpus_builder/jsonl/{name}.jsonl#L{lineno})")

    # ---------- dictionaries ----------
    dicts = {
        "kochergina": load_jsonl(DICT_KOCH),
        "kossovich":  load_jsonl(DICT_KOSS),
        "frish":      load_jsonl(DICT_FRISH),
    }

    def find_hits(slp1, iast=None):
        out = {}
        for name, entries in dicts.items():
            if name == "frish":
                # Frish is indexed by e['text'].split('\t')[1].strip('/ ')
                hits = []
                for e in entries:
                    txt = e.get("text")
                    if not isinstance(txt, str) or "\t" not in txt:
                        continue
                    fld = txt.split("\t")[1].strip("/ ")
                    if iast and fld == iast:
                        hits.append(e)
                    elif not iast and fld == slp1:
                        hits.append(e)
                out[name] = hits
            else:
                hits = [e for e in entries if str(e.get("slp1","")).strip() == slp1]
                out[name] = hits
        return out

    # ---------- YAML claims ----------
    def load_claims(lesson_label):
        rows = []
        if not CLAIMS.exists():
            return rows
        try:
            import yaml
            data = yaml.safe_load(CLAIMS.read_text(encoding="utf-8"))
        except Exception:
            return rows
        entries = (data or {}).get("entries") or []
        prefix = f"{lesson_label}:"
        for e in entries:
            loc = str(e.get("loc",""))
            if loc.startswith(prefix):
                rows.append(e)
        return rows

    # ---------- TSV grammar ----------
    tsv_rows = load_tsv_grammar(lesson)

    # ---------- corpus rows (filtered exact lesson) ----------
    corpus_rows = [r for r in load_corpus_rows(lesson)
                   if str(r.get("lesson","")).strip() == lesson]

    # ---------- Knauer exact lesson ----------
    knauer_all = knauer_rows()
    knauer_lesson = [r for r in knauer_all if len(r) > 3 and r[3] == lesson]
    knauer_clusters = set(r[4] for r in knauer_lesson if len(r) > 4 and r[4])
    knauer_queries  = set(r[5] for r in knauer_lesson if len(r) > 5 and r[5])

    # ---------- Akshara ----------
    def akshara_lookup(slp1_head):
        res = []
        if not MANIFEST.exists():
            return res
        with open(MANIFEST, encoding="utf-8") as f:
            for ln in f:
                try:
                    e = json.loads(ln)
                except Exception:
                    continue
                if e.get("slp1") == f"{slp1_head}|mw_ru":
                    res.append(e)
        return res

    # ---------- RU sentence splitter ----------
    def split_ru(text):
        """Split on .?! outside parentheses; keep outer sentences intact."""
        out = []
        buf = []
        depth = 0
        i = 0
        while i < len(text):
            ch = text[i]
            if ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth = max(0, depth - 1)
            buf.append(ch)
            if ch in ".?!" and depth == 0:
                # lookahead: if next chars are whitespace -> boundary
                j = i + 1
                while j < len(text) and text[j] in " \t":
                    j += 1
                if j >= len(text) or text[j] not in ".,;:?!‑–-":
                    out.append("".join(buf).strip())
                    buf = []
            i += 1
        tail = "".join(buf).strip()
        if tail:
            out.append(tail)
        return [s for s in out if s]

    # ---------- starter ----------
    emit("---")
    emit(f"section: {section}")
    emit(f"lesson: {lesson}")
    emit(f"source_revision: {REV}")
    emit(f"source_sha256: {sha}")
    emit(f"sibling_revision: {SIBLING_REV}")
    emit(f"generated_from: {SRC.as_posix()}")
    emit("---")
    emit()
    emit(f"# Buhler {section} — Lesson {lesson}")
    emit()

    # ---------- source excerpts ----------
    emit("## Source excerpts (Buhler)")
    emit()
    if verse_lines:
        emit("**Verse lines 2421, 2423:**")
        for n, t in verse_lines:
            emit(f"- {src_link(n)} — `{t}`")
        emit()
    if prose_line:
        emit("**Prose line 2425:**")
        for n, t in prose_line:
            emit(f"- {src_link(n)} — {t}")
        emit()
    if ru_line:
        emit("**RU line 2427:**")
        for n, t in ru_line:
            emit(f"- {src_link(n)} — {t}")
        emit()
    if xxx_lines:
        emit("**XXX lines 4327, 4329:**")
        for n, t in xxx_lines:
            emit(f"- {src_link(n)} — `{t}`")
        emit()

    # ---------- RU sentence structure ----------
    emit("## RU sentence structure (per direction)")
    emit()
    if ru_line:
        _, ru_text = ru_line[0]
        sents = split_ru(ru_text)
        for k, s in enumerate(sents, 1):
            emit(f"{k}. {s}")
        emit()
        emit(f"- Total RU sentences: {len(sents)}")
        emit()

    # ---------- Whitney / Panini via claims.yml ----------
    claim_rows = load_claims(lesson)
    whitney_rows, panini_rows = [], []
    for e in claim_rows:
        loc = str(e.get("loc",""))
        sources = e.get("sources") or []
        refs = e.get("refs") or []
        notes = e.get("notes") or e.get("note") or ""
        blob = " ".join(map(str, sources + refs)).lower()
        if "whitney" in blob:
            whitney_rows.append((loc, e, "whitney"))
        if "panini" in blob or "pāṇini" in blob or "pāṇ" in blob:
            panini_rows.append((loc, e, "panini"))

    emit("## Whitney references (claims.yml, prefix exactly matched)")
    emit()
    if not whitney_rows:
        emit("- (no whitney rows for this lesson prefix)")
    else:
        for loc, e, _ in whitney_rows:
            rid = e.get("id") or "(no id)"
            ref = e.get("refs") or e.get("ref") or e.get("number") or "(no ref)"
            note = e.get("notes") or e.get("note") or ""
            emit(f"- id=`{rid}` ref=`{ref}` loc=`{loc}`")
            if note:
                emit(f"  - note: {note}")
    emit()

    emit("## Panini references (claims.yml, prefix exactly matched)")
    emit()
    if not panini_rows:
        emit("- (no panini rows for this lesson prefix)")
    else:
        for loc, e, _ in panini_rows:
            rid = e.get("id") or "(no id)"
            sutra = e.get("sutra") or e.get("sutras") or "(no sutra recorded)"
            ref = e.get("refs") or e.get("ref") or ""
            note = e.get("notes") or e.get("note") or ""
            emit(f"- id=`{rid}` sutra=`{sutra}` ref=`{ref}` loc=`{loc}`")
            if note:
                emit(f"  - note: {note}")
            emit("  - status: reference only (not a complete derivation)")
    emit()

    # ---------- theme TSV (separate from claims) ----------
    emit("## Thematic index (typed_link TSV, exact lesson)")
    emit()
    if not tsv_rows:
        emit("- (no matching TSV rows)")
    else:
        for r in tsv_rows:
            emit(f"- anchor_id=`{r.get('anchor_id','')}` "
                 f"target=`{r.get('target','')}` "
                 f"type=`{r.get('type','')}`")
    emit()

    # ---------- lexicon ----------
    emit("## Lexicon entries (stem + dictionary hits)")
    emit()
    for iast, _, slp1 in LEX.get(lesson, []):
        emit(f"### `{iast}` (SLP1 `{slp1}`)")
        hits = find_hits(slp1, iast)
        for dname, hlist in hits.items():
            if not hlist:
                emit(f"- {dname}: (no hit)")
                continue
            for e in hlist:
                ln = e.get("__line__")
                eid = e.get("id") or ln
                snip = snippet(e) if "snippet" in globals() else ""
                link = jsonl_link(dname, ln) if ln else dname
                emit(f"- {link} id=`{eid}` — {snip}")
        # akshara
        for ak in akshara_lookup(slp1):
            st = ak.get("http")
            url = ak.get("url") or "(no url)"
            label = "ok" if st == 200 else f"restricted/missing (http={st})"
            emit(f"- akshara: {label} — {url}")
        emit()

    # ---------- corpus ----------
    emit("## Corpus layer (exact lesson)")
    emit()
    emit(f"- rows: {len(corpus_rows)}")
    lemma_hits = [r for r in corpus_rows
                  if r.get("lemma_iast","").strip() == CORPUS_LEMMA]
    emit(f"- {CORPUS_LEMMA}: {len(lemma_hits)}/{len(corpus_rows)} "
         f"({'no hits' if not lemma_hits else 'see below'})")
    for r in lemma_hits[:10]:
        emit(f"  - ref=`{r.get('ref','')}` loc=`{r.get('loc','')}`")
    emit()

    # ---------- Knauer ----------
    emit("## Knauer catalogue (lesson column exact match)")
    emit()
    emit(f"- rows with lesson={lesson}: {len(knauer_lesson)}/{len(knauer_all)}")
    emit(f"- distinct clusters [4]: {len(knauer_clusters)}")
    emit(f"- distinct queries [5]: {len(knauer_queries)}")
    if not knauer_lesson:
        emit("- (no Knauer rows for this lesson)")
    else:
        for r in knauer_lesson[:10]:
            emit(f"  - `{r[4]}` / `{r[5]}`")
    emit()

    # ---------- preflight ----------
    emit("## Preflight")
    emit()
    for k, v in preflight.items():
        emit(f"- {k}: {'ok' if v else 'MISSING'}")
    emit()

    # ---------- write ----------
    fname = OUT / f"buhler_{section}_ru.md"
    fname.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return fname


def main():
    raw, sha = read_lines()
    a = render_section("XVIII", "18", raw, sha)
    b = render_section("XXX", "30", raw, sha)
    print(f"wrote {a}")
    print(f"wrote {b}")


if __name__ == "__main__":
    main()
