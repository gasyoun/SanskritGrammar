# Emeneo sandhi-exercises → sandhi-drills gold enrich — extraction census

_Created: 13-09-2026 · H4486 (OxAlpha drain, class: data)_

Source: yadisk `Санскрит/18_Эмено/` — Emeneau & van Nooten, *Sanskrit Sandhi
and Exercises* (2nd revised edition), three .doc vintages (2016/2017/2019) +
one OCR pdf. `.doc` files stay local (handoff constraint); text extractions
are committed under `extracted/` (doc→html via macOS `textutil`, html→txt via
stdlib HTMLParser — no poppler, no LibreOffice/pandoc on this box).

## Census (regenerable: `python3 scripts/build_emeneo_sandhi_drills.py`)

| file | paragraphs | exercise headings | numbered item marks |
|---|---|---|---|
| emeneo-sandhi-exercises-2016.txt | 362 | 26 | 202 |
| emeneo-sandhi-exercises-2017.txt | 387 | 26 | 207 |
| emeneo-sandhi-exercises-2019.txt | 462 | 26 | 238 |

Machine-readable: `emeneo_items_census.tsv`, `emeneo_build_summary.json`.

See the [editorial concordance](editorial/README.md) for the 536 groups, rule index,
reading variants and mapping of exercises 11–14 to individual drill IDs.

## Verdict per source

- **2019 = primary** — cleanest extraction, all 26 exercise headings intact,
  bilingual EN+RU item glosses, MG course-lesson anchors («После X занятия»).
- **2016/2017 = duplicate vintages** of the same pamphlet (older conversion
  artifacts: glued headings, PAGE-field garbage at tail). Census only; no
  drills derived from them. The enrichment value is in the 2019 vintage.
- **sandhi-exercises_OCR.pdf — not used.** Same content as the .doc set;
  Devanagari/IAST OCR text layers on Sanskrit2003-class fonts are unreliable
  (DANGER_FACTS trap). The .doc text extractions supersede it.

## Drill harvest (from the 2019 vintage)

- External-sandhi exercises 11, 12, 13, 14 → 37 sentence items → split into
  80 junction drills + **15 verified compound drills** (Ex 11b + 14a) →
  95 drills raw → **94 drills** after exact-duplicate dedupe (Ex.11 items 6,7
  and 8 are the same junction asti + araṇye in the pamphlet; first occurrence
  kept, the dropped twin logged in `excluded`). Final split: 76 join + 18
  identify (see summary JSON); categories sum to 94.
- Format: kosha `sandhi-drills` gold columns (see EMENEO_FORMAT_MAPPING.md).
- The engine passes 37 selected examples. The editorial regression tests
  also cover §§47, 52, 55–56 and the scoped teaching readings.
  ESD-0067 is a punctuation control. ESD-0093 retains the compound override.
- The build summary records five excluded compounds and one dropped
  duplicate. The unparsed Ex. 11 item 13 is tracked separately in the
  [crosswalk](editorial/crosswalk.tsv) as group 208.

_Dr. Mārcis Gasūns_
