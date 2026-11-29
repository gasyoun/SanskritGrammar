#!/usr/bin/env python3
"""generate_whitney_root_classes.py — H8708: the Whitney CLASS witness as committed data.

Regenerates data/whitney_root_classes.json — the {root → [classes]} table that
mw_verify.cli.whitney_classes() reads — from crosswalk/roots.csv of a local clone of
gasyoun/WhitneyRoots, so the CLASS-family second reading of rule D-B computes identically
in CI and locally without a WhitneyRoots checkout (H6058's report could only compute it
on a machine with the clone).

Source & license: gasyoun/WhitneyRoots, crosswalk/roots.csv — Apache-2.0
(https://github.com/gasyoun/WhitneyRoots). Attribution lives in this docstring and in the
data file's provenance block. The parsing rule is mw_verify.cli.roots_csv_classes —
exactly the rule that produced the committed H6058 numbers: the roman digits I/V/X of the
non-empty `class` cell are summed; empty and multi-class `|` cells skip the row; the
`class_uncertain` cell is not read, as before (recorded in the provenance block).

The output is byte-deterministic for a given roots.csv — sorted keys, sorted class lists,
no timestamp — so a verifier can regenerate at the recorded commit and compare the bytes
against the committed file.

Usage:
  python generate_whitney_root_classes.py [--roots PATH] [--out PATH]
  (--roots defaults to $WHITNEY_ROOTS, else ~/Documents/GitHub/WhitneyRoots/crosswalk/roots.csv)
Model: GLM 5.3 Flash (glm-5.3-flash), 29-11-2026 (H8708).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from mw_verify.cli import roots_csv_classes  # noqa: E402

DEFAULT_ROOTS = Path.home() / "Documents" / "GitHub" / "WhitneyRoots" / "crosswalk" / "roots.csv"
DEFAULT_OUT = HERE / "data" / "whitney_root_classes.json"


def build(roots_csv: Path) -> str:
    """The committed table as one deterministic string for the given roots.csv."""
    table = roots_csv_classes(roots_csv)
    with open(roots_csv, encoding="utf-8", newline="") as fh:
        rows = sum(1 for _ in csv.DictReader(fh))
    clone = roots_csv.resolve().parent.parent
    commit = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    doc = {
        "@generated": "do not edit — regenerate with MonierWilliams_1899/generate_whitney_root_classes.py",
        "provenance": {
            "source_repo": "gasyoun/WhitneyRoots",
            "source_file": "crosswalk/roots.csv",
            "source_commit": commit,
            "source_file_sha256": hashlib.sha256(roots_csv.read_bytes()).hexdigest(),
            "source_rows": rows,
            "source_license": "Apache-2.0",
            "rule": "mw_verify.cli.roots_csv_classes — roman digit sum (I/V/X) of the non-empty "
                    "class cell; empty and multi-class (|) cells skip the row; the class_uncertain "
                    "cell is not read, as before",
            "generator": "MonierWilliams_1899/generate_whitney_root_classes.py",
            "handoff": "H8708",
        },
        "roots": {root: sorted(v) for root, v in table.items()},
    }
    return json.dumps(doc, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Write data/whitney_root_classes.json from a WhitneyRoots clone")
    ap.add_argument("--roots", default=os.environ.get("WHITNEY_ROOTS") or str(DEFAULT_ROOTS), type=Path)
    ap.add_argument("--out", default=str(DEFAULT_OUT), type=Path)
    a = ap.parse_args(argv)
    roots_csv = a.roots.expanduser()
    if not roots_csv.is_file():
        print(f"roots.csv not found: {roots_csv}", file=sys.stderr)
        return 1
    out = a.out.expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(roots_csv), encoding="utf-8")
    prov = json.loads(out.read_text(encoding="utf-8"))["provenance"]
    print(f"wrote {out} — commit {prov['source_commit'][:12]}, "
          f"sha256 {prov['source_file_sha256'][:12]}, {prov['source_rows']} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
