# Package `GITA_1_1_BEGINNER_H8812` — beginner exercise, Bhagavadgītā 1.1 (locative singular)

_Created: 07-12-2026 · Last updated: 07-12-2026_

_к.ф.н. М.Ю. Гасунс_

One teacher-reviewable beginner exercise for the January 2027 intake
«Грамматика санскрита с нуля» (start 16-01-2027, 09:00 Europe/Moscow), built on
Q121–Q140 of the [SanskritGrammar portfolio decisions](https://github.com/gasyoun/Uprava/blob/main/docs/PORTFOLIO_REVIEW_GRAMMAR_2026-12-02.md)
and the [December package § SanskritGrammar January beginner loop](https://github.com/gasyoun/Uprava/blob/main/docs/IMPLEMENTATION_PORTFOLIO_DECEMBER_2026.md#sanskritgrammar-january-beginner-loop).
Companion receipt: [RECEIPT_JANUARY_2027_BHG_1_1_BEGINNER_07-12-2026](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/RECEIPT_JANUARY_2027_BHG_1_1_BEGINNER_07-12-2026.md).

**Status: prepared, not delivered, not assessed.** The assessed path stays closed until the
H8797 Knauer cutover/rollback/consumer receipt passes **and** the teacher approves objective,
accepted alternatives, common errors and citation (Q123, Q131, Q133). The unscored
teacher-led variant is ready today and is the agreed January fallback (Q134).

## Files

| File | Answers | Reader |
|---|---|---|
| [`exercise.yml`](exercise.yml) | What exactly is asked, in Devanāgarī and IAST, with the answer key, accepted alternatives and common errors | teacher, then learner |
| [`rubric_v1.yml`](rubric_v1.yml) | How a short answer is scored, 5 points, partial credit, never-penalised cases | teacher |
| [`worked_example.md`](worked_example.md) | What a full-mark answer looks like, and what to do with typical beginner answers | teacher (shown after submission) |
| [`unscored_fallback.md`](unscored_fallback.md) | How to run the same lesson with no marks while the assessed gate is held | teacher |
| [`manifest.json`](manifest.json) | Machine pins (lexical data version, word pages, textbook locus, Systema consumer), gate state | tooling, reviewer |
| [`systema_staging.md`](systema_staging.md) | Which Systema homework-flow checks prove eligible delivery and the ineligible control | reviewer, teacher |

## The task in one sentence

Read the first half of BhG 1.1, then say in 3–5 sentences what case and number
*dharmakṣetre* is in, what stem type and gender it has and how you know, why
*kurukṣetre* ends the same way, and which version of the source you used.

Lesson target: **locative (saptamī) singular of an a-stem neuter** — the first nominal
declension of Кочергина, Занятие IX (locative functions: line 1645 of
`KocherginaUchebnik_1998/Kochergina_unicode.mdx`; glossary `kṣetra *n* - поле`, line 1130).

## Versions

- Exercise revision **`h8812.1`**
- Rubric revision **`h8812.rubric.v1`**
- Both revisions ride inside the homework prompt the learner receives, so an attempt is tied
  to the version delivered (Q132); a rubric change means a new revision and an explicit
  revised ruling for affected attempts (Q128).
- Package contract check: `python tools/check_exercise_package.py docs/exercises/GITA_1_1_BEGINNER_H8812 --selftest`
  (positive control + five negative controls; see the receipt §3).

## Source

- Passage: **Bhagavadgītā 1.1**. Text cross-checked against the kosha reading pack `gita-1`
  (built 2026-07-13, `data-version 0.1.0-dev`) and the H8811 Friday exercise.
- Lexical pins: `kosha-data-version:0.1.0-dev`, word pages `w/_44armakzetra.html` and
  `w/kurukzetra.html` (200 on 06-12-2026, H8811 receipt §3).
- Textbook authority: Кочергина, `KocherginaUchebnik_1998/Kochergina_unicode.mdx`
  (sha256 `fb2d9ea7…c400`), glossary line 1130, Занятие IX.
- The same passage feeds the Friday Kosha pilot exercise (H8811); the two exercises differ in
  level, prompt and cohort, and share only the source.

## What is deliberately absent

- No branded-host lookup in the required task (Q126): the live lookup is optional, and the
  exercise is answerable from the printed passage plus the course textbook.
- No learner records here: answers and reviews live in Systema (Q124, Q129); only a
  de-identified error summary is registered against the exercise revision after a lesson.
- No scoring of any real learner has happened; the fallback is unscored until the gate opens.

## Rejected approaches

- **Reusing the H8811 Friday exercise as-is** — rejected: its target form is the finite verb
  *akurvata* (3 pl. imperfect ātmanepada), which is not a beginner topic for the January
  cohort; a from-zero group needs a nominal case, and the same passage supplies one.
- **A Grammar Lab schema exercise** — rejected: the `data/grammar_lab/schemas/exercise.schema.json`
  `cluster` vocabulary covers verbal/morphonological topics only (alternation, root-type,
  grade, attestation, homonymy, tense-stem); nominal declension has no cluster there, so this
  package carries its own minimal contract instead of bending the Lab catalogue.
