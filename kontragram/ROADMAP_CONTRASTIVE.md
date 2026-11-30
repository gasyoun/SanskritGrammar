# Roadmap - Russian-Sanskrit contrastive grammar and sandhi concordance (2026-2027)

_Created: 30-11-2026 · Last updated: 30-11-2026_

This roadmap covers the work that turns the SanskritGrammar concordance of grammars into a
**contrastive grammar of Russian and Sanskrit**, organised by shared categories rather than by
book. The pilot domain is sandhi (junction phonology). The same schema is meant to carry later
domains: declension, conjugation, word formation and syntax.

The data live in `data/contrastive/` (not yet committed; see Phase 0). Whitney 1889 is the
spine of the numbering; Zalizniak (1975, 1978, 2004), Panini with his commentators, and
Russkaya grammatika 1980 (АГ-80, `rugram/`) are attached to it as equal sources. Everything is
`draft` until a human reviews it.

## 1. Where we are

| Item | Count / state |
|---|---|
| Categories (`categories.yml`) | 73: visarga, final nasals, final stops with root classes (j and h), vowels, plus four Russian-only categories |
| Loci (`loci.tsv`) | 1,828 rows; Whitney 124, Panini 100 rule rows, Zalizniak 1978 50, Zalizniak 2004 26, АГ-80 36; the rest are commentary and translation rows generated from `ashtadhyayi.com` data |
| Rows marked `(?)` | 119 (doubtful sutra-to-category pairs, double listings, hypotheses) |
| `rule_status` assessed | 96 of 1,828 |
| Relations (`relations.tsv`) | 70; 22 with a judgement (9 partial, 3 divergent, 7 absent_in_ru, 3 absent_in_skt), 48 still `tbd` |
| Terms (`terms.tsv`) | 152 rows: counts of each term per tradition, Russian side included |
| Roots (`roots.tsv`) and root lists (`root_lists.tsv`) | 46 and 184 rows |
| Evidence (`evidence.tsv`) | 78 DCS probe rows; no verdicts, only samples |
| Validation | `scripts/validate_contrastive.py`, `tests/test_contrastive.py`; currently 0 errors, 0 warnings |
| Fence patch | `lift_sandhi_fence.patch` prepared, not yet applied |

## 2. Principles

1. **Symmetry by shared categories.** A category is a phenomenon, not a book section. Each
   source contributes loci to it; the Russian side is not a footnote to the Sanskrit side.
2. **Whitney as spine, with letters.** Whitney is cited by section and sub-letter. Zalizniak is
   cited at section level with a numbered point. АГ-80 is cited by section and an opening phrase
   that the validator looks up in the text.
3. **Draft until reviewed.** `status` runs draft, reviewed, accepted. A `(?)` records a doubt and
   must carry a note.
4. **Sources do not have to agree.** Where they differ (vraj against vraśc; the default of h),
   the data record the difference instead of choosing.
5. **Rule or exception is a property of the source.** `rule_status` records how each source
   presents a statement, so that migrations (exception in one book, rule in another) become
   visible.
6. **Evidence is not proof.** Corpus rows are samples with stated limits (DCS `Unsandhied` is
   partly machine-reconstructed, 50-67% of sampled tokens).
7. **Everything is regenerable.** Specs live in scripts; TSV files are outputs. A change to a
   spec and a rebuild must give a clean diff.

## 3. Phases

Effort: S is one working session, M is two to four, L is five or more. Owner: M.G. is the
reviewer and decision maker; A is work I can do from the repositories.

### Phase 0 - Land the pack in the repository

| ID | Task | Output and acceptance | Effort | Owner |
|---|---|---|---|---|
| C-01 | Copy `data/contrastive/`, the contrastive scripts, tests and this document into the repo | `pytest tests/test_contrastive.py` passes in the repo | S | M.G. |
| C-02 | Apply `lift_sandhi_fence.patch`; amend rows 12, 27 and 29 and the fence item of the Grammar Lab plan with a dated note | Grammar Lab tests pass; sandhi loci are allowed in the builder | S | M.G. |
| C-03 | Make the validator CI-safe | The Panini check needs `sutrANi.tsv`; either vendor a pinned copy or skip with a warning; АГ-80 check needs `rugram/`, which is in the repo | S | A |
| C-04 | Pin external inputs | Commit hashes for `sanskrit/ashtadhyayi`, `ashtadhyayi-com/data`, the vidyut dhatupatha, DCS; recorded in the README of the data folder | S | A |
| C-05 | Follow repo process | Changelog entry, handoff note, validator list in `CLAUDE.md`, token and pre-push gates | S | M.G. |
| C-06 | Licence decision for full texts | List of sources with licence status; decide whether АГ-80 and Zalizniak stay in the public tree, move to a private submodule, or are cited by locator only | S | M.G. |
| C-07 | Document the regeneration order | README: build loci, relations, terms, root lists, probe, validate; one command | S | A |

### Phase 1 - Complete Sanskrit sandhi

| ID | Task | Sources | Effort |
|---|---|---|---|
| S-01 | Internal sandhi: retroflexion of s (ruki) and of n | Whitney §§ 180-196; Zalizniak § 35, 36 and the internal sandhi notes; Panini 8.3.55 onward and 8.4.1 onward (to be verified against `sutrANi.tsv`) | L |
| S-02 | Internal s and r, visarga within words | Whitney §§ 165-169; Panini 8.2.66 and neighbours | M |
| S-03 | Accent in vowel and consonant combination | Whitney §§ 128, 130; scope decision needed | S |
| S-04 | Coverage report | Script that lists every Whitney section of chapters II-III with no locus attached, so gaps are visible instead of guessed | S |
| S-05 | Vedic layer | Tag every locus with `layer`; collect Vedic variants (Whitney sub-letters, Panini `chandasi` sutras, Prātiśākhya references) | M |
| S-06 | Sandhi at pause and in verse | Hiatus in Vedic and at pada boundary; link to the prosody work | M |
| S-07 | Consistency of splits | Sections used in two categories (Whitney 170, 178) get a decision, not a double listing | S |

### Phase 2 - Russian side (АГ-80)

| ID | Task | Sources | Effort |
|---|---|---|---|
| R-01 | Phonotactics | АГ-80 §§ 59-96 (clusters by voicing, softness, place); convert prohibitions into alternations and record the conversion | L |
| R-02 | Inventory tables | АГ-80 §§ 8-17, 121-134 against Whitney §§ 29-72: place, manner, voicing, aspiration, nasals; one `inventory.tsv` | M |
| R-03 | Vowel tables | АГ-80 §§ 24-27 and tables 4-6 transcribed into structured data (position by vowel by outcome); check against `FONT_UNICODE_AUDIT.md` first | M |
| R-04 | Assimilation at morpheme junctions | АГ-80 §§ 213, 331, 631, 1062 (word formation) against Whitney internal sandhi | M |
| R-05 | Normative variation | Old Moscow norm and current speech (§§ 31, 59-60): a `variation` field or tag, because `optional` is too coarse | S |
| R-06 | Stress and accent | Russian stress (АГ-80 §§ 98 onward) against Vedic pitch and the classical absence of stress; a separate block | M |
| R-07 | Fill the 48 `tbd` relations | Each relation gets a judgement, an АГ-80 reference or an explicit "no analogue" with a reason | M |

### Phase 3 - Widen the concordance of grammars

| ID | Task | Notes | Effort |
|---|---|---|---|
| K-01 | Renou (Grammaire sanskrite), Wackernagel (Lautlehre) | Vedic and historical layer; Zalizniak's Ocherk is already attached | L |
| K-02 | Apte, Macdonell, Speijer, Perry | Speijer first: Whitney gives little syntax | L |
| K-03 | Buhler and Kochergina lessons | Link lessons to categories, not only sentences | M |
| K-04 | Panini translations | English (Vasu, in the data) first; French and German later, as agreed | M |
| K-05 | Commentary completeness | Bālamanoramā keys for 8.2.31-35 look shifted; `vartika.txt` has another key format; Tattvabodhinī, Nyāsa and Padamañjarī are partial | M |
| K-06 | Cross-numbering of Sutrapātha | Kaumudī order against Panini order, so that Siddhāntakaumudī can be cited in either | M |

### Phase 4 - Roots, notation, lists

| ID | Task | Notes | Effort |
|---|---|---|---|
| T-01 | Complete `roots.tsv` | All 50 h-final and 70 j-final roots of the Dhatupatha, each with the class assigned by Whitney, Zalizniak, Panini and by derived forms | M |
| T-02 | Spelling concordance | Whitney (sṛj), Zalizniak (sarj), Panini (sṛj), Dhatupatha SLP1; resolve the uncertain matches (tṛṅh and tarh, bṛh and varh) | M |
| T-03 | Zalizniak 1975 and 2004 | Do they use j1/j2 and h1/h2 in another notation? Map them to the 1978 units | M |
| T-04 | Defaults against derivations | Test the Zalizniak default (h1) and Panini default (ḍh) on every root; gluh and stṛh are the first known conflicts; check attestation in DCS | M |
| T-05 | Completeness dashboard | Per source: list sizes, share of the Dhatupatha covered, overlaps and disagreements | S |
| T-06 | The `maj` problem | Settle the form in § 34 of the Ocherk against the print edition; record the answer in `roots.tsv` | S |
| T-07 | Link to the repo's own article | Gasuns 2014 on morphonological root notation: connect its claims to the root tables | S |

### Phase 5 - Verification

| ID | Task | Notes | Effort |
|---|---|---|---|
| V-01 | Larger DCS samples | Separate hiatus from avagraha and from y/v written with a space; stratify by reconstructed and non-reconstructed `Unsandhied` | M |
| V-02 | Verdict vocabulary | confirmed, partial, refuted, inconclusive, with thresholds; no verdict without a stated sample | S |
| V-03 | Russian corpus evidence | The orthographic corpus does not show assimilation; find a spoken or phonetic source and check its licence | M |
| V-04 | Examples per category | `examples.tsv`: two or three attested examples per category with a source reference, used as golden tests | L |
| V-05 | Review of the `(?)` rows | Review queue by category; approve or reject cards; sampling and a second reviewer for a subset | L |
| V-06 | Drift guards | Check that cited Whitney, Zalizniak and АГ-80 sections still exist after re-conversion or OCR fixes | S |

### Phase 6 - Beyond sandhi

Each domain reuses the schema. A block name replaces `SANDHI`; the spine remains Whitney.

| ID | Domain | Sources | Notes |
|---|---|---|---|
| B-01 | Nominal morphology | Whitney ch. IV-VI; Zalizniak; Panini 7.1-7.3; АГ-80 vol. I | Eight cases and a vocative against six cases; gender, number, stems |
| B-02 | Verbal morphology | Whitney ch. VII-XII; Zalizniak classes; АГ-80 vol. I | Tense and mood against aspect; the root classes from Phase 4 feed this |
| B-03 | Non-finite forms | Participles, absolutives, infinitive | Absolutive against the Russian gerund and participles |
| B-04 | Word formation | Whitney ch. XVII-XVIII; АГ-80 vol. I | Compounds and suffixes; assimilation at junctions links back to Phase 2 |
| B-05 | Syntax | Apte, Speijer; АГ-80 vol. II | Whitney is thin here; case use, voice, agreement |
| B-06 | Particles | Link to the separate lecture materials on particles and syntax | Shared vocabulary of categories |

### Phase 7 - Outputs

| ID | Output | Condition |
|---|---|---|
| O-01 | Site pages per category | Generated from the data; `(?)` and draft rows visibly flagged |
| O-02 | Grammar Lab export | Only `accepted` rows; sandhi allowed after C-02 |
| O-03 | Error taxonomy for Russian learners | Derived from `absent_in_ru`, `partial` and `divergent` relations, reviewed by a teacher |
| O-04 | Article: rule and exception migration | Panini, Whitney, Zalizniak (a to o of vah and sah; the defaults of h; ṛ and lengthening) |
| O-05 | Article: contrastive assimilation | Voicing, softness, place, nasals; statement type (rule against prohibition) |
| O-06 | Article: root classes and notation | j and h classes, completeness of lists, derived forms |
| O-07 | Open dataset | Own annotations only, with a documented licence; source texts excluded |

## 4. Schema backlog

| Item | Why | Status |
|---|---|---|
| `statement_type` (replacement rule, prohibition, inventory, list) | АГ-80 states prohibitions; Sanskrit grammars state replacements; the conversion is currently invisible | proposed, awaiting decision |
| Full `rule_status` coverage | Only 96 of 1,828 rows are assessed | in progress |
| `variation` or norm tag | Old Moscow against current speech; Vedic against classical | proposed |
| Stable identifiers | `locus_id` is positional; a rebuild after inserting a spec row renumbers later rows | needs a decision: content-based ids or a frozen registry |
| `relations.tsv` per source pair | Today a relation is per category; some differences are between two sources only | open |
| Verdict vocabulary in `evidence.tsv` | See V-02 | proposed |
| `examples.tsv` | See V-04 | proposed |
| Versioning | A schema version in each file header | proposed |

## 5. Quality gates

Already enforced by the validator: unique ids, category and parent existence, closed
vocabularies (`status`, `layer`, `role`, `rule_status`, `q`), references to Whitney (with
sub-letters), Zalizniak (section, numbered point, sub-item, capital letter), Panini sutras,
АГ-80 sections and opening phrases, and links from commentary rows to rule rows.

To add:

1. Every category has at least one locus per applicable source, or an explicit `none` note.
2. No `(?)` without a note; no `accepted` row with `(?)`.
3. Every `relation` other than `tbd` has a reference or a stated reason.
4. `root_lists.tsv` agrees with `roots.tsv`.
5. A coverage report (S-04) and a drift report (V-06) in CI.
6. Regeneration is idempotent: rebuild and `git diff` must be empty.

A category is **done** when it has loci for each applicable source, a relation with a
judgement, assessed `rule_status`, an evidence row, at least one example, and no unresolved
`(?)`.

## 6. Risks

| Risk | Mitigation |
|---|---|
| Licence of АГ-80 and Zalizniak in a public repo | C-06; a private submodule or locator-only citation as fallback |
| One human reviewer for 119+ doubtful rows | Review queue by category, sampling, a second expert for a subset |
| Sutra-to-category mapping is a judgement | Mark `(?)`, record the commentary support, review by category |
| Circular corpus evidence | Report the reconstructed share; stratify; do not issue verdicts on samples alone |
| OCR gaps (ten Whitney sections have no marker: 136, 218, 235, 339, 378, 465, 849, 946, 951, 1053) | Do not cite them; fix at source; drift guard |
| Commentary data quality (shifted keys, partial coverage) | K-05; flag in the README until fixed |
| Scope creep into all of grammar | Phases 0-2 first; Phase 6 starts with one pilot domain only |
| Process overhead of the repo (handoffs, gates) | C-05 early; keep the pack self-contained so it can be reviewed as one change |
| Hypotheses in `relations.tsv` read as findings | Status `draft`, `(?)`, and the note that the judgement is the author's |

## 7. Decisions needed from M.G.

| Decision | Default if no answer |
|---|---|
| Add `statement_type` | yes |
| Next block: internal sandhi (S-01) or Russian phonotactics (R-01) | both in parallel, since the Russian side feeds the contrast |
| Who reviews the `(?)` rows and in what order | M.G., by category, after Phase 2 |
| Keep АГ-80 full text in the public tree | keep until the licence check (C-06) |
| Stable ids: content-based or frozen registry | frozen registry file |
| First domain beyond sandhi | nominal morphology (cases), because the contrast (eight against six) is clear and the sources are in place |

## 8. Known open problems

- `maj` in § 34 of the Ocherk: three spellings of one root in one book (maj, mṛj₂, marj); most
  likely a misprint in the print, to be settled from the edition (T-06).
- Membership of the j2 class: Panini names vraśc and gives vraj only by a vartika (after pari,
  pada-final); Whitney and Zalizniak list vraj; Zalizniak treats çc as a plain c.
- Defaults of h: Panini ḍh, Zalizniak h1; roots gluh and stṛh derive as ḍh and conflict with
  the Zalizniak default (attestation not checked).
- Some Whitney sections are split between two categories (170, 178).
- Notes on АГ-80: the term "assimilation" is rare in the phonetics chapters; "regressive" as a
  label is the author's tag, not the book's.
- DCS probes separate only merged and separate tokens; avagraha and y/v written with a space are
  not distinguished.

## 9. Suggested order

1. Phase 0 (C-01 to C-07): the pack becomes reviewable inside the repository.
2. Decisions in section 7.
3. Phase 1 and Phase 2 in parallel on internal sandhi and phonotactics (S-01, S-04, R-01, R-02).
4. Phase 4 (T-01 to T-06), because it closes the open problems around root classes.
5. Phase 5 review (V-05) for the finished categories, then V-01 and V-03.
6. Phase 3 in the order K-05, K-02, K-01.
7. Phase 6 pilot: nominal morphology (B-01).
8. Phase 7 outputs once a block reaches "done".

## 10. Inventory

| File | Role |
|---|---|
| `data/contrastive/categories.yml` | categories with Russian and English labels and tags |
| `data/contrastive/loci.tsv` | where each source speaks to a category |
| `data/contrastive/terms.tsv` | terms and their counts per tradition |
| `data/contrastive/relations.tsv` | relation of a category between the languages |
| `data/contrastive/roots.tsv`, `root_lists.tsv` | root classes and the lists of each author |
| `data/contrastive/evidence.tsv` | corpus samples |
| `scripts/build_loci_sandhi.py` | specs for all blocks; writes `loci.tsv` |
| `scripts/build_relations_stubs.py` | relations and hypotheses |
| `scripts/build_root_lists.py` | hand-compiled root lists |
| `scripts/extract_terms_visarga.py` | term counts (name predates the other blocks) |
| `scripts/dcs_probe.py` | DCS sampling for four blocks |
| `scripts/validate_contrastive.py`, `tests/test_contrastive.py` | validation |

Vocabularies. `rule_status`: rule, default, class_property, exception_rule, special_rule,
optional, vedic_variant, irregularity, scope_definition. `relation`: equivalent, partial,
divergent, absent_in_ru, absent_in_skt, tbd. `layer`: vedic, classical, both, modern_ru.

_Dr. Mārcis Gasūns_
