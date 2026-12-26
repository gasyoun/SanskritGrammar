"""mw_claims.frame — one pass over the source: counts per family, a seeded stratified sample
and worked examples (H6058 stage 1). Pure function of (source, allocation, seed)."""
from __future__ import annotations

import hashlib
import random
from collections import Counter
from pathlib import Path

from .extract import extract, restrict_v1_matches
from .markup import CONVERTER, FAMILIES, GENERATED, records

OWN_STREAM = {"RESTRICT": 2}  # family → offset from the seed of its own sampling stream (H8709)


class RestrictClock:
    """The draws the first frame's RESTRICT claims made on the shared stream (H6058), replayed claim by
    claim, so the published samples of the eleven other families reproduce byte for byte although
    the RESTRICT frame changed and the family now draws from its own stream (H8709)."""

    def __init__(self, alloc: int):
        self.alloc, self.seq = alloc, 0

    def replay(self, rec: dict, rng) -> None:
        for _ in restrict_v1_matches(rec["ctx"]):
            self.seq += 1
            if self.seq > self.alloc:  # the first alloc claims filled the reservoir without a draw
                rng.randrange(self.seq)


def wilson(k: int, n: int, z: float = 1.96):
    """Wilson score interval for k/n in percent, or None when n = 0."""
    if not n:
        return None
    p, d = k / n, 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_frame(src: Path, alloc: dict | None = None, seed: int = 6058, examples: int = 0, limit: int | None = None,
              frame=None):
    """Stream the source once. Returns (summary, sample, examples) where sample is
    {family: [claims]} drawn with Algorithm R — claim i (text order) enters a random slot with
    probability k/i — under random.Random(seed); examples use a separate stream. A family with an
    entry in OWN_STREAM draws from random.Random(seed + offset) instead, and the shared stream is
    paced by the first frame's draws of that family (RestrictClock, H8709)."""
    alloc = {f: int(n) for f, n in (alloc or {}).items() if f in FAMILIES}
    rng, rngx = random.Random(seed), random.Random(seed + 1)
    own = {f: random.Random(seed + off) for f, off in OWN_STREAM.items() if f in alloc}
    clock = {f: RestrictClock(alloc[f]) for f in own}
    n_rec = n_verb_art = raw_total = 0
    counts, sub, qua = Counter(), Counter(), Counter()
    res, seq = {f: [] for f in alloc}, Counter()
    ex = {f: [] for f in FAMILIES}
    for rec in records(src):
        n_rec += 1
        n_verb_art += bool(rec["verb"])
        claims, n_raw = extract(rec)
        raw_total += n_raw
        for c in claims:
            fam = c["family"]
            seq[fam] += 1
            c["id"] = f"MW-{fam}-{seq[fam]}"
            counts[fam] += 1
            sub[(fam, c.get("d") or c.get("pos") or c.get("period") or c.get("t") or "")] += 1
            if fam == "GEN":
                sub[("GEN", "source:" + c["src"])] += 1
            if c.get("q"):
                qua[(fam, c["q"])] += 1
            if examples:
                if len(ex[fam]) < examples:
                    ex[fam].append(c)
                else:
                    j = rngx.randrange(seq[fam])
                    if j < examples:
                        ex[fam][j] = c
            if frame is not None:
                import json  # noqa: PLC0415
                frame.write(json.dumps(c, ensure_ascii=False) + "\n")
            if fam in res:
                r = res[fam]
                if len(r) < alloc[fam]:
                    r.append(c)
                else:  # Algorithm R: claim i replaces a random slot with probability k/i
                    j = own[fam].randrange(seq[fam]) if fam in own else rng.randrange(seq[fam])
                    if j < alloc[fam]:
                        r[j] = c
        for fam, clk in clock.items():  # after the article's other claims, as in the first frame
            clk.replay(rec, rng)
        if limit and n_rec >= limit:
            break
    summary = {
        "_generated": GENERATED,
        "source": "Monier-Williams, A Sanskrit-English Dictionary (1899), CDSL source csl-orig/v02/mw/mw.txt",
        "source_sha256": sha256_of(src),
        "source_bytes": src.stat().st_size,
        "records": n_rec,
        "verb_articles": n_verb_art,
        "converter": CONVERTER,
        "families": {f: counts[f] for f in FAMILIES},
        "labelled_statements_before_dedup": raw_total,
        "claims_total": sum(counts.values()),
        "subtypes": {f"{k[0]}|{k[1]}": v for k, v in sorted(sub.items())},
        "qualifiers": {f"{k[0]}|{k[1]}": v for k, v in sorted(qua.items(), key=lambda kv: -kv[1])},
        "sampling": {
            "_comment": "one reservoir per family, Algorithm R, claims in text order; a family listed in "
                        "own_stream draws from its own random.Random(seed + offset), and the shared stream "
                        "is paced by that family's first-frame draws so the other samples reproduce byte "
                        "for byte (H8709)",
            "seed": seed,
            "shared_stream": "random.Random(seed)",
            "own_stream": {f: seed + off for f, off in OWN_STREAM.items()},
        },
    }
    return summary, res, ex


__all__ = ["run_frame", "wilson", "sha256_of"]
