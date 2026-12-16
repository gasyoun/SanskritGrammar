"""Tests for scripts/build_relations.py (GrammarRelations/relations.yml validator)."""
import copy

import build_relations as br


def _data():
    return copy.deepcopy(br.load())


def test_real_data_is_valid():
    assert br.validate(_data()) == []


def test_mdx_is_in_sync_with_data():
    text = br.MDX.read_text(encoding="utf-8")
    assert br.build(_data(), text) == text


def test_empty_locus_is_rejected():
    d = _data()
    d["edges"][0]["locus"] = ""
    assert any("locus" in e for e in br.validate(d))


def test_unknown_node_is_rejected():
    d = _data()
    d["edges"][0]["to"] = "nobody"
    assert any("неизвестный узел" in e for e in br.validate(d))


def test_inferred_cannot_be_verified():
    d = _data()
    inferred = next(e for e in d["edges"] if e["kind"] == "inferred")
    inferred["status"] = "verified"
    inferred["verified"] = "11-12-2026"
    assert any("inferred не может быть verified" in e for e in br.validate(d))


def test_orphan_requires_reason():
    d = _data()
    d["nodes"].append(
        {"id": "lonely", "label": "x", "original_year": "1", "edition_used": "x", "in_repo": True}
    )
    assert any("lonely" in e and "нет ни одного ребра" in e for e in br.validate(d))
    d["nodes"][-1]["orphan_ok"] = "причина"
    assert br.validate(d) == []


def test_weights_come_from_tsv():
    counts, total = br.tsv_counts()
    d = _data()
    derived = [e for e in d["edges"] if e.get("tsv_prefix")]
    assert derived
    for e in derived:
        assert e["weight"] == counts[e["tsv_prefix"]]
        assert "{total}" not in e["locus"] and str(total) in e["locus"]


def test_unknown_tsv_prefix_is_rejected():
    d = _data()
    e = next(e for e in d["edges"] if e.get("tsv_prefix"))
    e["tsv_prefix"] = "no-such-book"
    e["weight"] = 0
    assert any("нет строк с префиксом" in x for x in br.validate(d))
