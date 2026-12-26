# Can Pāṇinian Compound Type Be Recovered from an Unannotated Sanskrit Corpus? A Three-Pass, Cross-Family Agreement Study

_Created: 22-07-2026 · Last updated: 26-12-2026_

**ID:** A64 · **Readiness:** 4/5 (ACL methodology uplift executed — cross-family Pass C, clustered CIs, power/MDE, HLV soft labels, ReproEvalCard, Section E disclosure; human adjudication & venue `@DECIDE` remain — see [OUTLINE](OUTLINE_compound-type-kappa_A64.md)) ·
**Venue:** workshop / short methodology note candidate (ISCLS / NLP4DH / WSC-2027), not yet chosen — see OUTLINE § Venue candidates · **Home:** SanskritGrammar ·
**Canary:** `SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train`

Mārcis Gasūns, independent scholar ([ORCID 0000-0003-4513-884X](https://orcid.org/0000-0003-4513-884X)), gasyoun@ya.ru

## Abstract

The Digital Corpus of Sanskrit (DCS) marks compound membership (`Case=Cpd`) and segmentation,
but not Pāṇinian semantic type. I test whether type is reliably recoverable under Edgar
Leitan's Pāṇinian codebook using three blind LLM passes over 120 seeded two-member
compounds from 442,649 candidates across 57 DCS works: Anthropic Opus 4.8 (A), Sonnet 5 (B),
and a blind cross-family pass, DeepSeek V4 Pro (C; `temperature=0`, `reasoning_effort="low"`).
All channels are `model×model` (no `human×human` gold yet). At the coarse tier (`n=120`),
within-family A×B is high (κ=0.9295, pinned 95% CI [0.8356, 1.0], `CLEAR`), while
cross-family pairs drop (A×C κ=0.8174 [0.6812, 0.9266], B×C κ=0.7911 [0.6459, 0.9077], both
`BOUNDARY_DEMOTE`; Gwet's AC1 ≥ 0.9176); three-way Krippendorff's α clears the pre-registered
0.70 CI floor (α=0.8458 [0.7445, 0.9297], work-clustered [0.7413, 0.9286], `CLEAR`, 110/120
unanimous). At the fine vibhakti tier, cross-family A×C (κ=0.8173, `n=90`, item CI [0.7137,
0.9082] `CLEAR`, clustered [0.6905, 0.8970] `BOUNDARY_DEMOTE`) exceeds within-family A×B
(κ=0.7201, `n=93`, pinned [0.6017, 0.8171], `BOUNDARY_DEMOTE`) — though the paired difference
(`10` vs `4` two-vs-one splits) is not significant (exact McNemar `p=0.1796`). Three-way fine
α=0.7642 (`n=89`, [0.6710, 0.8474], `BOUNDARY_DEMOTE`). Four DCS `-tva` suffix artifacts drive
3/20 (15%) of A×B fine disagreements; one codebook-example overlap (`prameha-jit`) shifts κ
by ≤0.0036. Coarse class is reliably recoverable across families; fine vibhakti stays at the
boundary, with 32 contested items queued in a blinded packet for human adjudication.

## 1. Introduction

Pāṇinian grammar (via the Mahābhāṣya tradition) divides Sanskrit nominal compounds
(samāsa) into four coordinate semantic classes by which member dominates the compound's
reference: **tatpuruṣa** (uttarapadārthapradhāna — the right member dominates),
**bahuvrīhi** (anyapadārthapradhāna — an external referent dominates, i.e. the compound is
exocentric), **dvandva** (ubhayapadārthapradhāna — both members are coordinate), and
**avyayībhāva** (pūrvapadārthapradhāna — the left member dominates); a residual
**kevala-samāsa** class covers compounds outside the four pradhāna types. The Digital
Corpus of Sanskrit (DCS) marks that a token is a non-final compound member
(`feat_case = 'Cpd'`) and gives the compound's segmentation, but does not annotate which of
these types applies, which is evidence-limit EM4 in the Sangram morphology programme's
evidence-limit registry. The only type-adjacent signal available in DCS is the Universal
Dependencies edge `compound:coord` (an approximation of dvandva coordination), which covers
just 2,214 of 841,052 compound-member tokens (0.26%), exists only in the 3.9% of the corpus
that is syntactically parsed, and cannot distinguish tatpuruṣa from karmadhāraya or identify
bahuvrīhi at all.

Closing the gap between "attested" (segmentation) and "traditional" (Pāṇinian type)
therefore requires explicit classification. The question this paper answers is not what the
corpus type distribution is; it is whether that classification is reliable enough to publish
a type distribution at all, at what grain, and whether agreement survives crossing model
families. I measure reliability against a pre-registered 0.70 threshold, distinguishing
point-estimate passage from CI lower-bound clearance (`CLEAR` if CI₉₅,ₗₒ ≥ 0.70;
`BOUNDARY_DEMOTE` if point ≥ 0.70 > CI₉₅,ₗₒ; `FAIL` if point < 0.70).

## 2. Related work

**Agreement metrics, prevalence, and power.** I follow the standard computational-linguistics
framing of inter-coder reliability — Cohen's κ and Krippendorff's α with bootstrap 95%
confidence intervals — per Artstein and Poesio (2008), who argue that chance-corrected
agreement, not raw accuracy against a single reference, validates a classification scheme
before corpus-wide claims are drawn. Because `tatpuruṣa` accounts for 77.5–79.2% of sampled
compounds (A 78.3%, B 79.2%, C 77.5%), raw observed agreement is paired with Wilson 95% CIs (Wilson, 1927), prevalence-
robust Gwet's AC1 (Gwet, 2008), and Brennan–Prediger / PABAK diagnostics (Byrt et al.,
1993). Because small samples (`n = 89–120`) limit precision and compounds share source works,
I report minimum detectable effects (MDE) and statistical power (Card et al., 2020) alongside
work-clustered bootstrap CIs (Miller, 2024).

**Human label variation (HLV) and interpretive tasks.** For genuinely interpretive linguistic
categories such as *samāsa* semantics, collapsing annotator disagreements into a single
"true" label destroys information about borderline constructions. Following Uma et al.
(2021) and Plank (2022), I preserve the un-aggregated three-pass label distributions in a
companion soft-label artifact (`data/soft_labels_A64.json`) and report per-item Shannon
entropy alongside chance-corrected agreement.

**Sanskrit compound-type identification.** Two prior lines of work address the same
classification target from a different angle. Krishna et al. (2016) built a machine-learning
classifier for the four-way Pāṇinian compound-type distinction, combining rule features from
the Aṣṭādhyāyī, semantic relations from the Amarakoṣa lexical database, and corpus-derived
patterns via Adaptor Grammars; they report 77% accuracy with a random-forest classifier
against a single gold-labeled set, and find that grammar rules alone are insufficient without
lexical and corpus evidence. Sandhan et al. (2023, DepNeCTI) address the harder,
multi-component case — identifying nested compound spans and the semantic relations between
components — with a dependency-based framework that improves 13.1 F1 points (Labeled Span
Score) over prior baselines and releases two new annotated datasets. Neither paper
measures cross-pass or inter-annotator agreement for the classification task itself.

**Corpus.** The Digital Corpus of Sanskrit, including its Vedic treebank component with
Universal Dependencies syntactic annotation (Hellwig et al., 2020), is the source corpus for
this study's snapshot; its syntactic layer supplies the (insufficient) UD `compound:coord`
signal discussed in § 1.

**LLM annotators and agreement.** LLM annotators carry systematic biases inherited from
training data into labeling decisions (Vallejo Vera and Driggers, 2024, on political
party-cue bias), motivating the separation of within-family correlation from cross-family
agreement. Evaluations of LLMs as automatic annotators and adjudicators for fine-grained
tasks (Negi et al., 2026) likewise find LLMs more reliable at coarser structural sub-tasks
than at finer relational distinctions. To my knowledge, this study is the first to measure
two-tier, **within- and cross-family** inter-pass agreement for LLM-based Pāṇinian
compound-type classification in Sanskrit.

## 3. Data & method

**Snapshot.** The corpus snapshot is the pinned DCS master mirrored from
`gasyoun/dcs-conllu` (upstream: `OliverHellwig/sanskrit`), source commit
`04e0778d3dc971030229179e25eea043d06ff397`, imported `2026-06-06T16:22:57+00:00`, SHA-256
`8f3b06bd6ef0e47a9ccf81d147e73d5d240d64e0c12f6d789262eb422ebb23bc`. The upstream mirror's
history was later rewritten, orphaning the commit reference in git terms; the binding
provenance is the snapshot's own provenance table and checksum.

**Universe.** Tokens with `feat_case = 'Cpd'` (non-final compound members) total 841,052,
across 396,305 sentences. A compound is reconstructed as a maximal run of `Cpd`-tagged
tokens plus the following inflected head, yielding 595,021 total compounds: 442,649
two-member (one `Cpd` member + one inflected head) and 152,372 multi-member. This study's
universe is two-member compounds only (442,649), deferring multi-member compounds (§ 5) to
avoid conflating type ambiguity with bracketing ambiguity.

**Codebook.** Labels follow Edgar Leitan's Pāṇinian/Mahābhāṣya-arrangement codebook
(`codebook_leitan.md`, SHA-256 `0b18e973c269c46df3418445aa034159a00630813fce9ac706c0a0640334b9c9`):
five coarse classes (`tatpurusa`, `bahuvrihi`, `dvandva`, `avyayibhava`, `kevala-samasa`)
plus `unclear`, and — iff `coarse = tatpurusa` — thirteen fine subtypes (`tat-dvitiya`
through `tat-saptami`, `karmadharaya`, `dvigu`, `nan`, `pradi`, `gati`, `upapada`,
`tat-other`). `karmadharaya` and `dvigu` fold inside `tatpurusa` (`dvigu ⊂ karmadhāraya ⊂
tatpuruṣa`).

**Sampling & clustering.** A seeded sample of `n = 120` two-member compounds was drawn with
`random.Random(20260715)` from the 442,649-item universe. All 120 items come from **120
distinct sentences**, spanning **57 unique DCS works** (largest clusters: Mahābhārata 23,
Rāmāyaṇa 10, Suśrutasaṃhitā 5, Bhāratamañjarī 5, Garuḍapurāṇa 5).

**Three blind annotation passes (all `model×model`).**
- **Pass A** (legacy H989): Anthropic Opus 4.8 (`claude-opus-4-8`).
- **Pass B** (legacy H989): Anthropic Sonnet 5 (`claude-sonnet-5`).
- **Pass C** (26-12-2026, blind cross-family): DeepSeek V4 Pro (`deepseek-v4-pro`,
  machine-attested served ID for all 120 items), invoked via `scripts/run_a64_pass_c.py`
  with verbatim `codebook_leitan.md` + ASCII JSON schema addendum, `temperature=0`,
  `max_tokens=4096`, `reasoning_effort="low"`, `response_format="json_object"`, one
  isolated API request per item (`n_retries=1`; 289,467 prompt tokens / 227,840 cached,
  121,736 completion / 108,939 reasoning tokens). Pass C never read `pass_A.json`,
  `pass_B.json`, `validation_verdicts.tsv`, or `annotations_full.tsv`. Pass C additionally
  emitted an auxiliary self-reported `confidence ∈ [0, 1]` used solely for the calibration
  diagnostic in § 4.

**Metric signature & scorer audit.** Unicode normalization: `NFC`; label script: plain ASCII
without IAST diacritics (`tatpurusa`, `tat-sasthi`, `karmadharaya`, `nan`); source text:
IAST. `scripts/a64_acl_uplift.py` audited all three passes (`all_clean = True`): exact ID
parity (`n = 120`, zero duplicates/missing), valid enum labels, zero non-ASCII labels, zero
`coarse ↔ fine` invariant violations, and exact string matching (no substring/prefix bugs).
The frozen A×B pin check (`B = 2000`, `seed = 20260715`) matches `kappa_result.json`
byte-for-value; uplift bootstrap CIs use `B = 5000`, `seed = 20261226`, reported at both
item level and DCS-work-clustered level (57 clusters).

**Pre-registered gate-band rule (κ/α chosen conservatively over AC1).** `CLEAR` if `CI₉₅,ₗₒ ≥ 0.70`; `BOUNDARY_DEMOTE` if `point ≥ 0.70 > CI₉₅,ₗₒ`; `FAIL` if `point < 0.70`. Under 77.5–79.2% `tatpuruṣa` prevalence, κ/α penalize chance agreement more sharply than Gwet's AC1; keeping κ/α as the gate floor ensures minority classes (`bahuvrīhi`, `dvandva`) cannot be masked by majority-class agreement, while AC1 is reported alongside to diagnose prevalence effects.

**Sensitivity & artifact flags.** Auditing `validation_sample.tsv` against the codebook and
DCS `head_lemma` revealed two non-trivial artifacts (reported *beside*, never replacing,
the full denominators): (i) **1 codebook-example overlap** (`3952819`, `prameha-jit`, which
appears verbatim in `codebook_leitan.md` line 59); (ii) **4 DCS `-tva` taddhita-suffix
items** (`1101766 nṛpa-tvam`, `2030473 piśāca-tvam`, `3529054 anya-tvam`, `4629004
kāmāvasāyi-tvam`, where DCS tokenized the derivational suffix `-tva` as a `Case=Cpd`
compound head). One additional suffix-like head (`461473 caru-kalpaḥ`) is flagged in
`soft_labels_A64.json`.

## 4. Results

### 4.1 Pairwise and three-way agreement (all `model×model`)

The frozen H989/v0.25.0 pins remain byte-identical: A×B coarse **κ = 0.9295** (95% CI
`[0.8356, 1.0]`, `n = 120`, 117/120 agree) and A×B fine **κ = 0.7201** (`[0.6017, 0.8171]`,
`n = 93`, 73/93 agree). Table 1 reports the full uplift matrix (`scripts/a64_acl_uplift.py`,
`B = 5000`, `seed = 20261226`; exact output in `data/a64_uplift_tables.md`).

| Pair / Tier | Channel | n (works) | Agree (Wilson 95% CI) | Maj. Base | Cohen κ (item CI₉₅) | Work-clust. CI₉₅ | Gwet AC1 | BP-κ (K) | Kripp. α | Gate (item / clust.) |
|---|---|---:|---|---:|---|---|---:|---:|---:|---|
| A×B coarse | within-family | 120 (57) | 117/120 = 0.9750 [0.9291, 0.9915] | 0.792 | **0.9295** [0.8373, 1.0000] | [0.8349, 1.0000] | 0.9717 | 0.9700 (6) | 0.9297 | `CLEAR` / `CLEAR` |
| A×C coarse | cross-family | 120 (57) | 112/120 = 0.9333 [0.8739, 0.9658] | 0.783 | **0.8174** [0.6812, 0.9266] | [0.6889, 0.9190] | 0.9266 | 0.9200 (6) | 0.8180 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |
| B×C coarse | cross-family | 120 (57) | 111/120 = 0.9250 [0.8636, 0.9600] | 0.792 | **0.7911** [0.6459, 0.9077] | [0.6489, 0.9081] | 0.9176 | 0.9100 (6) | 0.7918 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |
| A×B fine | within-family | 93 (47) | 73/93 = 0.7849 [0.6910, 0.8562] | 0.430 | **0.7201** [0.6091, 0.8189] | [0.6023, 0.8064] | 0.7650 | 0.7670 (13) | 0.7205 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |
| A×C fine | cross-family | 90 (45) | 78/90 = 0.8667 [0.7813, 0.9221] | 0.467 | **0.8173** [0.7137, 0.9082] | [0.6905, 0.8970] | 0.8549 | 0.8556 (13) | 0.8182 | `CLEAR` / `BOUNDARY_DEMOTE` |
| B×C fine | cross-family | 90 (45) | 73/90 = 0.8111 [0.7182, 0.8786] | 0.467 | **0.7476** [0.6344, 0.8516] | [0.6336, 0.8362] | 0.7941 | 0.7954 (13) | 0.7478 | `BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE` |

_Table 1 note:_ Frozen H989 CIs use `B=2000, seed=20260715` (`[0.8356, 1.0]`, `[0.6017, 0.8171]`); Table 1 uses `B=5000, seed=20261226` uniformly across all 6 pairs for exact comparability.

**Three-way agreement (Opus 4.8 × Sonnet 5 × DeepSeek V4 Pro):**
- **Coarse (`n = 120`, 57 works):** 110/120 unanimous (`0.9167`, Wilson CI `[0.8534, 0.9541]`), 120/120 ≥2/3 majority, **Fleiss' κ = 0.8454** (`[0.7415, 0.9274]`), **Krippendorff's α = 0.8458** (item CI `[0.7445, 0.9297]`, work-clustered `[0.7413, 0.9286]`), mean item entropy `H = 0.0765` bits → **`CLEAR` / `CLEAR`**.
- **Fine (unanimous `tatpurusa`, `n = 89`, 44 works):** 67/89 unanimous (`0.7528`, Wilson CI `[0.6540, 0.8307]`), 86/89 ≥2/3 majority, 3 all-distinct splits, **Fleiss' κ = 0.7633** (`[0.6696, 0.8473]`), **Krippendorff's α = 0.7642** (item CI `[0.6710, 0.8474]`, work-clustered `[0.6586, 0.8339]`), mean `H = 0.2495` bits → **`BOUNDARY_DEMOTE` / `BOUNDARY_DEMOTE`**.

**`AMBIGUOUS` / `unclear` row (reported beside denominator):** 1 item (`1756061`,
`parikramya-āhavanīyasya`) was labeled `unclear` by both A and B and `kevala-samasa`
(`conf = 0.70`) by C. No other item received `unclear` from any pass.

### 4.2 Disagreement anatomy (why A×C beats A×B at fine grain)

**Coarse tier (10 non-unanimous items of 120).** The original 3 A×B disagreements sit on
the endocentric/exocentric and coordinate boundaries (`3557900 viśiṣṭa-guṇāḥ` "distinguished qualities / whose qualities are distinguished", `3579374
laukika-parīkṣakāṇām` "ordinary [people] and investigators / ordinary investigators", `5530319 jīra-dānum` "swift-giving / gift of speed"). Crossing to DeepSeek V4 Pro adds 7 more
disagreements, **4 of which are a single systematic shift**: C labels `-ābha`, `-mātra`,
`-ujjvala`, and `śata-` compounds as **bahuvrīhi** where both A and B label them
**tatpuruṣa** (`padma-ābham` "lotus-like", `naga-mātraiḥ` "mountain-sized", `jaṭhara-ujjvalā` "belly-bright", `śata-vitṛṇṇaḥ` "hundred-pierced"). Because
`tatpurusa` is 77.5–79.2% of the sample, those handful of exocentric flips pull pairwise
cross-family κ down by 0.11–0.14 points while Gwet's AC1 remains ≥ 0.9176.

**Fine tier (22 non-unanimous items of 89 unanimous `tatpurusa`).** In the original A×B
slice (`n = 93`, 20 disagreements): 5 `karmadharaya ↔ tat-sasthi`, 4 `tat-saptami ↔
upapada`, 3 `tat-other ↔ tat-sasthi` (**all 3 are `-tva` suffix items**), 2
`tat-caturthi ↔ tat-sasthi`, and 1 each of `tat-saptami ↔ tat-sasthi`, `tat-sasthi ↔
tat-trtiya`, `karmadharaya ↔ tat-caturthi`, `tat-caturthi ↔ tat-other`, `tat-dvitiya ↔
tat-sasthi`, and `tat-other ↔ tat-trtiya`.

Crucially, across the 89 items all three passes call `tatpurusa`, **`A == C ≠ B` occurs 10
times**, vs `B == C ≠ A` (5 times), `A == B ≠ C` (4 times), and all-three-distinct (3 times:
`etad-artham` "for this purpose", `puṭana-auṣadham` "roasting/incineration medicine", `draṣṭu-kāmyayā` "with desire to see"). On the 10 `A == C ≠ B` items, Opus 4.8
and DeepSeek V4 Pro agree on `tat-sasthi`/`tat-saptami` where Sonnet 5 chooses
`karmadharaya`/`upapada`/`tat-caturthi`/`tat-dvitiya`/`tat-saptami`/`tat-other`. **Statistical test (important caution):** this `10` vs `4` difference is **not** statistically significant at `n = 89` (exact two-sided paired McNemar / binomial `p = 0.1796`, one-sided `p = 0.0898`; exact χ² goodness-of-fit over `(10, 5, 4)`, `χ² = 3.2632, p = 0.1956`). Combined with unarchived legacy Pass A/B decoding parameters, this is suggestive of capability/prompting similarity outweighing vendor correlation at fine grain — not a proven causal effect.

### 4.3 Sensitivity slices, power/MDE, and Pass C calibration

| Sensitivity slice (beside full denominator) | n | Agree | κ / α | Item CI₉₅ | Gate Band |
|---|---:|---:|---:|---|---|
| A×B coarse excl. `prameha-jit` (codebook example) | 119 | 116/119 | 0.9293 | [0.8354, 1.0000] | `CLEAR` |
| A×B fine excl. `prameha-jit` | 92 | 72/92 | 0.7165 | [0.6059, 0.8200] | `BOUNDARY_DEMOTE` |
| A×B coarse excl. 4 DCS `-tva` suffix items | 116 | 113/116 | 0.9290 | [0.8332, 1.0000] | `CLEAR` |
| A×B fine excl. 4 DCS `-tva` suffix items | 89 | 72/89 | 0.7520 | [0.6412, 0.8501] | `BOUNDARY_DEMOTE` |
| A×B fine excl. both `-tva` and `prameha-jit` | 88 | 71/88 | 0.7487 | [0.6353, 0.8494] | `BOUNDARY_DEMOTE` |
| A×C fine excl. 4 DCS `-tva` suffix items | 86 | 76/86 | 0.8419 | [0.7427, 0.9245] | `CLEAR` |
| B×C fine excl. 4 DCS `-tva` suffix items | 86 | 70/86 | 0.7545 | [0.6402, 0.8570] | `BOUNDARY_DEMOTE` |
| A×B×C fine excl. 4 DCS `-tva` suffix items (α) | 85 | 66/85 | 0.7863 | [0.6981, 0.8658] | `BOUNDARY_DEMOTE` |
| A×B×C fine excl. both `-tva` and `prameha-jit` (α) | 84 | 65/84 | 0.7832 | [0.6920, 0.8628] | `BOUNDARY_DEMOTE` |

_(Full matrix including `caru-kalpaḥ` flagging is in `data/soft_labels_A64.json`; all three passes unanimously labeled `caru-kalpaḥ` as `tat-sasthi`.)_

**Power and MDE (α = 0.05, 80% power, one-sided vs. κ₀ = 0.70):**
- A×B coarse (`n = 120`, SE = 0.0409): MDE = 0.1017, power = 1.000.
- A×C coarse (`n = 120`, SE = 0.0628): MDE = 0.1562, power = 0.589 (work-clust. 0.638; ~213 items needed for 80% power).
- B×C coarse (`n = 120`, SE = 0.0663): MDE = 0.1649, power = 0.393 (~394 items needed).
- A×B fine (`n = 93`, SE = 0.0540): MDE = 0.1343, power = 0.102 (~4,137 items needed at κ = 0.7201).
- A×C fine (`n = 90`, SE = 0.0496): MDE = 0.1233, power = 0.764 (work-clust. 0.703; ~100 items needed).

**Pass C inter-model conformity proxy (vs. A∩B exact consensus, `n = 97` — NOT ground-truth calibration).**
Because A∩B consensus is itself LLM-derived, the 10-bin ECE (`0.0411` exact; `0.0228` coarse) measures *cross-family conformity*, not calibration against human gold. Mean self-reported confidence is `0.9349` against exact T1+T2 agreement `0.9072` (coarse agreement `0.9485`). Notably, DeepSeek V4 Pro assigned
its absolute lowest confidence to the DCS `-tva` suffix artifact `anya-tvam` (0.62) and
placed `piśāca-tvam` (0.70) and the A/B `unclear` item `parikramya-āhavanīyasya` (0.70)
in its second-lowest tier (tied with contested items `puṭana-auṣadham` and `jīra-dānum`;
`kāmāvasāyi-tvam` scored 0.85 and `nṛpa-tvam` 0.90),
yet expressed `0.90–0.95` confidence on the debatable `bahuvrīhi` vs `tatpuruṣa` flips —
classic generative overconfidence on genuinely ambiguous readings.

## 5. Discussion and limitations

**Cross-family evidence replaces the blind assumption — but `model×model` is still not
`human×human`.** Adding DeepSeek V4 Pro falsifies the simple hypothesis that all cross-family
pairs agree strictly less than within-family pairs: at coarse grain κ drops (0.93 →
0.79–0.82), whereas at fine grain Opus 4.8 × DeepSeek V4 Pro (`0.8173`) exceeds Opus 4.8 ×
Sonnet 5 (`0.7201`). Nevertheless, all three passes remain LLM annotators sharing public
pretraining exposure. Genuine human inter-annotator reliability remains unmeasured; the 32
contested items (10 coarse + 22 fine) are staged in a blinded adjudication packet
(`data/human_adjudication_queue_32.tsv`, zero model labels included) pending human ruling
(`@DECIDE` gate).

**Fine tier remains `BOUNDARY_DEMOTE`, not `CLEAR`.** Under the pre-registered CI
lower-bound floor (`CI₉₅,ₗₒ ≥ 0.70`), three-way fine α = 0.7642 (`[0.6710, 0.8474]`) and
work-clustered A×C fine (`[0.6905, 0.8970]`) do **not** clear the gate. Even excluding the
4 DCS `-tva` artifacts, three-way α CI₉₅,ₗₒ (`0.6981`) sits just below 0.70.

**Two-member-only & sampling-frame artifact.** Multi-member compounds (152,372 of 595,021)
remain excluded by design (§ 3). Zero `avyayībhāva` items appeared because the `Cpd`-plus-
inflected-nominal rule structurally excludes indeclinable, left-headed `avyayībhāva`.

**Contamination exposure & codebook overlap.** Public DCS texts (Mahābhārata, Rāmāyaṇa,
Purāṇas, etc.) are widely present on the web; exact pretraining n-gram overlap against
closed-weight models is **unverified**. Within the task, 1 item (`prameha-jit`) overlaps a
codebook example; excluding it changes κ by ≤ 0.0036 (§ 4.3).

**karmadhāraya/dvigu registry boundary.** This study keeps `dvigu ⊂ karmadhāraya ⊂
tatpuruṣa` per Leitan, whereas the repository's slot registry (C2) places `dvigu` with
`avyayībhāva` in SG-WF-010.

**Legacy Pass A/B metadata gap.** Exact API snapshot dates and decoding temperatures for
H989 Passes A and B were not archived in their original JSONs; Pass C remedies this with a
complete SHA-256 manifest (`data/pass_C_manifest.json`).

## 6. Conclusion

Adding a blind cross-family annotator (`deepseek-v4-pro`) upgrades A64 from a same-family
reproducibility check to a three-pass, two-family reliability evaluation: the coarse
Pāṇinian compound class is reliably recoverable across model families (**three-way α =
0.8458 [0.7445, 0.9297], `CLEAR`**), with prevalence-robust Gwet's AC1 ≥ 0.9176 across
all pairs. The fine `tatpuruṣa` vibhakti subtype remains **`BOUNDARY_DEMOTE`** (three-way
α = 0.7642 `[0.6710, 0.8474]`), sharpened by an unexpected reversal (cross-family A×C =
0.8173 > within-family A×B = 0.7201) and by the discovery that DCS `-tva` suffix artifacts
account for 15% of A×B fine disagreements. The next load-bearing step is blinded human
adjudication of the 32 contested items (`data/human_adjudication_queue_32.tsv`) — not
additional same-family LLM passes.

## References

- Artstein, R. and Poesio, M. (2008). Survey Article: Inter-Coder Agreement for
  Computational Linguistics. *Computational Linguistics*, 34(4):555–596.
  [https://aclanthology.org/J08-4004/](https://aclanthology.org/J08-4004/)
- Byrt, T., Bishop, J., and Carlin, J. B. (1993). Bias, prevalence and kappa. *Journal of
  Clinical Epidemiology*, 46(5):423–429.
  [https://doi.org/10.1016/0895-4356(93)90018-v](https://doi.org/10.1016/0895-4356(93)90018-v)
- Card, D., Henderson, P., Khandelwal, U., Jia, R., Mahowald, K., and Jurafsky, D. (2020).
  With Little Power Comes Great Responsibility. In *Proceedings of EMNLP 2020*, pp. 9263–9274.
  [https://aclanthology.org/2020.emnlp-main.745/](https://aclanthology.org/2020.emnlp-main.745/)
- Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of
  high agreement. *British Journal of Mathematical and Statistical Psychology*, 61(1):29–48.
  [https://doi.org/10.1348/000711006x126600](https://doi.org/10.1348/000711006x126600)
- Hellwig, O., Scarlata, S., Ackermann, E., and Widmer, P. (2020). The Treebank of Vedic
  Sanskrit. In *Proceedings of LREC 2020*, pp. 5137–5146.
  [https://aclanthology.org/2020.lrec-1.632/](https://aclanthology.org/2020.lrec-1.632/)
- Krishna, A., Satuluri, P., Sharma, S., Kumar, A., and Goyal, P. (2016). Compound Type
  Identification in Sanskrit: What Roles do the Corpus and Grammar Play? In *Proceedings of
  WSSANLP 2016*, pp. 1–10.
  [https://aclanthology.org/W16-3701/](https://aclanthology.org/W16-3701/)
- Miller, E. (2024). Adding Error Bars to Evals: A Statistical Approach to Language Model
  Evaluations. [https://arxiv.org/abs/2411.00640](https://arxiv.org/abs/2411.00640)
- Negi, G., Waskow, M. A., McCrae, J., Zayed, O., and Buitelaar, P. (2026). Large Language
  Models as Automatic Annotators and Annotation Adjudicators for Fine-Grained Opinion
  Analysis. [https://arxiv.org/abs/2601.16800](https://arxiv.org/abs/2601.16800)
- Plank, B. (2022). The "Problem" of Human Label Variation: On Ground Truth in Data,
  Modeling and Evaluation. In *Proceedings of EMNLP 2022*, pp. 10671–10682.
  [https://aclanthology.org/2022.emnlp-main.731/](https://aclanthology.org/2022.emnlp-main.731/)
- Sandhan, J., Narsupalli, Y., Muppirala, S., Krishnan, S., Satuluri, P., Kulkarni, A., and
  Goyal, P. (2023). DepNeCTI: Dependency-based Nested Compound Type Identification for
  Sanskrit. In *Findings of ACL: EMNLP 2023*, pp. 13679–13692.
  [https://aclanthology.org/2023.findings-emnlp.914/](https://aclanthology.org/2023.findings-emnlp.914/)
- Uma, A. N., Fornaciari, T., Hovy, D., Paun, S., Plank, B., and Poesio, M. (2021).
  Learning from Disagreement: A Survey. *Journal of Artificial Intelligence Research*, 72:1385–1470.
  [https://doi.org/10.1613/jair.1.12752](https://doi.org/10.1613/jair.1.12752)
- Vallejo Vera, S. and Driggers, H. (2024). Bias in LLMs as Annotators: The Effect of Party
  Cues on Labelling Decision by Large Language Models.
  [https://arxiv.org/abs/2408.15895](https://arxiv.org/abs/2408.15895)
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical
  Inference. *Journal of the American Statistical Association*, 22(158):209–212.
  [https://doi.org/10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953)

## Data availability & reproducibility

- Frozen H989/v0.25.0 assets (byte-identical): [`sangram/articles/tatpurusha/index.mdx`](https://github.com/gasyoun/SanskritGrammar/blob/main/sangram/articles/tatpurusha/index.mdx) and `sangram/articles/tatpurusha/data/`.
- ACL-uplift outputs (recomputable via `python scripts/a64_acl_uplift.py --check --canary`):
  `data/pass_C_deepseek_v4_pro.json`, `data/pass_C_manifest.json`, `data/a64_uplift_metrics.json`,
  `data/soft_labels_A64.json`, `data/a64_uplift_tables.md`, `data/human_adjudication_queue_32.tsv`.
- Evaluation card & prompt manifest: [`ReproEvalCard_A64.md`](ReproEvalCard_A64.md).
- Citation verification dossier: [`sweeps/2026-12-26-a64-citation-dossier.md`](sweeps/2026-12-26-a64-citation-dossier.md).
- Canary string: `SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train`.

## Acknowledgements & Responsible NLP AI-Use Disclosure (ARR Section E, Q E1)

No AI system is an author; Dr. Mārcis Gasūns takes full responsibility for the claims and
interpretations in this paper. Large language models were used (1) as **blind experimental
annotator subjects** in the `model×model` agreement study — Anthropic Opus 4.8
(`claude-opus-4-8`), Anthropic Sonnet 5 (`claude-sonnet-5`), and DeepSeek V4 Pro
(`deepseek-v4-pro`, `temperature=0`, `reasoning_effort="low"`, run `2026-12-26`) — and
(2) for **drafting and tooling assistance** — Claude Sonnet 5 (initial IMRaD draft, H1466),
Claude Fable 5.1 (author-voice pass, H3857), and Google Gemini (ACL methodology-uplift
orchestration, deterministic evaluation script, citation verification, and table edits,
`2026-12-26`). All reported numbers are verified deterministically from committed data via
`scripts/a64_acl_uplift.py --check`.

---

_Dr. Mārcis Gasūns_
