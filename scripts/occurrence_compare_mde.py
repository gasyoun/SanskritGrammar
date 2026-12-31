#!/usr/bin/env python3
"""Design-only McNemar power table for the acl-uplift occurrence comparison.

Paired binary outcome on the same occurrence: b = A wrong / B right, c = A right /
B wrong. With n pairs, q = P(discordant) and delta = |p01 - p10| (absolute accuracy
gain), compute the exact two-sided McNemar rejection probability by enumerating
b ~ Binomial(n, q) and c | b ~ Binomial(n-b, (q+delta)/(2q)). No outcome data is
read; this is a design calculation (see ACL_UPLIFT_PROTOCOL_2026-12-31.md).
"""
from __future__ import annotations

import argparse
import math


def binom_pmf(k: int, n: int, p: float) -> float:
    return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))


def mcnemar_p(b: int, c: int) -> float:
    """Exact two-sided McNemar p for b/c discordant counts (binomial, p=.5)."""
    m = b + c
    if m == 0:
        return 1.0
    lo = min(b, c)
    return min(1.0, 2 * sum(binom_pmf(k, m, 0.5) for k in range(lo + 1)))


def mcnemar_power(n: int, q: float, delta: float, alpha: float = 0.05) -> float:
    if q <= 0 or delta < 0 or delta > q:
        raise ValueError("need 0 < q and 0 <= delta <= q")
    p10 = (q - delta) / 2
    p01 = (q + delta) / 2
    theta = p01 / q
    total = 0.0
    for m in range(n + 1):
        pm = binom_pmf(m, n, q)
        for c in range(m + 1):
            b = m - c
            if mcnemar_p(b, c) <= alpha:
                total += pm * binom_pmf(c, m, theta)
    return total


def min_detectable(n: int, q: float, target: float = 0.80, step: float = 0.01) -> float | None:
    delta = step
    while delta <= q + 1e-12:
        if mcnemar_power(n, q, delta) >= target:
            return round(delta, 2)
        delta += step
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, nargs="+", default=[48, 96, 192])
    parser.add_argument("--q", type=float, nargs="+", default=[0.10, 0.20, 0.30])
    args = parser.parse_args(argv)
    for q in args.q:
        row = ", ".join(f"N={n}: {min_detectable(n, q)}" for n in args.n)
        print(f"q={q:.2f} MDE (alpha=.05 two-sided, power=.80): {row}")
    print("design-only; no outcome data read (RUN=NOT_RUN)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
