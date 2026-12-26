# Русско-первый конкорданс Бюлера — урок XXXV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXXV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXXV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Apte 1885 (синтаксис) | `apte:192` |
| Sangram | `sangram-article:imperative-optative`, `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:566`, `whitney-sec:570-571`, `whitney-sec:599-604`, `whitney-sec:603-604`, `whitney-sec:604` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 20 (buhler-1923.XXXV.d721df49, buhler-1923.XXXV.53420df9, buhler-1923.XXXV.1ebfc66d …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 0 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXXV.93b11d15` | `knauer-1908.12.1d3bc9cc` | 0.951 |
| `buhler-1923.XXXV.c8d9fc55` | `knauer-1908.12.b8a7096b` | 0.895 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-104` | XLIII, XXXV | ✅ |
| `frish:pc-105` | XXIX, XXXV | ✅ |
| `frish:pc-133` | XXXV | ✅ |
| `frish:pc-280` | XLIII, XLIV, XLVI, XXXV | ✅ |
| `frish:pc-287` | I, XLIV, XLV, XLVIII, XVI, XXXV | ✅ |
| `frish:pc-297` | X, XLIV, XLVII, XLVIII, XXXV | ✅ |
| `frish:pc-332` | X, XLIV, XXXV, XXXVIII | ✅ |
| `frish:pc-36` | XLIII, XLVIII, XVIII, XXXV, XXXVII | ✅ |
| `frish:pc-43` | XLIII, XLV, XLVIII, XXIX, XXXV | ✅ |
| `knauer-fraza:Nr.12` | XLII, XXXV, XXXVI, XXXVII | ✅ |
| `knauer-fraza:Nr.4` | XV, XVI, XVII, XXXV | ✅ |
| `kochergina-lesson:IV` | XXXV | ✅ |
| `kochergina-lesson:XII` | XI, XIV, XVI, XVII, XXXV | ✅ |
| `kochergina-lesson:XVI` | XLII, XXXV, XXXVI, XXXVII, XXXVIII | ✅ |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | ✅ |
| `kochergina-lesson:XXVI` | XI, XXIII, XXV, XXVIII, XXXI, XXXV | ✅ |
| `zalizniak-1978-sec:122` | XVI, XVII, XXXV | ✅ |
| `zalizniak-1978-sec:134` | XLII, XXXV | ✅ |
| `zalizniak-1978-sec:135` | XXXV, XXXVI | ✅ |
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

- 1 совпадение (scripts/data/matches.json): buhler-1923.XXXV.812 ↔ knauer-1908.12.272, score 0.956 — сомaṁ sunvatām (Nr.12.2) переиспользует предложение упражнения урока (vanavṛkṣān dhunvānasya…)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 33 |
| Из них `WIRED` (якорь резолвится в файле репо) | 26 |
| Из них `EXTERNAL` (страница вне репо) | 7 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 25 |
| Тем | 5 |
| Лемм в лемма-слое | 10 |
| Деванагарских строк урока | 20 |
| Вердикты провенанса строк | invented 11, quotation 1 |
| Лучший containment по строке | 0.642 |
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
