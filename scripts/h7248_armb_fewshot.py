#!/usr/bin/env python3
"""H7248 Arm B — pin the in-context examples (few-shot) from the TRAINING side.

The H7248 protocol requires Arm B's in-context examples to be drawn only from the
training side — never from the frozen evaluation sample. This script fetches, per
stratum, ONE chapter file that is NOT the manifest's chapter file (second-largest
chapter of the stratum's first text, same pinned DCS commit), filters usable
sentences with the freeze script's own rule, and freezes one example sentence per
stratum ordered by sha256(fewshot-seed|text|chapter|sent_index).

It also derives the tag inventories the runner prompt carries (UPOS set, FEATS
key set, FEATS key=Value set) from those same fetched training-side chapters —
never from the frozen sample.

Usage:
    python scripts/h7248_armb_fewshot.py            # build data/h7248/armb_fewshot.json (network)
    python scripts/h7248_armb_fewshot.py --check    # offline integrity + no-overlap proof
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import h7248_freeze_dcs_sample as fz  # reuse the pinned fetch/parse/filter rules

SEED = "h7248-armb-fewshot-2026-11-29"
OUT = ROOT / "data" / "h7248" / "armb_fewshot.json"
GOLD = ROOT / "data" / "h7248" / "gold_sample.jsonl"


def h(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


def build() -> dict:
    manifest = json.loads((ROOT / "data" / "h7248" / "manifest.json").read_text(encoding="utf-8"))
    manifest_ids = {s["id"] for s in manifest["sentences"]}

    examples: list[dict] = []
    inventory_sources: list[dict] = []
    all_upos: set[str] = set()
    all_feats_keys: set[str] = set()
    all_feats_pairs: set[str] = set()

    for stratum in sorted(fz.STRATA):
        text = sorted(fz.STRATA[stratum])[0]
        chapters = fz.list_chapters(text)
        # chapters[0] is the manifest's chapter (largest, deterministic) — take the
        # next one so no eval chapter file is touched; fall back only if the text
        # has a single chapter (recorded in the output).
        pick, fallback = chapters[1], False
        if len(chapters) < 2:
            pick, fallback = chapters[0], True
        name = pick[1]
        url = fz.RAW.format(repo=fz.DCS_REPO, sha=fz.DCS_PIN, route=fz.DCS_ROUTE,
                            text=urllib.parse.quote(text), name=urllib.parse.quote(name))
        payload = fz._get(url)
        sha = hashlib.sha256(payload).hexdigest()
        sents = fz.parse_conllu(payload)
        pool = []
        for idx, s in enumerate(sents):
            for t in s["tokens"]:
                all_upos.add(t["upos"])
                if t["feats"] in ("_", ""):
                    continue
                pairs = t["feats"].split("|")
                for p in pairs:
                    all_feats_pairs.add(p)
                    all_feats_keys.add(p.split("=", 1)[0])
            if not fz.usable(s["tokens"]):
                continue
            sid = h(SEED, text, name, str(idx))[:20]
            if sid in manifest_ids:
                continue  # belt-and-braces: same chapter fallback must never collide
            pool.append({"score": h(SEED, "order", text, name, str(idx)), "idx": idx, "id": sid})
        if not pool:
            raise SystemExit(f"no usable non-colliding sentences in {text}/{name}")
        pool.sort(key=lambda r: r["score"])
        chosen = pool[0]
        toks = sents[chosen["idx"]]["tokens"]
        examples.append({
            "stratum": stratum,
            "text": text,
            "chapter": name,
            "chapter_sha256": sha,
            "chapter_fallback_same_as_manifest": fallback,
            "sent_id": chosen["id"],
            "sent_index": chosen["idx"],
            "selection_rule": "min sha256(seed|order|text|chapter|sent_index) over usable, non-manifest-id sentences",
            "tokens": toks,
        })
        inventory_sources.append({"stratum": stratum, "text": text, "chapter": name,
                                  "chapter_sha256": sha, "sentences_parsed": len(sents)})

    out = {
        "handoff": "H7248",
        "purpose": "Arm B in-context examples, drawn ONLY from the training side "
                   "(chapters disjoint from the frozen evaluation sample), plus the "
                   "tag inventories the Arm B prompt carries.",
        "created": "29-11-2026",
        "seed": SEED,
        "corpus": {
            "repo": fz.DCS_REPO, "commit": fz.DCS_PIN, "commit_date": fz.DCS_PIN_DATE,
            "route": fz.DCS_ROUTE, "license": "CC BY 4.0",
            "citation": "Hellwig, Oliver (2010-2024). The Digital Corpus of Sanskrit (DCS).",
        },
        "inventory_sources": inventory_sources,
        "examples": examples,
        "upos_inventory": sorted(all_upos),
        "feats_key_inventory": sorted(all_feats_keys),
        "feats_pair_inventory": sorted(all_feats_pairs),
        "feats_pair_inventory_size": len(all_feats_pairs),
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                   encoding="utf-8", newline="\n")
    print(json.dumps({"examples": len(examples),
                      "upos_tags": len(all_upos),
                      "feats_keys": len(all_feats_keys),
                      "feats_pairs": len(all_feats_pairs)}, indent=2))
    return out


def check() -> int:
    data = json.loads(OUT.read_text(encoding="utf-8"))
    gold_ids = {json.loads(l)["sent"] for l in GOLD.read_text(encoding="utf-8").splitlines() if l.strip()}
    ex_ids = {e["sent_id"] for e in data["examples"]}
    assert len(ex_ids) == len(data["examples"]) == 4, "expected 4 distinct examples"
    assert not (ex_ids & gold_ids), "few-shot ids overlap the frozen sample"
    assert {e["stratum"] for e in data["examples"]} == {"vedic", "epic", "classical", "shastra"}
    for e in data["examples"]:
        assert e["tokens"] and all({"form", "lemma", "upos", "feats"} <= set(t) for t in e["tokens"])
        assert e["chapter_sha256"] and len(e["chapter_sha256"]) == 64
    assert data["upos_inventory"] and data["feats_key_inventory"]
    print(f"PASS armb_fewshot: 4 strata, {len(ex_ids)} ids disjoint from {len(gold_ids)} gold ids, "
          f"upos {len(data['upos_inventory'])}, feats keys {len(data['feats_key_inventory'])}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        return check()
    build()
    return check()


if __name__ == "__main__":
    raise SystemExit(main())
