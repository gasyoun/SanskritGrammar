# Русско-первый конкорданс Бюлера — урок III: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_III.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_III.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:278-301`, `whitney-sec:327-330`, `whitney-sec:751-752` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 17 (buhler-1923.III.2c5cc389, buhler-1923.III.161d37f0, buhler-1923.III.4993ef61 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 2 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.III.a1771091` | `knauer-1908.1.a1771091` | 1.0 |
| `buhler-1923.III.c741cacf` | `knauer-1908.1.c741cacf` | 1.0 |
| `buhler-1923.III.d7ea9942` | `knauer-1908.1.a2b8d233` | 0.852 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-131` | III, VI, XII, XLVII, XLVIII, XIV | ✅ |
| `frish:pc-274` | III, XI, XXVIII | ✅ |
| `frish:pc-276` | III, XI, XXVIII | ✅ |
| `frish:pc-309` | III, XLV, XIV, XXVII | ✅ |
| `frish:pc-310` | III, XLV, XIV, XXVII, XXVIII | ✅ |
| `frish:pc-316` | III | ✅ |
| `frish:pc-322` | III, XLIII, XLV | ✅ |
| `frish:pc-337` | III, V, XXXVII | ✅ |
| `frish:pc-349` | III, XLI, XLIII, XIX | ✅ |
| `frish:pc-52` | III, VIII, XLIII, XLV, XLVIII, XVII | ✅ |
| `frish:pc-72` | III, IV, XI | ✅ |
| `frish:pc-86` | III, XLV | ✅ |
| `frish:pc-93` | III, IV, XLVII, XXVI | ✅ |
| `kochergina-lesson:IX` | II, III | ✅ |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | ✅ |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | ✅ |
| `zalizniak-1978-sec:117-121` | III | ✅ |
| `zalizniak-1978-sec:71` | III | ✅ |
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

- —

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 24 |
| Из них `WIRED` (якорь резолвится в файле репо) | 19 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 20 |
| Тем | 4 |
| Лемм в лемма-слое | 12 |
| Деванагарских строк урока | 17 |
| Вердикты провенанса строк | invented 15 |
| Лучший containment по строке | 0.683 |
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
