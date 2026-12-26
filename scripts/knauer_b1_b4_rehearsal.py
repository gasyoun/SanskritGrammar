#!/usr/bin/env python3
"""H8797 — KnauerFrazy_1908 Slice B1–B4 staging rehearsal (entry point).

The gates live in :mod:`knauer_rehearsal` beside this file so no single module
breaks the repo's 5 000-token-per-file gate:
``knauer_rehearsal/common.py`` (plumbing, ledger), ``drift.py`` (B0 drift
adjudication), ``gates.py`` (B1–B4), ``report.py`` (receipt rendering).

See ``knauer_rehearsal/gates.py`` for what each gate proves and the three-valued
verdict vocabulary (PASS / FAIL / INCONCLUSIVE).

Usage::

    python scripts/knauer_b1_b4_rehearsal.py [--json-out PATH] [--md-out PATH]

Exit codes: 0 = every gate PASS · 1 = at least one FAIL · 3 = no FAIL but at
least one INCONCLUSIVE (a rehearsal that proved less than the full chain).
"""

from __future__ import annotations

import argparse
import importlib
import json
import sys
from datetime import datetime, timezone

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))

from knauer_rehearsal.common import FAIL, GENERATOR, INCONCLUSIVE, REPO, TIMING, Ledger  # noqa: E402
from knauer_rehearsal.gates import gate_b1, gate_b2, gate_b3, gate_b4, pins  # noqa: E402
from knauer_rehearsal.report import render_markdown  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Knauer B1–B4 staging rehearsal (H8797)")
    parser.add_argument("--json-out", default="docs/architecture/rehearsal/knauer_b1_b4_rehearsal_06-12-2026.json")
    parser.add_argument("--md-out", default="docs/architecture/rehearsal/KNAUER_B1_B4_STAGING_REHEARSAL_06-12-2026.md")
    args = parser.parse_args(argv)

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):  # pragma: no cover
            pass

    started = datetime.now(tz=timezone.utc)
    PILOT_COMMANDS: tuple = ()
    if (REPO / GENERATOR).exists():
        sys.path.insert(0, str(REPO / "packages" / "sg_tooling" / "src"))
        PILOT_COMMANDS = tuple(
            getattr(importlib.import_module("sg_tooling.generators.knauer"), "COMMANDS", ())
        )
    pin = pins()
    ledger = Ledger()

    gate_b1(ledger)
    gate_b2(ledger)
    gate_b3(ledger, pin)
    gate_b4(ledger, pin)

    TIMING.setdefault("cutover_seconds", (datetime.now(tz=timezone.utc) - started).total_seconds())
    # The timing row was added inside B4 before this total was known; refresh it.
    for row in ledger.rows:
        if row["check"] == "timed cutover+rollback window":
            row["detail"] = f"elapsed {round(TIMING['cutover_seconds'], 1)}s (whole rehearsal)"

    gates = {gate: ledger.gate_verdict(gate) for gate in sorted({r["gate"] for r in ledger.rows})}
    payload = {
        "handoff": "H8797",
        "work": "work:knauer-frazy-1908",
        "slice": "B1–B4 (staging rehearsal)",
        "generated_at": started.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "verdict": ledger.overall(),
        "gates": gates,
        "pins": pin,
        "commands": list(PILOT_COMMANDS),
        "checks": ledger.rows,
    }

    json_path = REPO / args.json_out
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path = REPO / args.md_out
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(render_markdown(payload), encoding="utf-8")

    for row in ledger.rows:
        print(f"[{row['gate']}] {row['verdict']:<12} {row['check']} :: {row['detail'][:160]}")
    print(f"\nOVERALL: {payload['verdict']}  gates={gates}")
    print(f"receipt: {json_path.relative_to(REPO).as_posix()} · {md_path.relative_to(REPO).as_posix()}")

    if payload["verdict"] == FAIL:
        return 1
    if payload["verdict"] == INCONCLUSIVE:
        return 3
    return 0



if __name__ == "__main__":
    raise SystemExit(main())
