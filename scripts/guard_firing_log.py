#!/usr/bin/env python3
"""Append one JSONL record per guard firing to the clone's central firing log.

S27 (AUDIT_QUESTIONS_39 #27, reports/S27_MAIN_TREE_CONTENTION_COST_WEEKLY_29-
08-2026.md) measured guard-refusal counts as **unknown** — "no central firing
record exists anywhere" (S2 census verdict). This script IS that record.

Every wired guard appends one line per firing:

    <main-checkout>/logs/guard_firings.jsonl

All linked worktrees of one clone share the main checkout's .git, so the log
resolves through `git rev-parse --git-common-dir` and stays ONE file per clone
no matter which worktree pushed. One JSON object per line::

    {"ts": "...Z", "guard": "stale-base", "verdict": "refuse",
     "repo": "Uprava", "host": "...", "detail": "..."}

Verdicts in use: "refuse" (guard blocked the action), "escape" (a documented
ALLOW_* override bypassed the guard), "skip" (guard inert — checker missing or
no interpreter at the floor), "circuit-break" (degraded §543/§605 verdict),
"trust-slice" (approval-config allowed exactly the one action).

FAIL-OPEN BY DESIGN. A telemetry failure must never alter a guard's verdict,
slow a push measurably, or print anything into the guard's stderr — every
failure mode here is swallowed and reported as False. While the log file is
absent, refusal counts stay unknown (never zero-filled); the consumer,
tools/s27_main_tree_contention_census.py, reads it and reports "unknown" when
it is missing and honest counts once it exists.

    python scripts/guard_firing_log.py --selftest
"""
from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "tools"))
from _msk import which_bin

sys.stdout.reconfigure(encoding="utf-8")

LOG_REL = ("logs", "guard_firings.jsonl")


def firings_path(toplevel: Path):
    """Path of the clone's central firing log, or None when unresolvable.

    The main checkout root is the parent of the common .git dir. A bare repo
    or any layout whose common dir is not `<root>/.git` has no main checkout
    to host the log — return None and let the caller fail open.
    """
    proc = subprocess.run(
        [which_bin("git"), "-C", str(toplevel), "rev-parse", "--git-common-dir"],
        capture_output=True, text=True, timeout=15,
        encoding="utf-8", errors="replace",
    )
    if proc.returncode != 0:
        return None
    common = Path(proc.stdout.strip())
    if not common.is_absolute():
        common = (toplevel / common).resolve()
    if common.name != ".git":
        return None
    return common.parent.joinpath(*LOG_REL)


def log_firing(toplevel: Path, guard: str, verdict: str, detail: str) -> bool:
    """Append one firing record. Returns True on a successful append.

    Never raises. A full disk, a read-only tree, a missing git — any of it
    degrades to False and the calling guard proceeds exactly as before.
    """
    try:
        path = firings_path(Path(toplevel))
        if path is None:
            return False
        record = {
            "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "guard": str(guard)[:64],
            "verdict": str(verdict)[:32],
            "repo": path.parent.parent.name,
            "host": platform.node()[:64],
            "detail": " ".join(str(detail).split())[:240],
        }
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        return True
    except OSError:
        return False
    except Exception:  # noqa: SE3 -- telemetry must never break the guard
        return False


def selftest() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        repo = root / "clone"
        subprocess.run([which_bin("git"), "init", "-q", "-b", "main", str(repo)], check=True)
        top = repo.resolve()

        # 1. a normal clone logs to its own logs/guard_firings.jsonl
        assert log_firing(top, "stale-base", "refuse", "deletes 2 line(s)") is True
        assert log_firing(top, "stale-base", "escape", "ALLOW_STALE_BASE_PUSH=1") is True
        out = (top / "logs" / "guard_firings.jsonl").read_text(encoding="utf-8")
        lines = [ln for ln in out.splitlines() if ln.strip()]
        assert len(lines) == 2, lines
        first = json.loads(lines[0])
        for key in ("ts", "guard", "verdict", "repo", "host", "detail"):
            assert key in first, first
        assert first["verdict"] == "refuse"
        assert first["repo"] == "clone"
        assert json.loads(lines[1])["verdict"] == "escape"
        # single line each, no embedded newlines even in multi-line detail
        assert log_firing(top, "g", "refuse", "line1\nline2\ttab") is True
        last = json.loads(
            (top / "logs" / "guard_firings.jsonl").read_text(encoding="utf-8")
            .splitlines()[-1])
        assert "line2" in last["detail"] and "\n" not in last["detail"]

        # 2. an unusual layout (common dir not <root>/.git) fails open
        odd = root / "odd"
        (odd / ".gitstuff").mkdir(parents=True)
        subprocess.run([which_bin("git"), "-C", str(odd), "init", "-q", "--separate-git-dir",
                        str(odd / ".gitstuff"), str(odd)], check=True)
        assert log_firing(odd, "g", "refuse", "x") is False

        # 3. a non-repo directory fails open
        assert log_firing(root, "g", "refuse", "x") is False
    print("selftest: OK")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="append one guard-firing record (fail-open)")
    ap.add_argument("--toplevel", default=".",
                    help="repo toplevel the firing happened in (default: cwd)")
    ap.add_argument("--guard", default="", help="guard name, e.g. stale-base")
    ap.add_argument("--verdict", default="",
                    help="refuse | escape | skip | circuit-break | trust-slice")
    ap.add_argument("--detail", default="", help="short single-line reason")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if not args.guard or not args.verdict:
        ap.error("--guard and --verdict are required")
        return 2
    # Always exit 0: in a `set -e` hook a nonzero here would abort the very
    # commit/push the guard was evaluating, and callers still `|| true`-guard.
    log_firing(Path(args.toplevel).resolve(), args.guard, args.verdict, args.detail)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
