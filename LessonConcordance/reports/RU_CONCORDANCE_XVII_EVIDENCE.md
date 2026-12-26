# Русско-первый конкорданс Бюлера — урок XVII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XVII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XVII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:imperative-optative` |
| Уитни 1889 | `whitney-sec:354-359`, `whitney-sec:361`, `whitney-sec:564-566` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 20 (buhler-1923.XVII.26999690, buhler-1923.XVII.b1ab1a63, buhler-1923.XVII.8efc425d …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 5 | 2 |
| kochergina | 0 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XVII.8efc425d` | `knauer-1908.3.8efc425d` | 1.0 |
| `buhler-1923.XVII.e31ac464` | `knauer-1908.4.e31ac464` | 1.0 |
| `buhler-1923.XVII.d9bb3318` | `knauer-1908.10.d9bb3318` | 1.0 |
| `buhler-1923.XVII.f5d1d4a6` | `knauer-1908.4.f5d1d4a6` | 1.0 |
| `buhler-1923.XVII.f11154dc` | `knauer-1908.4.f11154dc` | 1.0 |
| `buhler-1923.XVII.83cbad56` | `knauer-1908.10.3d8efed4` | 0.949 |
| `buhler-1923.XVII.8b3ac1c7` | `knauer-1908.10.13b7b47f` | 0.929 |
| `buhler-1923.XVII.8b3ac1c7` | `kochergina-1998.XII.86ad0662` | 0.937 |
| `buhler-1923.XVII.76d2fbf8` | `kochergina-1998.XVI.c14e9d6f` | 0.85 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-146` | I, XLVI, XLVII, XVII | ✅ |
| `frish:pc-239` | XLVI, XLVII, XVII | ✅ |
| `frish:pc-52` | III, VIII, XLIII, XLV, XLVIII, XVII | ✅ |
| `knauer-fraza:Nr.10` | IV, VI, XIV, XVI, XVII | ✅ |
| `knauer-fraza:Nr.3` | II, XIV, XVII, XXVI | ✅ |
| `knauer-fraza:Nr.4` | XV, XVI, XVII, XXXV | ✅ |
| `kochergina-lesson:XII` | XI, XIV, XVI, XVII, XXXV | ✅ |
| `kochergina-lesson:XIV` | XIV, XV, XVII | ✅ |
| `zalizniak-1978-sec:122` | XVI, XVII, XXXV | ✅ |
| `zalizniak-1978-sec:97-98` | XVII | ✅ |
| `zalizniak-1978-sec:99` | XVI, XVII | ✅ |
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

- 5 совпадений упражнений (scripts/data/matches.json): XVII.392 «जामातरः श्वशुरान्स्नुषाः श्वश्रूर्दुहितरश्च पुत्राश्च पितरौ सेवेरन्» ↔ knauer-1908.10.218 (exact 1.0); XVII.390 «संदिग्धां नावं नारोहेत्» ↔ knauer-1908.4.78 (exact 1.0); XVII.396 «नौषु नृणां युद्धमभवत्» ↔ knauer-1908.4.79 (exact 1.0); XVII.387 «ग्रामण्यां स्तेनाः शरानमुञ्चन्» ↔ knauer-1908.3.62 ( … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 17 |
| Из них `WIRED` (якорь резолвится в файле репо) | 12 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 13 |
| Тем | 4 |
| Лемм в лемма-слое | 4 |
| Деванагарских строк урока | 20 |
| Вердикты провенанса строк | invented 11, quotation 2 |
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
