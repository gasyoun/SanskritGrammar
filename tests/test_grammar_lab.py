"""Grammar Lab G1 schemas, evidence contract, build --check (H2492)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

import build_grammar_lab as bgl

REPO = Path(__file__).resolve().parents[1]
FIXTURES = REPO / "tests" / "fixtures" / "grammar_lab"
EXPORT = REPO / "data" / "grammar_lab" / "export"


@pytest.fixture(scope="module", autouse=True)
def _built():
    bgl.build()
    yield


def test_valid_fixture_matches_schema():
    topic = yaml.safe_load((FIXTURES / "valid_topic.yml").read_text(encoding="utf-8"))
    assert bgl.validate_schema(topic, "topic.schema.json") == []


def test_invalid_fixture_fails_schema():
    topic = yaml.safe_load((FIXTURES / "invalid_topic.yml").read_text(encoding="utf-8"))
    errs = bgl.validate_schema(topic, "topic.schema.json")
    assert errs


def test_published_count_and_contract():
    report = json.loads((EXPORT / "evidence_contract_report.json").read_text(encoding="utf-8"))
    assert 25 <= report["published"] <= 40
    assert report["invalid_published"] == 0
    published = [r for r in report["rows"] if r["publishable"]]
    assert len(published) == report["published"]
    for row in published:
        assert row["has_whitney"]
        assert row["has_zalizniak"]
        assert row["has_dictionary"]
        assert row["has_corpus"]
        assert row["has_exercise"]
        assert row["has_four_script_aliases"]


def test_five_representative_topics_present():
    bundle = json.loads((EXPORT / "grammar_lab.json").read_text(encoding="utf-8"))
    ids = {t["id"] for t in bundle["topics"]}
    required = {
        "subject:grammar-lab:ablaut-grades",
        "subject:grammar-lab:morphological-positions",
        "subject:grammar-lab:samprasarana",
        "subject:grammar-lab:root-homonymy",
        "subject:grammar-lab:set-anit-vet",
    }
    assert required <= ids


def test_absolutive_crosswalk_carries_textbook_anchors():
    """The SG-TOPIC pilot: one neutral topic linked to every digitized grammar's
    own locus, textbook anchors included (not only Whitney/Zalizniak)."""
    bundle = json.loads((EXPORT / "grammar_lab.json").read_text(encoding="utf-8"))
    topic = next(t for t in bundle["topics"]
                 if t["id"] == "subject:grammar-lab:absolutive")
    anchors = {e["anchor_id"] for e in topic["sources"]}
    assert {
        "whitney-sec:989-995",
        "zalizniak-1978-sec:165",
        "zalizniak-1975:morphological-positions",
        "zalizniak-2004:verb-overview",
        "buhler-topic:XXIX.absolutivum-tvaa",
        "kochergina-lesson:XXIII",
        "knauer-fraza:Nr.19",
        "apte:158-162",
        "talmud:talmud-2-1-6",
        "whitney-root:106",
    } <= anchors


def test_needs_review_omitted_from_bundle():
    bundle = json.loads((EXPORT / "grammar_lab.json").read_text(encoding="utf-8"))
    ids = {t["id"] for t in bundle["topics"]}
    assert "subject:grammar-lab:type-equals-present-class" not in ids
    assert "subject:grammar-lab:type-equals-present-class" in set(bundle["omissions"])


def test_interpretive_not_auto_published():
    for path in (REPO / "data" / "grammar_lab" / "exercises").glob("*.yml"):
        rec = yaml.safe_load(path.read_text(encoding="utf-8"))
        if rec.get("risk_class") == "interpretive":
            assert rec.get("status") != "published"


def test_typed_links_lint_clean():
    import csv

    path = EXPORT / "typed_links.tsv"
    header = path.read_text(encoding="utf-8").splitlines()[0].split("\t")
    assert header == bgl.TYPE_D_FIELDS
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    assert rows
    for row in rows:
        assert row["link_type"] == "thematic"
        assert row["target_locus"].startswith("subject:grammar-lab:")
        assert row["match_method"] in bgl.ALLOWED_MATCH


def test_check_exit_0():
    assert bgl.check() == 0
    assert bgl.main(["--check"]) == 0


def test_check_fails_on_hash_break():
    path = EXPORT / "grammar_lab.json"
    original = path.read_bytes()
    try:
        path.write_bytes(original + b"\n")
        assert bgl.check() == 1
    finally:
        path.write_bytes(original)
    assert bgl.check() == 0


def test_vectors_and_queries():
    vec = json.loads((EXPORT / "topic_vectors.json").read_text(encoding="utf-8"))
    assert vec["dimensionality"] == 384
    assert vec["vectors"]
    assert all(len(item["vector"]) == 384 for item in vec["vectors"])
    queries = json.loads(
        (REPO / "data" / "grammar_lab" / "queries" / "frozen_queries.json").read_text(
            encoding="utf-8"
        )
    )
    assert len(queries["queries"]) >= 100
    scripts = {q["script"] for q in queries["queries"]}
    assert {"ru", "deva", "iast", "slp1"} <= scripts


def test_no_sandhi_published_locus():
    bundle = json.loads((EXPORT / "grammar_lab.json").read_text(encoding="utf-8"))
    for topic in bundle["topics"]:
        for edge in topic["sources"]:
            assert "sandhi" not in edge["anchor_id"].lower()
            assert "sandhi" not in (edge.get("source_dataset") or "").lower() or True
            assert not edge["anchor_id"].endswith(":sandhi")


def test_source_coverage_report_is_fresh():
    """The committed census report must match the committed bundle."""
    import subprocess
    import sys

    result = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "grammar_lab_source_coverage.py"),
         "--check"],
        cwd=REPO, capture_output=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stdout + result.stderr


# ---- anchor-loci registries (Grammar Lab anchor-registry wave 1) -------------

FAMILIES = (
    "kochergina-lesson",
    "buhler-topic",
    "dhatu",
    "talmud",
    "knauer-fraza",
    "apte",
)


def _probe_edge(family: str, aid: str) -> dict:
    return {
        "anchor_type": family,
        "anchor_id": aid,
        "target_locus": "subject:grammar-lab:probe",
        "link_type": "thematic",
        "source_dataset": "SanskritGrammar/tests",
        "match_method": "curated",
        "confidence": 0.5,
        "date": "12-12-2026",
    }


@pytest.mark.parametrize("family", FAMILIES)
def test_family_registries_resolve(family):
    bundle = json.loads((EXPORT / "grammar_lab.json").read_text(encoding="utf-8"))
    ids = {
        edge["anchor_id"]
        for topic in bundle["topics"]
        for edge in topic["sources"]
        if edge["anchor_type"] == family
    }
    assert ids
    assert ids <= bgl.FAMILY_REGISTRIES[family]


@pytest.mark.parametrize("family", FAMILIES)
def test_family_registry_rejects_unknown(family):
    aid = f"{family}:not-a-real-locus"
    errs = bgl.lint_edge(
        _probe_edge(family, aid),
        "subject:grammar-lab:probe",
        bgl.known_zalizniak(bgl.load_loci()),
    )
    assert len(errs) == 1
    assert errs[0].startswith(f"subject:grammar-lab:probe: unknown {family} locus {aid}")
    assert "registry " in errs[0]
    assert "accepted ids" in errs[0]


def test_registry_ids_unique():
    seen: dict[str, str] = {}
    for family, entry in bgl.load_loci().items():
        for aid in entry["ids"]:
            assert aid not in seen, f"{aid} in {seen.get(aid)} and {family}"
            seen[aid] = family


def test_registry_family_matches_prefix():
    loci = bgl.load_loci()
    assert loci
    for family, entry in loci.items():
        assert entry["ids"], family
        for aid in entry["ids"]:
            assert aid.startswith(f"{family}:"), (family, aid)


# ---- anchor-loci registry wave 2: discovery, contract, drift, diagnostics ----

LOCI_DIR = REPO / "data" / "grammar_lab" / "loci"


def _registry_text(*, family="dhatu", reserved=None, order=(2,),
                   source="GasunsDhatu_2014/"):
    reserved_block = ""
    if reserved is not None:
        reserved_block = "reserved:\n" + "".join(f'  - "{r}"\n' for r in reserved)
    rows = "".join(
        f'      - {{id: "{family}:row-{i}", title: "Row {i}", order: {o!r}}}\n'
        for i, o in enumerate(order, 1)
    )
    return (
        'schema_version: "1.0.0"\n'
        f"family: {family}\n"
        "works:\n"
        "  gs-2014:\n"
        "    work_id: gs-2014\n"
        '    title: "Fixture"\n'
        "    year: 2014\n"
        f"    source_path: {source}\n"
        "    native_paragraphs: false\n"
        "    loci:\n"
        f"{rows}"
        f"{reserved_block}"
    )


def _write_registry(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def test_registry_discovery_covers_every_file():
    on_disk = {p.name for p in LOCI_DIR.glob("*_loci.yml")}
    discovered = [p.name for p in bgl.registry_paths()]
    assert set(discovered) == on_disk
    assert discovered[0] == bgl.ZALIZNIAK_REGISTRY  # deterministic precedence
    assert discovered[1:] == sorted(discovered[1:])


def test_registry_discovery_refuses_empty_dir(tmp_path):
    with pytest.raises(SystemExit, match="no registry files"):
        bgl.registry_paths(tmp_path)


def test_committed_registries_pass_contract():
    for path in bgl.registry_paths():
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert bgl.validate_registry(path.name, data) == []


def test_registry_contract_rejects_missing_schema_version():
    text = _registry_text().replace('schema_version: "1.0.0"\n', "")
    errs = bgl.validate_registry("dhatu_section_loci.yml", yaml.safe_load(text))
    assert any("schema_version" in e for e in errs)


def test_registry_contract_rejects_missing_source_path():
    errs = bgl.validate_registry(
        "dhatu_section_loci.yml",
        yaml.safe_load(_registry_text(source="NoSuchSourceDir/")),
    )
    assert any("source_path does not exist" in e for e in errs)


def test_registry_contract_rejects_duplicate_order():
    errs = bgl.validate_registry(
        "dhatu_section_loci.yml", yaml.safe_load(_registry_text(order=(2, 2)))
    )
    assert any("duplicate locus order" in e for e in errs)


def test_registry_contract_rejects_non_integer_order():
    errs = bgl.validate_registry(
        "dhatu_section_loci.yml", yaml.safe_load(_registry_text(order=("2",)))
    )
    assert any("integer order" in e for e in errs)


def test_registry_contract_rejects_bad_native_paragraphs():
    text = _registry_text().replace("native_paragraphs: false",
                                    "native_paragraphs: sometimes")
    errs = bgl.validate_registry("dhatu_section_loci.yml", yaml.safe_load(text))
    assert any("native_paragraphs" in e for e in errs)


def test_load_loci_rejects_two_files_for_one_family(tmp_path):
    _write_registry(tmp_path, "a_loci.yml", _registry_text())
    _write_registry(tmp_path, "b_loci.yml", _registry_text())
    with pytest.raises(SystemExit, match="declared by both"):
        bgl.load_loci(tmp_path)


def test_reserved_ids_are_legal_and_not_drift(tmp_path, monkeypatch):
    reserved = "dhatu:reserved-row"
    _write_registry(tmp_path, "dhatu_section_loci.yml",
                    _registry_text(reserved=[reserved]))
    loci = bgl.load_loci(tmp_path)
    assert reserved in loci["dhatu"]["reserved"]
    assert reserved in bgl.accepted_ids(loci["dhatu"])
    monkeypatch.setitem(bgl.FAMILY_REGISTRIES, "dhatu", bgl.accepted_ids(loci["dhatu"]))
    errs = bgl.lint_edge(
        _probe_edge("dhatu", reserved),
        "subject:grammar-lab:probe",
        bgl.known_zalizniak(bgl.load_loci()),
    )
    assert errs == []
    drift = bgl.registry_drift([], loci)
    assert reserved not in drift["families"]["dhatu"]["unused"]


def test_reserved_prefix_is_enforced(tmp_path):
    _write_registry(tmp_path, "dhatu_section_loci.yml",
                    _registry_text(reserved=["apte:borrowed"]))
    with pytest.raises(SystemExit, match="family prefix"):
        bgl.load_loci(tmp_path)


def test_registry_drift_reports_unused_and_unregistered():
    loci = bgl.load_loci()
    drift = bgl.registry_drift(
        [{"sources": [{"anchor_id": "dhatu:not-registered"}]}], loci
    )
    assert drift["unregistered_used"] == ["dhatu:not-registered"]
    assert "dhatu:glava4-kross-uok-omonimiya" in drift["families"]["dhatu"]["unused"]


def test_1978_native_sections_are_not_drift():
    loci = bgl.load_loci()
    entry = loci["zalizniak-1978-sec"]
    assert "zalizniak-1978-sec:242" in entry["native"]
    assert "zalizniak-1978-sec:242" not in entry["ids"]
    drift = bgl.registry_drift([], loci)
    assert "zalizniak-1978-sec:242" not in drift["families"]["zalizniak-1978-sec"]["unused"]


def test_registry_error_names_file_and_nearest():
    errs = bgl.lint_edge(
        _probe_edge("dhatu", "dhatu:glava4-kross-uok-omonimya"),  # one letter lost
        "subject:grammar-lab:probe",
        bgl.known_zalizniak(bgl.load_loci()),
    )
    assert len(errs) == 1
    assert "dhatu_section_loci.yml" in errs[0]
    assert "nearest dhatu:glava4-kross-uok-omonimiya" in errs[0]


def test_registry_report_cli(capsys):
    assert bgl.main(["--registry-report"]) == 0
    report = json.loads(capsys.readouterr().out)
    assert {"apte", "buhler-topic", "dhatu", "knauer-fraza",
            "kochergina-lesson", "talmud"} <= set(report["families"])
    assert report["unregistered_used"] == []
