#!/usr/bin/env python3
"""Proposal links occurrence -> MW entry for the frozen 24 (PR 4, #1342).

These are CANDIDATE proposals only: no link here is confirmed. The targets live
in proposals/mw_root_targets.tsv (10 lemma targets, native MW L + homonym +
HB claim); the builder expands them to the 24 sampled occurrences.

    python3 scripts/build_occurrence_link_proposals.py            # write
    python3 scripts/build_occurrence_link_proposals.py --check    # gate
    python3 scripts/build_occurrence_link_proposals.py --check \
        --native ../csl-orig/v02/mw/mw.txt                        # + native MW check
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import audit_occurrence_links as aol  # noqa: E402

BASE = REPO / "LessonConcordance" / "occurrence_links"
PROPOSALS = BASE / "proposals"
TARGETS = PROPOSALS / "mw_root_targets.tsv"
SAMPLES = BASE / "sampling" / "sample_ids.tsv"
CANDIDATES = BASE / "candidates.tsv"
LINKS = PROPOSALS / "proposal_links.tsv"
SUMMARY = PROPOSALS / "proposal_summary.json"

TARGET_COLUMNS = ["lemma_iast", "lemma_slp1", "target_kind", "root_slp1", "mw_L",
                  "mw_pc", "mw_hom", "mw_label_form", "hb_claim", "relation_kind", "evidence"]
LINK_COLUMNS = ["proposal_id", "sample_id", "candidate_id", "lesson", "lemma_iast",
                "token_iast", "locus", "mw_L", "mw_headword_slp1", "mw_pc", "mw_hom",
                "target_kind", "hb_claim", "relation_kind", "basis", "status", "verifier"]


def _tsv(columns: list[str], rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=columns, delimiter="\t", lineterminator="\n")
    w.writeheader()
    for row in rows:
        w.writerow({k: row.get(k, "") for k in columns})
    return buf.getvalue()


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_targets() -> list[dict]:
    header, rows = aol.read_tsv(TARGETS)
    if header != TARGET_COLUMNS:
        raise ValueError("mw_root_targets.tsv header drift")
    if len(rows) != 10 or len({r["lemma_iast"] for r in rows}) != 10:
        raise ValueError("expected 10 distinct lemma targets")
    return rows


def build() -> dict:
    targets = read_targets()
    by_lemma = {r["lemma_iast"]: r for r in targets}
    _samples_header, samples = aol.read_tsv(SAMPLES)
    _cand_header, candidates = aol.read_tsv(CANDIDATES)
    by_id = {c["candidate_id"]: c for c in candidates}
    out = []
    for sample in samples:
        target = by_lemma.get(sample["lemma_iast"])
        if target is None:
            raise ValueError(f"no MW target for lemma {sample['lemma_iast']!r}")
        cand = by_id[sample["candidate_id"]]
        out.append({
            "proposal_id": "PL-" + sample["sample_id"],
            "sample_id": sample["sample_id"], "candidate_id": sample["candidate_id"],
            "lesson": sample["lesson"], "lemma_iast": sample["lemma_iast"],
            "token_iast": sample["token_iast"], "locus": sample["locus"],
            "mw_L": target["mw_L"], "mw_headword_slp1": target["root_slp1"],
            "mw_pc": target["mw_pc"], "mw_hom": target["mw_hom"],
            "target_kind": target["target_kind"], "hb_claim": target["hb_claim"],
            "relation_kind": target["relation_kind"],
            "basis": "form;lemma;derivation;homonym;locus", "status": "candidate",
            "verifier": "UNKNOWN",
        })
        if cand["lesson"] != sample["lesson"] or cand["lemma_iast"] != sample["lemma_iast"]:
            raise ValueError(f"{sample['sample_id']}: sample/candidate drift")
    out.sort(key=lambda r: r["sample_id"])
    if len(out) != 24 or len({r["sample_id"] for r in out}) != 24:
        raise ValueError("proposal join must cover the 24 samples exactly once")
    summary = {
        "schema_version": 1, "generated_by": "scripts/build_occurrence_link_proposals.py",
        "proposals": len(out), "status": "candidate", "confirmed": 0,
        "by_lesson": dict(sorted(Counter(r["lesson"] for r in out).items())),
        "by_target_kind": dict(sorted(Counter(r["target_kind"] for r in out).items())),
        "by_relation_kind": dict(sorted(Counter(r["relation_kind"] for r in out).items())),
        "distinct_mw_L": len({r["mw_L"] for r in out}),
        "sample_sha256": _sha(SAMPLES), "targets_sha256": _sha(TARGETS),
    }
    return {
        "rows": out, "targets": targets,
        "outputs": {"proposal_links.tsv": _tsv(LINK_COLUMNS, out),
                    "proposal_summary.json": json.dumps(summary, ensure_ascii=False,
                                                         indent=2, sort_keys=True) + "\n"},
    }


def verify_targets(targets: list[dict], native: Path) -> None:
    """Optional native csl-orig check of the 10 targets (skipped without the clone)."""
    text = native.read_text(encoding="utf-8")
    blocks = {m.group(1): m.group(0) for m in re.finditer(r"<L>([^\n<]+).*?<LEND>", text, re.S)}
    for target in targets:
        block = blocks.get(target["mw_L"])
        if block is None:
            raise ValueError(f"native MW has no L={target['mw_L']}")
        first = block.splitlines()[0]
        if f"<pc>{target['mw_pc']}<" not in first:
            raise ValueError(f"{target['mw_L']}: pc drift")
        if f"<k1>{target['root_slp1']}<" not in first:
            raise ValueError(f"{target['mw_L']}: headword drift")
        if target["mw_hom"] == "unnumbered":
            if "<h>" in first:
                raise ValueError(f"{target['mw_L']}: expected unnumbered hom")
        elif f"<h>{target['mw_hom']}<" not in first:
            raise ValueError(f"{target['mw_L']}: wrong homonym (wanted <h>{target['mw_hom']}<)")
        if "<info verb=" not in block:
            raise ValueError(f"{target['mw_L']}: not a verb-root entry")
        flat = block.replace("/", "")
        if target["mw_label_form"].replace("/", "") not in flat:
            raise ValueError(f"{target['mw_L']}: label form {target['mw_label_form']!r} missing")
        if target["target_kind"] == "causative" and "Caus." not in block:
            raise ValueError(f"{target['mw_L']}: causative section missing")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--native", type=Path, default=None)
    args = parser.parse_args(argv)
    state = build()
    if args.native:
        verify_targets(state["targets"], args.native)
        print(f"native OK: {len(state['targets'])} MW targets verified against {args.native}")
    errors = []
    for name, text in state["outputs"].items():
        path = PROPOSALS / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                errors.append(f"STALE: {path.relative_to(REPO)}")
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
    print(f"candidate proposals {len(state['rows'])} over {len(state['targets'])} targets; "
          f"status=candidate; confirmed=0")
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS" + (" (check: in sync)" if args.check else " (written)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
