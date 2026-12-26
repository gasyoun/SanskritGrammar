# Roadmap — Russian–Sanskrit contrastive grammar (2026–2027)

_Created: 30-11-2026 · Last updated: 05-12-2026_

## Purpose and release boundary

Build a source-grounded Russian–Sanskrit contrastive grammar, organized by atomic linguistic categories rather than by book. Sandhi is the first domain. Later domains may reuse the data and review model for nominal and verbal morphology, word formation, and syntax.

The first public release is reviewed contrastive data with generated category pages. It starts with one atomic leaf category and expands only after the complete pilot passes review and reproducibility gates. Learner-facing products, Grammar Lab exports, and papers are downstream work; they are not deliverables of the first release.

The contrastive package landed in SanskritGrammar in H8722 / PR #1217. The repository-root tests now live in `tests/` and pass explicit source and data roots, so the root `pytest` command collects them (test discovery landed in [PR #1223](https://github.com/gasyoun/SanskritGrammar/pull/1223)); but no CI run has yet demonstrated the contrastive gate on the v2 schema, and the loci builder has not been re-run since the schema change.

## Current state (snapshot: 05-12-2026)

| Asset | Current state |
|---|---|
| Categories | 73 categories, 66 of them leaves (sandhi leaves and Russian-only categories) |
| Places and loci | 1318 source places (`places.tsv`); 1839 category bindings (`loci.tsv`): 347 primary/rule rows and 1492 supporting commentary/translation rows (no notes). Every binding is `draft`; 123 primary rows carry `(?)` |
| Ratings | 321 of 347 primary rows carry `rule_status` (`rule`, `exclusion`, `definition`, `facultative`) and an `argument` (`ratings.tsv`): 114 are the author's, 207 are drafts chosen from the grammar text on 05-12-2026 and wait for review. The 26 unrated rows are Zalizniak 2004 headings without text |
| Relations | Schema v2: 198 rows (66 leaf categories × 3 primary-source pairs). 3 are judged (`equivalent`, `draft`, the pilot's three pairs, author's choice); 195 are stubs. The Russian side is empty in 162 rows: only 12 of 66 leaves have an АГ-80 locus. The 70 v1 category-level rows are kept in `relations_legacy.tsv` and are not pair verdicts |
| IDs | Semantic, derived and checked for places, bindings, evidence and root-list rows; assigned `root:<Whitney spelling>` for roots. 2144 old IDs in `id_crosswalk.tsv`; 2161 issued IDs in `id_ledger.tsv` |
| Roots | 52 roots in Whitney spelling (`rih` and `lih` separate); 5 entries parked in `roots_outside_whitney.tsv`; 168 of 184 root-list rows keyed to a root. Not yet tied to the morphoclass crosswalk (8 forms absent there; `bhuj` has two homonyms) |
| Terms | 152 rows; no Russian label, 22 without English, 41 without a hit |
| Corpus evidence | 78 dated DCS probe rows (26–29 Nov 2026), all `probe_only`; no examples file; no Russian spoken evidence |
| Derived reports | Scripts compute the review pile, rating statistics and concordance, Pāṇini verification queue, rating consistency, relation worksheet, root-list matrix and package status; nothing derived is stored |
| Validation | The validator checks places against the digitized sources (fail-closed for АГ-80), derived IDs, crosswalk and ledger coverage, ratings against their copy in `loci.tsv`, and relations schema v2. 60 tests in `tests/`. CI evidence is still missing |
| Sandhi fence | Grammar Lab sandhi remains fenced; no fence patch is applied |

Counts are an inventory, not a quality claim. Refresh them with `scripts/package_status.py`; never infer reviewed or accepted status from row counts.

## Weakest spots, missing data and missing decisions

### Data we lack

| Gap | Why it matters | What closes it |
|---|---|---|
| **Russian side.** 54 of 66 leaf categories have no АГ-80 locus; 162 of 198 relation rows cite nothing on the Russian side | A contrastive grammar with one side missing cannot be compared; most pair rows cannot leave `stub` | Extend the АГ-80 loci beyond §§28–35 (data), or record absence explicitly (`absent_in_ru`, author's judgment) |
| **Zalizniak 2004 text.** Only section headings exist; 26 rows unrated | One of four primary sources is unusable | The text and its rights status |
| **Zalizniak 1978 coverage.** 28 of 66 pair rows have no Zalizniak locus | The pair AG-80 × Zalizniak 1978 is empty for those leaves | A search of the digitized text by Claude; absence recorded where the book is silent |
| **Pāṇini texts.** The repository holds sūtra IDs only. 70 of 71 rated sūtras were checked on 05-12-2026 (28 on the mirror with the Kāśikā, 34 on secondary web sources, 8 by wording only); 6.1.134 is unchecked | Ratings about Pāṇini rest on checked wording, but 8 sūtras have no function read | Read the function of the 8 wording-only sūtras and check 6.1.134 (`panini_checks.tsv`, `panini_verification_queue.tsv`) |
| **Commentary texts.** 1,492 supporting rows have no note and no text | Commentary may only interpret Pāṇini, but nothing can be checked | Keep as IDs; read per claim, as in P-01 |
| **Whitney's Roots volume** is not in the repository | Root numbers come from the morphoclass crosswalk; 8 forms are absent there | Link root identity to the crosswalk or to the Roots volume |
| **Usage evidence.** 78 DCS probe rows, no verdicts; no Russian spoken evidence. НКРЯ's spoken module offers transcripts and a multimedia corpus with audio, but no ready phonetic labels | No usage claim is possible | A claim-specific protocol (Phase 3); audio and a phonetic method for Russian |
| **Terms.** 152 rows without Russian labels | Terminology is the author's field; no Russian-facing page without it | The author's terminology decisions |

### Decisions we lack (the author's)

1. **Review of the 207 drafted ratings.** None has been judged. Until then they are a pile, not findings.
2. **What the relation values mean.** `equivalent`, `partial`, `divergent` have no written criteria. The three pilot pairs are all `equivalent` although Whitney covers both directions, internal and external, and АГ-80 only obstruents; the criterion is unstated.
3. **Pilot scope (P-04).** Normative-only with the usage gate marked closed, or a usage claim with a protocol.
4. **Pending approvals:** the АГ-80 §27 and §37 loci changed to obtain stable IDs; the `@offset` in АГ-80 keys; `facultative` as a fourth value; the unexplained difference between 8.4.53 (`rule`) and 8.4.55 (`definition`); the empty cells of the new `root:rih` row.
5. **The variation dimension** decided above (alternatives separate from `layer` and `rule_status`) is not implemented; `facultative` now lives in `rule_status`.
6. **Rights:** Zalizniak status unresolved; АГ-80 licence document not attached.

### Quality risks

- Every binding is `draft`; no row has been reviewed. A relation cannot be reviewed above the status of the rows it cites, so the pilot gate cannot pass yet.
- One rater and one drafter: no check of agreement. The same place is rated differently in 6 categories (`rating_consistency.tsv`).
- The drafted and the author's ratings cover different blocks, so statistics by source mix two selections.
- Several drafted `definition` rows are cross-references; some rows rest on short excerpts.

### Infrastructure

- No CI run has shown the contrastive tests or the validator.
- `build_loci_sandhi.py` needs sibling clones that were unavailable; it has not been re-run, so its output after the schema change is untested.
- No source pins (C-04); no changelog entry submitted; the patch was made against the `main` of 30-11-2026.
- No category-page or parent-summary generator exists.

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

- Every data entity has a stable semantic ID; IDs are derived from the row's fields and checked. A renamed ID gets a crosswalk entry; every ID ever issued is in the append-only ledger.
- Places (a spot in a source) are kept apart from bindings (a place bound to a category). AG-80 places are keyed by § and paragraph, with the offset of the verified phrase.
- Store relations at leaf categories. Generate parent summaries from child relations; do not hand-maintain parent verdicts.
- Compare each Russian–Sanskrit primary-source pair separately, then generate the category roll-up.
- `rule_status` has four values: `rule`, `exclusion`, `definition`, `facultative`, each with an argument. `ratings.tsv` is the only place where they are edited; `rating_source` says who chose the value, and a drafted rating is marked in `loci.tsv`. A closed or named list is an `exclusion` by the author's precedent (`docs/RATING_CONVENTIONS.md`).
- Keep variation as a controlled dimension independent of `layer` and `rule_status`: `layer` describes historical/traditional scope, `rule_status` describes how a source presents its statement, and variation records alternatives such as norm or optionality.
- Root labels follow one standard, Whitney spelling. Reuse root identity through the existing morphoclass crosswalk for identity and context only; keep sandhi-final classes distinct from morphology classes.
- Preserve source-specific disagreement, uncertainty, and unresolved questions. No generated summary may promote a draft or open question to a finding.

### Reproducibility and rights

- Run deterministic builders from the SanskritGrammar repository root with explicit input and output paths. CI must fail on pinned-source revision drift.
- Pin only external inputs consumed by a builder. Pin the small Panini sutra-ID snapshot used by CI; do not vendor full sutra texts. Pin Vidyut only when a root task actually consumes it.
- Keep source text and annotations distinct. Record the known AG-80 authorization and the absence of an attached public licence document; record the unresolved Zalizniak rights status. Document facts and gaps without treating uncertainty alone as a stop condition.
- Keep Grammar Lab sandhi fenced throughout this roadmap. The contrastive pilot and its category pages are independent of that fence.

## Phases and acceptance gates

Effort is indicative: S = one session, M = two to four sessions, L = five or more. Every phase produces reviewable artifacts; an item is complete only when its acceptance condition is evidenced. **Who:** A = needs the author, C = Claude can do alone, X = needs external data or tools.

### Phase 0 — Make the landed package safely executable

| ID | Work | Acceptance | Status · who |
|---|---|---|---|
| C-01 | Keep the H8722 package; the root pytest command discovers its tests; pass the repository root and `kontragram/data/contrastive` explicitly to the validator | The root CI test command collects and passes the contrastive tests; a CI run proves it | **partial** — tests are in `tests/`, no CI run · X |
| C-02 | Preserve the Grammar Lab sandhi fence | Grammar Lab behavior and tests remain unchanged | **done** — nothing changed |
| C-03 | CI-safe validation: repository root and a pinned Panini ID snapshot; fail on missing or unexpected IDs, never skip silently | CI validates categories, loci, source references and the snapshot with actionable failures | **partial** — fail-closed in the validator (АГ-80 included); CI run missing · X |
| C-04 | Pin the revisions of the external repositories consumed by deterministic builders | Rebuild inputs are immutable and recorded beside the data; a changed revision fails clearly | **open** · X |
| C-05 | Record the package landing, test discovery and commands in the change process | Changelog and command documentation point to the root invocation and the CI gate | **partial** — entry drafted, not submitted · A |
| C-06 | Record rights facts and gaps for each source; keep source text and annotations apart | AG-80 authorization and missing licence document stated; Zalizniak uncertainty recorded | **open** · A |
| C-07 | One deterministic repository-root rebuild/check entry point; DCS probing stays out | A clean rerun produces no diff | **open** — builder not re-run since the schema change · X |

**Phase 0 exit gate:** root CI collects and passes the contrastive tests; pinned-source validation is fail-closed; deterministic rebuild is clean; the Grammar Lab fence is unchanged; rights facts and gaps are documented. A local passing command alone does not close the gate.

### Phase 1 — Complete one vertical pilot: `SANDHI.stop.devoicing_before_surd`

| ID | Work | Acceptance | Status · who |
|---|---|---|---|
| P-01 | Resolve the atomic category against AG-80 §29, Whitney §159, Panini 8.4.55 and Zalizniak 1978; verify locators | Verified source loci; commentary only interprets the Panini rule | **done** — `docs/PILOT_P01_VERIFICATION.md`; Zalizniak §43 п.1 confirmed only as indirect, §34 А and §36 п.1 added |
| P-02 | Three pairwise comparisons: AG-80 × Whitney, × Panini, × Zalizniak 1978; unresolved judgments explicit. Define one stable basis tuple for the pilot—environment, operation, outcome—and use it for all three pairs; for each source record its formal realization, meaning or function, paradigmatic position, limits or variation, and the mapping to the tuple as match, mismatch, or uncertain | Each relation cites its pair's loci, with its own status, rationale and review trail; any pair without a commensurable basis stays explicitly open/incommensurable and is excluded from a category verdict. The ledger cites Yartseva (1981, pp. 29, 54–55, 85) for the method | **draft** — all three `equivalent` (author's choice), not reviewed; criteria for the values undefined · A |
| P-03 | Stable semantic IDs and the leaf-only relation model; old-ID crosswalk; variation separate from layer and statement type | IDs survive a reorder/rebuild; references resolve; parent summaries generated from the leaf | **mostly done** — IDs, crosswalk, ledger, leaf-only relations in place for the whole dataset; variation dimension and parent summaries open · A, C |
| P-04 | Separate normative comparison from usage evidence | The pilot page labels the normative scope and states whether a usage gate is open, passed or unsupported | **open** — recommended: normative-only, usage gate closed · A |
| P-05 | Generated category page and a full independent review of data, citations and summary | The page renders from reviewed data; issues resolved or visibly retained | **open** — no page generator; all pilot rows still `draft` · A, C |

**Pilot release gate:** all P-01–P-05 acceptance conditions pass; the pilot has no unresolved citation or identity errors; review signs off on the complete vertical slice. An uncertain comparison may remain published as uncertain if it is explicitly labeled.

### Phase 2 — Scale the sandhi data and category pages

| ID | Work | Acceptance | Status · who |
|---|---|---|---|
| S-01 | **Russian side:** extend АГ-80 loci beyond §§28–35 to the leaves that have a Russian counterpart; record absence where there is none | Every leaf has a Russian locus or an explicit absence judgment | **open** · A, C |
| S-02 | **Zalizniak 1978:** search the digitized text for the 28 leaves without a locus; record silence | Each pair row has a locus or a recorded absence | **open** · C |
| S-03 | **Zalizniak 2004:** obtain the text and its rights status; rate the 26 rows | Rows rated, rights recorded | **open** · X |
| S-04 | **Verify the Pāṇini sūtras** in `panini_verification_queue.tsv` | Each sūtra read against a text; arguments corrected | **mostly done** — 70 of 71 checked, five arguments corrected; open: 6.1.134 and the function of 8 wording-only sūtras · C |
| S-05 | **Review the 207 drafted ratings** in batches; use `review_pile.py` | Each row confirmed or changed by the author; `rating_source` becomes `author` | **open** · A |
| S-06 | **Define the relation values** and rate the remaining 195 pair rows by blocks, using `relation_worksheet.py` | Written criteria; stubs become judged or remain explicit | **open** · A |
| S-07 | **Root identity:** link roots to the morphoclass crosswalk; complete the `rih` row | All roots identified or marked absent | **open** · C, A |
| S-08 | **Terms:** Russian labels for the 152 terms, as a terminology decision | Labels reviewed by the author | **open** · A |
| S-09 | **Generators:** category pages and parent summaries from reviewed leaves; the variation dimension if adopted | Pages render from reviewed data; no hand-written aggregates | **open** · C, A |
| S-10 | Full independent review of the pilot, stratified review of later batches (source traditions, uncertainty markers, relation types, evidence types) | Review issues resolved or visibly retained | **open** · A |

Release reviewed data and generated category pages in increments. Every increment satisfies the same validation, provenance, rights-record and review gates as the pilot.

**Exit gate:** every released leaf has applicable source coverage or an explicit reason for absence, pairwise relations or explicit open status, stable IDs, resolved references, and a generated page with review status visible. Unreviewed leaves remain clearly marked draft and are not presented as findings.

### Phase 3 — Add claim-specific corpus evidence

- Design a sampling protocol for each usage claim before probing: population, strata, sample unit, exclusions, reconstruction handling, stopping rule.
- Keep DCS reconstruction status visible per relevant stratum; report results separately for reconstructed and non-reconstructed material.
- Treat current DCS probes as exploration only. Do not convert probe counts into confirmation or refutation.
- Add Russian spoken/phonetic evidence only when an appropriate source and its rights are established. НКРЯ's spoken module offers transcripts and an audio-aligned multimedia corpus; a devoicing claim would need audio and a stated phonetic method.
- Add examples only with traceable source references; examples are not a substitute for a usage protocol.

**Exit gate:** every published usage verdict is tied to its own protocol and evidence record, with denominators and limits. If the evidence cannot support a verdict, publish it as inconclusive or leave the gate open.

### Phase 4 — Extend the comparative grammar

Proceed to nominal morphology after the sandhi model is stable; do not rebuild the separate morphoclass comparison.

1. Nominal morphology: cases, number, gender, and stem classes across Whitney, Zalizniak, Panini, and AG-80.
2. Verbal morphology and non-finite forms, keeping root-class evidence linked but distinct.
3. Word formation, including junction processes linked back to sandhi.
4. Syntax and particles, where Whitney coverage is limited and additional primary grammars may be needed.

Each domain starts with one atomic category and passes through the same vertical-slice, review and publication gates before expansion.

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
- Edit ratings only in `ratings.tsv` and copy them with `scripts/apply_ratings.py`; do not edit `rule_status` or `argument` in `loci.tsv`. The builder no longer holds ratings.
- Register the canonical dataset and its downstream consumers in the owning repository registries when the dataset is actually published; do not register planned outputs as released assets.

## Known uncertainties to carry forward

- Whitney §159 covers voicing and devoicing in one section; its `(?)` stays. The pilot comparison rests on its devoicing examples only.
- Zalizniak 1978 §43 п.1 supports the pilot only indirectly; the devoicing itself is stated in §34 А and §36 п.1.
- AG-80 authorization is recorded, but a public licence document is not attached; Zalizniak rights remain unresolved.
- DCS `Unsandhied` is partly reconstructed and current probes do not distinguish all vowel-junction phenomena.
- The mirror's commentary cross-references number some sūtras one lower than the IDs used here (for example *śaś cho 'ṭi* is cited as 8.4.62, the ID is 8.4.63); sūtras were therefore checked by wording, not by number.
- Panini sutra-to-category mapping is interpretive; commentary may support interpretation but does not become an independent primary comparison row.
- The drafted ratings and the three `equivalent` pilot judgments are a first pass, not reviewed findings.

## Method reference

- Ярцева В. Н. *Контрастивная грамматика*. Москва: Наука, 1981. Relevant discussion: pp. 29, 54–55, 85. [Full text (PDF)](https://www.booksite.ru/fulltext/kontrgram/text.pdf).

_Dr. Mārcis Gasūns_
