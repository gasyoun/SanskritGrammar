#!/usr/bin/env python3
"""Build / check the Grammar Lab Wave-1 bundle (H2492).

Usage:
    python scripts/build_grammar_lab.py
    python scripts/build_grammar_lab.py --check
"""

from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
LAB = REPO / "data" / "grammar_lab"
SCHEMAS = LAB / "schemas"
TOPICS_DIR = LAB / "topics"
EX_DIR = LAB / "exercises"
EXPORT = LAB / "export"
LOCI_DIR = LAB / "loci"
ZALIZNIAK_REGISTRY = "zalizniak_section_loci.yml"
ZALIZNIAK_FAMILIES = ("zalizniak-1975", "zalizniak-1978-sec", "zalizniak-2004")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
PIN = LAB / "pins" / "whitneyroots_roots_slice.csv"
QUERIES = LAB / "queries" / "frozen_queries.json"
REPORT = LAB / "export" / "evidence_contract_report.json"

BUNDLE_NAME = "grammar_lab.json"
LINKS_NAME = "typed_links.tsv"
MANIFEST_NAME = "manifest.json"
VECTORS_NAME = "topic_vectors.json"
SCHEMA_VERSION = "1.0.0"
BUNDLE_VERSION = "1.1.0"
GENERATOR = "scripts/build_grammar_lab.py"
DATE = "13-08-2026"

TYPE_D_FIELDS = [
    "anchor_type",
    "anchor_id",
    "anchor_key_slp1",
    "target_locus",
    "link_type",
    "source_dataset",
    "match_method",
    "confidence",
    "evidence_count",
    "date",
]
WHITNEY_SEC_RE = re.compile(r"^whitney-sec:(\d+)(?:-(\d+))?$")
Z1978_RE = re.compile(r"^zalizniak-1978-sec:(\d+)$")
TOPIC_RE = re.compile(r"^subject:grammar-lab:[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^[0-3][0-9]-[0-1][0-9]-[0-9]{4}$")
ALLOWED_MATCH = {"id-link", "curated", "xref", "exact"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def load_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_json_schema(name: str) -> dict:
    return json.loads((SCHEMAS / name).read_text(encoding="utf-8"))


def validate_schema(instance: dict, schema_name: str) -> list[str]:
    schema = load_json_schema(schema_name)
    try:
        import jsonschema
    except ImportError:
        return _lite_required(instance, schema)
    validator = jsonschema.Draft202012Validator(schema)
    return [f"{schema_name}: {e.message}" for e in validator.iter_errors(instance)]


def _lite_required(instance: dict, schema: dict) -> list[str]:
    errs = []
    for key in schema.get("required", []):
        if key not in instance:
            errs.append(f"missing {key}")
    return errs


def _register_locus(
    entry: dict, seen: dict[str, str], family: str, aid: str, *, reserved: bool = False
) -> None:
    if aid in seen:
        raise SystemExit(f"duplicate locus id {aid} in {family} and {seen[aid]}")
    if not aid.startswith(f"{family}:"):
        raise SystemExit(f"{family}: locus id {aid!r} does not carry the family prefix")
    seen[aid] = family + (" (reserved)" if reserved else "")
    entry["reserved" if reserved else "ids"].add(aid)


def registry_paths(loci_dir: Path = LOCI_DIR) -> list[Path]:
    """Every *_loci.yml under loci_dir, Zalizniak first, then name order."""
    paths = sorted(
        loci_dir.glob("*_loci.yml"),
        key=lambda p: (p.name != ZALIZNIAK_REGISTRY, p.name),
    )
    if not paths:
        raise SystemExit(f"no registry files under {loci_dir}")
    return paths


def validate_registry(name: str, data: object) -> list[str]:
    """Check one registry against architecture §3 (the data contract)."""
    if not isinstance(data, dict):
        return [f"{name}: registry root must be a mapping"]
    errs: list[str] = []
    if not SEMVER_RE.match(str(data.get("schema_version") or "")):
        errs.append(f"{name}: schema_version must be MAJOR.MINOR.PATCH")
    if name == ZALIZNIAK_REGISTRY:
        return errs  # legacy shape frozen by wave 1 (architecture §6)
    family = data.get("family")
    if not isinstance(family, str) or not family:
        return errs + [f"{name}: missing family"]
    works = data.get("works")
    if not isinstance(works, dict) or not works:
        return errs + [f"{name}: works must be a non-empty mapping"]
    for work_id, work in works.items():
        where = f"{name}: works.{work_id}"
        if not isinstance(work, dict):
            errs.append(f"{where}: must be a mapping")
            continue
        if work.get("work_id") != work_id:
            errs.append(f"{where}: work_id {work.get('work_id')!r} does not equal the key")
        if not isinstance(work.get("native_paragraphs"), bool):
            errs.append(f"{where}: native_paragraphs must be a boolean")
        source = work.get("source_path")
        if not isinstance(source, str) or not source:
            errs.append(f"{where}: missing source_path")
        elif not (REPO / source).exists():
            errs.append(f"{where}: source_path does not exist: {source}")
        rows = work.get("loci")
        if not isinstance(rows, list) or not rows:
            errs.append(f"{where}: loci must be a non-empty list")
            continue
        orders = [row.get("order") if isinstance(row, dict) else None for row in rows]
        if any(not isinstance(order, int) for order in orders):
            errs.append(f"{where}: every locus needs an integer order")
        elif len(set(orders)) != len(orders):
            dupes = sorted({o for o in orders if orders.count(o) > 1})
            errs.append(f"{where}: duplicate locus order {dupes}")
    reserved = data.get("reserved") or []
    if not isinstance(reserved, list) or any(not isinstance(r, str) for r in reserved):
        errs.append(f"{name}: reserved must be a list of strings")
    return errs


def load_loci(loci_dir: Path = LOCI_DIR) -> dict[str, dict]:
    """Load every registry into {family: {works, ids, reserved, native, file}}.

    The Zalizniak registry keeps its existing shape and is folded in under the
    three zalizniak-* families; every other registry declares its own `family`.
    `ids` are registered loci, `reserved` legal-but-unused ids, and `native` ids
    a work's own § apparatus accepts by construction (1978 §§ 1–242).
    """
    merged: dict[str, dict] = {}
    seen: dict[str, str] = {}
    family_file: dict[str, str] = {}
    for path in registry_paths(loci_dir):
        name = path.name
        try:
            data = load_yaml(path)
        except yaml.YAMLError as exc:
            raise SystemExit(f"{name}: malformed registry YAML: {exc}") from exc
        problems = validate_registry(name, data)
        if problems:
            raise SystemExit("; ".join(problems))
        if name == ZALIZNIAK_REGISTRY:
            works = data["works"]
            for work_id in ("zalizniak-1975", "zalizniak-2004"):
                entry = merged.setdefault(
                    work_id,
                    {"works": {}, "ids": set(), "reserved": set(),
                     "native": set(), "file": name},
                )
                entry["works"][work_id] = works[work_id]
                for row in works[work_id]["loci"]:
                    _register_locus(entry, seen, work_id, row["id"])
            entry = merged.setdefault(
                "zalizniak-1978-sec",
                {"works": {}, "ids": set(), "reserved": set(),
                 "native": set(), "file": name},
            )
            entry["works"]["zalizniak-1978"] = works["zalizniak-1978"]
            for n in works["zalizniak-1978"]["used_sections"]:
                _register_locus(entry, seen, "zalizniak-1978-sec", f"zalizniak-1978-sec:{n}")
            # Native 1978 §§ exist even if unused; accept 1–242 without
            # counting them as registered rows (they are not drift).
            for n in range(1, 243):
                entry["native"].add(f"zalizniak-1978-sec:{n}")
            continue
        family = data["family"]
        if family in family_file:
            raise SystemExit(f"{family}: declared by both {family_file[family]} and {name}")
        family_file[family] = name
        entry = merged.setdefault(
            family,
            {"works": {}, "ids": set(), "reserved": set(), "native": set(), "file": name},
        )
        for work_id, work in data["works"].items():
            entry["works"][work_id] = work
            for row in work["loci"]:
                _register_locus(entry, seen, family, row["id"])
        for aid in data.get("reserved") or []:
            _register_locus(entry, seen, family, aid, reserved=True)
    return merged


def accepted_ids(entry: dict) -> set[str]:
    return entry["ids"] | entry["reserved"] | entry["native"]


# Built once: lint_edge() dispatches on this table, not on an if-chain.
_LOCI = load_loci()
FAMILY_REGISTRIES: dict[str, set[str]] = {
    family: accepted_ids(entry) for family, entry in _LOCI.items()
}
REGISTRY_FILE_BY_FAMILY: dict[str, str] = {
    family: entry["file"] for family, entry in _LOCI.items()
}


def known_zalizniak(loci: dict) -> set[str]:
    """Thin view over the merged loader result; existing call sites unchanged."""
    known: set[str] = set()
    for family in ZALIZNIAK_FAMILIES:
        known |= accepted_ids(loci[family])
    return known


def registry_drift(topics: list[dict], loci: dict | None = None) -> dict:
    """Report registry rows never used and anchor ids with no registry.

    Non-fatal by design (architecture §5): reserved and native ids stay legal.
    """
    loci = _LOCI if loci is None else loci
    used = {
        str(edge.get("anchor_id") or "")
        for topic in topics
        for edge in topic.get("sources") or []
    }
    accepted_all: set[str] = set()
    families: dict[str, dict] = {}
    for family, entry in sorted(loci.items()):
        accepted = accepted_ids(entry)
        accepted_all |= accepted
        families[family] = {
            "registry": entry["file"],
            "registered": len(entry["ids"]),
            "reserved": sorted(entry["reserved"]),
            "native": len(entry["native"]),
            "used": len(entry["ids"] & used),
            "unused": sorted(entry["ids"] - used),
        }
    return {
        "families": families,
        "unregistered_used": sorted(
            aid for aid in used if aid.split(":", 1)[0] in loci and aid not in accepted_all
        ),
        "unused_total": sum(len(row["unused"]) for row in families.values()),
    }


def load_pin() -> dict[int, dict]:
    out: dict[int, dict] = {}
    with PIN.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            out[int(row["whitney_no"])] = row
    return out


def lint_edge(edge: dict, topic_id: str, known_z: set[str]) -> list[str]:
    errs: list[str] = []
    for field in (
        "anchor_type",
        "anchor_id",
        "target_locus",
        "link_type",
        "source_dataset",
        "match_method",
        "confidence",
        "date",
    ):
        if field not in edge:
            errs.append(f"{topic_id}: edge missing {field}")
    if edge.get("target_locus") != topic_id:
        errs.append(f"{topic_id}: target_locus {edge.get('target_locus')}")
    if edge.get("link_type") != "thematic":
        errs.append(f"{topic_id}: link_type {edge.get('link_type')}")
    if edge.get("match_method") not in ALLOWED_MATCH:
        errs.append(f"{topic_id}: match_method {edge.get('match_method')}")
    if not DATE_RE.match(str(edge.get("date") or "")):
        errs.append(f"{topic_id}: bad date {edge.get('date')}")
    aid = str(edge.get("anchor_id") or "")
    at = edge.get("anchor_type")
    if at == "whitney-sec":
        m = WHITNEY_SEC_RE.match(aid)
        if not m:
            errs.append(f"{topic_id}: bad whitney-sec {aid}")
        else:
            lo = int(m.group(1))
            hi = int(m.group(2) or lo)
            if not (1 <= lo <= hi <= 1316):
                errs.append(f"{topic_id}: whitney-sec out of range {aid}")
    elif at == "whitney-root":
        if not re.match(r"^whitney-root:\d+$", aid):
            errs.append(f"{topic_id}: bad whitney-root {aid}")
    elif at == "zalizniak-1975":
        if aid not in known_z:
            errs.append(f"{topic_id}: unknown 1975 locus {aid}")
    elif at == "zalizniak-1978-sec":
        if not Z1978_RE.match(aid) or aid not in known_z:
            errs.append(f"{topic_id}: unknown 1978 locus {aid}")
    elif at == "zalizniak-2004":
        if aid not in known_z:
            errs.append(f"{topic_id}: unknown 2004 locus {aid}")
        if aid.endswith(":sandhi"):
            errs.append(f"{topic_id}: Sandhi locus is fenced")
    elif at in FAMILY_REGISTRIES:
        accepted = FAMILY_REGISTRIES[at]
        if aid not in accepted:
            nearest = difflib.get_close_matches(aid, sorted(accepted), n=3, cutoff=0.6)
            hint = f"; nearest {', '.join(nearest)}" if nearest else ""
            errs.append(
                f"{topic_id}: unknown {at} locus {aid} "
                f"(registry {REGISTRY_FILE_BY_FAMILY[at]}; "
                f"{len(accepted)} accepted ids{hint})"
            )
    return errs


def evidence_row(topic: dict, exercises: dict[str, dict]) -> dict:
    omissions: list[str] = []
    whitney = any(
        e["anchor_type"] in {"whitney-sec", "whitney-root"} for e in topic["sources"]
    )
    zal = any(str(e["anchor_type"]).startswith("zalizniak") for e in topic["sources"])
    dictionary = bool(topic.get("dictionary_evidence"))
    corpus = bool(topic.get("corpus_evidence"))
    aliases = topic.get("aliases") or {}
    four = all(aliases.get(k) for k in ("ru", "deva", "iast", "slp1"))
    pub_ex = False
    for eid in topic.get("exercise_ids") or []:
        ex = exercises.get(eid)
        if ex and ex.get("status") == "published" and ex.get("risk_class") == "deterministic":
            pub_ex = True
    if not whitney:
        omissions.append("missing Whitney anchor")
    if not zal:
        omissions.append("missing Zalizniak anchor")
    if not dictionary:
        omissions.append("missing dictionary evidence")
    if not corpus:
        omissions.append("missing corpus evidence")
    if not pub_ex:
        omissions.append("missing publishable exercise")
    if not four:
        omissions.append("missing four-script aliases")
    publishable = topic.get("status") == "published" and not omissions
    return {
        "topic_id": topic["id"],
        "has_whitney": whitney,
        "has_zalizniak": zal,
        "has_dictionary": dictionary,
        "has_corpus": corpus,
        "has_exercise": pub_ex,
        "has_four_script_aliases": four,
        "publishable": publishable,
        "omissions": omissions,
    }


def load_topics() -> list[dict]:
    paths = sorted(TOPICS_DIR.glob("*.yml"))
    return [load_yaml(p) for p in paths]


def load_exercises() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for path in sorted(EX_DIR.glob("*.yml")):
        rec = load_yaml(path)
        out[rec["id"]] = rec
    return out


def build_queries(topics: list[dict]) -> dict:
    queries = []
    qid = 0
    intents = (
        ("exact", "ru"),
        ("transliteration", "iast"),
        ("transliteration", "slp1"),
        ("transliteration", "deva"),
        ("russian", "ru"),
    )
    for topic in topics:
        if topic["status"] != "published":
            continue
        aliases = topic["aliases"]
        for intent, script in intents:
            values = aliases.get(script) or []
            if not values:
                continue
            qid += 1
            queries.append(
                {
                    "id": f"q{qid:03d}",
                    "query": values[0],
                    "script": script,
                    "intent": intent,
                    "acceptable_topic_ids": [topic["id"]],
                }
            )
        # form-to-concept / root-to-topic extras from title
        qid += 1
        queries.append(
            {
                "id": f"q{qid:03d}",
                "query": topic["title_ru"],
                "script": "ru",
                "intent": "form-to-concept",
                "acceptable_topic_ids": [topic["id"]],
            }
        )
    # Pad to ≥100 with second aliases where present.
    for topic in topics:
        if qid >= 100:
            break
        if topic["status"] != "published":
            continue
        for script, intent in (("ru", "russian"), ("iast", "transliteration")):
            vals = (topic["aliases"].get(script) or [])[1:]
            for val in vals:
                if qid >= 120:
                    break
                qid += 1
                queries.append(
                    {
                        "id": f"q{qid:03d}",
                        "query": val,
                        "script": script,
                        "intent": intent,
                        "acceptable_topic_ids": [topic["id"]],
                    }
                )
    return {
        "schema_version": SCHEMA_VERSION,
        "split": "frozen-test",
        "note": "G2 may tune fusion only on a designated development subset; this file is the frozen test set.",
        "queries": queries,
    }


def stable_json(obj: object) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def content_view(manifest: dict) -> dict:
    view = dict(manifest)
    view.pop("generated_at", None)
    return view


def write_manifest_if_content_changed(out_path: Path, manifest: dict) -> bool:
    """H3066 (FINDINGS 464): a rebuild whose CONTENT is unchanged must not
    touch the file. generated_at alone changes every run, which turned every
    verify-style invocation into a tracked-file diff. Compare content_view()
    (generated_at excluded); on equality keep the committed bytes so repeated
    runs are byte-idempotent. Returns True only when the file was rewritten."""
    if out_path.exists():
        try:
            old = json.loads(out_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            old = None
        if isinstance(old, dict) and content_view(old) == content_view(manifest):
            # Content-equal: skip ONLY when the committed bytes are already the
            # canonical serialization of themselves (LF, key order). A legacy
            # CRLF/non-canonical copy is rewritten ONCE, then stays stable.
            if out_path.read_bytes() == stable_json(old):
                return False
    out_path.write_bytes(stable_json(manifest))
    return True


def build() -> dict:
    if not TOPICS_DIR.is_dir() or not any(TOPICS_DIR.glob("*.yml")):
        # Local authoring helper; CI consumes committed YAML.
        sys.path.insert(0, str(REPO / "scripts"))
        import grammar_lab_inventory as inv  # noqa: WPS433

        inv.emit()

    topics = load_topics()
    exercises = load_exercises()
    loci = load_loci()
    known_z = known_zalizniak(loci)
    pin = load_pin()
    errors: list[str] = []

    for topic in topics:
        errors.extend(validate_schema(topic, "topic.schema.json"))
        if not TOPIC_RE.match(topic.get("id") or ""):
            errors.append(f"bad topic id {topic.get('id')}")
        for edge in topic.get("sources") or []:
            errors.extend(lint_edge(edge, topic["id"], known_z))
        for card in topic.get("dictionary_evidence") or []:
            n = int(card["whitney_no"])
            if n not in pin:
                errors.append(f"{topic['id']}: whitney_no {n} not in pin slice")
        for card in topic.get("corpus_evidence") or []:
            if card.get("status") == "not_attested" and "impossib" in (card.get("limitation") or "").lower():
                errors.append(f"{topic['id']}: non-attestation overclaims")

    for ex in exercises.values():
        errors.extend(validate_schema(ex, "exercise.schema.json"))
        if ex["risk_class"] == "interpretive" and ex.get("status") == "published":
            if not ex.get("approval_record"):
                errors.append(f"{ex['id']}: interpretive published without approval")
        if ex["risk_class"] == "deterministic":
            distractors = ex.get("distractors") or []
            if ex.get("answer") in distractors:
                errors.append(f"{ex['id']}: answer listed as distractor")
            if len(set(distractors)) != len(distractors):
                errors.append(f"{ex['id']}: duplicate distractors")

    reports = [evidence_row(t, exercises) for t in topics]
    published = [t for t in topics if t["status"] == "published"]
    review = [t for t in topics if t["status"] == "needs_review"]
    invalid_pub = [r for r in reports if r["topic_id"] in {t["id"] for t in published} and not r["publishable"]]
    if invalid_pub:
        errors.append(f"invalid published topics: {[r['topic_id'] for r in invalid_pub]}")
    if not (25 <= len(published) <= 40):
        errors.append(f"published count {len(published)} not in 25–40")

    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        raise SystemExit(1)

    published_ex = [
        exercises[eid]
        for t in published
        for eid in t.get("exercise_ids") or []
        if eid in exercises and exercises[eid]["status"] == "published"
    ]
    bundle_topics = []
    for topic in published:
        bundle_topics.append(
            {
                "id": topic["id"],
                "schema_version": topic["schema_version"],
                "status": topic["status"],
                "title_ru": topic["title_ru"],
                "cluster": topic.get("cluster"),
                "aliases": topic["aliases"],
                "summary_ru": topic["summary_ru"],
                "alignment_note": topic.get("alignment_note"),
                "prerequisites": topic["prerequisites"],
                "difficulty": topic["difficulty"],
                "sources": topic["sources"],
                "dictionary_evidence": topic["dictionary_evidence"],
                "corpus_evidence": topic["corpus_evidence"],
                "exercise_ids": topic["exercise_ids"],
                "provenance": topic["provenance"],
            }
        )

    bundle = {
        "schema_version": SCHEMA_VERSION,
        "bundle_version": BUNDLE_VERSION,
        "topics": sorted(bundle_topics, key=lambda t: t["id"]),
        "exercises": sorted(published_ex, key=lambda e: e["id"]),
        "omissions": [t["id"] for t in review],
    }

    links: list[dict] = []
    for topic in published:
        for edge in topic["sources"]:
            row = {k: edge.get(k, "") if edge.get(k) is not None else "" for k in TYPE_D_FIELDS}
            links.append(row)
    links.sort(key=lambda r: (r["target_locus"], r["anchor_id"], r["anchor_type"]))

    queries = build_queries(published)
    EXPORT.mkdir(parents=True, exist_ok=True)
    QUERIES.parent.mkdir(parents=True, exist_ok=True)
    (EXPORT / BUNDLE_NAME).write_bytes(stable_json(bundle))
    with (EXPORT / LINKS_NAME).open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=TYPE_D_FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(links)
    QUERIES.write_bytes(stable_json(queries))
    REPORT.write_bytes(
        stable_json(
            {
                "schema_version": SCHEMA_VERSION,
                "published": len(published),
                "needs_review": len(review),
                "invalid_published": 0,
                "typed_links": len(links),
                "frozen_queries": len(queries["queries"]),
                "rows": reports,
            }
        )
    )

    # Vectors depend on the just-written bundle.
    sys.path.insert(0, str(REPO / "scripts"))
    import grammar_lab_embed as embed  # noqa: WPS433

    vec = embed.build_vectors(bundle)
    embed.write_vectors(vec)

    feeds = []
    for fid, rel, rights in (
        ("grammar_lab_bundle", f"data/grammar_lab/export/{BUNDLE_NAME}", "aggregate-public-safe"),
        ("typed_links", f"data/grammar_lab/export/{LINKS_NAME}", "aggregate-public-safe"),
        ("topic_vectors", f"data/grammar_lab/export/{VECTORS_NAME}", "aggregate-public-safe"),
        ("frozen_queries", "data/grammar_lab/queries/frozen_queries.json", "aggregate-public-safe"),
        ("evidence_contract", f"data/grammar_lab/export/{REPORT.name}", "aggregate-public-safe"),
        (
            "zalizniak_loci",
            "data/grammar_lab/loci/zalizniak_section_loci.yml",
            "pointer-only-no-bulk-gloss",
        ),
    ):
        path = REPO / rel
        feeds.append(
            {
                "id": fid,
                "path": rel.replace("\\", "/"),
                "sha256": sha256_file(path),
                "rights": rights,
            }
        )
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "bundle_version": BUNDLE_VERSION,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "generator": GENERATOR,
        "published_topic_count": len(published),
        "needs_review_count": len(review),
        "feeds": feeds,
        "source_snapshot": {
            "whitneyroots_revision": "b453ce0e739c761aa0e32a1df6200d9875b148a5",
            "pin": "data/grammar_lab/pins/whitneyroots_roots_slice.csv",
            "loci": "data/grammar_lab/loci/zalizniak_section_loci.yml",
        },
        "embedding": {
            "model_name": vec["model_name"],
            "intended_sidecar_model": vec["intended_sidecar_model"],
            "revision": vec["revision"],
            "dimensionality": vec["dimensionality"],
            "backend": vec["backend"],
            "semantic_ready": vec["semantic_ready"],
            "source_text_sha256": vec["source_text_sha256"],
        },
        "omissions": [t["id"] for t in review],
    }
    errors = validate_schema(manifest, "manifest.schema.json")
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        raise SystemExit(1)
    write_manifest_if_content_changed(EXPORT / MANIFEST_NAME, manifest)
    print(
        f"published={len(published)} needs_review={len(review)} "
        f"links={len(links)} queries={len(queries['queries'])} "
        f"vectors={len(vec['vectors'])} backend={vec['backend']}"
    )
    return manifest


def check() -> int:
    man_path = EXPORT / MANIFEST_NAME
    if not man_path.is_file():
        print("manifest missing; run build first", file=sys.stderr)
        return 1
    manifest = json.loads(man_path.read_text(encoding="utf-8"))
    errs = validate_schema(manifest, "manifest.schema.json")
    for feed in manifest.get("feeds") or []:
        path = REPO / feed["path"]
        if not path.is_file():
            errs.append(f"missing feed {feed['path']}")
            continue
        digest = sha256_file(path)
        if digest != feed["sha256"]:
            errs.append(f"hash mismatch {feed['id']}: {digest} != {feed['sha256']}")
    count = manifest.get("published_topic_count", 0)
    if not (25 <= count <= 40):
        errs.append(f"published_topic_count {count}")
    report = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.is_file() else {}
    if report.get("invalid_published", 1) != 0:
        errs.append("evidence contract reports invalid published topics")
    drift = registry_drift(load_topics())
    new_style_unused = sum(
        len(row["unused"])
        for family, row in drift["families"].items()
        if family not in ZALIZNIAK_FAMILIES
    )
    if new_style_unused or drift["unregistered_used"]:
        print(
            f"registry drift: {new_style_unused} registered id(s) unused, "
            f"{len(drift['unregistered_used'])} used id(s) unregistered "
            f"(see --registry-report)",
            file=sys.stderr,
        )
    if errs:
        for err in errs:
            print(err, file=sys.stderr)
        return 1
    print("check ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument(
        "--registry-report",
        action="store_true",
        help="print registry usage drift as JSON and exit 0",
    )
    args = p.parse_args(argv)
    if args.registry_report:
        report = registry_drift(load_topics())
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    if args.check:
        return check()
    build()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
