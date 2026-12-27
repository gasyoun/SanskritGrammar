# Emeneo → kosha sandhi-drills format mapping

_Created: 13-09-2026 · H4486 (OxAlpha drain)_

## Target gold format

kosha `sandhi-drills` (data-v0.2.0, `data/sandhi/sandhi_drills.tsv`) columns:

```
id  type  rule  category  lesson  difficulty  question  answer  choices  context
```

The [editorial crosswalk](editorial/README.md) links these IDs to Russian and English exercise numbers. `--check` compares all three generated files with a fresh build.

## Field mapping

| kosha field | Emeneo source | convention |
|---|---|---|
| `id` | — | `ESD-####` (Emeneau sandhi drill; kosha uses `SD-####`, disjoint) |
| `type` | item shape | `join` (junction resolved by rule application — the surface may still be identical when the net change is invisible, e.g. ESD-0078 itas + tatas: 57+59 fires but s before dental t stays s), `identify` (junction unchanged — pragṛhiya, m+vowel, voiceless-before-voiceless etc.) |
| `rule` | pamphlet rule no. | `E41…E71`, chains `E66+E67`; pamphlet rule = Whitney ch.III ref (in `context`) |
| `category` | rule class | kosha corpus-sandhi taxonomy: `vowel coalescence` (41–49), `visarga` (50–59), `anusvāra / nasal` (60–65), `consonant` (66–71), `unchanged junction` |
| `lesson` | «После X занятия» anchor | first MG-course lesson number of the exercise: Ex11→7, Ex12→6, Ex13→7, Ex14→5 (full hint preserved in `context`) |
| `difficulty` | junction type | `identify`=easy, sentence `join`=medium, compound=medium |
| `question`/`answer` | derived | junction engine applied after [scoped readings](editorial/readings.tsv), with the exceptions below |
| `choices` | — | answer + 3 distractors; unchanged-surface cases use one [curated rule-error variant](editorial/distractors.tsv) rather than a reversed string. Other mechanical variants are unchanged. These are pedagogical hypotheses, not observed error-frequency data. |
| `context` | provenance | `Emeneau&vanNooten 2nd ed. Ex.N item L; rule EXX (Whitney ch.III); После … занятия` |

## Interpretation decisions (rule-faithful, documented)

1. **Scope.** The regression set covers 37 selected worked examples. ESD-0067
   is a full-stop control. ESD-0089 takes the missing item number from group
   241. For ESD-0012, §47 preserves the second vowel without applying §43
   again. For ESD-0042 and ESD-0028, §§52 and 55 take precedence over §56.
2. **Pamphlet typos, engine follows Whitney:** the pamphlet prints `vāñ mama`
   (rule 69) — Whitney 161a, cited by that rule, gives `vāṅ`; excluded from
   parity, engine gives `vāṅmadhura` for `vāk+madhura`.
3. **brahma+rṣi**: the pamphlet tags it rule 43, but `a + r-` is pure compound
   fusion with no surface change — engine labels `E-none`.
4. **ṛ-final stems** (rule 45): semivowelization keeps the following vowel —
   `pitṛ+artham → pitrartham`, `māndhātṛ+upākhyāna → māndhātrupākhyāna`.
5. **Phrase vs compound aspirates** (W163/P8.4.62): phrases double
   (`tat+hiranyam → tad dhiranyam`, parity-verified); compounds simplify to a
   single aspirate — `vāk+hasta+vant → vāghastavant` (attested,
   `COMPOUND_ATTESTED_OVERRIDES`).
6. **Recovered source-confirmed compounds** (original 94 IDs unchanged):
   ESD-0096 group 208 `jñāna + īśa → jñāneśa` (E43, source-specific gloss normalization);
   ESD-0097 group 243 `tat + ḍiṇḍima → taḍḍiṇḍima` (E67+E71);
   ESD-0098 group 244 `vidyut + lekhā → vidyullekhā` (E68; Whitney §162).
   Remaining exclusions: `bhātṛ+ṛṣi` (source reading conflict and theoretical ṛ+ṛ),
   `go+aśva` (dvandva morphology-dependent), `vidyut+mālā` (alternative
   external nasalization, Whitney §161). See [teacher cards](editorial/remaining-compounds.md).
   `vāk+hasta` as a bare junction is covered by the existing compound-level override.
7. **kosha lesson column**: kosha uses integer lessons 1–N; the MG-course
   anchor is carried in `context` verbatim so nothing is lost in the mapping.

## Enrichment vs duplicate verdict

- The junction/rule layer DUPLICATES kosha corpus-sandhi coverage (the same
  Whitney rules induce kosha's 13k-rule table).
- The ITEM layer ENRICHES: 97 derived practice items keyed to MG's
  own course lessons (Kochergina/Zaliznyak/Elizarenkova anchors), a corpus the
  kosha drills (auto-induced from DCS) do not contain. Verdict: **gold
  enrichment**.

_Dr. Mārcis Gasūns_
