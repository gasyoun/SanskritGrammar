"""Offline fixtures for the bot-run approval pass (H8622).

GitHub parks the ``pull_request`` runs of a PR that ``github-actions[bot]``
itself pushed (``action_required``), so the required check never reports and
the rolling ledger PR can never merge. These fixtures prove, without a network:

* the pass names ONLY the parked bot runs of the ONE open rolling PR at its
  exact head SHA -- older heads, other branches, other actors, runs that
  already ran or are running, and rows with a missing field are never named;
* a needed approval that fails is red and loud (never a green night over a
  stuck PR), and so are an unreadable PR/listing and an auto-merge that cannot
  be switched on;
* a night that sees no run at all is a warning, never a receipt;
* the wait is bounded, with one settling round for late siblings;
* a no-change night still runs the pass (``orch.main``), ``--approve-only``
  never touches git, and the nightly workflow grants ``actions: write``.
"""
from __future__ import annotations

import json

import consolidation_ledger_bot_runs as bot
import consolidation_ledger_pr_orchestrate as orch
from test_consolidation_ledger_pr_orchestrate import (
    FOREIGN_DATED_BRANCH,
    FOREIGN_PR_BRANCH,
    SHA1,
    SHA2,
    FakeRunner,
    _is_pr_create,
    _pr_list_response,
)

ROLLING = orch.ROLLING_BRANCH

# --------------------------------------------------------------------------
# Bot-run approval (H8622). GitHub parks the pull_request runs of a PR that
# github-actions[bot] itself pushed; the pass must approve exactly those.
# --------------------------------------------------------------------------

PR = "1191"
REPO = "gasyoun/SanskritGrammar"
HEAD = "c" * 40  # the PR's exact head
STALE = "d" * 40  # yesterday's head of the same rolling branch
FOREIGN_SHA = "e" * 40  # a run that is nobody's business
PR_VIEW = ("gh", "pr", "view", PR, "--json", "headRefOid,autoMergeRequest")
LISTING = ("gh", "api",
           (f"repos/{REPO}/actions/runs?event=pull_request"
            f"&branch={ROLLING}&per_page={bot.RUNS_PAGE}"))


def _run(rid, sha=HEAD, branch=ROLLING, event="pull_request", status="completed",
         conclusion="action_required", actor=bot.BOT_LOGIN, drop=()):
    row = {"id": rid, "head_sha": sha, "head_branch": branch, "event": event,
           "status": status, "conclusion": conclusion,
           "actor": {"login": actor} if actor is not None else None}
    for key in drop:
        row.pop(key, None)
    return row


def _listing(*runs):
    return json.dumps({"total_count": len(runs), "workflow_runs": list(runs)})


class _Sleeper:
    def __init__(self):
        self.sleeps = []

    def __call__(self, seconds):
        self.sleeps.append(seconds)


def _approval_runner(listings, approve_rc=0, approve_err="", auto=True, pr_view_rc=0):
    """FakeRunner over the approval probes. `listings` is consumed per round
    (its last page repeats)."""
    pr_json = json.dumps({"headRefOid": HEAD,
                          "autoMergeRequest": {"mergeMethod": "SQUASH"} if auto else None})
    r = FakeRunner({PR_VIEW: (pr_view_rc, pr_json, "" if pr_view_rc == 0 else "gh: no PR")})
    pending = list(listings)
    real_run = r.run

    def run(tool, *args):
        key = (tool,) + args
        if key == LISTING:
            r.calls.append((tool, args))
            page = pending.pop(0) if len(pending) > 1 else pending[0]
            return (0, page, "")
        if tool == "gh" and args[:3] == ("api", "-X", "POST"):
            r.calls.append((tool, args))
            return (approve_rc, "", approve_err)
        return real_run(tool, *args)

    r.run = run
    return r


def _approve_calls(r):
    return [c for c in r.calls if c[0] == "gh" and c[1][:3] == ("api", "-X", "POST")]


def test_approval_names_only_parked_bot_runs_of_the_exact_pr_head():
    parked = [_run("1"), _run("2")]
    decoys = [
        _run("8", sha=STALE),                             # older head, same branch
        _run("9", branch=FOREIGN_PR_BRANCH),              # another branch
        _run("10", conclusion="success"),                 # already ran
        _run("11", actor="gasyoun"),                      # a human-triggered run
        _run("12", event="push"),                         # not a PR run
        _run("13", status="in_progress", conclusion=None),  # already running
        _run("14", actor=None),                           # actor unknown
        _run("15", drop=("head_sha",)),                   # head unknown
        _run("16", sha=FOREIGN_SHA),                      # some other SHA
    ]
    # Order the decoys first: the predicate must not depend on position.
    r = _approval_runner([_listing(*(decoys + parked))])
    res = bot.approve_pending(r, PR, REPO, sleep=_Sleeper())
    assert res.error == "" and res.seen == 6 and res.auto_merge == "already"
    assert res.parked == ("1", "2") and res.approved == ("1", "2")
    assert res.failed == ()
    assert len(_approve_calls(r)) == 2
    for call in _approve_calls(r):
        assert call[1][1:3] == ("-X", "POST")
        assert call[1][3] in (f"repos/{REPO}/actions/runs/1/approve",
                              f"repos/{REPO}/actions/runs/2/approve")
    text = " ".join(r.argv_text())
    assert STALE not in text and FOREIGN_SHA not in text
    assert FOREIGN_PR_BRANCH not in text and FOREIGN_DATED_BRANCH not in text
    # Nothing else was mutated: no git call, no merge, no PR write.
    assert [c for c in r.mutations() if c[0] == "git"] == []
    assert not [c for c in r.calls if c[0] == "gh" and c[1][:2] == ("pr", "merge")]


def test_predicate_fails_closed_on_a_missing_head():
    runs = bot.parse_runs(_listing(_run("1")))
    assert bot.select_approval_targets(runs, "") == ()
    assert bot.select_approval_targets(runs, STALE) == ()


def test_failed_approval_is_red_and_loud(tmp_path, capsys, monkeypatch):
    summary = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    r = _approval_runner([_listing(_run("1"), _run("2"))],
                         approve_rc=1, approve_err="HTTP 403: Forbidden")
    res = bot.approve_pending(r, PR, REPO, sleep=_Sleeper())
    assert res.parked == ("1", "2") and res.approved == ()
    assert sorted(rid for rid, _ in res.failed) == ["1", "2"]
    assert len(res.failed) == 2, "one row per run, not one per retry"
    assert bot.report_approval(res) == 1
    captured = capsys.readouterr()
    assert "::error::" in captured.out and "BLOCKED" in captured.err
    assert "HTTP 403" in captured.err
    body = summary.read_text(encoding="utf-8")
    assert "❌" in body and "BLOCKED" in body


def test_a_run_approved_on_a_later_round_is_not_a_failure():
    # Round 1: the approve call fails; round 2 sees it parked again and gets
    # through; round 3: nothing parked any more -> green.
    parked = _listing(_run("1"))
    r = _approval_runner([parked, parked, _listing(_run("1", status="queued",
                                                        conclusion=None))])
    outcomes = iter([(1, "", "boom"), (0, "", "")])
    real_run = r.run

    def run(tool, *args):
        if tool == "gh" and args[:3] == ("api", "-X", "POST"):
            r.calls.append((tool, args))
            return next(outcomes)
        return real_run(tool, *args)

    r.run = run
    res = bot.approve_pending(r, PR, REPO, sleep=_Sleeper())
    assert res.failed == () and res.approved == ("1",)
    assert bot.report_approval(res) == 0


def test_auto_merge_is_switched_on_only_when_missing():
    on = _approval_runner([_listing(_run("1"))], auto=True)
    assert bot.approve_pending(on, PR, REPO, sleep=_Sleeper()).auto_merge == "already"
    assert ("gh", ("pr", "merge", "--auto", "--squash", PR)) not in on.calls

    off = _approval_runner([_listing(_run("1"))], auto=False)
    res = bot.approve_pending(off, PR, REPO, sleep=_Sleeper())
    assert res.auto_merge == "enabled"
    assert ("gh", ("pr", "merge", "--auto", "--squash", PR)) in off.calls


def test_auto_merge_that_cannot_be_enabled_is_red(capsys):
    r = _approval_runner([_listing(_run("1"))], auto=False)
    real_run = r.run

    def run(tool, *args):
        if tool == "gh" and args[:2] == ("pr", "merge"):
            r.calls.append((tool, args))
            return (1, "", "auto-merge is not allowed")
        return real_run(tool, *args)

    r.run = run
    assert bot.report_approval(bot.approve_pending(r, PR, REPO, sleep=_Sleeper())) == 1
    assert "auto-merge is not allowed" in capsys.readouterr().err


def test_waits_for_parked_runs_then_takes_one_settling_round():
    sleeper = _Sleeper()
    parked = [_run(str(i)) for i in range(7)]
    r = _approval_runner([
        _listing(),                 # t=0: GitHub has not created the runs yet
        _listing(*parked),          # t=5: seven parked -> approve all
        _listing(*[_run(str(i), status="queued", conclusion=None) for i in range(7)]),
    ])
    res = bot.approve_pending(r, PR, REPO, sleep=sleeper)
    # one wait for GitHub to create the runs, one settling wait before the
    # last look for late siblings
    assert sleeper.sleeps == [bot.APPROVE_INTERVAL_S] * 2
    assert len(_approve_calls(r)) == 7
    assert res.approved == tuple(str(i) for i in range(7))
    assert bot.report_approval(res) == 0


def test_no_run_seen_is_a_warning_never_a_receipt(tmp_path, capsys, monkeypatch):
    summary = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    sleeper = _Sleeper()
    r = _approval_runner([_listing()])
    res = bot.approve_pending(r, PR, REPO, sleep=sleeper, polls=3, interval=1)
    assert sleeper.sleeps == [1, 1], "bounded wait: polls-1 sleeps, then stop"
    assert res.seen == 0 and res.parked == () and _approve_calls(r) == []
    assert bot.report_approval(res) == 0, "no run is not a delivery failure"
    captured = capsys.readouterr()
    assert "::warning::" in captured.out and "NOT a delivery receipt" in captured.out
    body = summary.read_text(encoding="utf-8")
    assert "not a receipt" in body and "✅" not in body


def test_unreadable_pr_or_listing_fails_closed(capsys, monkeypatch):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    # The PR cannot be read: runs are unchecked -> red, zero mutations.
    r = _approval_runner([_listing(_run("1"))], pr_view_rc=1)
    res = bot.approve_pending(r, PR, REPO, sleep=_Sleeper())
    assert res.head_sha == "" and "unchecked" in res.error
    assert bot.report_approval(res) == 1
    assert r.mutations() == []
    assert "::error::" in capsys.readouterr().out

    # The run listing is unparseable -> red, zero mutations.
    r = _approval_runner(["<html>not json</html>"])
    res = bot.approve_pending(r, PR, REPO, sleep=_Sleeper())
    assert "unparseable" in res.error
    assert bot.report_approval(res) == 1
    assert r.mutations() == []
    assert "::error::" in capsys.readouterr().out


def _pr_list(number=PR):
    """The `gh pr list` probe and its answer for one open PR."""
    key = ("gh", "pr", "list", "--head", ROLLING, "--state", "open", "--json", "number")
    return key, (0, json.dumps([{"number": int(number)}]), "")


def _night(**over):
    """Probe answers for a NO-CHANGE night with the rolling PR open."""
    resp = {
        ("git", "diff", "--name-only"): (0, "", ""),
        ("git", "ls-remote", "--heads", "origin", ROLLING):
            (0, f"{SHA1}\trefs/heads/{ROLLING}\n", ""),
        ("git", "log", "-1", "--format=%B", SHA1): (0, orch.OWNER_MARKER + "\n", ""),
        _pr_list()[0]: _pr_list()[1],
    }
    resp.update(over)
    return resp


def test_no_change_night_still_approves_the_parked_pr(monkeypatch):
    # The regression this handoff exists for: on a no-change night the PR is
    # already open, its runs are parked, and the old flow did nothing at all.
    monkeypatch.setenv("GITHUB_REPOSITORY", REPO)
    monkeypatch.setattr(bot.time, "sleep", lambda seconds: None)
    base = _approval_runner([_listing(_run("1"))])
    base.responses.update(_night())
    assert orch.main([], base) == 0
    assert [c[1][3] for c in _approve_calls(base)] == [
        f"repos/{REPO}/actions/runs/1/approve"]
    assert not [c for c in base.calls if _is_pr_create(c)]


def test_failed_approval_turns_the_whole_nightly_run_red(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", REPO)
    monkeypatch.setattr(bot.time, "sleep", lambda seconds: None)
    r = _approval_runner([_listing(_run("1"))], approve_rc=1,
                         approve_err="HTTP 403: Forbidden")
    r.responses.update(_night())
    assert orch.main([], r) == 1


def test_approve_only_touches_no_git_and_names_only_the_rolling_pr(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", REPO)
    monkeypatch.setattr(bot.time, "sleep", lambda seconds: None)
    r = _approval_runner([_listing(_run("1"))])
    r.responses[_pr_list()[0]] = _pr_list()[1]
    assert orch.main(["--approve-only"], r) == 0
    assert not [c for c in r.calls if c[0] == "git"], "approve-only never touches git"
    for text in r.argv_text():
        assert FOREIGN_DATED_BRANCH not in text and FOREIGN_PR_BRANCH not in text
        assert SHA2 not in text


def test_approve_only_with_no_open_pr_is_a_clean_noop(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", REPO)
    empty = _pr_list_response()[0]
    r = FakeRunner({empty: (0, "[]", "")})
    assert orch.main(["--approve-only"], r) == 0
    assert r.calls == [("gh", _pr_list_response()[0][1:])]


def test_workflow_grants_the_approval_permission():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    text = (root / ".github" / "workflows" /
            "consolidation-ledger-nightly.yml").read_text(encoding="utf-8")
    assert "actions: write" in text, \
        "without `actions: write` the GITHUB_TOKEN cannot approve the parked runs"
    assert "pull-requests: write" in text, "auto-merge needs it"


def test_waits_for_pr_head_to_match_expected_pushed_sha():
    sleeper = _Sleeper()
    stale_view = json.dumps({"headRefOid": STALE,
                             "autoMergeRequest": {"mergeMethod": "SQUASH"}})
    fresh_view = json.dumps({"headRefOid": HEAD,
                             "autoMergeRequest": {"mergeMethod": "SQUASH"}})
    views = iter([stale_view, fresh_view])
    r = FakeRunner({})

    def run(tool, *args):
        key = (tool,) + args
        if key == PR_VIEW:
            r.calls.append((tool, args))
            return (0, next(views, fresh_view), "")
        if key == LISTING:
            r.calls.append((tool, args))
            return (0, _listing(_run("1"), _run("2"),
                                _run("9", sha=STALE, conclusion="success")), "")
        if tool == "gh" and args[:3] == ("api", "-X", "POST"):
            r.calls.append((tool, args))
            return (0, "", "")
        return (0, "", "")

    r.run = run
    res = bot.approve_pending(r, PR, REPO, sleep=sleeper, polls=3, interval=1,
                              expected_head=HEAD)
    assert res.error == "" and res.head_sha == HEAD
    assert res.parked == ("1", "2") and res.approved == ("1", "2")
    assert sleeper.sleeps[0] == 1
    assert bot.report_approval(res) == 0


def test_stale_pr_head_past_wait_window_fails_closed(capsys, monkeypatch):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    sleeper = _Sleeper()
    stale_view = json.dumps({"headRefOid": STALE,
                             "autoMergeRequest": {"mergeMethod": "SQUASH"}})
    r = FakeRunner({PR_VIEW: (0, stale_view, "")})
    res = bot.approve_pending(r, PR, REPO, sleep=sleeper, polls=3, interval=1,
                              expected_head=HEAD)
    assert "stayed at" in res.error and HEAD[:12] in res.error
    assert res.parked == () and _approve_calls(r) == []
    assert sleeper.sleeps == [1, 1]
    assert bot.report_approval(res) == 1
    assert "::error::" in capsys.readouterr().out


def test_orchestrate_passes_pushed_head_to_approval(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", REPO)
    monkeypatch.setattr(bot.time, "sleep", lambda seconds: None)
    stale_view = json.dumps({"headRefOid": STALE,
                             "autoMergeRequest": {"mergeMethod": "SQUASH"}})
    fresh_view = json.dumps({"headRefOid": HEAD,
                             "autoMergeRequest": {"mergeMethod": "SQUASH"}})
    views = iter([stale_view, fresh_view])
    r = FakeRunner({
        ("git", "diff", "--name-only"): (0, orch.LEDGER_REL + "\n", ""),
        ("git", "ls-remote", "--heads", "origin", ROLLING):
            (0, f"{STALE}\trefs/heads/{ROLLING}\n", ""),
        ("git", "log", "-1", "--format=%B", STALE): (0, orch.OWNER_MARKER + "\n", ""),
        _pr_list()[0]: _pr_list()[1],
        ("git", "rev-parse", "HEAD"): (0, HEAD + "\n", ""),
    })
    real_run = r.run

    def run(tool, *args):
        key = (tool,) + args
        if key == PR_VIEW:
            r.calls.append((tool, args))
            return (0, next(views, fresh_view), "")
        if key == LISTING:
            r.calls.append((tool, args))
            return (0, _listing(_run("7")), "")
        if tool == "gh" and args[:3] == ("api", "-X", "POST"):
            r.calls.append((tool, args))
            return (0, "", "")
        return real_run(tool, *args)

    r.run = run
    assert orch.main([], r) == 0
    assert [c[1][3] for c in _approve_calls(r)] == [
        f"repos/{REPO}/actions/runs/7/approve"]
