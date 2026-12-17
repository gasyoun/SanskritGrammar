#!/usr/bin/env python3
"""Build the RUSSIAN-FIRST concordance reports for all 48 Bühler lessons (I–XLVIII).

This is the reader-order layer of LessonConcordance/ (H8816): the same curated
links as `typed_link_buhler_lessons.tsv`, regrouped so that the Russian witnesses
a Russian-speaking student can actually open (Кочергина, Кнауэр, Зализняк,
Толчельников, Гасунс) come first, and the non-Russian apparatus (Уитни, Apte,
Speyer, Sangram, Pāṇini, DCS) comes second. Both directions are reported:

  forward  — урок → тема → локус свидетеля (what the lesson says, and where a
             Russian grammar says the same thing, with the exception delta taken
             verbatim from topics.yml);
  reverse  — локус свидетеля → уроки, которые на него ссылаются (a Russian
             lesson index: which Bühler lessons point at Kochergina XXIII, etc.).

Witness status is PROBED, never asserted: a locus is WIRED only when its anchor
resolves in the local source file committed to this repo; EXTERNAL when the page
is off-repo (Wikisource, GitHub CSV); GAP-UNWIRED when no locus convention exists
yet (Коссович, Лихушина, Миллер, Akshara) — those are listed as gaps with
the cost of closing them, not silently dropped.

Measured and unmeasured quantities are kept apart (COMPARISON_METHOD.md § 6):
coverage/cost tables are recomputed here; translation accuracy, borrowing route
and print collation are named as not measured.

Generated — do NOT hand-edit LessonConcordance/reports/RU_CONCORDANCE_*.md.

    python3 scripts/build_russian_concordance.py            # write
    python3 scripts/build_russian_concordance.py --check    # verify in sync
"""
import json
import os
import re
import sys
import time
from collections import defaultdict, OrderedDict

import yaml

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from ru_concordance_data import ABSENT_RU, ANCHOR_FILES, RU_PREFIXES, UNWIRED_RU  # noqa: E402
from ru_concordance_render import render_lesson, sort_lessons  # noqa: E402
from buhler_crosslinks import INDEX, reverse_index_md  # noqa: E402
from build_lesson_concordance import (  # noqa: E402  (reuse, do not duplicate)
    CLAIMS,
    GH,
    TARGET_LABELS,
    target_url,
)

OUT_DIR = os.path.join(ROOT, "LessonConcordance", "reports")
TSV = os.path.join(ROOT, "LessonConcordance", "typed_link_buhler_lessons.tsv")
TOPICS = os.path.join(ROOT, "LessonConcordance", "topics.yml")
MATCHES = os.path.join(ROOT, "scripts", "data", "matches.json")
SENTENCES = os.path.join(ROOT, "scripts", "data", "sentences.json")
PROVENANCE = os.path.join(ROOT, "scripts", "data", "buhler_provenance.csv")
CORPUS_LAYER = os.path.join(ROOT, "BuhlerLeitfaden_1923", "corpus_layer", "corpus_layer.tsv")
COVERAGE_JSON = os.path.join(OUT_DIR, "ru_concordance_coverage.json")

def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def anchor_status(prefix, tail, cache):
    """PROBE, not assert: WIRED only if the locus anchor resolves in the local file."""
    spec = ANCHOR_FILES.get(prefix)
    if not spec:
        if prefix in {"whitney-sec"}:
            return "EXTERNAL", "страница Wikisource; локально только диапазон §"
        if prefix in {"talmud", "dhatu"}:
            return "EXTERNAL", "CSV/указатель в репо без постраничных якорей"
        if prefix == "sangram-article":
            return "WIRED", "статья sangram/articles/<slug>"
        return "UNKNOWN", ""
    rel, pattern = spec
    if rel not in cache:
        path = os.path.join(ROOT, rel)
        cache[rel] = read(path) if os.path.exists(path) else None
    text = cache[rel]
    if text is None:
        # H9065: «файла нет» ≠ «якорь сломан» — проба не запускается. Так live
        # ведёт себя fri.txt (H9061 сгенерил WIRED-отчёты из песочницы, где
        # файл существовал; в репо и на машинах его нет). UNKNOWN держит
        # byte-parity --check детерминированным на любом свежем чекауте.
        return "UNKNOWN", "файла пробы нет в репо: " + rel
    if prefix == "frish" and tail.startswith("pc-"):
        tail = tail[len("pc-"):]  # frish:pc-141-142 → страница/диапазон
    first = tail.split("-")[0]
    if prefix == "knauer-fraza":
        first = first.replace("Nr.", "").strip()
    pat = pattern.format(tail=first)
    if re.search(pat, text, re.M):
        return "WIRED", rel
    return "BROKEN", "якорь не найден в " + rel


def lesson_rows(rows):
    """TSV rows grouped: lesson → topic → [locus dicts]."""
    out = defaultdict(lambda: defaultdict(list))
    for r in rows:
        anchor = r["anchor_id"]
        m = re.match(r"buhler-topic:([IVXLC]+)\.(.+)$", anchor)
        if not m:
            continue
        out[m.group(1)][m.group(2)].append(r)
    return out


def reverse_index(rows):
    """locus → set of lesson numbers that reference it (both-directions layer)."""
    rev = defaultdict(set)
    for r in rows:
        m = re.match(r"buhler-topic:([IVXLC]+)\.", r["anchor_id"])
        if m:
            rev[r["target_locus"]].add(m.group(1))
    return rev


def matches_for(lesson, mdata):
    fwd = [m for m in mdata if m["a"].get("lesson") == lesson and m["a"]["book"] == "buhler"]
    per_book = defaultdict(lambda: {"exact": 0, "fuzzy": 0, "ids": []})
    for m in fwd:
        book = m["b"]["book"]
        key = "exact" if m.get("exact") else "fuzzy"
        per_book[book][key] += 1
        per_book[book]["ids"].append((m["a"]["id"], m["b"]["id"], m["score"]))
    return fwd, per_book


def provenance_for(lesson, rows):
    out = []
    for r in rows:
        if r["lesson"] != lesson:
            continue
        out.append(r)
    return out


def corpus_rows(lesson, rows):
    return [r for r in rows if r["lesson"] == lesson]


def load_csv(path, delimiter=","):
    import csv

    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=delimiter))


def exceptions_delta(topic):
    """Take the Russian witnesses' own statements from topics.yml verbatim."""
    exc = topic.get("exceptions") or {}
    out = []
    for key, label in (("kochergina", "Кочергина"), ("zalizniak-1978", "Зализняк-1978")):
        val = exc.get(key)
        if val:
            out.append((label, val))
    return exc.get("verdict", ""), out


def build_lesson(lesson, topics_doc, rows_by_lesson, rev, mdata, sentences, prov, corpus, frish_spots=None):
    lesson_block = topics_doc[lesson]
    topics = lesson_block.get("topics") or []
    tsv_topics = rows_by_lesson.get(lesson, {})
    cache = {}

    # --- forward inventory (rules) -------------------------------------------
    rule_inventory = []
    ru_loci, ext_loci = defaultdict(list), defaultdict(list)
    for t in topics:
        key = t.get("key")
        verdict, deltas = exceptions_delta(t)
        ru_here, ext_here = [], []
        for r in tsv_topics.get(key, []):
            prefix = r["target_locus"].split(":")[0]
            status, detail = anchor_status(prefix, r["target_locus"].split(":", 1)[1], cache)
            spot = (t.get("spots") or {}).get(r["target_locus"], "")
            if not spot and prefix == "frish" and frish_spots:
                # фраза-утверждение frish = русский глосс Фриша из словаря FRI
                # (scripts/data/frish_vocab_seeds.tsv) + лемма урока, которую он глоссирует
                spot = frish_spots.get(r["target_locus"], "")
            rec = {
                "locus": r["target_locus"],
                "label": TARGET_LABELS.get(prefix, prefix),
                "confidence": r["confidence"],
                "evidence_count": r["evidence_count"],
                "status": status,
                "detail": detail,
                "spot": spot,
                "lessons": sorted(rev.get(r["target_locus"], set())),
            }
            (ru_here if prefix in RU_PREFIXES else ext_here).append(rec)
            (ru_loci if prefix in RU_PREFIXES else ext_loci)[prefix].append(r["target_locus"])
        rule_inventory.append(
            {
                "key": key,
                "title": t.get("title", ""),
                "buhler_locus": t.get("buhler_locus", ""),
                "claims": t.get("topic_claims") or [],
                "verdict": verdict,
                "deltas": deltas,
                "ru": ru_here,
                "ext": ext_here,
                "notes": t.get("notes", ""),
                "lemmas": t.get("lemmas") or [],
            }
        )

    # --- exercise inventory (both directions) --------------------------------
    fwd, per_book = matches_for(lesson, mdata)
    lesson_sentences = [s for s in sentences if s.get("lesson") == lesson and s["book"] == "buhler"]
    lesson_prov = provenance_for(lesson, prov)
    prov_counts = defaultdict(int)
    for p in lesson_prov:
        prov_counts[p["verdict"]] += 1
    best_containment = max((float(p["top_containment"]) for p in lesson_prov if p.get("top_containment")), default=0.0)

    return {
        "lesson": lesson,
        "title": lesson_block.get("title", ""),
        "mdx_locus": lesson_block.get("mdx", ""),
        "claims": lesson_block.get("claims") or [],
        "reuse_clusters": lesson_block.get("reuse_clusters") or [],
        "rule_inventory": rule_inventory,
        "ru_loci": dict(ru_loci),
        "ext_loci": dict(ext_loci),
        "matches": fwd,
        "matches_per_book": {k: {"exact": v["exact"], "fuzzy": v["fuzzy"]} for k, v in per_book.items()},
        "match_rows": [
            {"buhler": a, "witness": b, "score": s} for k, v in per_book.items() for (a, b, s) in v["ids"]
        ],
        "sentences": len(lesson_sentences),
        "sentence_ids": [s["id"] for s in lesson_sentences],
        "provenance": dict(prov_counts),
        "best_containment": round(best_containment, 3),
        "corpus_layer": corpus_rows(lesson, corpus),
        "lemma_count": sum(len(t.get("lemmas") or []) for t in topics),
        "topic_count": len(topics),
    }



def build_ru_reverse(rows, lesson):
    """Независимый от языка урок указатель: все русские локусы, релевантные уроку."""
    out = defaultdict(list)
    for r in rows:
        prefix = r["target_locus"].split(":")[0]
        if prefix not in RU_PREFIXES:
            continue
        m = re.match(r"buhler-topic:([IVXLC]+)\.(.+)$", r["anchor_id"])
        if not m:
            continue
        out[r["target_locus"]].append(m.group(1))
    # оставить локусы, релевантные уроку, и топ-соседей (кто ещё на них ссылается)
    return {k: sorted(set(v)) for k, v in sorted(out.items()) if lesson in v or len(v) >= 2}


def load_frish_spots():
    """locus → «лемма: русский глосс Фриша» из seeds-файла build_frish_seeds.py."""
    path = os.path.join(ROOT, "scripts", "data", "frish_vocab_seeds.tsv")
    if not os.path.exists(path):
        return {}
    import csv

    out = defaultdict(list)
    with open(path, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["match_type"] == "exact" and r["gloss_ru"]:
                gloss = r["gloss_ru"]
                gloss = gloss[:90].rstrip() + ("…" if len(gloss) > 90 else "")
                out[r["target_locus"]].append(f"{r['lemma_root']}: {gloss}")
    return {k: "; ".join(OrderedDict.fromkeys(v)) for k, v in out.items()}


def main(argv):
    check = "--check" in argv
    t0 = time.time()

    with open(TOPICS, encoding="utf-8") as fh:
        topics_doc = yaml.safe_load(fh)["lessons"]
    lessons = sort_lessons(topics_doc.keys())  # все уроки из topics.yml (сейчас 48: I–XLVIII)
    rows = load_csv(TSV, "\t")
    with open(MATCHES, encoding="utf-8") as fh:
        mdata = json.load(fh)
    with open(SENTENCES, encoding="utf-8") as fh:
        sentences = json.load(fh)
    prov = load_csv(PROVENANCE)
    corpus = load_csv(CORPUS_LAYER, "\t")

    rows_by_lesson = lesson_rows(rows)
    rev = reverse_index(rows)
    frish_spots = load_frish_spots()

    os.makedirs(OUT_DIR, exist_ok=True)
    written, failures = [], []
    coverage = OrderedDict()

    for lesson in lessons:
        if lesson not in topics_doc:
            failures.append(f"урок {lesson} отсутствует в topics.yml")
            continue
        d = build_lesson(lesson, topics_doc, rows_by_lesson, rev, mdata, sentences, prov, corpus, frish_spots)
        ru_rev = build_ru_reverse(rows, lesson)
        reader_md, evidence_md = render_lesson(d, ru_rev)
        for text, suffix in ((reader_md, ""), (evidence_md, "_EVIDENCE")):
            path = os.path.join(OUT_DIR, f"RU_CONCORDANCE_{lesson}{suffix}.md")
            old = read(path) if os.path.exists(path) else None
            if check:
                if old != text:
                    failures.append(f"{os.path.relpath(path, ROOT)} не в синхроне с данными")
            else:
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
            written.append(os.path.relpath(path, ROOT))
        wired = sum(1 for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "WIRED")
        external = sum(1 for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "EXTERNAL")
        broken = sum(1 for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "BROKEN")
        coverage[lesson] = {
            "topics": d["topic_count"],
            "ru_loci": sum(len(t["ru"]) for t in d["rule_inventory"]),
            "ext_loci": sum(len(t["ext"]) for t in d["rule_inventory"]),
            "wired": wired,
            "external": external,
            "broken": broken,
            "lemmas": d["lemma_count"],
            "sentences": d["sentences"],
            "matches": {k: v for k, v in d["matches_per_book"].items()},
            "corpus_layer_rows": len(d["corpus_layer"]),
        }

    index_path = os.path.join(OUT_DIR, INDEX)
    index_md = reverse_index_md(rev, lessons)
    if check:
        if not os.path.isfile(index_path) or read(index_path) != index_md:
            failures.append(os.path.relpath(index_path, ROOT) + " не в синхроне с данными")
    else:
        with open(index_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(index_md)
    written.append(os.path.relpath(index_path, ROOT))

    elapsed = round(time.time() - t0, 2)
    payload = {
        "_note": "Машинная сводка русско-первого конкорданса (H8816). Пересобирается scripts/build_russian_concordance.py; поля времени в файл не пишутся (детерминизм --check).",
        "generated_by": "scripts/build_russian_concordance.py",
        "lessons": list(coverage),
        "coverage": coverage,
        "unwired_ru": [u[0] for u in UNWIRED_RU],
        "absent_ru": [u[0] for u in ABSENT_RU],
        "tsv_rows_total": len(rows),
    }
    blob = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    old_json = read(COVERAGE_JSON) if os.path.exists(COVERAGE_JSON) else None
    if check:
        if old_json != blob:
            failures.append(os.path.relpath(COVERAGE_JSON, ROOT) + " не в синхроне с данными")
    else:
        with open(COVERAGE_JSON, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(blob)

    for lesson, c in coverage.items():
        print(
            f"{lesson}: {c['topics']} тем · RU {c['ru_loci']} / внеш. {c['ext_loci']} локусов · "
            f"wired {c['wired']} external {c['external']} broken {c['broken']} · "
            f"строк {c['sentences']} · corpus_layer {c['corpus_layer_rows']}"
        )
    print(f"elapsed {elapsed}s · files: {', '.join(written)} · json: {os.path.relpath(COVERAGE_JSON, ROOT)}")
    if failures:
        for f in failures:
            print("FAIL:", f, file=sys.stderr)
        return 1
    print("PASS" + (" (check: in sync)" if check else " (written)"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
