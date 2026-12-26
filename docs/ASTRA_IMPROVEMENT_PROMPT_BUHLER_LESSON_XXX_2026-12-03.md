# Prompt for Astra — propose improvements to the Bühler Lesson XXX concordance work

_Created: 03-12-2026 · Audience: Astra (Astral, `astral-sh`) reading the **public** repo_

## What Astra can actually read

Astra can only open **public** GitHub URLs. This repo is public
(`gasyoun/SanskritGrammar`), so these all resolve for it:

| What | URL |
|---|---|
| Repo root | https://github.com/gasyoun/SanskritGrammar |
| Claims register (the core artifact) | https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims.yml |
| Errata register | https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/errata.yml |
| Claims builder (verdict logic + SUTRA-FAIL gate) | https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_claims.py |
| Errata builder | https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_errata.py |
| Rendered claims page | https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/CLAIMS_VERIFIED.md |
| Rendered errata page | https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/ERRATA.mdx |
| Concordance plan | https://github.com/gasyoun/SanskritGrammar/tree/main/docs/BUHLER_LESSON_CONCORDANCE_PLAN_2026 |
| Tests for both builders | https://github.com/gasyoun/SanskritGrammar/blob/main/tests/test_build_claims.py and `tests/test_build_errata.py` |
| Repo conventions for agents | https://github.com/gasyoun/SanskritGrammar/blob/main/AGENTS.md |
| Existing prompt-style precedent | https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/concordance_witness_agent_prompt_RU.md |

**Important caveat to put in front of Astra:** the newest work (the two-frame
Pāṇini/Whitney discipline, the six newly anchored flagged claims, the decisions
doc `docs/DECISIONS_BUHLER_LESSON_FIRST_2026-12-02/`) was **not yet on `main`** when
this prompt was written — it sat on the branch `rugram-root-url` and returned 404 on
`main`. It is committed on that branch. So: **give Astra the branch URL, not `main`**,
otherwise it reviews the pre-correction state:

    https://github.com/gasyoun/SanskritGrammar/blob/rugram-root-url/BuhlerLeitfaden_1923/claims.yml

Once the branch is merged to `main`, the `main` URLs in the table below become the
right ones and the caveat can be deleted.

---

## The prompt (copy from here down)

> You are reviewing a **digital-humanities grammar-verification project** — not a
> software library. Read the files before proposing anything; do not pattern-match
> on filenames.
>
> **What the project is.** `gasyoun/SanskritGrammar` publishes electronic editions
> of Sanskrit grammars (Bühler 1923, Kochergina 1998, Whitney 1889, Zalizniak) and
> verifies the grammatical assertions they make against two independent authorities:
> the **Aṣṭādhyāyī of Pāṇini** (via a local sūtra graph) and **usage frequency**
> (via DCS corpus counts). The artifact under review is `BuhlerLeitfaden_1923/`,
> specifically the claims register `claims.yml` (406 entries) and the errata
> register `errata.yml`.
>
> **The one rule you must not break.** Pāṇini and Whitney answer **different
> questions and must never be ranked**:
> - Pāṇini is **generative**: is the form derivable, and by which sūtra? The sūtra
>   order *is* the argument (anuvṛtti, adhikāra, paribhāṣā).
> - Whitney is **distributional**: how often is the licensed form actually used?
>
> A Whitney §-number cannot overturn a derivation; a sūtra cannot settle a
> frequency question. A claim can be TRUE in one frame and MISLEADING in the other.
> Never average them, never say one "outranks" the other. If you propose a change
> that ranks them, it is wrong by construction.
>
> **What "improvement" means here.** Not refactoring for elegance. A good
> proposal does one of these:
> 1. **Finds a claim whose verdict is wrong or unsupported** — especially a
>    flagged claim (`verdict_fact` in OVERSTATED/FALSE/UNTESTABLE, or
>    `verdict_pedagogy` set) that is graded in the *wrong frame*: a frequency
>    question graded by a sūtra, or a derivability question graded by a §-number.
> 2. **Finds a sūtra citation that exists but is semantically wrong.** The
>    `SUTRA-FAIL` gate only checks that a cited sūtra exists in the graph, not
>    that it says what the `ref:` claims it says. This is the highest-value class
>    of bug in the repo and the gate cannot catch it.
> 3. **Finds a gap in the test suite** that would let such a bug land.
>
> **What is already known — do not re-propose.** These are in flight on a branch:
> - the two-frame discipline itself (already implemented in `build_claims.py` /
>   `build_errata.py` docstrings and rendered notes);
> - ten flagged claims deliberately left without a sūtra because they are
>   frequency/pedagogy questions (HB-2, 57, 58, 100, 150, 158, 268, 400, 402, 403);
> - `corpus_layer` for Lesson XXX is blocked on a missing local `dcs_full.sqlite`.
>
> **Deliverable.** Propose **at most 6** improvements, ranked by
> (a) risk of a wrong verdict reaching a reader, then (b) effort. For each:
>
> ```
> N. <one-line title>
>    File: <path:line if visible on GitHub>
>    Problem: <what is wrong, in ≤3 sentences>
>    Frame: generative | distributional | neither  (which frame the fix lives in)
>    Fix: <concrete change — quote the current text and the proposed text>
>    Evidence: <sūtra number / § / corpus number that supports you, and say
>               whether you VERIFIED it in the repo or are quoting from memory>
>    Risk if unaddressed: <what a reader would wrongly learn>
> ```
>
> Be explicit about the **Evidence** line: mark anything you did not actually
> check against the repo as `[unverified — from memory]`. An honest unverified
> proposal is useful; a confident wrong sūtra number is worse than silence.
> Do **not** propose changes to files you could not open (they may have moved).
