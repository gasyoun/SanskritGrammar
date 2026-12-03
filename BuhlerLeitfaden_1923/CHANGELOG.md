_Created: 25-08-2026 · Last updated: 03-12-2026_

# Changelog — BuhlerLeitfaden_1923

All notable changes to this book's digital edition are documented here.
Cross-book/infra changes (errata system, site tooling, docs) live in the
[root CHANGELOG](https://github.com/gasyoun/SanskritGrammar/blob/main/CHANGELOG.md).

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this book adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **Урок XXX: worked-ключ к одиннадцати фразам (H8795).** В [раздел IV методички](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_UPRAZHNENIIA_2026.md) добавлен урок XXX — разбор 30-1 (инфинитив ↔ герундив) и ключ XXX-1…XXX-11 «перевод → решающая форма → сверка с поздним параллельным местом → варианты → нерешённое», таблица свидетелей с `sha256` (yadisk `06 том VI`: «Упражнения 2005–2015», «Ответы 2005–2015», колода `buhler_anki.docx`, Slaje, *Schlüssel zu den Übungsstücken*, Wichtrach 1986, с. 30) и инвентарь 30-A из одиннадцати обратных задач (объём не установлен). Покрытие: источник-ответ 11/11, Anki 11/11, поздние параллели 5/5 Knauer (C0045 — положительный контроль дословности) и 1/1 Кочергина (C0105, занятие XXIII, упр. IV); нерешённых конфликтов 2 — `छ`/`च्छ` в C0105 (страничный свидетель не сверен) и `dorbhyām` в XXX-2; все одиннадцать `invented` по `buhler_provenance.csv`. (DeepSeek V4.1 Flash `deepseek-flash`)
- **Пометы о сквозной нумерации II класса в уроках XXXVII–XL (H6674).**
  Параграфы §§1–14 идут сквозь четыре урока (§1 — XXXVII; §§2–5 — XXXVIII;
  §§6–10 — XXXIX; §§11–14 — XL): под каждый заголовок добавлена однострочная
  помета «Примечание оцифровки» с картой серии. Текст уроков не менялся;
  нумерация авторская (сверена с `Buhler_Unicode.docx`), не дефект конверсии.
  Побочно: в `LessonConcordance/topics.yml` снята пережившая H6564 риск-строка
  локуса урока IV про жирный делимитер V.
- **Сдвиг ссылок на строки mdx (+1…+4) после вставки помет:** `claims.yml`
  (126 loc), `errata.yml` (2 loc), `topics.yml` (диапазоны и `buhler_locus`) —
  скриптом со сверкой побайтового содержимого каждой строки (0 расхождений);
  `catalog.mdx`, `lesson-backlinks.json`, `CLAIMS_VERIFIED.md`, `claims.json`,
  `ERRATA.mdx` перегенерированы. Замороженные ревью-записи (`review/lesson-*.md`,
  `verdict_validation`) не трогались — их ссылки на строки mdx уехали на +1…+4,
  оставаясь внутри своих уроков.

### Fixed
- **Три дефекта оцифровки урока XXX зарегистрированы в `errata.yml` (H8795).** Строки `kind: digitization`, все открыты, текст `Buhler_Unicode.mdx` не правился: `अपाकर्तुं` (652; в mdx `अपाकर्तंु` — переставлены анусвара и матра), `भवद्भिर्मोक्तव्य` (654; в mdx `भवद्भिर्माेक्तव्य` — две матры на одном согласном) и `पुष्टावनड्वाहौ` (656; в mdx `पुष्टावन ड्व ाहौ` — слово разорвано пробелами). Все три опознаются без бумажной книги: порядок знаков невозможен, а «Упражнения 2005–2015» (с. 9) и колода Anki печатают эти места верно. (DeepSeek V4.1 Flash `deepseek-flash`)

## [0.6.1] - 2026-10-13
### Fixed
- **Маркеры уроков V и XXXIX нормализованы до заголовков `## УРОК N.` (H6564, GLM-5.3-Flash `z-ai/glm-5.3-flash`).**
  Последние два урока, невидимые парсеру маркеров (`extract_sentences.py` lesson_re) из-за
  жирных делимитеров `**Урок V.**` (mdx 652) и `**Урок XXXIX**` (mdx 5647), получили
  заголовки в формате «## УРОК N. <тема>» — собранная страница теперь несёт 48 якорей
  `id=урок-*`. Текст обоих уроков сверен с исходником (`Buhler_Unicode.docx`): расхождений
  нет, у XXXIX начало с §6 — дефект самого источника, не конверсии.
  [LessonConcordance/topics.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/topics.yml): добавлена строка XXXIX
  (claims HB-299…HB-307), обновлены локус-заметки V и XXXVIII; конкорданс
  ([catalog.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/catalog.mdx), 46 уроков) и
  [lesson-backlinks.json](https://github.com/gasyoun/SanskritGrammar/blob/main/src/lesson-backlinks.json) перегенерированы.

## [0.6.0] - 2026-08-31
### Added
- **Five-artifact parity: разделы II–IV методички (H3804, Fable 5 `claude-fable-5`).**
  The Bühler line's coverage row in
  [docs/CONVENTION_METODICHKA_ARTIFACT_SHAPE_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/CONVENTION_METODICHKA_ARTIFACT_SHAPE_2026.md)
  now reads yes across, on the Apte (H3739) numbering:
  [METODICHKA_BUHLER_CORPUS_LAYER_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_CORPUS_LAYER_2026.md)
  (раздел II — 31 lemmas across уроки XVIII/XXVIII/XXXIV/XXXVIII/XLIII/XLIV/XLV + the
  Scherzl government frames, bands from kosha `rank_all`, one DCS-attested example each,
  `corpus_layer/` data registry: `lemmas_selected.tsv` → `corpus_layer.tsv`);
  [METODICHKA_BUHLER_V1_OTSYLKI_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_OTSYLKI_2026.md)
  (раздел III — MW s.v. getword links on SLP1 keys, all 30 verified offline against
  csl-orig `mw.txt` + live spot-check during a CDSL per-IP throttle window; Scherzl
  pages from `government_lexicon.jsonl`; Whitney/Очерк §§; Kochergina parallels);
  [METODICHKA_BUHLER_V1_UPRAZHNENIIA_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_UPRAZHNENIIA_2026.md)
  (раздел IV — чтения/разборы/переводы drawn from Bühler's own lessons with урок+пункт
  citations, keys ⟦MG-виза⟧; Decision D of the companion plan delivered). Russian
  renderings and keys are pre-visa drafts.

## [0.5.0] - 2026-07-28
### Added
- **Методичка-компаньон v1 (H1757, Fable 5 `claude-fable-5`).**
  [METODICHKA_BUHLER_COMPANION_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_COMPANION_2026.md)
  (durable spec in the Kochergina COMPANION shape, + sibling `.meta.md`) and
  [METODICHKA_BUHLER_V1_KOMMENTARII_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_KOMMENTARII_2026.md)
  — Russian commentary on all 17 flagged claims (8 FALSE misprint-class, 7 OVERSTATED,
  2 pedagogy-only), the Scherzl↔DCS case-government section (693/982 confirmed, 3.9 %
  dep-arc ceiling stated), the 8-row errata slice, Knauer cross-references, and the
  24-badge frequency annex. `claims.yml` gains 17 learner-facing `methodichka` fills
  (0 → 17; Apte precedent), regenerated into `claims.json`/`CLAIMS_VERIFIED.md`.
  Pre-print gate: every verdict awaits ⟦MG-виза⟧.

### Changed
- **A65 claim-level write-backs: HB-2, HB-10, HB-57, HB-100 now cite the probe that
  answered the author's note (H1276, Fable 5 `claude-fable-5`).** The four Bühler notes on
  the sheet `sanskritgrammar-a65-verdict-validation-disagreements_16.07.26` were discharged
  back on 16–17-07 by the H1049 fan-out — five research handoffs and two questions-log rows,
  not in-place edits — so the merged evidence was invisible at the point of use. Each entry
  now names its note, its discharging probe and the verdict, with the against-expectation
  results stated rather than smoothed: HB-57's translation check confirms neutralization but
  at Cramér's V 0.084 (significant, negligible); HB-100 stays UNTESTABLE and redirects to
  Zaliznyak's flag-free voice picture (T2607-24). HB-10 additionally gains an `mg_footnote` —
  the Whitney §1128 caveat now renders over the reading site, where the reader meets the
  erroneous "Acc. или Abl." itself, not only in the internal `note` field. M.G.-footnote
  tally 23 → 24.

## [0.4.0] - 2026-07-20
### Added
- **Scherzl's 1 168 case-government relations adjudicated against the DCS treebank (H1372, Opus 4.8 `claude-opus-4-8`).** Every governed-case relation in [`government_lexicon.jsonl`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/government_lexicon.jsonl) is checked, root by root, against the [dcs-conllu](https://github.com/gasyoun/dcs-conllu) dependency treebank (15 900 CoNLL-U files, 5.69 M tokens, 754 726 sentences) — new [`SCHERZL_GOVERNMENT_CORPUS_ADJUDICATION_2026.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/SCHERZL_GOVERNMENT_CORPUS_ADJUDICATION_2026.md) report, [`government_corpus_verdicts.tsv`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/government_corpus_verdicts.tsv) + richer [`government_vs_dcs_adjudication.jsonl`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/government_vs_dcs_adjudication.jsonl) (per-relation verdict + evidence), [`dcs_verb_government_profiles.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/dcs_verb_government_profiles.json) (corpus valency frame per verb), and the [`adjudicate_government_vs_dcs.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/adjudicate_government_vs_dcs.py) + [`aggregate_dcs_gov.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/aggregate_dcs_gov.py) builders.
  - **Result: Scherzl's 19th-century government catalogue is strongly corroborated.** Four pre-registered verdict tiers on two strictly-separated evidence layers — a direct dependency **government arc** (case-marked child of the verb; strong) and **co-occurrence measured against chance** (expected = verb_freq · corpus base-rate of the case). Verdicts: **693 CONFIRMED (59.3 %)**, **1 CONTRADICTED (0.1 %)**, 288 UNATTESTED-INSUFFICIENT (24.7 %), 186 NOT-ADJUDICABLE (15.9 %). On the **982 adjudicable** relations, **70.6 % are confirmed by a direct arc and just one is contradicted**.
  - **The one contradiction hand-adjudicates to no defect.** √arc + ablative is an `example_only` reading Scherzl himself marks `replaceable_by: instr`; the corpus attests exactly that instrumental alternant (arc governs Acc·14/Dat·9/**Ins·3**, no ablative) — system-vs-usage divergence, not a transcription error, so **zero errata routed**. The CONTRADICTED double gate (well-observed verb **and** below-half-chance co-occurrence) is deliberately conservative so a sparse parse cannot manufacture a contradiction — a case that co-occurs heavily (jñā + genitive) is never flagged just because the ~4 %-parsed treebank missed the arc.
  - **Honest caveats baked into the report.** The **~3.9 % dependency-parse ceiling** is the headline, not the confirmation rate: a zero dep-count is never disconfirming on its own, so CONFIRMED is a floor. Each relation matches its **most specific** DCS lemma (reading-stem first, anusvāra `ṁ→ṃ` normalisation recovering 11 prefixed verbs like `saṃdhā`/`praśaṃs`/`śaṃs`; bare root only as fallback) — never summing stem + root. NOT-ADJUDICABLE is dominated by lemma-form mismatches (Scherzl guṇa `sarj` vs DCS `sṛj`), not missing verbs; closing it needs a stem→root normaliser (guṇa/vṛddhi undo), left as a follow-up.

## [0.3.7] - 2026-07-17
### Changed
- **HB-10 (ā government) @WAITING closed; source xlsx committed (H1205, Sonnet 5
  `claude-sonnet-5`).** `index_Shertsl_Byuler_dopoln_180721.xlsx` was untracked (also
  the dangling link target of the [0.3.6] entry below) — now committed, so both that
  entry's blob link and this one resolve. Cross-checked HB-10's claim (Whitney §1128:
  adpositional ā governs only the ablative, not "Acc. or Abl." as Bühler's Russian
  edition states) against the sheet's own «Abl. в соединении с предлогами и наречиями»
  list (pp. 216–221) — ā appears there, and in no accusative-governing list anywhere
  in the sheet. Independent 19th-century corroboration, added to
  [`claims.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims.yml) HB-10's note; `CLAIMS_VERIFIED.md` regenerated.

## [0.3.6] - 2026-07-17
### Added
- **Government (Rektion) lexicon + 5-source verb-class/voice census from the Scherzl index (H1195, Opus 4.8 `claude-opus-4-8`).** Turned [`index_Shertsl_Byuler_dopoln_180721.xlsx`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/index_Shertsl_Byuler_dopoln_180721.xlsx) (Olga's collated Scherzl case-government catalogue) into four datasets under [`government_class_index/`](https://github.com/gasyoun/SanskritGrammar/tree/main/BuhlerLeitfaden_1923/government_class_index) + [README](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/README.md): [`government_structure.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/government_structure.json) (197 case-government sub-uses across 7 cases — 45 direct/33 indirect/119 none — page-anchored, with governing verbs/prefixes + glossed examples); [`government_lexicon.jsonl`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/government_lexicon.jsonl) (763 root/stem rows, **1 168 governed-case + 246 case-alternation relations**; valency profile instr 285 > acc 278 > abl 179 > dat 150 > gen 133 > loc 118 > nom 25); [`verb_class_voice_census.jsonl`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/verb_class_voice_census.jsonl) (per-root class + voice from index/Apte/Bühler joined to **Whitney** `roots.csv` + **Talmud** `whitney_talmud.json` — 697/763 join); [`verb_class_disagreements.csv`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/verb_class_disagreements.csv). **"Verb classes not equal to Whitney and Talmud" resolved into 3 honest kinds** (382 unique base roots): Western-vs-Indian dhātupāṭha differences (10, e.g. taḍ 10 vs 2, dṛś 1 vs 4 — the real answer), Bühler-idiosyncratic likely-typos (8, HB-60 family), join-ambiguous low-confidence (4); gold standard = the workbook's own 8 blue human-flags. Talmud adds ryad/tip/seṭ/pada morphoclass the 19th-c index lacks. Screening only — every conflict needs per-root verification before errata/A60 (follow-up in [H1195](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1195-Sonnet_SanskritGrammar_buhler-scherzl-government-and-verbclass-index_17.07.26.md)). Regenerate: [`build_government_class_index.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/government_class_index/build_government_class_index.py).

## [0.3.5] - 2026-07-17
### Changed
- **Aorist figure refreshed in HB-1/HB-20/HB-61 (H1140).** 2,452 / 0.31% -> 12,054 / 2.30%
  (feat_formation), which the old tense-code method undercounted by omitting root+thematic aorists.
  Verdicts unchanged (aorist stays rarest of the three past tenses; HB-61 ratio 1:25 -> ~1:4/~1:5).
  Found by the new cross-register consistency check.

## [0.3.4] - 2026-07-16
### Added
- **HB-21 (Урок XII.3б u-stem feminine -vī frequency) — MEASURED TRUE (H1044)** — new instrument [`u_stem_feminine_freq.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/u_stem_feminine_freq.py): the prior blocker ("needs lemma+gender+agreement joins the relational dump does not carry") didn't hold up — DCS lemmatizes guru/bahu to one lemma across genders, so a surface-form split of the already `feat_gender=Fem`-tagged tokens (gurv-/bahv- glide-inflected vs plain u-stem shape) needs no join at all. Testing Bühler's own two named examples: **guru — 95 -vī tokens vs 77 plain-u = 55.2%** (a real but narrow majority); **bahu — 150 -vī tokens vs 20 plain-u = 88.2%** (a strong majority). Both confirm "более употребительны" in the claimed direction, though not by an identical margin. Results: [`hb21_u_stem_feminine_freq.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/hb21_u_stem_feminine_freq.json). (Sonnet 5 `claude-sonnet-5`, [H1044](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1044-Sonnet_SanskritGrammar_u-stem-feminine-freq-hb21_16.07.26.md))

## [0.3.3] - 2026-07-16
### Added
- **HB-256 (Урок XXXII.3 suppletive comparative/superlative frequency) — MEASURED TRUE (H1042)** — new instrument [`suppletive_comparative_freq.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/suppletive_comparative_freq.py): ranked all 9 pairs Bühler names (antika/alpa/guru/dīrgha/praśasya/priya/bahu/yuvan/vṛddha → nedīyas·kanīyas·garīyas·drāghīyas·śreyas(jyāyas)·preyas·bhūyas·yavīyas·varṣīyas(jyāyas)) against every ADJ lemma ending in the same suffixes (103 comparative + 141 superlative types after excluding confirmed non-superlative homographs — ṣaṣṭha "sixth", vāsiṣṭha patronymic, etc.). **7/10 of the comparative top-10 and 6/10 of the superlative top-10 are named-set members** — bhūyas #1 (654 tok), śreyas #2, kanīyas #3, śreṣṭha #1 (2,952), bhūyiṣṭha #3 — confirming "наиболее часто" as an absolute-frequency claim. Results: [`hb256_suppletive_comparative_freq.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/hb256_suppletive_comparative_freq.json). (Sonnet 5 `claude-sonnet-5`, [H1042](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1042-Sonnet_SanskritGrammar_suppletive-comparative-freq-hb256_16.07.26.md))

## [0.3.2] - 2026-07-16
### Changed
- **HB-158 (Урок XX gender resolution across mixed-gender conjuncts) — SIZED, not "no instrument" (H1035)** — new probe [`gender_resolution_probe.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/gender_resolution_probe.py), reusing the same DCS head/deprel treebank slice ZalizniakOcherk_1978's [H1022](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/treebank_syntax_stats.py) opened: 1,847 mixed-gender NOUN `conj` groups exist, but restricting to genuine PREDICATE adjectives whose resolved gender covers the whole coordination (not an ordinary attributive adjective trivially agreeing with one conjunct) leaves **n = 4** in the entire annotated slice. 2/4 match the stated rule exactly; 2/4 show agreement with the nearest/first-listed conjunct instead — the RIVAL proximity/attraction strategy this entry's own note already anticipated from Whitney/Speijer. n=4 (2-for/2-against) is a genuine data desert, not a missing instrument — recorded with numbers so it is never re-derived. Results: [`hb158_gender_resolution_probe.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/hb158_gender_resolution_probe.json). (Sonnet 5 `claude-sonnet-5`, [H1035](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1035-Sonnet_SanskritGrammar_gender-resolution-probe-hb158_16.07.26.md))

## [0.3.1] - 2026-07-16
### Changed
- **HB-268 (Урок XXXIII dvigu proportions) — blocker MEASURED, not presumed (H1008 negative pilot)** — the H1004 structural compound tagger finds the NUM-first class, but its final-member gender census (5,763 clusters probed, 99.9% gender coverage) shows **56% masculine finals**: the surface class is dominated by numeral BAHUVRĪHIS (caturbhuja-type), which are precisely not dvigus. With compound-FUNCTION tagging absent from DCS (OCH-60 probe), the «большей частью / реже» proportions stay uncountable — dead end recorded with numbers so it is never re-derived. (Fable 5 `claude-fable-5`, [H1008](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1008-Fable_SanskritGrammar_root-shape-parser-och16_16.07.26.md))
### Added
- **8 FALSE claim-verification misprints transcribed into [`errata.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/errata.yml)** — the 0.3.0 entry below queued these as "candidates" but never actually wrote them; closed the gap (HB-60/133/186/199/200/211/219/372, `page: 0` + Урок/mdx-line locator, no printed pagination available for this book). `ERRATA.md` regenerated (8 open, 0 fixed). (Sonnet 5 `claude-sonnet-5`)

## [0.3.0] - 2026-07-15
### Added
- **Backlog FULLY DRAINED — 403 verified claims (H797)** — all 339 pending candidates verdicted by 6 parallel agents under a shared drain style guide (loc-alignment validation + manual spot-check of every FALSE at merge) and promoted as HB-65..HB-403: register tally **381 TRUE · 7 OVERSTATED · 8 FALSE · 7 UNTESTABLE · 23 M.G. footnotes**; [`claims_harvest.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims_harvest.yml) is `candidates: []`. Bühler's own grammar survives nearly untouched (3 new OVERSTATED, each on a concrete counterexample: pṝ→pūrayati, ūrṇoti, apatha); **all 8 FALSE are misprint-class** — sentences self-contradicted by the paradigm/example printed next to them («окончание āḥ» vs brahmahā; kroṣṭṛ for kroṣṭu; «a» for «aṅ»; krudh in a t/p/s list; «гласный» for «согласный»; «sam давать» for san; the viśvapā exception list; plus the core's «impf. VII кл.») — so the claims register doubles as an errata sweep of the 1923/2008 text, 8 localized candidates queued for errata.yml. (Fable 5 `claude-fable-5`)

## [0.2.1] - 2026-07-15
### Added
- **Russian-language folder README documenting the register findings** — [`README.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/README.md): по-русски, для читателя без английского — метод двух осей и триангуляция DCS/Уитни/Талмуд, итог 64 проверенных (58 TRUE · 4 OVERSTATED · 1 FALSE · 1 UNTESTABLE · 13 сносок М.Г.), шесть главных выводов (калибровка хеджей Бюлера vs Кочергина на одном числе -iṣya 56,8 %; редкое-прежде-частого; перевёрнутый перфект/имперфект; FALSE-опечатка «VII вм. VI»; корпусные сноски; двойная верификация PR #184), инструкция воспроизведения чисел и остаток фазы 2. Closes the gap that the register's synthesis/notes are English-only while the Kochergina register has its Russian reading-site overlay. (Fable 5 `claude-fable-5`)

## [0.2.0] - 2026-07-14
### Added
- **Claim-verification register (H797 Phase 2, first cross-grammar port)** — [`claims.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims.yml): 64 falsifiable grammatical assertions verified on the two axes (fact vs DCS-2021/Whitney 1889/Tolchelnikov-Talmud · pedagogy) — 58 TRUE, 4 OVERSTATED (the Урок-I "все времена имеют обе формы" absolute; ā+Acc government; genitive "всякого рода"; perfect claimed rarer than imperfect vs DCS 61,986 > 47,554), 1 FALSE (a-aorist "как impf. VII кл." beside its own thematic paradigm — likely a 1923 misprint for VI), 1 UNTESTABLE, 13 M.G. frequency footnotes (PPP = 29.8% of all verbal tokens; optative 9.3%; periphrastic future 14× rarer than simple; absolutive -ya 78.4%). Backlog: [`claims_harvest.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims_harvest.yml) — 339 candidates from the 6-reader full-book sweep (404 harvested, 65 promoted/merged). Rendered table: [`CLAIMS_VERIFIED.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/CLAIMS_VERIFIED.md). (Fable 5 `claude-fable-5`)
- **Seed slice (same day, concurrent session — absorbed into the register above)** — [PR #184](https://github.com/gasyoun/SanskritGrammar/pull/184) landed BU-1..BU-5 + a 40-candidate harvest + the book-local battery [`verify_claims_dcs.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/verify_claims_dcs.py) (kept — it independently reproduces the tense/mood shares, imperative person distribution and PPP suffix split via `tense_case_data.json`). Reconciliation: BU-1→HB-57, BU-4→HB-38, BU-5→HB-56 (double-verified), BU-3 promoted as HB-64 (imperative 2nd person 62.7%, cross-confirms Kochergina HK-17 to 0.3pp); BU-2's FALSE grading of the aorist «равноправно» claim re-graded TRUE in HB-61 — the same clause says «редких форм», so «равноправно» is semantic interchangeability, not frequency parity (reconciliation recorded in HB-61's note). (Sonnet 5 `claude-sonnet-5`)

## [0.1.0] - 2026-07-07
### Added
- Extracted Markdown via Word97 piece-table parsing, then a formatting-faithful
  LibreOffice+pandoc reconversion (italics, rowspan/colspan paradigm tables
  preserved — 97 grid tables, the highest of any book here).
- Converted `.docx` → `.md`/`.mdx` via the `/docx-to-md` skill (Pandoc GFM with
  grid tables, images extracted to `Buhler_Unicode_media/`, UTF-8 Devanagari
  intact).
- Initial mint: reprint source (Stockholm, 1923; electronic edition v2.0 by
  N. P. Likhushina).

_Dr. Mārcis Gasūns_
