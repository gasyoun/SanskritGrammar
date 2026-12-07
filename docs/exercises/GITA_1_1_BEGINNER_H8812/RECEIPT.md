# Receipt · January beginner Gītā 1.1 exercise (H8812)

_Created: 07-12-2026 · Last updated: 07-12-2026_

_Dr. Mārcis Gasūns_

Evidence for the H8812 package: the exercise, the staging walkthrough on the
existing Systema homework flow, and the gate that keeps assessed release closed.

## Scope

- One beginner exercise around **Bhagavadgītā 1.1** (Devanagari/IAST, short
  answer, worked example, source, versioned rubric).
- Delivered through the **existing Systema homework flow** — no new controller,
  model or route.
- Staged with **one eligible and one ineligible synthetic account**. Nothing
  learner-identifying leaves the machine.
- **Intermediate Lab not touched** — separate programme.

## Prior art and consolidation

A richer machine-readable draft of the same exercise already existed on the
remote branch `h8812-gita-beginner-feedback` (commit `c8e1e4e`, «Gita 1.1
beginner homework package draft (prepared, assessed gate held)»), with
`exercise.yml` / `manifest.json` / `rubric_v1.yml` / `worked_example.md` /
`unscored_fallback.md` and verified pins. That draft is adopted here as the
canonical package, file for file. A short Markdown rendering of the exercise
written in parallel was removed rather than shipped as a second source of truth;
this receipt and the README are the only new prose. The prior branch's unrelated
stale-base diffs (hooks/workflows) were **not** carried over.

## Revision and source pins

| Pin | Value |
|---|---|
| Exercise revision | `h8812.1` |
| Rubric version | `h8812.rubric.v1` |
| Dictionary data version | `0.1.0-dev` (kosha) |
| dharmakṣetra source | <https://samskrtam.ru/w/_44armakzetra.html> |
| kurukṣetra source | <https://samskrtam.ru/w/kurukzetra.html> |
| kosha commit inspected | `6568e3ddb258c15618c2f9a421760a9864549879` (2026-12-06) |
| Systema rehearsal base | `4bf7d6c8` (origin/main at branch point) |
| Systema worktree | `~/Documents/GitHub-worktrees/Systema-Sanscriticum/systema-h8812-staging` |
| Systema branch | `h8812-gita-staging` |
| Systema PR | <https://github.com/gasyoun/Systema-Sanscriticum/pull/4698> |
| SanskritGrammar PR | this branch's PR (content package) |

Source entries read from the local kosha pages:

- `w/_44armakzetra.html` — «dharma—kṣetra n. ‘law-field’ = kuru-kṣetra, q.v.,
  Bhag. i, 1», data-version `0.1.0-dev`;
- `w/kurukzetra.html` — «kuru—kṣetra n. ‘the field of the Kurus’, N. of an
  extensive plain near Delhi …», data-version `0.1.0-dev`.

## Staging walkthrough (positive control)

`tests/Feature/JanuaryBeginnerGitaExerciseStagingTest.php` in the Systema
worktree, synthetic fixtures only:

```bash
vendor/bin/phpunit --filter JanuaryBeginnerGitaExerciseStagingTest
```

Environment: PHP **8.6.0**, PHPUnit **11.5.56**. Result:

```
... 3 / 3 (100%)
OK, but there were issues!
Tests: 3, Assertions: 19 — 0 failures
```

What the three tests establish:

1. **Eligible learner (positive):** a user with a paid `block_1` payment opens
   the January lesson, sees the prompt carrying both revision strings
   (`h8812.1`, `h8812.rubric.v1`), submits the short answer, receives teacher
   feedback with reasoning under the rubric, then an accepted close. Mail is
   queued to the learner.
2. **Ineligible account (negative):** a user with no payment and no lesson grant
   is refused (HTTP 403) and no `homework_submissions` row is created.
3. **Closed window (negative):** a paid learner cannot submit once
   `homework_closed_at` is set (404), and no row is created.

## Unscored fallback

Default delivery is **feedback-only**: the teacher walks C1–C5 of
`h8812.rubric.v1` and writes what to improve, but no score, no pass/fail and no
rubric display reaches the learner.

**Assessed release remains gated on:**

- H8797 — Knauer B1–B4 cutover / rollback / consumer proof. Status at receipt
  time: **🟡 queued** in the handoff registry;
- teacher approval of the exercise text and rubric.

Neither condition is met, so this package ships unscored by design. The rubric
file states the same gate in normative form.

## Independent check

The delivery rehearsal is a different-family artefact from the exercise package:
the package is a YAML/JSON contract plus Markdown rendering in SanskritGrammar,
the check is an executable Laravel feature test in Systema. The test fails if the
prompt loses the revision strings, if the ineligible account gains access, or if
the closed-window guard regresses. The two PRs are opened separately so each
repo's owner reviews its own surface: Systema #4698 (delivery) and this
SanskritGrammar PR (content).

A distinct-model verifier (GLM-5.3-Flash, not the DeepSeek executor) read the
whole package and the test file read-only and returned **PASS** on five
dimensions: Sanskrit correctness, rubric coherence, gate logic, test quality and
cross-file consistency. Two of its non-blocking findings were fixed before close:
the grammar_lab schema pointer now names `topic.schema.json` (where the `cluster`
enum actually lives), and the Systema test now asserts the revision strings on
the rendered lesson page, not only on the fixture (15 → 19 assertions). The
remaining C2 pass/fail tightening is deferred to teacher approval and will bump
the rubric version.

## Risks and rollback

- **H8797 not closed** — assessed scoring impossible; unscored fallback is in
  place. No workaround.
- **Teacher approval pending** — text may still change; changing either exercise
  or rubric text requires bumping `h8812.1` / `h8812.rubric.v1` so attempts stay
  tied to the version received.
- **Rollback:** delete `docs/exercises/GITA_1_1_BEGINNER_H8812/` (content only)
  and revert the Systema test commit. No schema, config or data migration.

## Next review trigger

Re-open this receipt when either:

1. H8797 closes with cutover/rollback/consumer proof, or
2. the course teacher approves the text and rubric.

Then add the teacher approval record, flip the rubric to scored mode and stage
one assessed attempt before the January 2027 intake starts.
