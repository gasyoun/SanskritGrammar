#!/usr/bin/env python3
"""Cross-file contract check for a teaching exercise package (H8812).

Validates that the four files of a package agree with each other and with the
passage they teach. This is the automated half of the evidence for H8812: a
positive control (the real package passes) and a negative control (mutated
copies fail for the right reason) both run from ``--selftest``.

Package layout (see docs/exercises/GITA_1_1_BEGINNER_H8812/):

    manifest.json    package id, pins, gates
    exercise.yml     exercise id / revision / rubric version + passage + answer key
    rubric_v1.yml    criteria, points, rubric version
    unscored_fallback.md
    worked_example.md

Usage:
    python tools/check_exercise_package.py docs/exercises/GITA_1_1_BEGINNER_H8812
    python tools/check_exercise_package.py --selftest docs/exercises/GITA_1_1_BEGINNER_H8812

Exit code 0 = every check passed. Exit code 1 = at least one check failed.
Stdlib + PyYAML only; no network, no writes.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import yaml

DEVANAGARI = set("ऀँंःअआइईउऊऋएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहािीुूृेैोौ्ंँ़ऽ")
REQUIRED_FILES = (
    "manifest.json",
    "exercise.yml",
    "rubric_v1.yml",
    "unscored_fallback.md",
    "worked_example.md",
)


def load_package(path: Path) -> dict:
    missing = [name for name in REQUIRED_FILES if not (path / name).is_file()]
    if missing:
        raise SystemExit(f"missing package file(s): {', '.join(missing)}")
    return {
        "manifest": json.loads((path / "manifest.json").read_text(encoding="utf-8")),
        "exercise": yaml.safe_load((path / "exercise.yml").read_text(encoding="utf-8")),
        "rubric": yaml.safe_load((path / "rubric_v1.yml").read_text(encoding="utf-8")),
        "fallback": (path / "unscored_fallback.md").read_text(encoding="utf-8"),
        "worked": (path / "worked_example.md").read_text(encoding="utf-8"),
    }


def check(pkg: dict) -> list[str]:
    """Return human-readable failures; an empty list means the package is coherent."""
    m, ex, ru = pkg["manifest"], pkg["exercise"], pkg["rubric"]
    failures: list[str] = []

    # 1. The three files must name the same exercise and the same rubric version.
    if ex.get("exercise_revision") != m.get("exercise_revision"):
        failures.append("exercise_revision differs between exercise.yml and manifest.json")
    if ex.get("rubric_version") != m.get("rubric_version"):
        failures.append("rubric_version differs between exercise.yml and manifest.json")
    if ru.get("rubric_version") != m.get("rubric_version"):
        failures.append("rubric_version differs between rubric_v1.yml and manifest.json")
    if ru.get("exercise_revision") != m.get("exercise_revision"):
        failures.append("exercise_revision differs between rubric_v1.yml and manifest.json")
    if not str(m.get("exercise_revision", "")).strip():
        failures.append("manifest.json carries no exercise_revision")

    # 2. Rubric arithmetic must match its own declared maximum.
    criteria = ru.get("criteria") or []
    if not criteria:
        failures.append("rubric_v1.yml lists no criteria")
    total = sum(float(c.get("points") or 0) for c in criteria)
    if float(ru.get("max_score") or -1) != total:
        failures.append(f"rubric max_score={ru.get('max_score')} but criteria sum to {total}")
    for c in criteria:
        for field in ("id", "points", "name", "pass", "fail"):
            if not c.get(field):
                failures.append(f"rubric criterion {c.get('id', '?')} lacks {field}")

    # 3. The passage must be present in both scripts and actually be Devanagari.
    deva = str(ex.get("passage_deva") or "")
    iast = str(ex.get("passage_iast") or "")
    if not deva:
        failures.append("exercise.yml carries no Devanagari passage")
    elif not (set(deva) & DEVANAGARI):
        failures.append("passage_deva contains no Devanagari characters")
    if not iast:
        failures.append("exercise.yml carries no IAST passage")
    if deva and iast and iast.split()[0] not in str(m.get("passage", {}).get("iast", "")):
        failures.append("exercise.yml passage disagrees with manifest passage (first IAST word)")

    # 4. The question must be answerable: key, accepted alternatives, common errors.
    if not ex.get("answer_key"):
        failures.append("exercise.yml carries no answer_key")
    if not ex.get("accepted_alternatives"):
        failures.append("exercise.yml carries no accepted_alternatives")
    if not ex.get("not_accepted"):
        failures.append("exercise.yml carries no not_accepted (common errors)")
    if not ex.get("worked_example", "worked_example.md"):
        failures.append("exercise.yml does not point at a worked example")
    for name in ("unscored_fallback.md", "worked_example.md"):
        body = pkg["fallback"] if name.startswith("unscored") else pkg["worked"]
        if str(m.get("exercise_revision")) not in body:
            failures.append(f"{name} does not name exercise revision {m.get('exercise_revision')}")

    # 5. Pins and gates: a prepared package must be honest about what blocks assessment.
    if not m.get("pins"):
        failures.append("manifest.json carries no pins")
    gate = (m.get("gates") or {}).get("assessed_release") or {}
    if gate.get("state") not in {"held", "open"}:
        failures.append("assessed_release gate has no explicit state")
    if gate.get("state") == "held" and not gate.get("requires"):
        failures.append("held assessed_release gate names no blocking requirement")
    if gate.get("state") == "open" and not gate.get("teacher_approval"):
        failures.append("open assessed_release gate without teacher approval")

    return failures


# Each mutation is a (name, mutator) pair that must make the check fail, and the
# substring the resulting failure must contain — a gate that merely "fails" for an
# unrelated reason is not a negative control.
def mutations(pkg: dict):
    def bump_revision(p):
        p["manifest"]["exercise_revision"] = "h8812.zzz-mutation"

    def zero_max_score(p):
        p["rubric"]["max_score"] = 99

    def strip_deva(p):
        p["exercise"]["passage_deva"] = ""

    def open_without_approval(p):
        p["manifest"]["gates"]["assessed_release"]["state"] = "open"
        p["manifest"]["gates"]["assessed_release"]["teacher_approval"] = None

    def drop_criterion(p):
        p["rubric"]["criteria"] = p["rubric"]["criteria"][:-1]

    return [
        ("revision drift between files", bump_revision, "exercise_revision differs"),
        ("rubric arithmetic broken", zero_max_score, "criteria sum to"),
        ("Devanagari passage removed", strip_deva, "no Devanagari passage"),
        ("assessed gate opened without teacher", open_without_approval, "without teacher approval"),
        ("rubric criterion removed", drop_criterion, "criteria sum to"),
    ]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("package", type=Path, help="exercise package directory")
    parser.add_argument("--selftest", action="store_true", help="also run negative controls")
    args = parser.parse_args(argv)

    pkg = load_package(args.package)
    failures = check(pkg)
    if failures:
        print(f"FAIL positive control — {args.package}")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"PASS positive control — {args.package}: "
          f"{pkg['manifest']['exercise_revision']} / {pkg['manifest']['rubric_version']} coherent")

    if not args.selftest:
        return 0

    problems = 0
    for name, mutate, expected in mutations(pkg):
        broken = copy.deepcopy(pkg)
        mutate(broken)
        got = check(broken)
        if not got:
            print(f"FAIL negative control — {name}: mutation was not caught")
            problems += 1
        elif not any(expected in g for g in got):
            print(f"FAIL negative control — {name}: caught for the wrong reason: {got}")
            problems += 1
        else:
            print(f"PASS negative control — {name}: refused ({expected})")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
