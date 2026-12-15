# Русско-первый конкорданс Бюлера — урок V: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_V.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_V.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:preverbs`, `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:1128`, `whitney-sec:170-172`, `whitney-sec:341-344`, `whitney-sec:759-762` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 31 (buhler-1923.V.3f24bf18, buhler-1923.V.dd3191d7, buhler-1923.V.3095def9 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 2 | 2 |
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.V.dd3191d7` | `knauer-1908.10.dd3191d7` | 1.0 |
| `buhler-1923.V.22f6c2d3` | `knauer-1908.2.22f6c2d3` | 1.0 |
| `buhler-1923.V.3095def9` | `knauer-1908.2.849439c9` | 0.955 |
| `buhler-1923.V.22f6c2d3` | `knauer-1908.2.2a9c941c` | 0.842 |
| `buhler-1923.V.b0886c5e` | `kochergina-1998.XIII.c6512795` | 0.979 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.17` | V, XLVIII, XVIII | ✅ |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | ✅ |
| `kochergina-lesson:VI` | I, IV, V, XIX | ✅ |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | ✅ |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | ✅ |
| `kochergina-lesson:XXXIX` | V, IX, XIII | ✅ |
| `zalizniak-1978-sec:118` | V, VI, VIII | ✅ |
| `zalizniak-1978-sec:212` | V, IX, XIII | ✅ |
| `zalizniak-1978-sec:44` | IV, V, XIX | ✅ |
| `zalizniak-1978-sec:84` | IV, V, VI, XII | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | — |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | — |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | — |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | — |
| `knauer-fraza:Nr.10` | IV, VI, XIV, XVI, XVII | — |
| `knauer-fraza:Nr.14` | VIII, XLIII, XIII, XLV, XXIX | — |
| `knauer-fraza:Nr.6` | IX, XX, XXII, XXIV, XXV | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- —

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 19 |
| Из них `WIRED` (якорь резолвится в файле репо) | 13 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 13 |
| Тем | 5 |
| Лемм в лемма-слое | 10 |
| Деванагарских строк урока | 31 |
| Вердикты провенанса строк | — |
| Лучший containment по строке | 0.0 |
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
