#!/usr/bin/env python3
"""Check the occurrence -> MW-L entry -> source pilot.

Static checks are offline and run in CI. ``--native`` re-verifies every row
against the native csl-orig ``v02/mw/mw.txt`` (auto-detected as a sibling when
present); ``--live`` additionally probes every external URL.

Usage:
    python scripts/check_occurrence_roundtrip.py
    python scripts/check_occurrence_roundtrip.py --native ../csl-orig/v02/mw/mw.txt
    python scripts/check_occurrence_roundtrip.py --live
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "LessonConcordance" / "occurrence_roundtrip"
PAGE = REPO / "LessonConcordance" / "occurrence_roundtrip.mdx"
DEFAULT_NATIVE = REPO.parent / "csl-orig" / "v02" / "mw" / "mw.txt"

ENTRY_FIELDS = [
    "mw_L", "pc", "headword_slp1", "headword_iast", "hom", "entry_kind",
    "root_slp1", "root_iast", "selected_stem_slp1", "selected_stem_iast",
    "selected_node_kind", "role", "note", "mw_url",
]
OCC_FIELDS = [
    "occurrence_id", "token_iast", "token_slp1", "token_deva", "form_kind",
    "stem_iast", "stem_slp1", "root_iast", "root_slp1", "mw_L", "source_kind",
    "source_id", "source_citation", "source_url", "source_text_iast",
    "corpus_occurrence_locus", "corpus_lemma", "corpus_lemma_rank",
    "corpus_claim", "sense_status", "sense_note",
]


def read_tsv(path: Path, expected: list[str]) -> list[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        if reader.fieldnames != expected:
            raise AssertionError(
                f"{path}: header drift\n  expected {expected}\n  found    {reader.fieldnames}"
            )
        return list(reader)


def load() -> tuple[list[dict[str, str]], list[dict[str, str]], str]:
    entries = read_tsv(DATA / "mw_entries.tsv", ENTRY_FIELDS)
    occurrences = read_tsv(DATA / "occurrences.tsv", OCC_FIELDS)
    page = PAGE.read_text(encoding="utf-8")
    return entries, occurrences, page


def native_entry_blocks(native: Path) -> dict[str, str]:
    text = native.read_text(encoding="utf-8")
    blocks: dict[str, str] = {}
    for match in re.finditer(r"<L>([^\n<]+).*?<LEND>", text, re.S):
        blocks[match.group(1)] = match.group(0)
    return blocks


def check_native(entries: list[dict[str, str]], native: Path) -> None:
    blocks = native_entry_blocks(native)
    assert blocks, f"no <L> blocks parsed from {native}"
    for entry in entries:
        block = blocks.get(entry["mw_L"])
        assert block is not None, f"native MW has no L={entry['mw_L']}"
        first = block.splitlines()[0]
        assert f"<pc>{entry['pc']}<" in first, (entry["mw_L"], "pc", first)
        assert f"<k1>{entry['headword_slp1']}<" in first, (entry["mw_L"], "k1", first)
        if entry["entry_kind"] == "root":
            assert "<info verb=" in block, (entry["mw_L"], "root entry lacks <info verb>")
        if entry["hom"] == "1":
            assert "<h>1" in first, (entry["mw_L"], "hom 1", first)
        elif entry["hom"] == "2":
            assert "<h>2" in first, (entry["mw_L"], "hom 2", first)
        elif entry["hom"] == "3":
            assert "<h>3" in first, (entry["mw_L"], "hom 3", first)

    # The selected entries must carry the exact passages the page depends on.
    assert "kArayati" in blocks["54148"], "MW L 54148 lost the Caus. kArayati"
    assert "rAja-darSanaM mAM kAraya" in blocks["54148"], (
        "MW L 54148 no longer quotes rAja-darSanaM mAM kAraya"
    )
    assert "practise austerity" in blocks["82608"], (
        "MW L 82608 lost the 'practise austerity' sense"
    )
    assert "to rule" in blocks["82606"], "MW L 82606 is no longer the cl. 4 Ā 'to rule' entry"
    assert "warming one's self" in blocks["82609"], (
        "MW L 82609 is no longer the mfn. 'warming oneself' entry"
    )

    # A stem/form must not be passed off as a dictionary headword.
    native_text = native.read_text(encoding="utf-8")
    for not_headword in ("kAraya", "taptum"):
        assert f"<k1>{not_headword}<" not in native_text, (
            f"{not_headword} is a MW headword; the stem/form claim needs review"
        )


def check_data(entries: list[dict[str, str]], occurrences: list[dict[str, str]]) -> None:
    selected = [e for e in entries if e["role"] == "selected"]
    by_l = {e["mw_L"]: e for e in selected}
    assert len(selected) == 2, f"expected exactly 2 selected MW entries, got {len(selected)}"
    assert len({e["mw_L"] for e in entries}) == len(entries), "duplicate MW L in the index"
    assert len(occurrences) == 2, f"expected exactly 2 selected occurrences, got {len(occurrences)}"
    assert len({o["occurrence_id"] for o in occurrences}) == len(occurrences), "duplicate occurrence id"

    for occ in occurrences:
        entry = by_l.get(occ["mw_L"])
        assert entry is not None, f"{occ['occurrence_id']}: mw_L {occ['mw_L']} is not selected"
        assert occ["root_slp1"] == entry["root_slp1"], (
            f"{occ['occurrence_id']}: root {occ['root_slp1']} != entry {entry['root_slp1']}"
        )
        assert occ["root_iast"] == entry["root_iast"], (
            f"{occ['occurrence_id']}: root IAST drift"
        )
        assert occ["stem_slp1"] and occ["stem_iast"], f"{occ['occurrence_id']}: empty form/stem"
        assert occ["sense_status"] in {"resolved", "open"}, (
            f"{occ['occurrence_id']}: bad sense_status {occ['sense_status']!r}"
        )
        parsed = urllib.parse.urlsplit(entry["mw_url"])
        assert parsed.scheme == "https", f"{occ['occurrence_id']}: MW URL is not https"
        assert parsed.netloc == "www.sanskrit-lexicon.uni-koeln.de", (
            f"{occ['occurrence_id']}: unexpected MW host {parsed.netloc}"
        )
        query = urllib.parse.parse_qs(parsed.query)
        assert query.get("dict") == ["mw"], f"{occ['occurrence_id']}: dict != mw"
        assert query.get("input") == ["slp1"], f"{occ['occurrence_id']}: input != slp1"
        assert query.get("key") == [entry["headword_slp1"]], (
            f"{occ['occurrence_id']}: URL key {query.get('key')} != {entry['headword_slp1']}"
        )

    k = {o["occurrence_id"]: o for o in occurrences}
    karaya = k["karaya-xviii"]
    if karaya["mw_L"] != "54148":
        raise AssertionError("karaya must select MW L 54148, not a same-headword homonym")
    assert karaya["source_kind"] == "corpus", "karaya must be corpus-selected"
    assert karaya["source_id"].startswith("Hitop"), "karaya source must be Hitopadeśa"
    assert karaya["corpus_occurrence_locus"].strip(), "karaya must carry a corpus locus"
    assert "kāraya" in karaya["source_text_iast"], "karaya source text drift"
    assert karaya["form_kind"].startswith("causative"), "karaya must be labelled causative"
    assert karaya["sense_status"] == "open", "karaya lexeme-level sense must stay open"

    taptum = k["taptum-c0045"]
    if taptum["mw_L"] != "82608":
        raise AssertionError("taptum must select MW L 82608, not a same-headword homonym")
    assert taptum["source_kind"] == "textbook", "taptum must be textbook-selected"
    assert taptum["source_id"] == "buhler-1923.XXX.6e7cdf33", "taptum source id drift"
    assert not taptum["corpus_occurrence_locus"].strip(), (
        "taptum must not claim a corpus occurrence"
    )
    assert taptum["corpus_claim"].startswith("none"), "taptum corpus claim must be none"
    assert "infinitive" in taptum["form_kind"], "taptum must be labelled infinitive"
    assert taptum["sense_status"] == "resolved", "taptum sense is resolved by MW L 82608"

    assert any(o["sense_status"] == "open" for o in occurrences), (
        "the unresolved sense must stay visibly open"
    )


def check_page(page: str, entries: list[dict[str, str]], occurrences: list[dict[str, str]]) -> None:
    ids = set(re.findall(r'id="([^"]+)"', page))
    hrefs = re.findall(r"\]\(#([^)]+)\)", page)
    assert hrefs, "page has no in-page links"
    missing = sorted({h for h in hrefs if h not in ids})
    assert not missing, f"in-page links without an anchor: {missing}"

    by_l = {e["mw_L"]: e for e in entries if e["role"] == "selected"}
    for occ in occurrences:
        entry = by_l[occ["mw_L"]]
        assert f'id="occ-{occ["occurrence_id"]}"' in page, f"missing occurrence anchor {occ['occurrence_id']}"
        assert f'id="mw-l-{entry["mw_L"]}"' in page, f"missing entry anchor {entry['mw_L']}"
        assert f"[MW L {entry['mw_L']}](#mw-l-{entry['mw_L']})" in page, (
            f"missing forward link for {occ['occurrence_id']}"
        )
        assert f"[`{occ['token_iast']}`](#occ-{occ['occurrence_id']})" in page, (
            f"missing reverse link for {occ['occurrence_id']}"
        )
        assert entry["mw_url"] in page, f"missing external MW URL for L {entry['mw_L']}"
        assert occ["source_url"] in page, f"missing source URL for {occ['occurrence_id']}"

    assert f"| Selected occurrences with a unique selected MW L entry | {len(occurrences)} | {len(occurrences)} |" in page
    assert f"| Selected occurrences with an external MW entry URL | {len(occurrences)} | {len(occurrences)} |" in page
    assert f"| Selected occurrences with a reverse link from their entry | {len(occurrences)} | {len(occurrences)} |" in page
    assert f"| Selected occurrences with a source and return-to-source link | {len(occurrences)} | {len(occurrences)} |" in page
    corpus = [o for o in occurrences if o["source_kind"] == "corpus"]
    textbook = [o for o in occurrences if o["source_kind"] == "textbook"]
    resolved = [o for o in occurrences if o["sense_status"] == "resolved"]
    assert f"| Corpus-selected occurrences with a DCS occurrence locus | {len(corpus)} | {len(corpus)} |" in page
    assert f"| Textbook-selected occurrences with a corpus-attestation claim | 0 | {len(textbook)} |" in page
    assert f"| Selected occurrences with a resolved sense | {len(resolved)} | {len(occurrences)} |" in page
    assert f"The selected denominator is **{len(occurrences)}** occurrences" in page
    assert "selected occurrences only" in page.lower()
    assert "not a corpus-wide" in page.lower()
    assert "corpus example, not textbook wording" in page.lower()
    assert "no corpus-occurrence claim" in page.lower()
    assert "not the 124 concordance clusters" in page.lower()


def check_live(entries: list[dict[str, str]], occurrences: list[dict[str, str]]) -> None:
    urls = sorted({e["mw_url"] for e in entries} | {o["source_url"] for o in occurrences})
    for url in urls:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "SanskritGrammar-occurrence-roundtrip/1.0"},
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                assert response.status == 200, (url, response.status)
                body = response.read(4000).decode("utf-8", "replace")
                assert "not found" not in body.lower(), (url, "getword returned 'not found'")
            print(f"live OK: {url}")
        except urllib.error.HTTPError as exc:
            if exc.code in {429, 403}:
                print(f"live RATE-LIMITED ({exc.code}, not a dead link): {url}")
                continue
            raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", type=Path, default=None, help="path to csl-orig v02/mw/mw.txt")
    parser.add_argument("--live", action="store_true", help="probe every external MW URL")
    args = parser.parse_args()

    entries, occurrences, page = load()
    check_data(entries, occurrences)
    check_page(page, entries, occurrences)

    native = args.native or (DEFAULT_NATIVE if DEFAULT_NATIVE.exists() else None)
    if native:
        check_native(entries, native)
        print(f"native OK: {native}")

    from render_occurrence_roundtrip import render  # same directory, imported by tests

    if render() != page:
        raise AssertionError(f"{PAGE} is stale; run python scripts/render_occurrence_roundtrip.py")
    print("page OK: generated page is current")

    if args.live:
        check_live(entries, occurrences)

    print(f"OK: {len(occurrences)} selected occurrences checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
