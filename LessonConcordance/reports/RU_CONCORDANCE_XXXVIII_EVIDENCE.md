# Русско-первый конкорданс Бюлера — урок XXXVIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXXVIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXXVIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:preverbs`, `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:1086-1091`, `whitney-sec:610-618`, `whitney-sec:626-633` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — 2 строк `corpus_layer.tsv`; см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 22 (buhler-1923.XXXVIII.5ec39349, buhler-1923.XXXVIII.ae65733c, buhler-1923.XXXVIII.679c69e7 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 2 | 5 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXXVIII.a589041a` | `knauer-1908.11.a589041a` | 1.0 |
| `buhler-1923.XXXVIII.1864a4ef` | `knauer-1908.11.1864a4ef` | 1.0 |
| `buhler-1923.XXXVIII.5c6a7179` | `knauer-1908.11.8adebf7f` | 0.966 |
| `buhler-1923.XXXVIII.1bdc8c31` | `knauer-1908.11.d7d46730` | 0.925 |
| `buhler-1923.XXXVIII.78c61293` | `knauer-1908.11.20fb75d8` | 0.925 |
| `buhler-1923.XXXVIII.698b643a` | `knauer-1908.11.7e946c38` | 0.922 |
| `buhler-1923.XXXVIII.6fd6f95e` | `knauer-1908.11.81339314` | 0.892 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-121` | VI, XXXVIII | ✅ |
| `frish:pc-199` | XXXVIII | ✅ |
| `frish:pc-243` | VIII, XLVIII, XXXVIII | ✅ |
| `frish:pc-293` | XLIV, XIV, XXVIII, XXXVIII | ✅ |
| `frish:pc-327` | XXXVIII | ✅ |
| `frish:pc-332` | X, XLIV, XXXV, XXXVIII | ✅ |
| `frish:pc-48` | XLIV, XLV, XVIII, XXXVIII | ✅ |
| `frish:pc-50` | XLIV, XLV, XVIII, XXXVIII | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | ✅ |
| `kochergina-lesson:XVI` | XLII, XXXV, XXXVI, XXXVII, XXXVIII | ✅ |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | ✅ |
| `zalizniak-1978-sec:126-129` | XXXVIII | ✅ |
| `zalizniak-1978-sec:129` | XL, XXX, XXXVIII | ✅ |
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

- 4 совпадения упражнений с Knauer Nr. 11 (scripts/data/matches.json: buhler-1923.XXXVIII.875/.877/.880/.891 ↔ knauer-1908.11.*)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 21 |
| Из них `WIRED` (якорь резолвится в файле репо) | 16 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 16 |
| Тем | 4 |
| Лемм в лемма-слое | 7 |
| Деванагарских строк урока | 22 |
| Вердикты провенанса строк | adapted 2, invented 23, quotation 6, unknown 1 |
| Лучший containment по строке | 1.0 |
| Строк `corpus_layer.tsv` | 2 |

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
