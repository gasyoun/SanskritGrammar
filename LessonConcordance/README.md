# LessonConcordance — поурочный конкорданс Бюлера (урок × все источники)

_Created: 01-10-2026 · Last updated: 17-12-2026_

**[Уроки I–XLVIII и обратный указатель по книгам](reports/BOOK_TO_BUHLER.md)** · [Урок XXX](reports/RU_CONCORDANCE_XXX.md) · [Урок XXXI](reports/RU_CONCORDANCE_XXXI.md)

Нажмите номер урока, затем локус в таблице. Вернуться к другим урокам на ту же тему
можно по номерам в графе «Обратные уроки» или через указатель. Ссылки закреплены
за редакцией источников, а не за перемещающейся веткой. В словаре Фриша `pc` обозначает
печатную страницу словаря. Если браузер не выделил текст, найдите, например, `<pc>111`.
Наличие ссылки само по себе не подтверждает утверждения и не меняет статус приёмки.

Для каждого урока [Бюлера-1923](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/Buhler_Unicode/)
(48 уроков) и каждой темы внутри него — связи с локусами всех остальных
оцифрованных источников сайта. Зерно связи «урок+тема» (голос MG D2),
лемма-слой для проверки полноты грамматик, per-topic вердикты по гипотезе
об исключениях. План и решения D1–D16:
[docs/BUHLER_LESSON_CONCORDANCE_PLAN_2026/](https://github.com/gasyoun/SanskritGrammar/tree/main/docs/BUHLER_LESSON_CONCORDANCE_PLAN_2026);
пилот — хендофф
[H5595](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H5595-OxAlpha_SanskritGrammar_buhler-lesson-concordance-pilot_01.10.26.md).

Как читать готовый урок (образец — XXX, все слои сразу):
[docs/BUHLER_LESSON_XXX_GUIDE_2026-12-07.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/BUHLER_LESSON_XXX_GUIDE_2026-12-07.md) —
маршрут чтения, пять тем, реестр утверждений, опечатки, корпусные числа и команды
перегенерации. Урок XXXI (числительные) —
[docs/BUHLER_LESSON_XXXI_GUIDE_2026-12-13.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/BUHLER_LESSON_XXXI_GUIDE_2026-12-13.md) — 31 строка-связь и матрица «тема × книга». Метод «урок-первым» (F1–F13) —
[DECISIONS_BUHLER_LESSON_FIRST_2026-12-02/](https://github.com/gasyoun/SanskritGrammar/tree/main/docs/DECISIONS_BUHLER_LESSON_FIRST_2026-12-02).

## Слои

- [typed_link_buhler_lessons.tsv](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/typed_link_buhler_lessons.tsv) —
  Type-D датасет (10 колонок по
  [TYPED_LINK_ID_GRAMMAR.md](https://github.com/gasyoun/Uprava/blob/main/TYPED_LINK_ID_GRAMMAR.md) §1;
  anchor `buhler-topic:<урок>.<тема>`, target — локус источника: `whitney-sec`, `kochergina-lesson`,
  `knauer-fraza`, `zalizniak-1978-sec`, `sangram-article`, `dhatu`, `talmud`, …).
  Линт: [kosha typed_link_lint.py](https://github.com/gasyoun/kosha/blob/main/scripts/typed_link_lint.py) — 0 ошибок обязательно.
- [topics.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/topics.yml) —
  контролируемый словарь тем (версионируется, D13), вердикты об исключениях с цитатами локусов,
  лемма-таблица урока (корень × З-1975 × З-1978 × crosswalk-покрытие).
- [catalog.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/catalog.mdx) —
  сгенерированная студенческая страница (генератор, не руки).
- [occurrence_roundtrip.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/occurrence_roundtrip.mdx) —
  пилот «вхождение → статья MW → источник»: `kāraya` (корпус, Hitop 3.102.5, урок XVIII) и
  `taptum` (учебник, C0045, урок XXX); индекс статей ключуется нативным MW L
  ([mw_entries.tsv](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/occurrence_roundtrip/mw_entries.tsv)).
  Проверка round-trip и якорей — [check_occurrence_roundtrip.py](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/check_occurrence_roundtrip.py).
- [COMPARISON_METHOD.md](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/COMPARISON_METHOD.md) —
  методика четырёхуровневого сравнения (дословно · орфографический вариант ·
  адаптация · неразрешимо), разобранное сравнение 30-1 ↔ Кнауэр 19.5 и три контроля
  (положительный, отрицательный, опровергающий); отделяет измеренные величины от
  неизмеренной точности переводов. Проверка — [check_comparison_method.py](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/check_comparison_method.py).


## Русско-первый слой (H8816)

- [`reports/RU_CONCORDANCE_XVIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XVIII.md) +
  [`..._XVIII_EVIDENCE.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XVIII_EVIDENCE.md) и
  [`reports/RU_CONCORDANCE_XXX.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXX.md) +
  [`..._XXX_EVIDENCE.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXX_EVIDENCE.md) —
  тот же курированный материал в читательском порядке: читательская часть (русские свидетели первыми,
  честные пробелы) и доказательная (нерусский аппарат: Уитни, Apte, Speyer, Sangram, Pāṇini, DCS;
  оба направления упражнений; покрытие, цена, остатки).
- [`RU_CONCORDANCE_METHODOLOGY_2026.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/RU_CONCORDANCE_METHODOLOGY_2026.md) —
  оценка метода: чем русско-первый порядок НЕ является (не иерархия доказательности, не датасет,
  не публикация), где упирается (конвенции локуса, не курирование) и три варианта следующей партии с ценой.
- Генератор: [`scripts/build_russian_concordance.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_russian_concordance.py)
  (`--check` — побайтовая сверка отчётов, обратного указателя и машинной сводки `reports/ru_concordance_coverage.json` с данными; данные свидетелей и рендер — `scripts/ru_concordance_data.py`, `scripts/ru_concordance_render.py`).

## Указатели на существующие регистры (D3 — индекс, не дубль)

Посев и обратные ссылки: [claims.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims.yml)
(HB-утверждения урока), [Concordance/catalog.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/Concordance/catalog.mdx)
(общие предложения), [corpus_layer.tsv](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/corpus_layer/corpus_layer.tsv)
(леммы с DCS-частотами), [WHITNEY_CONCORDANCE_SANGRAM_KOCHERGINA_2026.md](https://github.com/gasyoun/SanskritGrammar/blob/main/WHITNEY_CONCORDANCE_SANGRAM_KOCHERGINA_2026.md)
(свидетельские вердикты). В kosha-манифест датасет не регистрируется до Q2.1 unified release (прецедент D2b).

## Транспорт

Один урок = один дренажный проход (хендофф); DoD — план-док § «Definition of Done».
Автопроверка гипотезы об исключениях: вердикт по каждой теме копится в topics.yml.

Экспорт гид-слоёв (route:/gaps:) в клубный сервис Systema:
[`scripts/export_lesson_first_guides.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/export_lesson_first_guides.py)
пишет `resources/data/lesson_first_guides.json` дословно из topics.yml; после любой правки route:/gaps: — прогон
`python scripts/export_lesson_first_guides.py --check --out <Systema>/resources/data/lesson_first_guides.json`
(байт-сверка, Z9V фаза 2).

Канонический генератор клубного конкорданса (H9062):
[`scripts/export_grammar_concordance.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/export_grammar_concordance.py)
проектирует topics.yml (все 48 уроков, включая лемма-слой root/gloss/z1975/z1978/crosswalk) в
`resources/data/grammar_concordance.json`; topics.yml — единственный источник правды, править клубный JSON руками запрещено.
После любой правки topics.yml — прогон
`python scripts/export_grammar_concordance.py --check --out <Systema>/resources/data/grammar_concordance.json`
(байт-сверка; контракт проекции закреплён тестами `tests/test_concordance_export.py`).

### Как обновить координаты ссылок в GitHub

Для текстов новой редакции пересоберите [индекс строк](buhler_source_lines.json) по полному SHA сохранённого коммита. Из корня репозитория:

```sh
python scripts/buhler_crosslinks.py "$(git rev-parse HEAD)" > LessonConcordance/buhler_source_lines.json
python scripts/build_russian_concordance.py
python scripts/build_russian_concordance.py --check
```

Проверьте изменения индекса перед коммитом. Неразрешённый локус остаётся текстом с пометкой. Ссылки в отдельных авторских руководствах XXX и XXXI фиксируют просмотренную редакцию и не изменяются этой командой.

_Гасунс_
