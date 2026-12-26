"""mw_verify.pooled — the supplementary token pool of the report (H6058 stage 2): not a verdict, a second
reading beside the per-claim verdicts. Moved verbatim out of cli.py when the file outgrew its size budget."""
from __future__ import annotations

from mw_claims import wilson


def pooled_tokens(results: list[dict], by_id: dict) -> dict:
    """Supplementary, not a verdict: pool the tokens of every sampled claim of a family (the
    per-claim verdict needs 10–20 tokens, the pool does not) and count how many fall outside
    MW's label — a gender not claimed, the other number or voice, not the claimed position."""
    def outside(r) -> int | None:
        ev, c = r.get("ev") or {}, by_id[r["id"]]
        if r.get("harvest_fp") or r.get("reason") == "probe-gap" or not ev or not ev.get("n"):
            return None
        f = r["family"]
        if f == "GEN":
            return round(ev["n"] * sum(s for g, s in ev["shares"].items() if g not in set(c["g"])))
        if f == "NUMBER" and c.get("g") is not None:
            return round(ev["n"] * (1 - ev["shares"].get(c["num"], 0)))
        if f == "VOICE" and c.get("q") not in ("ep-also", "Ved") and "shares" in ev and not r.get("both_claimed"):
            return round(ev["n"] * (1 - ev["shares"].get(c["voice"], 0)))
        if f == "POSITION" and c.get("q") != "rarely":
            return round(ev["n"] * (1 - ev["share"]))
        if f == "MORPH" and ev.get("share") is not None:
            return ev["n"] - ev["hit"]
        return None

    out = {}
    for f in ("GEN", "NUMBER", "VOICE", "POSITION", "MORPH"):
        hits = [(r["ev"]["n"], o) for r in results if r["family"] == f for o in [outside(r)] if o is not None]
        n, o = sum(x for x, _ in hits), sum(y for _, y in hits)
        out[f] = {"pooled_tokens": n, "tokens_outside_the_label": o,
                  "outside_share": round(o / n, 4) if n else None, "wilson95": wilson(o, n),
                  "claims_pooled": len(hits)}
    return out
