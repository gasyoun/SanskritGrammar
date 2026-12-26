# Русско-первый конкорданс Бюлера — урок XV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:consonant-stems`, `sangram-article:imperative-optative` |
| Уитни 1889 | `whitney-sec:369-375`, `whitney-sec:739` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 19 (buhler-1923.XV.9b365bbe, buhler-1923.XV.df3841d5, buhler-1923.XV.01fef83f …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 4 |
| kochergina | 3 | 0 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XV.8f6475ae` | `knauer-1908.4.8f6475ae` | 1.0 |
| `buhler-1923.XV.f1c9ae55` | `knauer-1908.4.f1c9ae55` | 1.0 |
| `buhler-1923.XV.d8cb7dc6` | `knauer-1908.4.d8cb7dc6` | 1.0 |
| `buhler-1923.XV.05c476ae` | `knauer-1908.4.a78807b6` | 0.969 |
| `buhler-1923.XV.b5cb4c1a` | `knauer-1908.4.5dfd01af` | 0.964 |
| `buhler-1923.XV.48d6e405` | `knauer-1908.10.86586ddc` | 0.94 |
| `buhler-1923.XV.01fef83f` | `knauer-1908.10.49892a2c` | 0.915 |
| `buhler-1923.XV.b5cb4c1a` | `kochergina-1998.XIX.b5cb4c1a` | 1.0 |
| `buhler-1923.XV.c14e9d6f` | `kochergina-1998.XVI.c14e9d6f` | 1.0 |
| `buhler-1923.XV.c14e9d6f841d` | `kochergina-1998.XVI.c14e9d6f` | 1.0 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-102` | I, VI, XV, XVI | ✅ |
| `frish:pc-253` | XLVI, XV, XVIII | ✅ |
| `frish:pc-296` | VI, XLV, XLVIII, XV | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | ✅ |
| `knauer-fraza:Nr.4` | XV, XVI, XVII, XXXV | ✅ |
| `kochergina-lesson:XIV` | XIV, XV, XVII | ✅ |
| `kochergina-lesson:XIX` | XLIV, XV, XVI | ✅ |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | ✅ |
| `zalizniak-1978-sec:226` | XV, XVI | ✅ |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | — |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 5 совпадений упражнений (scripts/data/matches.json): buhler-1923.XV.351 «लोकस्य स्रष्टृभ्यो वसूनां दातृभ्यो देवेभ्यो नमो नमः» ↔ knauer-1908.4.81 (exact 1.0); XV.350 «शास्त्रस्य कर्त्रे पाणिनये नमः» ↔ kochergina-1998.XIX.461 (exact 1.0); XV.352 «Imperativus Ātmanepada» ↔ kochergina-1998.XVI.380 (iast 1.0); XV.348 «मुक्तय ईश्वरः सृष्टेः कर्ता मनुष्यैर्भक्त्या … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 16 |
| Из них `WIRED` (якорь резолвится в файле репо) | 12 |
| Из них `EXTERNAL` (страница вне репо) | 4 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 12 |
| Тем | 3 |
| Лемм в лемма-слое | 4 |
| Деванагарских строк урока | 19 |
| Вердикты провенанса строк | invented 9, quotation 2 |
| Лучший containment по строке | 1.0 |
| Строк `corpus_layer.tsv` | 0 |

### 5.2. Не измерено (и не должно подаваться как результат)

| Величина | Почему |
|---|---|
| Точность русских переводов | Слепого второго прохода не было |
| Маршрут заимствования (Бюлер ↔ Кнауэр ↔ Кочергина) | Уровни 1–2 дают тождество текста, не историю передачи |
| Полнота русских свидетелей | Фриш / Коссович / Akshara / Лихушина не подключены (§ 2) |
| Сверка с печатной страницей 1923 г. | Дефекты отнесены к оцифровке по второму свидетелю |

## 6. Остатки урока

- — разрывов якорей не найдено.

---

_Гасунс_
