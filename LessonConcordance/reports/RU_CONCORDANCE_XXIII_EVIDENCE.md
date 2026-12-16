# Русско-первый конкорданс Бюлера — урок XXIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:present-perfect-participles` |
| Уитни 1889 | `whitney-sec:442-447`, `whitney-sec:444-449`, `whitney-sec:450`, `whitney-sec:463-470`, `whitney-sec:655` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 18 (buhler-1923.XXIII.a286e60f, buhler-1923.XXIII.fdb9e45b, buhler-1923.XXIII.16b2bb6f …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 4 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXIII.716c2095` | `knauer-1908.7.716c2095` | 1.0 |
| `buhler-1923.XXIII.1ae4ec45` | `knauer-1908.7.1ae4ec45` | 1.0 |
| `buhler-1923.XXIII.09816b6d` | `knauer-1908.7.09816b6d` | 1.0 |
| `buhler-1923.XXIII.6acf79c5` | `knauer-1908.7.ed9c1ebe` | 0.984 |
| `buhler-1923.XXIII.978f6dda` | `knauer-1908.7.8a72dca7` | 0.958 |
| `buhler-1923.XXIII.130ab192` | `knauer-1908.7.542d9f10` | 0.941 |
| `buhler-1923.XXIII.38e9ba75` | `knauer-1908.7.1a241ded` | 0.935 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-151` | XXIII | ✅ |
| `frish:pc-241` | XXIII | ✅ |
| `frish:pc-315` | XXIII | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | ✅ |
| `knauer-fraza:Nr.7` | XX, XXIII, XXIV, XXV, XXXII | ✅ |
| `kochergina-lesson:XXIX` | XX, XXII, XXIII, XXIV, XXXII | ✅ |
| `kochergina-lesson:XXVI` | XI, XXIII, XXV, XXVIII, XXXI, XXXV | ✅ |
| `kochergina-lesson:XXXI` | XXIII, XXV, XXVI, XXXI | ✅ |
| `zalizniak-1978-sec:185` | XXIII, XXXII | ✅ |
| `zalizniak-1978-sec:91` | XXIII, XXIV | ✅ |
| `zalizniak-1978-sec:93` | XXIII, XXXII | ✅ |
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

- 3 точных совпадения упражнений с Knauer (scripts/data/matches.json, все exact 1.0): buhler-1923.XXIII.510 ↔ knauer-1908.7.140 (जीवतः पुत्रस्य मुखं पश्यन्तौ पितरौ तुष्यतः — причастия), XXIII.513 ↔ knauer-1908.7.141 (कुप्यते मा कुप्यत), XXIII.517 ↔ knauer-1908.7.145 (गुरुषु पिताचार्यो माता च गरीयांसः — сравнительная garīyāṃsaḥ) — Nr.7 Кнауэра = упражнение-двой … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 24 |
| Из них `WIRED` (якорь резолвится в файле репо) | 17 |
| Из них `EXTERNAL` (страница вне репо) | 7 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 18 |
| Тем | 5 |
| Лемм в лемма-слое | 3 |
| Деванагарских строк урока | 18 |
| Вердикты провенанса строк | adapted 1, invented 13, quotation 1 |
| Лучший containment по строке | 0.829 |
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
