# Русско-первый конкорданс Бюлера — урок IV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_IV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_IV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:174-179`, `whitney-sec:335-343`, `whitney-sec:751-758` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 31 (buhler-1923.IV.ffe41fa8, buhler-1923.IV.73a6e3cf, buhler-1923.IV.f44679fa …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 4 |
| kochergina | 3 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.IV.ffe41fa8` | `knauer-1908.10.ffe41fa8` | 1.0 |
| `buhler-1923.IV.2057821f` | `knauer-1908.2.2057821f` | 1.0 |
| `buhler-1923.IV.8c1908ad` | `knauer-1908.10.8c1908ad` | 1.0 |
| `buhler-1923.IV.a90f58d2` | `knauer-1908.2.be84510c` | 0.949 |
| `buhler-1923.IV.7b565956` | `knauer-1908.10.4fe53ead` | 0.947 |
| `buhler-1923.IV.b8b7c701` | `knauer-1908.2.cd7859f2` | 0.938 |
| `buhler-1923.IV.e7c2d2d6` | `knauer-1908.2.db5a6658` | 0.842 |
| `buhler-1923.IV.e7c2d2d6` | `kochergina-1998.XIII.e7c2d2d6` | 1.0 |
| `buhler-1923.IV.b8b7c701` | `kochergina-1998.XIII.b8b7c701` | 1.0 |
| `buhler-1923.IV.95c8e8b4` | `kochergina-1998.VI.95c8e8b4` | 1.0 |
| `buhler-1923.IV.8e29edc2` | `kochergina-1998.VI.95c8e8b4` | 0.857 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-224` | IV, XLIV, XLV, XXIX | ✅ |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | ✅ |
| `frish:pc-244` | IV, V, XL, IX, XX | ✅ |
| `frish:pc-249` | IV, XL, XLIV, XLVII | ✅ |
| `frish:pc-250` | IV, XLV, XLVI | ✅ |
| `frish:pc-72` | III, IV, XI | ✅ |
| `frish:pc-93` | III, IV, XLVII, XXVI | ✅ |
| `knauer-fraza:Nr.10` | IV, VI, XIV, XVI, XVII | ✅ |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | ✅ |
| `kochergina-lesson:VI` | I, IV, V, XIX | ✅ |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | ✅ |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | ✅ |
| `zalizniak-1978-sec:117` | IV | ✅ |
| `zalizniak-1978-sec:44` | IV, V, XIX | ✅ |
| `zalizniak-1978-sec:84` | IV, V, VI, XII | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | — |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | — |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 3 совпадения упражнений с Kochergina XIII (scripts/data/matches.json: buhler-1923.IV.50 ↔ kochergina-1998.XIII.268, exact 1.0; IV.52 ↔ XIII.263, exact 1.0; IV.72 ↔ XIII.264, score 0.95)
- 3 совпадения упражнений с Knauer (IV.51 ↔ knauer-1908.10.207, exact; IV.61 ↔ knauer-1908.10.208, exact; IV.67 ↔ knauer-1908.2.17, exact)
- 2 совпадения sandhi-примеров с Kochergina VI (IV.92 «agnī rocate» ↔ kochergina-1998.VI.51, exact; IV.91 «agniḥ rocate» ↔ тот же локус, 0.86)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 22 |
| Из них `WIRED` (якорь резолвится в файле репо) | 10 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 18 |
| Тем | 4 |
| Лемм в лемма-слое | 6 |
| Деванагарских строк урока | 31 |
| Вердикты провенанса строк | invented 30 |
| Лучший containment по строке | 0.662 |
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
