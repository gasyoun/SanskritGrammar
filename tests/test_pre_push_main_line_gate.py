"""Pre-push main-line plausibility gate — vendoring + live wiring.

`.githooks/pre-push` gate (7) invokes `scripts/pre_push_main_line_gate.py`
(fail-closed against a shallow clone, a rewrite of main, or a shrunk remote
line — the 27-08 force-push class, H4157). The hook shipped here without the
checker, so every push to main printed

    pre-push: WARNING main-line gate SKIPPED: .../scripts/pre_push_main_line_gate.py
    missing — push proceeds unchecked.

These tests pin the closure:
1. the checker's own `--selftest` passes;
2. the hook still names the checker and the file exists (never unvendored);
3. through the REAL `.githooks/pre-push` hook (core.hooksPath) a clean
   fast-forward push to main passes and writes the witness — the gate ran;
4. a force-rewrite of main is refused by the gate, not silently skipped.

The wiring test is skipped where no POSIX shell exists (the hook is bash).
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "scripts" / "pre_push_main_line_gate.py"

pytestmark = pytest.mark.skipif(
    shutil.which("sh") is None,
    reason="the pre-push hook is a bash script; no POSIX shell on PATH",
)


def _git(cwd: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env.update(
        {
            "GIT_AUTHOR_NAME": "h4157",
            "GIT_AUTHOR_EMAIL": "h4157@example.test",
            "GIT_COMMITTER_NAME": "h4157",
            "GIT_COMMITTER_EMAIL": "h4157@example.test",
        }
    )
    proc = subprocess.run(
        [shutil.which("git") or "git", "-C", str(cwd), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=120,
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {args}: {proc.stderr or proc.stdout}")
    return proc


def _build_clone(root: Path, name: str, commits: int = 1) -> Path:
    server = root / f"{name}.git"
    _git(root, "init", "-q", "--bare", "-b", "main", str(server))
    clone = root / name
    _git(root, "clone", "-q", f"file://{server}", str(clone))
    _git(clone, "config", "core.autocrlf", "false")
    for i in range(commits):
        (clone / f"f{i}.txt").write_bytes(f"c{i}\n".encode())
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "-m", f"c{i}")
    _git(clone, "push", "-q", "origin", "main")
    return clone


def _wire_hook(clone: Path) -> None:
    """Copy the REAL hook + the files the main-line gate needs beside it."""
    (clone / ".githooks").mkdir(exist_ok=True)
    for rel in (".githooks/pre-push", ".githooks/secret_gate.py",
                ".githooks/secret_rules.py"):
        shutil.copy2(ROOT / rel, clone / rel)
    os.chmod(clone / ".githooks/pre-push", 0o755)
    (clone / "scripts").mkdir(exist_ok=True)
    for rel in ("scripts/pre_push_main_line_gate.py",
                "scripts/guard_firing_log.py"):
        shutil.copy2(ROOT / rel, clone / rel)
    (clone / "tools").mkdir(exist_ok=True)
    for rel in ("tools/_msk.py", "tools/pyfloor.py"):
        shutil.copy2(ROOT / rel, clone / rel)
    _git(clone, "config", "core.hooksPath", ".githooks")


def test_checker_selftest_passes():
    proc = subprocess.run(
        [sys.executable, str(GATE), "--selftest"],
        capture_output=True, text=True, timeout=300,
    )
    assert proc.returncode == 0, proc.stderr or proc.stdout
    assert "selftest: OK" in proc.stdout


def test_hook_reference_resolves_to_a_vendored_checker():
    hook = (ROOT / ".githooks" / "pre-push").read_text(encoding="utf-8")
    assert "scripts/pre_push_main_line_gate.py" in hook
    assert GATE.is_file()


def test_clean_fast_forward_push_runs_the_gate_and_writes_the_witness(tmp_path):
    clone = _build_clone(tmp_path, "clean")
    _wire_hook(clone)
    (clone / "new.txt").write_bytes(b"work\n")
    _git(clone, "add", "new.txt")
    _git(clone, "commit", "-q", "-m", "lane work")

    proc = _git(clone, "push", "origin", "main", check=False)

    assert proc.returncode == 0, proc.stderr
    assert "main-line gate SKIPPED" not in proc.stderr
    witness = clone / "logs" / "main_line_witness.json"
    assert witness.is_file(), proc.stderr
    assert '"count": 1' in witness.read_text(encoding="utf-8")


def test_force_rewrite_of_main_is_refused_by_the_gate(tmp_path):
    clone = _build_clone(tmp_path, "rewrite")
    _wire_hook(clone)
    _git(clone, "checkout", "-q", "--orphan", "poison")
    (clone / "p.txt").write_bytes(b"orphan root\n")
    _git(clone, "add", "p.txt")
    _git(clone, "commit", "-q", "-m", "poison")

    proc = _git(clone, "push", "-f", "origin", "poison:main", check=False)

    assert proc.returncode != 0
    assert "main-line gate" in proc.stderr
