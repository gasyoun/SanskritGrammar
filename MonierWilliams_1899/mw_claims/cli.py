"""mw_claims.cli — the command line of harvest_mw_claims.py (H6058 stage 1)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .frame import run_frame
from .markup import FAMILIES, GENERATED, mw_source

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="harvest_mw_claims.py",
        description="Harvest the frame of grammatical claims in MW 1899 (H6058 stage 1): counts per family, "
                    "a seeded stratified sample, worked examples. Emits numbers; rules nothing.")
    ap.add_argument("--counts", type=Path, help="write the per-family counts as JSON")
    ap.add_argument("--sample", type=Path, help="write the stratified sample as JSONL (needs --alloc)")
    ap.add_argument("--alloc", type=Path, help='JSON {family: n} — the allocation of the sample')
    ap.add_argument("--seed", type=int, default=6058)
    ap.add_argument("--frame", type=Path, help="dump the complete frame as JSONL (large; do not commit)")
    ap.add_argument("--limit", type=int, help="stop after N records (tests)")
    ap.add_argument("--examples", type=int, default=0, help="print N random examples per family (precision check)")
    a = ap.parse_args(argv)
    alloc = json.loads(a.alloc.read_text(encoding="utf-8")) if a.alloc and a.alloc.is_file() else {}
    if a.sample and not {f: n for f, n in alloc.items() if f in FAMILIES}:
        sys.exit("--sample needs --alloc {family: n}")

    src = mw_source()
    if a.frame:
        a.frame.parent.mkdir(parents=True, exist_ok=True)
    with (open(a.frame, "w", encoding="utf-8") if a.frame else open("/dev/null")) as frame:
        summary, res, ex = run_frame(src, alloc, a.seed, a.examples, a.limit, frame if a.frame else None)
    if a.limit:
        summary = dict(summary, _truncated=f"stopped after {a.limit} records — counts are not the frame")

    print(f"records={summary['records']} verb_articles={summary['verb_articles']} "
          f"source_sha256={summary['source_sha256'][:16]}…")
    for f in FAMILIES:
        print(f"  {f:9s} {summary['families'][f]:7d}")
    for f in FAMILIES:
        for c in ex[f]:
            print(f"  [{f}] ⟨{c['lemma']}⟩ {c['m']} ⇒ {c['quote']}")
    if a.counts:
        a.counts.parent.mkdir(parents=True, exist_ok=True)
        a.counts.write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {a.counts}")
    if a.sample:
        a.sample.parent.mkdir(parents=True, exist_ok=True)
        with open(a.sample, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"_generated": GENERATED, "seed": a.seed, "allocation": alloc,
                                 "source_sha256": summary["source_sha256"],
                                 "method": "stratified reservoir sample per family (Algorithm R), random.Random(seed), "
                                           "claims drawn in text order; RESTRICT draws from its own stream "
                                           "random.Random(seed + 2) while the shared stream is paced by the first "
                                           "frame's RESTRICT draws (H8709)"}, ensure_ascii=False) + "\n")
            for f in FAMILIES:
                for c in sorted(res.get(f, []), key=lambda c: c["id"]):
                    fh.write(json.dumps(c, ensure_ascii=False) + "\n")
        print(f"wrote {a.sample}: " + ", ".join(f"{f}={len(res[f])}" for f in FAMILIES if f in res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
