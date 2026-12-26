"""The site build is the only gate that renders a page, so nothing may skip it.

929dc55 shipped a generated `ERRATA.mdx` whose relative links pointed at files
that are not Docusaurus routes. `npm run test:site` (68/68) and `typecheck` both
passed on that tree; only `npm run build` failed, because `onBrokenLinks: 'throw'`
is the one setting that turns a bad link into an error, and only a build renders
pages far enough to check them.

The pressure to weaken this is real and boring: the `quality` job runs `npm ci`
plus a full build on every PR (~4 min), and the obvious optimisation is
`paths-ignore: ['**/*.mdx', 'docs/**']` on the trigger — which removes exactly
the docs-only changes that need rendering from the only check that can see them.
The second way to lose the gate is quieter: `continue-on-error: true`, or an
`if:` that pins the step to non-PR events. Both leave a green run that never
built anything.

These tests pin the three properties that make the gate real, so the decision to
drop it has to be made in the open instead of in a path filter:

1. no `paths` / `paths-ignore` on any trigger of `.github/workflows/ci.yml`;
2. the build step exists, has no `if:`, and is not `continue-on-error`;
3. the broken-link policy is still `throw` — with `warn` the build runs, reports
   success, and the site ships broken links (a worse failure: it looks green).

A fourth test guards the one path where a generated docs change used to land
*without* the build: the claims/errata regen bot merged its own PR with
`--admin` the moment it opened it, checks pending or absent.
"""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CI_WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"
REGEN_WORKFLOW = ROOT / ".github" / "workflows" / "claims-errata-regen.yml"
DOCUSAURUS_CONFIG = ROOT / "docusaurus.config.mjs"

PATH_FILTER_KEYS = ("paths", "paths-ignore")


def _load_workflow(path):
    """Parse a workflow, tolerating PyYAML's YAML-1.1 reading of `on:` as True."""
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert isinstance(doc, dict), f"{path.name} is not a mapping"
    return doc


def _triggers(doc):
    """Return the trigger mapping, whichever key PyYAML produced for `on:`."""
    for key in ("on", True):
        if key in doc:
            return doc[key]
    raise AssertionError("workflow has no `on:` trigger block")


def _quality_steps(doc):
    jobs = doc.get("jobs") or {}
    assert "quality" in jobs, "ci.yml lost its `quality` job"
    return jobs["quality"].get("steps") or []


def test_no_trigger_path_filter_on_the_ci_workflow():
    """A docs-only change must not be excludable from the build.

    `pull_request` with no filters runs for every PR, docs included — measured on
    PR #1239 (a single JSON data file), whose `quality` job ran "Build site for
    this commit" and passed. Adding a filter here is the regression.
    """
    triggers = _triggers(_load_workflow(CI_WORKFLOW))
    assert isinstance(triggers, dict), "unexpected scalar `on:` in ci.yml"
    offenders = []
    for event, spec in triggers.items():
        if not isinstance(spec, dict):
            continue
        for key in PATH_FILTER_KEYS:
            if key in spec:
                offenders.append(f"{event}.{key}")
    assert not offenders, (
        "ci.yml path-filters its triggers: "
        + ", ".join(offenders)
        + " — the site build would no longer see docs-only changes. "
        "See tests/test_ci_site_build_gate.py for why that is the 929dc55 class."
    )


def test_site_build_step_is_present_and_unconditional():
    """The build must run on every event this workflow fires for."""
    build_steps = [
        step for step in _quality_steps(_load_workflow(CI_WORKFLOW))
        if isinstance(step, dict) and "npm run build" in str(step.get("run", ""))
    ]
    assert build_steps, "ci.yml no longer runs `npm run build` in the quality job"
    for step in build_steps:
        name = step.get("name", "<unnamed>")
        assert not step.get("if"), (
            f"build step {name!r} is conditional (`if:`) — it must run for PRs too"
        )
        assert step.get("continue-on-error") in (None, False), (
            f"build step {name!r} is continue-on-error — a failed build would be green"
        )


def test_broken_links_still_fail_the_build():
    """`throw` is what makes the build a link gate; `warn` makes it a no-op."""
    src = DOCUSAURUS_CONFIG.read_text(encoding="utf-8")
    assert "onBrokenLinks: 'throw'" in src, (
        "docusaurus.config.mjs no longer sets onBrokenLinks: 'throw' — with "
        "'warn' a broken in-site link ships and the build stays green"
    )


def test_regen_bot_waits_for_checks_before_merging():
    """A generated docs change must not be merged before its build has run.

    The regen workflow rewrites ERRATA.mdx / CLAIMS_VERIFIED.md and opens a PR
    from the bot. It used to merge that PR with `--admin` immediately, so the one
    docs change nobody reads line by line landed without the site build ever
    seeing it. The gate is `gh pr checks --watch` before the merge.
    """
    src = REGEN_WORKFLOW.read_text(encoding="utf-8")
    assert "gh pr checks" in src, (
        "claims-errata-regen.yml merges its own PR without waiting for checks"
    )
    checks_at = src.index("gh pr checks")
    merge_at = src.index("gh pr merge")
    assert checks_at < merge_at, (
        "the checks wait must come before `gh pr merge` — otherwise the bot still "
        "lands generated registers before the site build has run"
    )
