# Русско-первый конкорданс Бюлера — урок XXXIV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXXIV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXXIV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:bahuvrihi`, `sangram-article:compounds-overview` |
| Уитни 1889 | `whitney-sec:1292-1299`, `whitney-sec:1298`, `whitney-sec:1304-1306`, `whitney-sec:1307`, `whitney-sec:1313`, `whitney-sec:1315` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — 5 строк `corpus_layer.tsv`; см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 41 (buhler-1923.XXXIV.0dd90466, buhler-1923.XXXIV.8c18da73, buhler-1923.XXXIV.8e683203 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXXIV.82271e25` | `kochergina-1998.XIV.6d093b45` | 0.923 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.15` | XLIII, XI, XIII, XXXIV | ✅ |
| `kochergina-lesson:XXXII` | XXXIII, XXXIV | ✅ |
| `kochergina-lesson:XXXIII` | XXIX, XXXIV | ✅ |
| `kochergina-lesson:XXXX` | XXXIV | ✅ |
| `zalizniak-1978-sec:194` | XXXIV | ✅ |
| `zalizniak-1978-sec:195` | XXXIV | ✅ |
| `zalizniak-1978-sec:200` | XXXIV | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | — |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | — |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | — |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | — |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | — |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | — |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 1 совпадение списка глаголов с Kochergina XIV (scripts/data/matches.json: buhler-1923.XXXIV.804 «ā-rabh I. Ā» ↔ kochergina-1998.XIV.301 «ārabh - Ā», score 0.92) — табличная строка списка глаголов, не фразовое упражнение — записано честно

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 19 |
| Из них `WIRED` (якорь резолвится в файле репо) | 10 |
| Из них `EXTERNAL` (страница вне репо) | 9 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 10 |
| Тем | 6 |
| Лемм в лемма-слое | 0 |
| Деванагарских строк урока | 41 |
| Вердикты провенанса строк | invented 16, quotation 1 |
| Лучший containment по строке | 1.0 |
| Строк `corpus_layer.tsv` | 5 |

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
