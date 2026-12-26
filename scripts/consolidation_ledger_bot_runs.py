#!/usr/bin/env python3
"""Approve the parked bot runs of the ONE open rolling ledger-refresh PR (H8622).

GitHub's recursion guard parks the ``pull_request`` runs of a PR that
``github-actions[bot]`` itself pushed: they are created with status
``completed`` and conclusion ``action_required`` and zero jobs, and nobody
approves them. The ruleset's required check therefore never reports,
auto-merge can never fire, ``main`` keeps the old stamp and every PR is
red-gated -- while the nightly job stays green, which is how 26-11-2026 went
unnoticed for eight nights.

This module is the pass that unblocks it, and it is scoped to ONE thing: the
parked runs of the single open PR on ``chore/ledger-refresh`` at its exact
head SHA. Every field must match before a run is approved -- head SHA, branch,
``pull_request`` event, parked status+conclusion, and the ``github-actions[bot]``
actor. A run on any other branch, any other head SHA, or any other actor is
never named. Auto-merge is switched on when it is off.

Fail-loud contract (offline fixtures:
``tests/test_consolidation_ledger_bot_runs.py``):

* a needed approval that fails, a PR or run listing that cannot be read, or an
  auto-merge that cannot be enabled turns the nightly run RED (exit 1) instead
  of leaving the PR stuck in silence;
* a night that sees no run at all for the PR head is a WARNING, never a
  receipt of delivery;
* the wait for GitHub to create the parked runs is bounded, one settling round
  catches late siblings, and no run is approved twice in a pass.

The nightly orchestration that calls this lives in
``consolidation_ledger_pr_orchestrate.py``; the notices below are shared with it.
"""
from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import dataclass

ROLLING_BRANCH = "chore/ledger-refresh"

# Bot-run approval constants (H8622).
BOT_LOGIN = "github-actions[bot]"
ACTION_REQUIRED = "action_required"
PARKED_STATUS = "completed"  # a parked run is `completed` + conclusion `action_required`
APPROVE_POLLS = 12  # bounded wait for GitHub to create the parked runs after a push
APPROVE_INTERVAL_S = 5  # 12 x 5 s = a 60 s ceiling, then an honest warning
RUNS_PAGE = 100


def _error(msg):
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::error::{msg}")
    print(f"ERROR: {msg}", file=sys.stderr)


def _warning(msg):
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning::{msg}")
    print(f"WARNING: {msg}", file=sys.stderr)


def _summary(msg):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(msg + "\n")


# --------------------------------------------------------------------------
# Pure bot-run approval predicate. A run is approvable only when EVERY field
# matches; a missing or unexpected field means "not ours" and it is never named.
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class ApprovalResult:
    """What the approval pass saw and did for the ONE open rolling PR."""

    pr_number: str
    head_sha: str  # the PR's exact head the predicate was scoped to
    seen: int  # pull_request runs on this head, any state
    parked: tuple  # run ids that matched the predicate (deduplicated)
    approved: tuple  # run ids the approve API accepted
    failed: tuple  # (run id, error) pairs -- parked and NOT approved
    auto_merge: str  # already | enabled | failed: <err> | skipped
    error: str = ""  # a probe that could not run (fail closed)


def parse_runs(payload):
    """One page of ``GET /repos/{repo}/actions/runs`` as field tuples, or None.

    Field order: (id, head_sha, head_branch, event, status, conclusion, actor).
    Anything unparseable returns None so the caller fails closed.
    """
    try:
        page = json.loads(payload or "{}")
        items = page.get("workflow_runs") or []
    except (json.JSONDecodeError, AttributeError):
        return None
    if not isinstance(items, list):
        return None
    rows = []
    for item in items:
        if not isinstance(item, dict):
            return None
        actor = item.get("actor")
        rows.append((
            str(item.get("id") or ""),
            str(item.get("head_sha") or ""),
            str(item.get("head_branch") or ""),
            str(item.get("event") or ""),
            str(item.get("status") or ""),
            str(item.get("conclusion") or ""),
            str(actor.get("login") or "") if isinstance(actor, dict) else "",
        ))
    return tuple(rows)


def select_approval_targets(runs, head_sha):
    """Run ids that may be approved: the PR's exact head, parked, bot-triggered."""
    if not head_sha:
        return ()
    return tuple(row[0] for row in runs
                 if row[0]
                 and row[1] == head_sha
                 and row[2] == ROLLING_BRANCH
                 and row[3] == "pull_request"
                 and row[4] == PARKED_STATUS
                 and row[5] == ACTION_REQUIRED
                 and row[6] == BOT_LOGIN)


# --------------------------------------------------------------------------
# Bot-run approval (H8622). Read -> predicate -> approve -> ensure auto-merge.
# --------------------------------------------------------------------------

def _repo_slug(runner):
    """The ``owner/repo`` for ``gh api`` paths: the Actions env, else gh itself."""
    slug = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if slug:
        return slug, None
    rc, out, err = runner.run("gh", "repo", "view", "--json", "nameWithOwner",
                              "--jq", ".nameWithOwner")
    slug = out.strip()
    if rc != 0 or "/" not in slug:
        return "", ("cannot resolve the repository slug (GITHUB_REPOSITORY is unset "
                    f"and gh repo view failed): {err.strip() or out.strip()}")
    return slug, None


def _approve_round(runner, repo, head_sha, skip=()):
    """List the rolling branch's PR runs once and approve the parked targets.

    Returns (seen, parked, approved, failed, error). `seen` counts every
    pull_request run on this head in any state. Ids in `skip` were approved
    earlier in this pass and are not hammered again.
    """
    rc, out, err = runner.run(
        "gh", "api",
        f"repos/{repo}/actions/runs?event=pull_request&branch={ROLLING_BRANCH}"
        f"&per_page={RUNS_PAGE}")
    if rc != 0:
        return 0, (), (), (), (f"cannot list the rolling PR's workflow runs: "
                               f"{err.strip() or out.strip()}")
    runs = parse_runs(out)
    if runs is None:
        return 0, (), (), (), f"unparseable workflow-run listing: {out[:200]!r}"
    seen = sum(1 for row in runs
               if row[1] == head_sha
               and row[2] == ROLLING_BRANCH
               and row[3] == "pull_request")
    targets = select_approval_targets(runs, head_sha)
    approved, failed = [], []
    for run_id in targets:
        if run_id in skip:
            continue  # approved earlier in this pass; a lagging listing is not a new target
        rc, out, err = runner.run("gh", "api", "-X", "POST",
                                  f"repos/{repo}/actions/runs/{run_id}/approve")
        if rc == 0:
            approved.append(run_id)
        else:
            failed.append((run_id, err.strip() or out.strip()))
    return seen, targets, tuple(approved), tuple(failed), ""


def approve_pending(runner, pr_number, repo, sleep=None,
                    polls=APPROVE_POLLS, interval=APPROVE_INTERVAL_S,
                    expected_head=""):
    """Approve the parked bot runs of ONE open PR and make sure auto-merge is on.

    When ``expected_head`` is given (right after a push or force-with-lease),
    first waits until GitHub reports that exact ``headRefOid`` on the PR so a
    lagging PR read cannot inspect yesterday's completed runs and declare the
    new head clear. Fails closed if the PR never catches up in the wait window.

    Bounded: polls until runs show up on the PR head (GitHub creates them a
    few seconds after the push), keeps polling while nothing is there, and
    takes one more round after parked runs were seen so late-created siblings
    are approved too. Never raises; the caller reads the result.
    """
    if sleep is None:  # resolved per call so a fixture can replace time.sleep
        sleep = time.sleep
    rounds = max(1, polls)
    pr_view = ("gh", "pr", "view", pr_number, "--json", "headRefOid,autoMergeRequest")
    head_sha = ""
    auto_on = False
    for i in range(rounds):
        rc, out, err = runner.run(*pr_view)
        if rc != 0:
            return ApprovalResult(pr_number, "", 0, (), (), (), "skipped",
                                  f"cannot read PR #{pr_number} (runs unchecked): "
                                  f"{err.strip() or out.strip()}")
        try:
            pr = json.loads(out or "{}")
            head_sha = str(pr.get("headRefOid") or "")
            auto_on = bool(pr.get("autoMergeRequest"))
        except (json.JSONDecodeError, AttributeError):
            return ApprovalResult(pr_number, "", 0, (), (), (), "skipped",
                                  f"unparseable gh pr view output: {out!r}")
        if not head_sha:
            return ApprovalResult(pr_number, "", 0, (), (), (), "skipped",
                                  f"PR #{pr_number} reports no headRefOid")
        if not expected_head or head_sha == expected_head:
            break
        if i + 1 < rounds:
            sleep(interval)
    else:
        return ApprovalResult(
            pr_number, head_sha, 0, (), (), (), "skipped",
            f"PR #{pr_number} headRefOid stayed at {head_sha[:12]} instead of "
            f"pushed {expected_head[:12]} after wait window",
        )

    seen, parked_all, approved_all, failed_all, error = 0, [], [], [], ""
    parked_seen = False
    for i in range(rounds):
        done_before = tuple(approved_all)
        seen, parked, approved, failed, error = _approve_round(
            runner, repo, head_sha, done_before)
        if error:
            break
        parked_all += [r for r in parked if r not in parked_all]
        approved_all += [r for r in approved if r not in approved_all]
        failed_all += list(failed)
        new = [r for r in parked if r not in done_before]
        if parked:
            parked_seen = True
        if seen and not parked and parked_seen:
            break  # stable: runs on this head, none parked any more
        if seen and not parked and i > 0:
            break  # runs exist and none was ever parked: nothing to approve
        if parked_seen and i > 0 and not new:
            break  # the settling round found nothing new to approve
        if i + 1 < rounds:
            sleep(interval)
    # A run is only "failed" if it never got through (a transient first
    # attempt that a later round approved is not a delivery blocker). One row
    # per run, carrying its last error.
    last_error = {}
    for run_id, msg in failed_all:
        last_error[run_id] = msg
    failed_all = [(run_id, msg) for run_id, msg in last_error.items()
                  if run_id not in approved_all]

    if error:
        return ApprovalResult(pr_number, head_sha, seen, tuple(parked_all),
                              tuple(approved_all), tuple(failed_all), "skipped", error)

    auto_merge = "already"
    if not auto_on:
        rc, out, err = runner.run("gh", "pr", "merge", "--auto", "--squash", pr_number)
        auto_merge = ("enabled" if rc == 0
                      else "failed: " + (err.strip() or out.strip()))
    return ApprovalResult(pr_number, head_sha, seen, tuple(parked_all),
                          tuple(approved_all), tuple(failed_all), auto_merge, "")


def report_approval(res):
    """Print + summarize the approval pass. Returns the process exit code.

    RED (1) when delivery is still blocked: a probe could not run, a parked
    run could not be approved, or auto-merge could not be switched on.
    """
    where = f"PR #{res.pr_number} @ {res.head_sha[:12]}" if res.head_sha \
        else f"PR #{res.pr_number}"
    if res.error or res.failed or res.auto_merge.startswith("failed"):
        detail = (res.error
                  or "; ".join(f"run {rid}: {msg}" for rid, msg in res.failed)
                  or res.auto_merge)
        _error(f"bot-run approval left delivery BLOCKED for {where}: {detail}")
        _summary(f"❌ Bot-run approval ({where}): delivery BLOCKED — `{detail}`")
        return 1
    line = (f"Bot-run approval ({where}): {len(res.parked)} parked, "
            f"{len(res.approved)} approved, {res.seen} run(s) on this head; "
            f"auto-merge {res.auto_merge}")
    if res.seen == 0:
        _warning(f"no pull_request run is visible for {where} after the wait "
                 f"window -- nothing was approved; this is NOT a delivery receipt")
        _summary(f"⚠️ {line} — **no run seen: not a receipt**")
        print(line)
        return 0
    print(line)
    _summary(("✅ " if res.parked else "ℹ️ ") + line)
    return 0
