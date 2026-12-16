# SanskritGrammar OxAlpha code-review roadmap

_Created: 29-08-2026 · Last updated: 16-12-2026_

> **Truth-pass 16-12-2026.** The ten-slice review and future gate design landed. The gate was not enabled by this review. Evidence: [#889](https://github.com/gasyoun/SanskritGrammar/pull/889).

Original review plan (H3550): SanskritGrammar 30-day risk-ranked code review and future independent review gate.

## Wave 0

Install canonical GitHub adapter and labels in a setup-only green PR, and mint the plan family this roadmap belongs to (the batch layer never landed it for this repo).

## Wave 1

Rank fixed-window merged PRs, retain at most ten executable-risk slices, run independent Standards and Spec passes, and publish an evidence ledger without merging axes.

## Wave 2

Reproduce candidates and merge only minimal regression-tested P0/P1 repairs.

## Wave 3

Design executable-path OxAlpha status review, extra human approval for sensitive paths, failure policy, rollout, observability, and rollback. Do not activate it.

## Non-goals

No P2/P3 fixes, deployment, generated-data rewrite, workflow activation, or protection mutation.

_Dr. Mārcis Gasūns_
