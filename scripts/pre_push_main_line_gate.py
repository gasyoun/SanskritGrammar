#!/usr/bin/env python3
"""Refuse a push to main that would install work on an implausible line —
the shallow-clone force-push class of 27-08 (INCIDENT_POPULATION N1, H4082
drill gaps G2/G6).

WHY A PRE-PUSH LINE-LEVEL CHECK IS NOT ENOUGH
---------------------------------------------
The stale-base checker (scripts/pre_push_stale_base_check.py) verifies
foreign-work deletion AGAINST THE FETCHED BASE. The 27-08 incident broke that
premise twice: a ``fetch --depth=1`` rewrites what "base" means (the grafted
4-commit line looked like the whole of main), and throwaway clones carry no
hooks at all. This gate therefore checks the LINE ITSELF, not the diff on it.

THE THREE CHECKS (fail-closed, in order)
----------------------------------------
1. SHALLOW CLONE — the clone is grafted (``<common-dir>/shallow`` exists).
   A grafted view of main cannot prove ancestry for anything it did not
   fetch, which is exactly how the 27-08 fake line grew and pushed.
   Remedy (measured 13.9 s, +1.1 MB, H3319/GAPS): ``git fetch --unshallow
   --filter=blob:none``.
2. REWIND / REWRITE — the remote tip is NOT an ancestor of the pushed line.
   A normal push to main is a fast-forward; a non-ancestor update is either a
   force-push rewriting main (the attack) or a divergence that must be
   reconciled first (RECIPES §21/§22, FINDINGS §570 clean re-land). Git's own
   server-side refusal only fires without ``--force``; with branch protection
   unavailable on the private repo (HTTP 403, GitHub Pro pending) a forced
   rewrite from a hooked clone is otherwise unstoppable. Escape (hook side):
   ``ALLOW_MAIN_LINE_REWIND=1``.
3. SHRUNK LINE — the commit count of the remote-tracking branch is LOWER than
   the last witnessed count (``<main-checkout>/logs/main_line_witness.json``,
   gitignored local evidence like guard_firings.jsonl). The live catch of
   27-08 was arithmetic: ``rev-list --count origin/main`` = 4 vs 17,793.
   The witness self-bootstraps on the first passing check and never accepts a
   decrease without the escape. An unresolvable tracking ref also refuses —
   fail closed.

   Optional absolute floor for repos that want one: ``MAIN_LINE_MIN_COUNT``
   env (default 0 = disabled — this hook is copied to young repos where a
   tiny main is correct).

RECORDING
---------
On every PASS the witness is updated (count + tip + UTC ts) BEFORE later hook
gates run: it is a witness of the last line SEEN, not of server acceptance.
Refusals/escapes/skips are recorded by the hook through
scripts/guard_firing_log.py (guard name ``main-line-witness``).

LIMITS (honest, per the drill's verdict)
----------------------------------------
- Hooks bind only clones that have them; a throwaway ``--depth=1`` clone with
  no hooks can still force-push. That half of G2 needs branch protection
  (MG's open GitHub-Pro @DECIDE) — this gate is the per-clone half.
- The witness is per-clone. Another machine's shrink is invisible until its
  own next push.

    python scripts/pre_push_main_line_gate.py <local_sha> <tracking> [remote_sha]
    python scripts/pre_push_main_line_gate.py --selftest
"""
from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "tools"))
from _msk import which_bin

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

WITNESS_REL = ("logs", "main_line_witness.json")
UNSHALLOW_REMEDY = "git fetch --unshallow --filter=blob:none  # 13.9 s measured, H3319"


def fail(msg: str) -> int:
    print(f"pre-push main-line gate: BLOCKED — {msg}", file=sys.stderr)
    return 1


def git(toplevel: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [which_bin("git"), "-C", str(toplevel), *args],
        capture_output=True, text=True, timeout=60,
        encoding="utf-8", errors="replace",
    )


def common_dir(toplevel: Path) -> Path | None:
    proc = git(toplevel, "rev-parse", "--git-common-dir")
    if proc.returncode != 0:
        return None
    common = Path(proc.stdout.strip())
    if not common.is_absolute():
        common = (toplevel / common).resolve()
    return common


def witness_path(toplevel: Path) -> Path | None:
    """<main-checkout>/logs/main_line_witness.json, or None when unresolvable.

    Same resolution rule as guard_firing_log.py: the main checkout root is the
    parent of the common .git dir; all linked worktrees share ONE file.
    """
    common = common_dir(toplevel)
    if common is None or common.name != ".git":
        return None
    return common.parent.joinpath(*WITNESS_REL)


def read_witness(path: Path | None) -> dict:
    if path is None:
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def write_witness(path: Path | None, branch: str, count: int, tip: str) -> bool:
    """Record the last line SEEN for one branch. Never raises."""
    if path is None:
        return False
    try:
        data = read_witness(path)
        data[branch] = {
            "count": count,
            "tip": tip,
            "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "host": platform.node()[:64],
        }
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
        return True
    except OSError:
        return False


def run_gate(toplevel: Path, local_sha: str, tracking: str,
             remote_sha: str = "") -> int:
    # A new branch (all-zero remote sha) has no line to be implausible yet.
    if remote_sha and not remote_sha.strip("0"):
        return 0

    # (1) shallow clone — the grafted-view class.
    common = common_dir(toplevel)
    if common is not None and (common / "shallow").exists():
        return fail(
            "this clone is SHALLOW (grafted history); it cannot prove ancestry "
            f"for main and must not push to it. Remedy: {UNSHALLOW_REMEDY}. "
            "Legitimate need right now: ALLOW_MAIN_LINE_REWIND=1."
        )

    # (2) the remote tip must be an ancestor of the pushed line (FF or
    # up-to-date). remote_sha from the hook's stdin is the authoritative
    # pre-update value; fall back to the tracking ref when absent.
    base = remote_sha or tracking
    verify = git(toplevel, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
    if verify.returncode != 0:
        return fail(
            f"cannot resolve the remote line ('{base}') — fail closed. "
            "Fetch and re-check before pushing to main."
        )
    ancestry = git(toplevel, "merge-base", "--is-ancestor", base, local_sha)
    if ancestry.returncode != 0:
        return fail(
            f"remote tip '{base}' is NOT an ancestor of the pushed line — this "
            "push REWRITES main (force-push/divergence class of 27-08). "
            "Reconcile first: RECIPES §21/§22, FINDINGS §570 clean re-land. "
            "Ruled rewrite: ALLOW_MAIN_LINE_REWIND=1."
        )

    # (3) the line must not SHRINK against the last witness.
    count_proc = git(toplevel, "rev-list", "--count", tracking)
    if count_proc.returncode != 0:
        return fail(
            f"cannot count '{tracking}' — fail closed ({count_proc.stderr.strip()})."
        )
    count = int(count_proc.stdout.strip() or "0")
    wpath = witness_path(toplevel)
    witness = read_witness(wpath)
    branch = tracking.split("/", 1)[-1] if "/" in tracking else tracking
    seen = witness.get(branch) if isinstance(witness, dict) else None
    if isinstance(seen, dict):
        prev = seen.get("count")
        if isinstance(prev, int) and count < prev:
            return fail(
                f"'{tracking}' SHRANK: {prev} -> {count} commits since the last "
                "witnessed line — the 4-vs-17793 catch of 27-08. Treat as a "
                "repo-integrity incident: FINDINGS §569 (stop duplicate "
                "execution), §584 (read through a fresh worktree). "
                "Ruled rewind: ALLOW_MAIN_LINE_REWIND=1."
            )
    floor = int(os.environ.get("MAIN_LINE_MIN_COUNT", "0") or "0")
    if floor and count < floor:
        return fail(
            f"'{tracking}' has {count} commits, below MAIN_LINE_MIN_COUNT={floor} "
            "— implausibly small main line."
        )

    # PASS — record the witness before the hook's later gates run.
    tip_proc = git(toplevel, "rev-parse", "--verify", "--quiet",
                   f"{tracking}^{{commit}}")
    write_witness(wpath, branch, count,
                  tip_proc.stdout.strip() if tip_proc.returncode == 0 else base)
    return 0


def selftest() -> int:
    import tempfile

    def gx(cwd: Path, *args: str, check: bool = True) -> str:
        proc = subprocess.run([which_bin("git"), "-C", str(cwd), *args], capture_output=True,
                              text=True, encoding="utf-8", timeout=60)
        if check and proc.returncode != 0:
            raise RuntimeError(proc.stderr or proc.stdout)
        return proc.stdout.strip()

    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        # "server" bare repo + a full working clone.
        server = root / "server.git"
        gx(root, "init", "-q", "--bare", "-b", "main", str(server))
        clone = root / "clone"
        gx(root, "clone", "-q", str(server), str(clone))
        gx(clone, "config", "user.email", "gate@example.test")
        gx(clone, "config", "user.name", "gate")
        (clone / "f.txt").write_text("one\n", encoding="utf-8")
        gx(clone, "add", "f.txt")
        gx(clone, "commit", "-q", "-m", "c1")
        gx(clone, "push", "-q", "origin", "main")

        # 1. first push passes and bootstraps the witness.
        local = gx(clone, "rev-parse", "HEAD")
        base = gx(clone, "rev-parse", "origin/main")
        assert run_gate(clone, local, "origin/main", base) == 0
        wpath = witness_path(clone)
        assert wpath is not None and wpath.exists()
        seen = read_witness(wpath)["main"]
        assert seen["count"] == 1 and seen["tip"] == base, seen

        # 2. fast-forward push passes and updates the witness. The gate runs
        # PRE-push, so the tracking ref must already hold the new line —
        # exactly the real flow (fetch/push keeps it current, then push).
        (clone / "f.txt").write_text("one\ntwo\n", encoding="utf-8")
        gx(clone, "add", "f.txt")
        gx(clone, "commit", "-q", "-m", "c2")
        gx(clone, "push", "-q", "origin", "main")
        local2 = gx(clone, "rev-parse", "HEAD")
        assert run_gate(clone, local2, "origin/main", base) == 0
        assert read_witness(wpath)["main"]["count"] == 2

        # 3. new branch (all-zero remote sha) skips clean.
        assert run_gate(clone, local2, "origin/feature", "0" * 40) == 0

        # 4. rewind/rewrite: remote tip not an ancestor -> refuse.
        other = root / "other"
        gx(root, "clone", "-q", str(server), str(other))
        gx(other, "config", "user.email", "gate@example.test")
        gx(other, "config", "user.name", "gate")
        gx(other, "checkout", "-q", "--orphan", "rewritten")
        (other / "f.txt").write_text("different root\n", encoding="utf-8")
        gx(other, "add", "f.txt")
        gx(other, "commit", "-q", "-m", "orphan root")
        gx(other, "push", "-q", "origin", "rewritten")
        gx(clone, "fetch", "-q", "origin")
        rew = gx(clone, "rev-parse", "origin/rewritten")
        assert run_gate(clone, local2, "origin/main", rew) == 1

        # 5. shrunk line: witness ahead of reality -> refuse.
        write_witness(wpath, "main", 10, base)
        assert run_gate(clone, local2, "origin/main", base) == 1
        write_witness(wpath, "main", 2, base)  # restore honest witness

        # 6. unresolvable tracking ref -> fail closed.
        assert run_gate(clone, local2, "origin/does-not-exist", "") == 1

        # 7. shallow clone -> refuse even with a perfect line.
        shallow = root / "shallow"
        gx(root, "clone", "-q", "--depth=1", f"file://{server}", str(shallow))
        s_common = common_dir(shallow)
        assert s_common is not None
        if not (s_common / "shallow").exists():
            # transport may skip grafting; force the marker the way a
            # --depth=1 fetch over the network leaves it.
            (s_common / "shallow").write_text(
                gx(shallow, "rev-parse", "HEAD") + "\n", encoding="utf-8")
        s_local = gx(shallow, "rev-parse", "HEAD")
        s_base = gx(shallow, "rev-parse", "origin/main")
        assert run_gate(shallow, s_local, "origin/main", s_base) == 1

        # 8. a witness under an unusual layout fails open (no file, no crash).
        assert write_witness(None, "main", 1, base) is False

    print("selftest: OK")
    return 0


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in args:
        return selftest()
    if len(args) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    proc = git(Path.cwd(), "rev-parse", "--show-toplevel")
    toplevel = Path(proc.stdout.strip()) if proc.returncode == 0 else Path.cwd()
    return run_gate(toplevel, args[0], args[1], args[2] if len(args) > 2 else "")


if __name__ == "__main__":
    raise SystemExit(main())
