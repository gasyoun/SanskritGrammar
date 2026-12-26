# Русско-первый конкорданс Бюлера — урок XXII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:consonant-stems` |
| Уитни 1889 | `whitney-sec:383-392`, `whitney-sec:412-419`, `whitney-sec:438-441` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 16 (buhler-1923.XXII.78dfec29, buhler-1923.XXII.dedd419c, buhler-1923.XXII.05b83a2e …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 1 | 3 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXII.2620cd19` | `knauer-1908.6.2620cd19` | 1.0 |
| `buhler-1923.XXII.5d70e50d` | `knauer-1908.6.f15cb997` | 0.938 |
| `buhler-1923.XXII.874c27bc` | `knauer-1908.6.10334539` | 0.926 |
| `buhler-1923.XXII.8acd5952` | `knauer-1908.5.e6b3513d` | 0.925 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | ✅ |
| `knauer-fraza:Nr.6` | IX, XX, XXII, XXIV, XXV | ✅ |
| `kochergina-lesson:XXIX` | XX, XXII, XXIII, XXIV, XXXII | ✅ |
| `kochergina-lesson:XXX` | XXI, XXII | ✅ |
| `zalizniak-1978-sec:100` | XXII | ✅ |
| `zalizniak-1978-sec:90` | XXII | ✅ |
| `zalizniak-1978-sec:92` | XXII | ✅ |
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

- 2 совпадения упражнений с Knauer (scripts/data/matches.json: buhler-1923.XXII.497 ↔ knauer-1908.5.97, score 0.928; buhler-1923.XXII.498 ↔ knauer-1908.6.124, exact 1.0)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 17 |
| Из них `WIRED` (якорь резолвится в файле репо) | 12 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 11 |
| Тем | 4 |
| Лемм в лемма-слое | 1 |
| Деванагарских строк урока | 16 |
| Вердикты провенанса строк | invented 11, quotation 1 |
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
