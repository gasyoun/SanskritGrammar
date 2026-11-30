# Roadmap — Russian–Sanskrit contrastive grammar (2026–2027)

_Created: 30-11-2026 · Last updated: 30-11-2026_

## Purpose and release boundary

Build a source-grounded Russian–Sanskrit contrastive grammar, organized by atomic linguistic categories rather than by book. Sandhi is the first domain. Later domains may reuse the data and review model for nominal and verbal morphology, word formation, and syntax.

The first public release is reviewed contrastive data with generated category pages. It starts with one atomic leaf category and expands only after the complete pilot passes review and reproducibility gates. Learner-facing products, Grammar Lab exports, and papers are downstream work; they are not deliverables of the first release.

The contrastive package landed in SanskritGrammar in H8722 / PR #1217. The repository-root contrastive tests and CI evidence landed in [PR #1223](https://github.com/gasyoun/SanskritGrammar/pull/1223), merged 30-11-2026. C-01's test-discovery and CI condition is met; **Phase 0 remains open** for its other acceptance gates.

## Current state (snapshot: 30-11-2026)

| Asset | Current state |
|---|---|
| Categories | 73 categories, including sandhi leaf categories and Russian-only categories |
| Loci | 1,828 rows; all remain `draft` |
| Relations | 70 rows: 22 judged, 48 `tbd` |
| Terms | 152 rows; Russian labels are not yet populated |
| Roots and root lists | 46 root rows and 184 list rows |
| Corpus evidence | 78 dated DCS probe rows; probes are samples, not verdicts; no examples file |
| Validation | The repository-root suite includes `tests/test_contrastive.py`; the required CI gate passed on PR #1223 |
| Sandhi fence | Grammar Lab sandhi remains fenced; no fence patch is applied |

Counts are an inventory, not a quality claim. Refresh them when the data inventory changes; never infer reviewed or accepted status from row counts.

## Decisions that govern all phases

### Comparison and evidence

- Compare **primary grammars in pairs**. A category summary is derived from those pairwise comparisons; do not collapse disagreement into a language-level verdict.
- State a shared basis of comparison before judging a pair. Record the source form, meaning or function, paradigmatic position, and relevant limits or variation on both sides. Keep the starting basis stable across pairs within a category; distinguish central from peripheral values where the sources do so. If the sources do not support a commensurable basis, keep the pair open as incommensurable and do not infer a category verdict from it. Pilot this procedure in Phase 1 and refine it before scaling. This operationalizes Yartseva's methodological discussion (1981, pp. 29, 54–55, 85).
- Use primary sources for comparison units. Commentaries and translations may explain Panini but are supporting evidence, not independent grammar sources.
- Keep normative statements separate from corpus usage. Label a grammar-to-grammar comparison as normative. Make a usage claim only after its own evidence gate passes.
- Do not claim Russian speech behavior from an orthographic grammar or corpus. Require appropriate phonetic or spoken evidence.
- Make corpus verdicts claim-specific and stratified, with the sampling frame, exclusions, reconstruction status, and denominator recorded. There is no global hit-rate threshold.
- Treat DCS probe rows as dated exploratory samples. Keep DCS refresh outside the deterministic rebuild; run it only as a separate, explicit evidence refresh.

### Data model

- Give every data entity a stable semantic ID. Migrate positional IDs and all references together; preserve a checked crosswalk from old IDs.
- Store relations at leaf categories. Generate parent summaries from child relations; do not hand-maintain parent verdicts.
- Compare each Russian–Sanskrit primary-source pair separately, then generate the category roll-up.
- Keep variation as a controlled dimension independent of `layer` and `rule_status`: `layer` describes historical/traditional scope, `rule_status` describes how a source presents its statement, and variation records alternatives such as norm or optionality.
- Reuse root identity through the existing morphoclass crosswalk. Use that crosswalk for identity and context only; keep sandhi-final classes distinct from morphology classes.
- Preserve source-specific disagreement, uncertainty, and unresolved questions. No generated summary may promote a draft or open question to a finding.

### Reproducibility and rights

- Run deterministic builders from the SanskritGrammar repository root with explicit input and output paths. CI must fail on pinned-source revision drift.
- Pin only external inputs consumed by a builder. Pin the small Panini sutra-ID snapshot used by CI; do not vendor full sutra texts. Pin Vidyut only when a root task actually consumes it.
- Keep source text and annotations distinct. Record the known AG-80 authorization and the absence of an attached public licence document; record the unresolved Zalizniak rights status. Document facts and gaps without treating uncertainty alone as a stop condition.
- Keep Grammar Lab sandhi fenced throughout this roadmap. The contrastive pilot and its category pages are independent of that fence.

## Phases and acceptance gates

Effort is indicative: S = one session, M = two to four sessions, L = five or more. Every phase produces reviewable artifacts; an item is complete only when its acceptance condition is evidenced.

### Phase 0 — Make the landed package safely executable

| ID | Work | Acceptance |
|---|---|---|
| C-01 | Keep the H8722 package; ensure its test is discovered by repository-root pytest and pass the repository root and `kontragram/data/contrastive` explicitly to the validator. | Met by the repository-root contrastive test suite and required CI run in [PR #1223](https://github.com/gasyoun/SanskritGrammar/pull/1223). Phase 0 remains open until its other gates pass. |
| C-02 | Preserve the Grammar Lab sandhi fence. Remove the proposed fence patch from the roadmap; do not alter Grammar Lab policy as part of this project. | Grammar Lab behavior and tests remain unchanged; contrastive builders operate independently. |
| C-03 | Make validation CI-safe using the repository root and a small pinned Panini ID snapshot. Validate source references and fail on missing or unexpected IDs; never skip the Panini check silently. | CI validates categories, loci, repository source references, and the pinned ID snapshot with actionable failures. |
| C-04 | Pin the revisions of the external repositories actually consumed by deterministic builders, including the Ashtadhyayi sources. Refuse drift until a reviewed pin update is made. | Rebuild inputs are immutable and recorded beside the data; a changed revision fails clearly. No unused dependency is pinned. |
| C-05 | Record the package landing, test discovery fix, and validation commands in the repository's documented change process. | Changelog and applicable command documentation point to the root invocation and the CI gate. Do not claim C-01 complete before CI evidence exists. |
| C-06 | Record rights facts and gaps for each source and distinguish source text from original annotations. | AG-80 authorization and missing public licence document are both stated; Zalizniak uncertainty is recorded. No rights status is guessed. |
| C-07 | Provide one deterministic repository-root rebuild/check entry point for checked-in data. Keep DCS probing out of it. | A clean rerun produces no diff; the separate dated DCS refresh is opt-in and reports its input revision, date, seed, and strata. |

**Phase 0 exit gate:** root CI collects and passes the contrastive validator test; pinned-source validation is fail-closed; deterministic rebuild is clean; the Grammar Lab fence is unchanged; rights facts and gaps are documented. A local passing command alone does not close the gate.

### Phase 1 — Complete one vertical pilot: `SANDHI.stop.devoicing_before_surd`

| ID | Work | Acceptance |
|---|---|---|
| P-01 | Resolve the atomic category against the primary grammars: AG-80 §29, Whitney §159, Panini 8.4.55, and Zalizniak 1978 §43.1. Verify locators against the checked source files. | The category has verified source loci, with commentary used only to interpret the Panini rule. The missing Zalizniak locus is added if source verification confirms it. |
| P-02 | Record the three pairwise comparisons (AG-80 × Whitney, AG-80 × Panini, and AG-80 × Zalizniak 1978) in a separate pilot comparison ledger; keep `relations.tsv` for category-level summaries. Define one stable basis tuple for the pilot—environment, operation, outcome—and use it for all three pairs. For each source, record its formal realization, meaning or function, paradigmatic position, limits or variation, and mapping to the tuple as match, mismatch, or uncertain. Keep unresolved judgments explicit. | Each pair has source loci, its own status, rationale, and review trail. Any pair for which no commensurable basis can be established is explicitly open/incommensurable and excluded from a category verdict. No pair is inferred from another pair. The ledger cites Yartseva (1981, pp. 29, 54–55, 85) for the method; the source loci support the grammatical claims. |
| P-03 | Apply stable semantic IDs and the leaf-only relation model to the pilot; retain an old-ID crosswalk. Keep source variation separate from historical layer and statement type. | IDs survive a reorder/rebuild; all cross-references resolve; parent summaries are generated from the leaf. |
| P-04 | Separate the normative comparison from empirical usage evidence. Do not make a Russian speech claim without phonetic evidence. | The pilot page labels the normative scope and states whether a separate usage gate is open, passed, or unsupported. |
| P-05 | Build the generated category page and conduct a full independent review of the pilot data, citations, and summary. | Page renders from the reviewed data; review issues are resolved or visibly retained as open; no learner-facing output is implied. |

**Pilot release gate:** all P-01–P-05 acceptance conditions pass; the pilot has no unresolved citation or identity errors; review signs off on the complete vertical slice. An uncertain comparison may remain published as uncertain if it is explicitly labeled.

### Phase 2 — Scale the sandhi data and category pages

- Complete the remaining sandhi leaves in bounded batches, preserving source-level distinctions and the pilot's data contract.
- Use the root crosswalk only for identity; maintain the separate j-final and h-final sandhi classes and their source-specific assignments.
- Generate parent/category summaries from reviewed leaves. Never hand-author aggregate verdicts.
- Run full independent review on the pilot and stratified review on later batches, covering source traditions, uncertainty markers, relation types, and evidence types.
- Release reviewed data and generated category pages in increments. Every increment must satisfy the same validation, provenance, rights-record, and review gates as the pilot.

**Exit gate:** every released leaf has applicable source coverage or an explicit reason for absence, pairwise relations or explicit open status, stable IDs, resolved references, and a generated page with review status visible. Unreviewed leaves remain clearly marked draft and are not presented as findings.

### Phase 3 — Add claim-specific corpus evidence

- Design a sampling protocol for each usage claim before probing: define population, strata, sample unit, exclusions, reconstruction handling, and stopping rule.
- Keep DCS reconstruction status visible per relevant stratum; report results separately for reconstructed and non-reconstructed material.
- Treat current DCS probes as exploration only. Do not convert probe counts into confirmation or refutation.
- Add Russian spoken/phonetic evidence only when an appropriate source and its rights are established.
- Add examples only with traceable source references; examples are not a substitute for a usage protocol.

**Exit gate:** every published usage verdict is tied to its own protocol and evidence record, with denominators and limits. If the evidence cannot support a verdict, publish it as inconclusive or leave the gate open.

### Phase 4 — Extend the comparative grammar

Proceed to nominal morphology after the sandhi model is stable; do not rebuild the separate morphoclass comparison.

1. Nominal morphology: cases, number, gender, and stem classes across Whitney, Zalizniak, Panini, and AG-80.
2. Verbal morphology and non-finite forms, keeping root-class evidence linked but distinct.
3. Word formation, including junction processes linked back to sandhi.
4. Syntax and particles, where Whitney coverage is limited and additional primary grammars may be needed.

Each domain starts with one atomic category and passes through the same vertical-slice, review, and publication gates before expansion.

### Phase 5 — Governed downstream outputs

These outputs follow reviewed data releases and require their own acceptance criteria:

- Grammar Lab export only for accepted rows and only after a separate decision lifts the existing sandhi fence.
- Learner error taxonomy only after a teacher reviews the mapped relations; no learner-effectiveness claim without learner evidence.
- Articles or papers only after claim-level evidence, source review, and publication review.
- An open dataset only for original annotations and permitted metadata, with an explicit dataset licence; source texts are excluded unless separately cleared.

## Release and change control

- The first release contains reviewed data and generated category pages for the pilot leaf. It does not include learner products, Grammar Lab output, or papers.
- Every release records the source revisions, schema/data revision, validation result, review state, and any open limitations.
- Changes to source pins, IDs, schema, or verdict rules require an explicit migration or decision record and a clean rebuild.
- Register the canonical dataset and its downstream consumers in the owning repository registries when the dataset is actually published; do not register planned outputs as released assets.

## Known uncertainties to carry forward

- The current category has an open question on Whitney §159 and an open relation judgment; neither is resolved by this roadmap.
- Confirm Zalizniak 1978 §43.1 against the source before treating it as an established locus.
- AG-80 authorization is recorded, but a public licence document is not attached; Zalizniak rights remain unresolved.
- DCS `Unsandhied` is partly reconstructed and current probes do not distinguish all vowel-junction phenomena.
- Panini sutra-to-category mapping is interpretive; commentary may support interpretation but does not become an independent primary comparison row.

## Method reference

- Ярцева В. Н. *Контрастивная грамматика*. Москва: Наука, 1981. Relevant discussion: pp. 29, 54–55, 85. [Full text (PDF)](https://www.booksite.ru/fulltext/kontrgram/text.pdf).

_Dr. Mārcis Gasūns_
