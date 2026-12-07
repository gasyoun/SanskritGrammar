# Gītā 1.1 — beginner exercise package (H8812)

_Created: 06-12-2026 · Last updated: 07-12-2026_

_Dr. Mārcis Gasūns_

One beginner exercise on **Bhagavadgītā 1.1** for the January 2027 intake of
«Грамматика санскрита с нуля». Machine-readable contract first, human-readable
rendering second; one source of truth per field.

**Delivery status: UNSCORED (feedback-only).** Assessed release stays gated on
**H8797** (Knauer B1–B4 cutover / rollback / consumer proof) plus teacher
approval. Until both fire, the exercise runs through the existing Systema
homework flow with free-form teacher feedback — no grade, no pass/fail, no
rubric score shown to the learner.

## Files

| File | What it is |
|---|---|
| [`exercise.yml`](exercise.yml) | Exercise contract: passage (Devanagari/IAST), gloss, prompt, short answer key, accepted alternatives, source ids, revision `h8812.1` |
| [`rubric_v1.yml`](rubric_v1.yml) | Versioned rubric `h8812.rubric.v1`: criteria C1–C5, partial credit, unscored mode, teacher owner |
| [`worked_example.md`](worked_example.md) | Teacher answer key / worked example with reasoning |
| [`unscored_fallback.md`](unscored_fallback.md) | How to run the lesson without scoring while the gate is closed |
| [`manifest.json`](manifest.json) | Package manifest: intake, pins (kosha data `0.1.0-dev`, textbook locus, Systema consumer pin), status |
| [`RECEIPT.md`](RECEIPT.md) | Staging evidence: Systema test, eligible/ineligible controls, source pins, risks, next trigger |

## Revision pins

- Exercise revision: `h8812.1`
- Rubric version: `h8812.rubric.v1`
- Dictionary data version: `0.1.0-dev` (kosha)
- Source pages: kosha `w/_44armakzetra.html`, `w/kurukzetra.html`
  (see [`manifest.json`](manifest.json) pins for verified URLs and bytes)
- Delivery rehearsal: `tests/Feature/JanuaryBeginnerGitaExerciseStagingTest.php`
  in Systema-Sanscriticum, branch `h8812-gita-staging`,
  PR <https://github.com/gasyoun/Systema-Sanscriticum/pull/4698>

Both revision strings ride inside the prompt text the learner receives, so a
submitted attempt is always tied to the exercise and rubric versions it saw.

## Why not the grammar_lab schema

The `data/grammar_lab/schemas/exercise.schema.json` `cluster` vocabulary covers
verbal/morphophonological topics (alternation, root-type, grade, attestation,
homonymy, tense-stem); nominal declension has no cluster there. The package
therefore carries its own minimal contract (`exercise.yml` + `rubric_v1.yml`)
instead of bending the existing catalogue. See the `notes` field of
`exercise.yml`.

## Scope boundary

- Intermediate Lab stays a separate programme — not touched here.
- No production database write: the staging walkthrough is a Laravel feature
  test with synthetic fixtures.
- No learner-identifying data leaves the machine; the receipt carries counts and
  verdicts only.

## 7. Post-lesson summary template (no names)

The teacher records only the typical error class for the group summary — never a
student name, phone, handle or answer text.

```text
Дата: <ДД-ММ-ГГГГ> · Группа: январь-2027 · Задание: БхГ 1.1, ревизия h8812.1
Режим: без оценки (unscored fallback)
Типичная ошибка: <C1 падеж | C2 род/основа | C3 словарная форма | C4 перенос | C5 источник>
Комментарий: <1–2 строки, без имён>
```
