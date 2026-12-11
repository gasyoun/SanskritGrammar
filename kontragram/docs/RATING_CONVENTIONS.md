# Rating conventions for `rule_status`

_Written 05-12-2026 from the author's decisions and from the rules used for the drafted ratings. Not a source; a working record._

## The four values

| value | meaning |
|---|---|
| `rule` | a statement for the category as a whole, without a list of its own |
| `exclusion` | a listed or named group, a variant, an irregularity, a Vedic departure, anything that departs from the general rule |
| `definition` | fixes a scope, a term or an order of application; prescribes and excludes nothing |
| `facultative` | the source itself allows an alternative; neither rule nor exclusion |

Every rating carries an `argument`. `rating_source` says who chose the value (`author` or `draft`); `argument_source` says who wrote the argument. In `loci.tsv` a drafted argument starts with `[draft]`, and one where the value was also drafted starts with `[draft rating]`.

## Decisions of the author (precedents)

- A closed list of twelve roots (Whitney §155 b) cannot be a rule: it is a small group, so an exclusion by default. Lists of roots or class members are `exclusion`.
- A rule for named roots or items (`special_rule`) is an `exclusion`; so are `exception_rule`, `vedic_variant` and `irregularity`.
- A facultative is its own value, neither rule nor exclusion (`optional` became `facultative`).
- Rows that only delimit a scope are `definition`: Whitney §141 a, §153 a–b, §160 a and b; Pāṇini 8.4.55 and 6.3.111; Zalizniak 1978 §43 п.1 in `devoicing_before_surd`.
- Bundled sub-points that differ in kind are split into rows with one letter each (Whitney §160 a, b, c).
- The pilot category `devoicing_before_surd` is rated: АГ-80 §29 rule, Whitney §159 rule, Pāṇini 8.4.55 definition, Zalizniak §34 А and §36 п.1 rule, §43 п.1 definition.

## Rules used for the drafted ratings

1. A general statement for a whole category, with no list → `rule`.
2. A closed or named list, named roots or items, a class list, a Vedic departure, a sporadic or irregular case, an "exception" → `exclusion`.
3. A pointer, an introduction, a classification, a typology, a description of a sound, a convention about how units are read → `definition`.
4. The source says vā, "allowed", "may be", "optional", "facultative", or reports that authorities differ → `facultative`.
5. The same place (one sūtra or section) already rated by the author in another category → the author's label is reused, and the argument says so.
6. A sub-point row is rated on its own letter; a bundle is split when its parts differ in kind.
7. No text in the repository → not rated. This is why the 26 Zalizniak 2004 rows are unrated.
8. A Pāṇini sūtra is checked against a text wherever one could be read, and the check is recorded in `panini_checks.tsv` (mirror page with the Kāśikā, a web source, or wording only); only 6.1.134 is unchecked. The mirror numbers some sūtras differently from the IDs, so the check is by wording.

## Known weak spots

- 207 of 321 ratings are drafts; none has been reviewed by the author.
- Pāṇini 8.4.53 is `rule` while 8.4.55 is `definition`; both are the author's labels, and the difference has not been explained.
- Treating lists as exclusions makes Whitney's root classes exclusions against Zalizniak's defaults j₁ and h₁. That follows the precedent but should be mentioned in any comparison.
- Several drafted `definition` rows are cross-references, and a few rows (Whitney §137 c and §213 f, Pāṇini 8.3.40, 8.3.45, 8.3.46) rest on short excerpts or unchecked wording.
- The drafted ratings cover the stop, nasal, visarga and vowel blocks; the author's cover mostly the root classes, the aspirate transfer and the vowel exceptions, so counts per source mix two different selections.

Regenerate the reports with `python scripts/rating_report.py --out-dir <dir>`; list the drafts with `python scripts/review_pile.py`.
