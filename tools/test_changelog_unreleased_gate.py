#!/usr/bin/env python3
"""Pair test for scripts/changelog_unreleased_gate.py (H4669) — BOTH halves.

Positive: a change that only appends changelog_queue/ fragments (no new
content lines under ## [Unreleased]) passes exit 0, in both --blob and
--staged surfaces. Negative halves drive the REAL CLI / module functions
(no stubbed gate):

  1. a direct "- " bullet added inside ## [Unreleased] in the AFTER blob,
     absent from BEFORE, exits 1;
  2. --blob with a nonexistent/corrupt sha exits 2 fail-loud (H4669 — the
     absent-blob path used to return 0, failing open on internal error);
  3. pre-existing bullets unchanged from BEFORE stay allowed (comparative
     rule, H3355 docstring case).

Y9X (11-11-2026) adds the SECOND half of the zone: content in the preamble
ABOVE `## [Unreleased]` (the three-hash `### Unreleased` zombie heading
cut_release never reads) is checked the same way, an H1 document title stays
free, and an own-data canary pins the live CHANGELOG.md's zone empty.
"""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))
import pyfloor  # noqa: E402  (H3541 floor: newline= on write)

GATE = ROOT / "scripts" / "changelog_unreleased_gate.py"

_spec = importlib.util.spec_from_file_location("changelog_unreleased_gate", GATE)
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)

IDENT = ["-c", "user.email=t@t", "-c", "user.name=t"]

BASE = "# Changelog\n\n## [Unreleased]\n\n## [0.1.0] - 2026-01-01\n- birth\n"
POINTER = "<!-- entries land in changelog_queue/ (H3355) -->\n"
BOGUS_SHA = "0123456789abcdef0123456789abcdef01234567"


def git_env() -> dict:
    """Strip GIT_* so a fixture can never touch the CANONICAL repo's config."""
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


class FixtureRepo:
    """Temp git repo with a CHANGELOG.md; commit() returns full shas."""

    def __init__(self, tmp: str):
        self.dir = Path(tmp)
        r = self._run("git", "init", "-q", "-b", "main", str(self.dir))
        assert r.returncode == 0, r.stderr

    def _run(self, *cmd: str) -> subprocess.CompletedProcess:
        return subprocess.run(list(cmd), capture_output=True, text=True,
                              env=git_env(), cwd=str(self.dir), timeout=60)

    def write(self, text: str) -> None:
        pyfloor.write_text(self.dir / "CHANGELOG.md", text, encoding="utf-8",
                           newline="\n")

    def add_queue_fragment(self, slug: str = "2026-09-14-000000-h4669-test.md") -> None:
        qdir = self.dir / "changelog_queue"
        qdir.mkdir(exist_ok=True)
        pyfloor.write_text(qdir / slug, "- H4669 test queue fragment\n",
                           encoding="utf-8", newline="\n")

    def commit(self, msg: str = "c") -> str:
        r = self._run("git", *IDENT, "add", "-A")
        assert r.returncode == 0, r.stderr
        r = self._run("git", *IDENT, "commit", "-qm", msg)
        assert r.returncode == 0, r.stderr
        return self._run("git", "rev-parse", "HEAD").stdout.strip()

    def cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(GATE), *args],
                              capture_output=True, text=True, env=git_env(),
                              cwd=str(self.dir), timeout=60)


class PositiveBlobHalves(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = FixtureRepo(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def test_queue_fragment_only_passes_exit_0(self):
        self.repo.write(BASE.replace("## [Unreleased]\n",
                                     "## [Unreleased]\n" + POINTER))
        base = self.repo.commit("base")
        # only a changelog_queue/ fragment is appended — changelog body unchanged
        self.repo.add_queue_fragment()
        after = self.repo.commit("queue fragment only")
        r = self.repo.cli("--blob", after, "--base", base)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_preexisting_bullet_unchanged_stays_allowed(self):
        # H3355 comparative rule: branches written before the convention
        # still push when they add nothing NEW under [Unreleased].
        self.repo.write("# Changelog\n\n## [Unreleased]\n- legacy bullet\n"
                        "\n## [0.1.0] - 2026-01-01\n- birth\n")
        base = self.repo.commit("legacy base")
        self.repo.write("# Changelog\n\n## [Unreleased]\n- legacy bullet\n"
                        + POINTER + "\n## [0.1.0] - 2026-01-01\n- birth\n")
        after = self.repo.commit("pointer added, legacy bullet untouched")
        r = self.repo.cli("--blob", after, "--base", base)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_existing_rev_without_changelog_still_passes(self):
        # Guards the H4669 fix: an EXISTING rev whose tree has no
        # CHANGELOG.md stays "nothing to enforce" (exit 0), not exit 2.
        self.repo.write(BASE)
        base = self.repo.commit("base")
        r = self.repo._run("git", "rm", "-q", "CHANGELOG.md")
        self.assertEqual(r.returncode, 0, r.stderr)
        after = self.repo.commit("drop changelog")
        r = self.repo.cli("--blob", after, "--base", base)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class NegativeBlobHalves(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = FixtureRepo(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def test_direct_bullet_added_exits_1(self):
        self.repo.write(BASE.replace("## [Unreleased]\n",
                                     "## [Unreleased]\n" + POINTER))
        base = self.repo.commit("base")
        self.repo.write(BASE.replace("## [Unreleased]\n",
                                     "## [Unreleased]\n- sneaky direct bullet\n"
                                     + POINTER))
        after = self.repo.commit("direct append")
        r = self.repo.cli("--blob", after, "--base", base)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("changelog_queue", r.stdout)

    def test_nonexistent_blob_sha_exits_2_fail_loud(self):
        # H4669: this used to exit 0 ("nothing to enforce") — fail-open on
        # an internal error. Must exit 2 and say so on stderr.
        self.repo.write(BASE)
        self.repo.commit("base")
        r = self.repo.cli("--blob", BOGUS_SHA)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn("GATE ERROR", r.stderr)

    def test_corrupt_blob_token_exits_2_fail_loud(self):
        self.repo.write(BASE)
        self.repo.commit("base")
        r = self.repo.cli("--blob", "garbage-not-a-sha")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn("GATE ERROR", r.stderr)

    def test_nonexistent_base_sha_does_not_pass_new_bullet(self):
        # A bogus --base must never widen the pass: the comparison degrades
        # to an empty baseline, so a genuinely new bullet still exits 1.
        self.repo.write(BASE)
        self.repo.commit("base")
        self.repo.write(BASE.replace("## [Unreleased]\n",
                                     "## [Unreleased]\n- sneaky direct bullet\n"))
        after = self.repo.commit("direct append")
        r = self.repo.cli("--blob", after, "--base", BOGUS_SHA)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)


class StagedSurfaceRealIndex(unittest.TestCase):
    """--staged reads the REAL index of the fixture repo (pre-commit path)."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = FixtureRepo(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def _stage(self, text: str) -> None:
        self.repo.write(text)
        r = self.repo._run("git", "add", "CHANGELOG.md")
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_staged_queue_only_passes_exit_0(self):
        self.repo.write(BASE)
        self.repo.commit("base")
        self.repo.add_queue_fragment()
        self._stage(BASE.replace("## [Unreleased]\n",
                                 "## [Unreleased]\n" + POINTER))
        r = self.repo.cli("--staged")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_staged_direct_bullet_exits_1(self):
        self.repo.write(BASE)
        self.repo.commit("base")
        self._stage(BASE.replace("## [Unreleased]\n",
                                 "## [Unreleased]\n- sneaky direct bullet\n"))
        r = self.repo.cli("--staged")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)


class ModuleFunctionUnits(unittest.TestCase):
    """Direct drives of the REAL module functions (no subprocess)."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = FixtureRepo(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def test_unreleased_violations_collects_bullets_and_prose(self):
        text = ("# Changelog\n\n## [Unreleased]\n"
                "- bullet one\n"
                "\n"
                "<!-- a comment is free -->\n"
                "stray prose is a merge surface too\n"
                "## [0.1.0] - 2026-01-01\n- birth\n")
        out = gate.unreleased_violations(text)
        self.assertEqual(out, ["- bullet one",
                               "stray prose is a merge surface too"])

    def test_check_blob_missing_rev_returns_2(self):
        self.repo.write(BASE)
        self.repo.commit("base")
        self.assertEqual(gate.check(BOGUS_SHA, None, cwd=str(self.repo.dir)), 2)

    def test_check_after_text_new_bullet_returns_1(self):
        self.repo.write(BASE)
        self.repo.commit("base")
        rc = gate.check_after_text(
            BASE.replace("## [Unreleased]\n",
                         "## [Unreleased]\n- new one\n"),
            "HEAD", cwd=str(self.repo.dir))
        self.assertEqual(rc, 1)

    def test_check_after_text_not_staged_returns_0(self):
        self.repo.write(BASE)
        self.repo.commit("base")
        self.assertEqual(gate.check_after_text(None, "HEAD",
                                               cwd=str(self.repo.dir)), 0)


class PreambleZoneUnits(unittest.TestCase):
    """Y9X (11-11-2026): the [Unreleased] zone is TWO-SIDED.

    The zombie zone is the preamble ABOVE `## [Unreleased]` — a three-hash
    `### Unreleased` heading cut_release's UNRELEASED regex never matches, so
    bullets parked there were invisible to the release cut AND (before this
    half of the gate) to this check. Seven of them stranded through
    v0.195.553: H8045, H8024, H7851, H7754, H7661, 2× A68.
    """

    ZOMBIE = ("### Unreleased\n- stranded bullet\n\n"
              "## [Unreleased]\n<!-- pointer -->\n\n"
              "## [0.1.0] - 2026-01-01\n- birth\n")
    CLEAN = ("# Changelog\n\n## [Unreleased]\n<!-- pointer -->\n\n"
             "## [0.1.0] - 2026-01-01\n- birth\n")

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = FixtureRepo(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def test_preamble_bullet_and_heading_are_violations(self):
        self.assertEqual(gate.unreleased_violations(self.ZOMBIE),
                         ["### Unreleased", "- stranded bullet"])

    def test_h1_document_title_is_free(self):
        self.assertEqual(gate.unreleased_violations(self.CLEAN), [])

    def test_zombie_zone_pushed_over_a_clean_base_exits_1(self):
        # comparative: a clean base, then a branch that parks the zone on top
        self.repo.write(self.CLEAN)
        base = self.repo.commit("clean base")
        self.repo.write(self.ZOMBIE)
        after = self.repo.commit("zombie zone")
        r = self.repo.cli("--blob", after, "--base", base)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_inherited_zone_is_not_a_new_violation(self):
        # comparative rule: content the branch merely INHERITS stays allowed
        self.repo.write(self.ZOMBIE)
        base = self.repo.commit("zone already there")
        r = self.repo.cli("--blob", base, "--base", base)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class LiveChangelogCanary(unittest.TestCase):
    """Own-data guard: the real CHANGELOG.md must carry NOTHING in its
    [Unreleased] zone. A regrowth lands here (and in the pre-commit gate)
    instead of silently re-creating a zone cut_release will never read."""

    def test_live_changelog_zone_is_empty(self):
        text = pyfloor.read_text(ROOT / "CHANGELOG.md", encoding="utf-8")
        self.assertEqual(
            gate.unreleased_violations(text), [],
            "CHANGELOG.md has content in the [Unreleased] zone (Y9X zombie "
            "class) — move it to changelog_queue/ via "
            "tools/changelog_queue_consume.py --append")


if __name__ == "__main__":
    unittest.main()
