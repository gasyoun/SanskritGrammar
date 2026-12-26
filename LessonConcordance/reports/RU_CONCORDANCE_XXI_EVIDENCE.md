# Русско-первый конкорданс Бюлера — урок XXI: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXI.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXI.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:consonant-stems` |
| Уитни 1889 | `whitney-sec:180-183`, `whitney-sec:217-219`, `whitney-sec:218-219`, `whitney-sec:222-223` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 24 (buhler-1923.XXI.d7a6a9fd, buhler-1923.XXI.568c249c, buhler-1923.XXI.3e09c428 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 1 | 4 |
| kochergina | 1 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXI.e9f94114` | `knauer-1908.5.e9f94114` | 1.0 |
| `buhler-1923.XXI.1e0db4ab` | `knauer-1908.5.699b7098` | 0.96 |
| `buhler-1923.XXI.020c6233` | `knauer-1908.5.f1cfd129` | 0.952 |
| `buhler-1923.XXI.4ab7f1f2` | `knauer-1908.5.217aef94` | 0.939 |
| `buhler-1923.XXI.e429cdfd` | `knauer-1908.5.b4bc5b70` | 0.898 |
| `buhler-1923.XXI.d7a6a9fd` | `kochergina-1998.XIV.d7a6a9fd` | 1.0 |
| `buhler-1923.XXI.568c249c` | `kochergina-1998.XIV.8bc5e50c` | 0.957 |
| `buhler-1923.XXI.f6b29c45` | `kochergina-1998.XXX.197e6d1a` | 0.947 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-126` | XLV, XLVII, XXI | ✅ |
| `frish:pc-138` | XLV, XXI | ✅ |
| `frish:pc-340` | XL, XLIII, X, XLV, XLVIII, XXI | ✅ |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | ✅ |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | ✅ |
| `kochergina-lesson:XXX` | XXI, XXII | ✅ |
| `zalizniak-1978-sec:34` | XX, XXI, XXVII, XXVIII | ✅ |
| `zalizniak-1978-sec:45` | XIII, XXI | ✅ |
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

- 4 совпадения (scripts/data/matches.json): buhler-1923.XXI.464 ↔ kochergina-1998.XIV.299, exact 1.0; XXI.465 ↔ kochergina-1998.XIV.300, 0.958 (у Кочергиной nīrujasya против nīrujastu); XXI.475 ↔ knauer-1908.5.96, exact 1.0; XXI.484 (N. V. sg. upānat) ↔ kochergina-1998.XXX.758, 0.947

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 19 |
| Из них `WIRED` (якорь резолвится в файле репо) | 13 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 14 |
| Тем | 5 |
| Лемм в лемма-слое | 7 |
| Деванагарских строк урока | 24 |
| Вердикты провенанса строк | invented 13, quotation 2 |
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
