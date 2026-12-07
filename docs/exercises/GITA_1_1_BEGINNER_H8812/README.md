# Gītā 1.1 — beginner exercise package (H8812)

_Created: 07-12-2026 · Last updated: 07-12-2026_

_Dr. Mārcis Gasūns_

One beginner exercise on **Bhagavadgītā 1.1** for the January 2027 intake of
«Грамматика санскрита с нуля». The package is deliberately small: one verse
line, one short-answer task, one worked example, one versioned rubric.

**Delivery status: UNSCORED (feedback-only).** Assessed release stays gated on
**H8797** (Knauer B1–B4 cutover / rollback / consumer proof) plus teacher
approval. Until both fire, the exercise is staged through the existing Systema
homework flow and returned with free-form teacher feedback — no grade, no
pass/fail, no rubric score shown to the learner.

## Files

| File | What it is |
|---|---|
| [`EXERCISE_h8812.1.md`](EXERCISE_h8812.1.md) | Learner-facing prompt: Devanagari + IAST, task, source and versions |
| [`WORKED_EXAMPLE_h8812.1.md`](WORKED_EXAMPLE_h8812.1.md) | Teacher answer key / worked example with reasoning |
| [`RUBRIC_h8812.rubric.v1.md`](RUBRIC_h8812.rubric.v1.md) | Versioned rubric (C1–C5), unscored feedback mapping, assessed gate |
| [`RECEIPT.md`](RECEIPT.md) | Staging evidence: Systema test, eligible/ineligible controls, source pins, risks |

## Revision pins

- Exercise revision: `h8812.1`
- Rubric version: `h8812.rubric.v1`
- Dictionary data version: `0.1.0-dev` (kosha)
- Source pages: [`w/_44armakzetra.html`](https://samskrtam.ru/w/_44armakzetra.html),
  [`w/kurukzetra.html`](https://samskrtam.ru/w/kurukzetra.html)
- Delivery rehearsal: `tests/Feature/JanuaryBeginnerGitaExerciseStagingTest.php`
  in the Systema-Sanscriticum worktree, branch `h8812-gita-staging`

Both revision strings ride inside the prompt text the learner receives, so a
submitted attempt is always tied to the exercise and rubric versions it saw.

## Scope boundary

- Intermediate Lab stays a separate programme — not touched here.
- No production database write: the staging walkthrough is a Laravel feature
  test with synthetic fixtures.
- No learner-identifying data leaves the machine; the receipt carries counts and
  verdicts only.
