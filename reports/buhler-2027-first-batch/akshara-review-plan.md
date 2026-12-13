# Russian dictionary review for Bühler XVIII and XXX

12 December 2026 · local only

The [manifest](akshara_verified.json) records 11 exact matches and one PWG cross-reference. The August response bodies are unavailable for comparison.

## 1. Reproduce without model calls

Use the UTF-8 snapshots in ~/.cache/buhler-akshara/canonical. Each manifest URL corresponds to its case-sensitive head plus .html (kf, kar, Sru, tap, dfS). Keep raw pages and verified_ru.json outside Git. Check source hashes before regeneration. Preserve changed snapshots as new revisions.

From the repository root with Beautiful Soup, pytest and the existing sibling checkouts, run

    python -m pytest -q scripts/test_recover_buhler_akshara.py
    python scripts/recover_buhler_akshara.py
    python scripts/build_buhler_2027_first_batch.py

Require 12 unique keys, one loaded translation panel per selected dictionary and head, matching page and text hashes, six links per lesson and unchanged reports.

## 2. DeepSeek Flash proposes readings

Codex prepares four short evidence packets, one per root. Use lesson excerpts, source references and locally prepared glosses. Keep restricted bodies out of prompts. Request one row per dictionary with head, homonym, sense candidate, supporting phrase, rejected alternative and uncertainty. Cache by evidence hash.

| Lesson | Root | Test |
|---|---|---|
| XVIII | kṛ | PWG kar I names kṛ. Mark the cross-reference and leave the isolated causative provisional. |
| XVIII | śru | Contrast Apte I and II without supplying a missing object. |
| XXX | tap | Compare tapas taptum with heating senses. Record the construction separately. |
| XXX | dṛś | Retain nominal PWG as a contrast. Require verbal evidence for draṣṭum. |

## 3. Independent verification

Reserve two fresh Flash calls for disputed items with proposed answers hidden. Limit each of the six calls to 2,000 input and 500 output tokens. Count retries within the 15,000-token ceiling. Log actual usage, cache hits and provider charges where available. Stop at the ceiling.

Codex checks decisions against saved originals. Count direct matches, cross-references, relevant verbal evidence and resolved contextual senses separately. Require a disposition for each row, including negative evidence. Leave unresolved cases visible. No additional lessons, publication or paid escalation.

[Execution specification](execution-spec.md) · [Reviewed Russian readings and coverage](akshara-review-ru.md)
