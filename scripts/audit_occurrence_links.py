#!/usr/bin/env python3
"""Occurrence-link contract, generator and 48-lesson coverage audit #1342 PR1; H8814 read-only."""
from __future__ import annotations

import argparse, csv, hashlib, io, json, re, sys
from collections import defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
BASE = REPO / "LessonConcordance" / "occurrence_links"
SCHEMA_PATH = BASE / "schema.json"
TOPICS = REPO / "LessonConcordance" / "topics.yml"
CLAIMS = REPO / "BuhlerLeitfaden_1923" / "claims.yml"
SENTENCES = REPO / "scripts" / "data" / "sentences.json"
LAYER = REPO / "BuhlerLeitfaden_1923" / "corpus_layer"
CANDIDATE_SOURCE = LAYER / "example_candidates.tsv"
LEMMAS_SOURCE = LAYER / "lemmas_selected.tsv"
CORPUS_SOURCE = LAYER / "corpus_layer.tsv"
ROUNDTRIP = REPO / "LessonConcordance" / "occurrence_roundtrip"
OCCURRENCES = ROUNDTRIP / "occurrences.tsv"
MW_ENTRIES = ROUNDTRIP / "mw_entries.tsv"

INPUT_PATHS = (
    "LessonConcordance/topics.yml",
    "BuhlerLeitfaden_1923/claims.yml",
    "scripts/data/sentences.json",
    "BuhlerLeitfaden_1923/corpus_layer/example_candidates.tsv",
    "BuhlerLeitfaden_1923/corpus_layer/lemmas_selected.tsv",
    "BuhlerLeitfaden_1923/corpus_layer/corpus_layer.tsv",
    "LessonConcordance/occurrence_roundtrip/occurrences.tsv",
    "LessonConcordance/occurrence_roundtrip/mw_entries.tsv",
)
SUMMARY_NAME = "summary.json"
PROVENANCE_NAME = "inputs.json"
LESSON_RE = re.compile(r"Урок\s+([IVXLCDM]+)")
_PUNCT = ".,!?;:()[]{}\"'“”‘’।"
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

FORM_EVIDENCE = {"form", "stem", "lemma", "derivation"}
ANCHOR_EVIDENCE = {"locus", "quote"}
BASIS_CODES = {"form", "stem", "lemma", "derivation", "homonym", "locus", "quote",
               "sense", "rule", "parse", "H8814-control", "topic", "frequency"}
STATUSES = {"candidate", "confirmed", "disputed", "rejected", "unknown"}
SCOPES = {"control", "pilot"}
LINK_TYPES = {"occurrence_to_mw_entry", "occurrence_to_mw_sense",
              "occurrence_to_grammar_rule", "occurrence_to_parse"}
SELECTION_STATES = {"open", "control_repeat", "invalid_locus"}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def columns(name: str) -> list[str]:
    return schema()["tables"][name]["columns"]


def roman_to_int(text: str) -> int:
    total = prev = 0
    for ch in reversed(text.upper()):
        val = ROMAN[ch]
        total += -val if val < prev else val
        prev = max(prev, val)
    return total


def read_tsv(path: Path) -> tuple[list[str], list[dict]]:
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        return list(reader.fieldnames or []), list(reader)


def tsv_text(name: str, rows: list[dict]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns(name), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: row.get(key, "") for key in columns(name)})
    return buf.getvalue()


def load_topics() -> tuple[dict, list[str]]:
    lessons = yaml.safe_load(TOPICS.read_text(encoding="utf-8"))["lessons"]
    order = sorted(lessons, key=roman_to_int)
    if [roman_to_int(item) for item in order] != list(range(1, len(order) + 1)):
        raise ValueError("topics.yml lessons are not one contiguous Roman sequence")
    return lessons, order


def claims_per_lesson(lessons: dict) -> dict[str, int]:
    counts: dict[str, set] = defaultdict(set)
    for entry in yaml.safe_load(CLAIMS.read_text(encoding="utf-8"))["entries"]:
        match = LESSON_RE.search(entry.get("loc", ""))
        if match and match.group(1) in lessons:
            counts[match.group(1)].add(entry["id"])
    return {key: len(value) for key, value in counts.items()}


def textbook_examples_per_lesson(lessons: dict) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for sentence in json.loads(SENTENCES.read_text(encoding="utf-8")):
        if sentence.get("book") == "buhler" and sentence.get("lesson") in lessons:
            counts[sentence["lesson"]] += 1
    return counts


def _char_start(sentence: str, token: str) -> str:
    return str(sentence.index(token)) if sentence.count(token) == 1 else "UNKNOWN"


def _token_position(sentence: str, token: str) -> str:
    hits = [i for i, word in enumerate(sentence.split()) if word.strip(_PUNCT) == token]
    return str(hits[0]) if len(hits) == 1 else "UNKNOWN"


def make_candidate_id(lesson: str, lemma_slp1: str, token: str, locus: str) -> str:
    return "occ-" + hashlib.sha256("|".join((lesson, lemma_slp1, token, locus)).encode()).hexdigest()[:12]


def make_link_id(scope: str, link_type: str, from_id: str, to_id: str) -> str:
    return "lk-" + hashlib.sha256("|".join((scope, link_type, from_id, to_id)).encode()).hexdigest()[:12]


def load_control() -> tuple[list[dict], list[dict]]:
    return read_tsv(OCCURRENCES)[1], read_tsv(MW_ENTRIES)[1]


def control_lesson(occ: dict, lesson_set: set[str]) -> str:
    match = re.search(r"-([ivxlcdm]+)$", occ["occurrence_id"])
    if match and match.group(1).upper() in lesson_set:
        return match.group(1).upper()
    match = re.search(r"buhler-1923\.([IVXLCDM]+)", occ.get("source_id", ""))
    if match and match.group(1) in lesson_set:
        return match.group(1)
    raise ValueError(f"cannot resolve lesson for H8814 control {occ['occurrence_id']!r}")


def build_candidate_rows(lessons: dict, occurrences: list[dict]) -> list[dict]:
    source_sha = sha256_file(CANDIDATE_SOURCE)
    control_loci = {(o["corpus_occurrence_locus"].strip(), o["token_iast"])
                    for o in occurrences if o["corpus_occurrence_locus"].strip()}
    rows, seen = [], set()
    for raw in read_tsv(CANDIDATE_SOURCE)[1]:
        if raw["lesson"] not in lessons:
            continue
        cid = make_candidate_id(raw["lesson"], raw["lemma_slp1"], raw["form"], raw["dcs_sent"])
        if cid in seen:
            continue
        seen.add(cid)
        locus = raw["dcs_sent"].strip()
        if not locus or re.search(r"\bNone\b", locus):
            state = "invalid_locus"
        elif (locus, raw["form"]) in control_loci:
            state = "control_repeat"
        else:
            state = "open"
        rows.append({
            "candidate_id": cid, "lesson": raw["lesson"],
            "lemma_iast": raw["lemma_iast"], "lemma_slp1": raw["lemma_slp1"],
            "token_iast": raw["form"],
            "token_position": _token_position(raw["example_iast"], raw["form"]),
            "char_start": _char_start(raw["example_iast"], raw["form"]),
            "locus": locus, "work": raw["dcs_text"], "sentence_iast": raw["example_iast"],
            "lemma_rank": raw["rank_all"], "band": raw["band"],
            "selection_state": state, "source_sha256": source_sha,
        })
    rows.sort(key=lambda r: (roman_to_int(r["lesson"]), r["lemma_slp1"], r["work"],
                             r["locus"], r["token_iast"], r["candidate_id"]))
    return rows


def build_control_links(lessons: dict, occurrences: list[dict]) -> list[dict]:
    lesson_set = set(lessons)
    occ_sha = sha256_file(OCCURRENCES)
    rows = []
    for occ in occurrences:
        oid = occ["occurrence_id"]
        from_id, to_id = f"occ:{oid}", f"mw:{occ['mw_L']}"
        rows.append({
            "link_id": make_link_id("control", "occurrence_to_mw_entry", from_id, to_id),
            "scope": "control", "link_type": "occurrence_to_mw_entry",
            "from_id": from_id, "to_id": to_id,
            "lesson": control_lesson(occ, lesson_set),
            "locus": occ["corpus_occurrence_locus"].strip() or occ["source_citation"].strip(),
            "basis": "form;locus;homonym;H8814-control", "status": "confirmed",
            "verifier": "H8814 check_occurrence_roundtrip.py",
            "source_input": "LessonConcordance/occurrence_roundtrip/occurrences.tsv",
            "source_sha256": occ_sha,
            "note": "H8814 control; excluded from pilot counts; text lives in occurrence_roundtrip",
        })
    rows.sort(key=lambda r: (roman_to_int(r["lesson"]), r["from_id"]))
    return rows


def coverage_rows(order: list[str], lessons: dict, candidates: list[dict],
                  links: list[dict]) -> list[dict]:
    claims = claims_per_lesson(lessons)
    examples = textbook_examples_per_lesson(lessons)
    by_lesson: dict[str, list[dict]] = defaultdict(list)
    links_by_lesson: dict[str, list[dict]] = defaultdict(list)
    for cand in candidates:
        by_lesson[cand["lesson"]].append(cand)
    for link in links:
        links_by_lesson[link["lesson"]].append(link)

    rows = []
    for lesson in order:
        cand = by_lesson[lesson]
        eligible = [c for c in cand if c["selection_state"] == "open"]
        all_links = links_by_lesson[lesson]
        pilot = [l for l in all_links if l["scope"] == "pilot"]
        confirmed = [l for l in pilot if l["status"] == "confirmed"]
        arts = {l["from_id"] for l in confirmed if l["link_type"] == "occurrence_to_mw_entry"}
        senses = {l["from_id"] for l in confirmed if l["link_type"] == "occurrence_to_mw_sense"}
        rules = {l["from_id"] for l in confirmed if l["link_type"] == "occurrence_to_grammar_rule"}
        linked = {l["from_id"] for l in confirmed}
        rows.append({
            "lesson": lesson, "topics": len(lessons[lesson].get("topics") or []),
            "claims": claims.get(lesson, 0), "textbook_examples": examples.get(lesson, 0),
            "dcs_candidates": len(cand), "eligible_candidates": len(eligible),
            "unique_tokens": len({c["token_iast"] for c in eligible}),
            "control_links": sum(1 for l in all_links if l["scope"] == "control"),
            "exact_articles": len(arts), "verified_senses": len(senses), "rules": len(rules),
            "confirmed_links": len(confirmed),
            "full_routes": len(arts & senses & rules),
            "missing_links": sum(1 for c in eligible if "occ:" + c["candidate_id"] not in linked),
            "disputed_links": sum(1 for l in pilot if l["status"] == "disputed"),
        })
    return rows


def summarize(candidates: list[dict], links: list[dict]) -> dict:
    eligible = [c for c in candidates if c["selection_state"] == "open"]
    pilot = [l for l in links if l["scope"] == "pilot"]
    return {
        "candidates": len(candidates),
        "unique_tokens": len({c["token_iast"] for c in candidates}),
        "eligible_candidates": len(eligible),
        "eligible_unique_tokens": len({c["token_iast"] for c in eligible}),
        "control_repeats": sum(1 for c in candidates if c["selection_state"] == "control_repeat"),
        "invalid_locus": sum(1 for c in candidates if c["selection_state"] == "invalid_locus"),
        "control_links": sum(1 for l in links if l["scope"] == "control"),
        "confirmed_links": sum(1 for l in pilot if l["status"] == "confirmed"),
        "full_routes": 0,
        "missing_links": sum(1 for c in eligible if c["candidate_id"] not in
                             {l["from_id"][4:] for l in pilot if l["status"] == "confirmed"}),
        "disputed_links": sum(1 for l in pilot if l["status"] == "disputed"),
    }


def slice_counts() -> dict:
    out = {}
    for lesson in ("XVIII", "XXX"):
        out[lesson] = {}
        for name, path in (("lemmas_selected", LEMMAS_SOURCE),
                           ("example_candidates", CANDIDATE_SOURCE),
                           ("corpus_layer", CORPUS_SOURCE)):
            out[lesson][name] = sum(1 for r in read_tsv(path)[1] if r["lesson"] == lesson)
    return out


def provenance_text() -> str:
    payload = {
        "schema_version": 1,
        "generated_by": "scripts/audit_occurrence_links.py",
        "note": "sha256 is over the exact input bytes; a changed hash invalidates link source_sha256",
        "inputs": [{"path": p,
                    "bytes": (REPO / p).stat().st_size,
                    "sha256": sha256_file(REPO / p)} for p in INPUT_PATHS],
        "slice_counts": slice_counts(),
    }
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def summary_text(summary: dict) -> str:
    return json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def input_hashes() -> dict[str, str]:
    return {p: sha256_file(REPO / p) for p in INPUT_PATHS}


def assert_link_basis(link: dict) -> None:
    codes = {c for c in link.get("basis", "").split(";") if c}
    unknown = codes - BASIS_CODES
    if unknown:
        raise ValueError(f"{link.get('link_id')}: unknown basis codes {sorted(unknown)}")
    if link.get("status") == "confirmed":
        if not (codes & FORM_EVIDENCE):
            raise ValueError(f"{link.get('link_id')}: confirmed link basis lacks form evidence")
        if not (codes & ANCHOR_EVIDENCE):
            raise ValueError(f"{link.get('link_id')}: confirmed link basis lacks anchor evidence")
        if codes <= {"topic", "frequency"}:
            raise ValueError(f"{link.get('link_id')}: topic/frequency alone is not a basis")
        if link.get("link_type") == "occurrence_to_mw_entry" and "homonym" not in codes:
            raise ValueError(f"{link.get('link_id')}: MW entry link without homonym check")


def assert_link_source(link: dict, hashes: dict[str, str]) -> None:
    path = link.get("source_input", "")
    if path not in hashes:
        raise ValueError(f"{link.get('link_id')}: source_input {path!r} is not a recorded input")
    if link.get("source_sha256") != hashes[path]:
        raise ValueError(f"{link.get('link_id')}: source sha256 changed; re-verify the link")


def validate_candidates(rows: list[dict], lesson_set: set[str]) -> None:
    seen = set()
    for row in rows:
        cid = row["candidate_id"]
        if cid in seen:
            raise ValueError(f"duplicate candidate_id {cid}")
        seen.add(cid)
        expect = make_candidate_id(row["lesson"], row["lemma_slp1"], row["token_iast"], row["locus"])
        if cid != expect or not re.fullmatch(r"occ-[0-9a-f]{12}", cid):
            raise ValueError(f"candidate_id does not match its content key: {cid}")
        if row["lesson"] not in lesson_set:
            raise ValueError(f"unknown lesson {row['lesson']!r}")
        if row["selection_state"] not in SELECTION_STATES:
            raise ValueError(f"bad selection_state {row['selection_state']!r}")
        for field in ("token_position", "char_start"):
            if row[field] != "UNKNOWN" and not row[field].isdigit():
                raise ValueError(f"{cid}: {field} must be UNKNOWN or an integer")


def validate_links(links: list[dict], candidates: list[dict], occurrences: list[dict],
                   entries: list[dict], hashes: dict[str, str], lesson_set: set[str]) -> None:
    candidate_ids = {"occ:" + c["candidate_id"] for c in candidates}
    expected = {o["occurrence_id"]: o["mw_L"] for o in occurrences}
    selected = [e for e in entries if e["role"] == "selected"]
    if len(selected) != 2:
        raise ValueError("H8814 control: exactly 2 selected MW entries expected")
    selected_L = {e["mw_L"] for e in selected}
    seen = set()
    for link in links:
        lid = link["link_id"]
        if lid in seen:
            raise ValueError(f"duplicate link_id {lid}")
        seen.add(lid)
        if link["scope"] not in SCOPES or link["status"] not in STATUSES:
            raise ValueError(f"{lid}: bad scope/status")
        if link["link_type"] not in LINK_TYPES:
            raise ValueError(f"{lid}: bad link_type")
        expect = make_link_id(link["scope"], link["link_type"], link["from_id"], link["to_id"])
        if lid != expect or not re.fullmatch(r"lk-[0-9a-f]{12}", lid):
            raise ValueError(f"{lid}: link_id does not match its endpoints")
        if link["lesson"] not in lesson_set:
            raise ValueError(f"{lid}: unknown lesson")
        assert_link_basis(link)
        assert_link_source(link, hashes)
        if link["scope"] == "control":
            oid = link["from_id"][4:]
            if oid not in expected:
                raise ValueError(f"{lid}: control endpoint is not an H8814 occurrence")
            want = "mw:" + expected[oid]
            if link["to_id"] != want:
                raise ValueError(f"{lid}: wrong MW homonym {link['to_id']} (expected {want})")
            if link["to_id"][3:] not in selected_L:
                raise ValueError(f"{lid}: target MW L is not a selected H8814 entry")
        else:
            if link["from_id"] not in candidate_ids:
                raise ValueError(f"{lid}: pilot endpoint is not a candidate occurrence")
        if link["status"] == "confirmed" and link["verifier"] in ("", "UNKNOWN"):
            raise ValueError(f"{lid}: confirmed link needs a named verifier")


def build() -> dict:
    lessons, order = load_topics()
    occurrences, entries = load_control()
    candidates = build_candidate_rows(lessons, occurrences)
    links = build_control_links(lessons, occurrences)
    coverage = coverage_rows(order, lessons, candidates, links)
    summary = summarize(candidates, links)
    summary["full_routes"] = sum(r["full_routes"] for r in coverage)
    summary["missing_links"] = sum(r["missing_links"] for r in coverage)
    return {"lessons": lessons, "order": order, "occurrences": occurrences,
            "entries": entries, "candidates": candidates, "links": links,
            "coverage": coverage, "summary": summary,
            "outputs": {"candidates.tsv": tsv_text("candidates.tsv", candidates),
                        "links.tsv": tsv_text("links.tsv", links),
                        "coverage.tsv": tsv_text("coverage.tsv", coverage),
                        SUMMARY_NAME: summary_text(summary),
                        PROVENANCE_NAME: provenance_text()}}


def h8814_control_ok() -> str:
    """Re-run the existing H8814 static validator; never write its files."""
    sys.path.insert(0, str(REPO / "scripts"))
    import check_occurrence_roundtrip as h8814
    entries, occurrences, page = h8814.load()
    h8814.check_data(entries, occurrences)
    h8814.check_page(page, entries, occurrences)
    return f"H8814 control OK: {sum(e['role'] == 'selected' for e in entries)} selected entries, {len(occurrences)} occurrences"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="read-only: exit 1 if any generated file is stale")
    args = parser.parse_args(argv)
    state = build()
    hashes = input_hashes()
    errors = []

    validate_candidates(state["candidates"], set(state["lessons"]))
    validate_links(state["links"], state["candidates"], state["occurrences"],
                   state["entries"], hashes, set(state["lessons"]))
    if len(state["coverage"]) != len(state["order"]):
        errors.append("coverage does not have one row per lesson")
    print(h8814_control_ok())

    for name, text in state["outputs"].items():
        path = BASE / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                errors.append(f"STALE: {path.relative_to(REPO)}")
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
    s = state["summary"]
    print("candidates {candidates} · unique_tokens {unique_tokens} · eligible {eligible_candidates} "
          "(unique {eligible_unique_tokens}) · confirmed_links {confirmed_links} · full_routes {full_routes} "
          "· control_links {control_links}".format(**s))
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS" + (" (check: in sync)" if args.check else " (written)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
