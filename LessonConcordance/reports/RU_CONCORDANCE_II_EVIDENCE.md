# Русско-первый конкорданс Бюлера — урок II: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_II.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_II.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:conjugation-overview` |
| Уитни 1889 | `whitney-sec:126-127`, `whitney-sec:180-183`, `whitney-sec:234-242`, `whitney-sec:326-331` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 15 (buhler-1923.II.bedb47ea, buhler-1923.II.b62470bf, buhler-1923.II.f7c48055 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| apte | 0 | 1 |
| knauer | 0 | 3 |
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.II.593902f9` | `knauer-1908.1.be7ccaf6` | 0.952 |
| `buhler-1923.II.3f779d1a` | `knauer-1908.1.b564e8ba` | 0.889 |
| `buhler-1923.II.b5e33847` | `knauer-1908.1.16da8763` | 0.842 |
| `buhler-1923.II.b5e33847` | `kochergina-1998.XXXV.cbb7eb82` | 0.923 |
| `buhler-1923.II.b5e33847` | `apte-1885.5.9ae81d9a` | 0.842 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-111` | II, XLIII, IX, XLIV, XLVIII, XXXI | ✅ |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | ✅ |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | ✅ |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | ✅ |
| `frish:pc-169` | II, XLIV, XLV, XIX, XXXVII | ✅ |
| `frish:pc-231` | II, XLVI, XLVII | ✅ |
| `frish:pc-281` | II, IX, XLIV, XLV, XLVIII, XIV | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | ✅ |
| `knauer-fraza:Nr.3` | II, XIV, XVII, XXVI | ✅ |
| `kochergina-lesson:IX` | II, III | ✅ |
| `kochergina-lesson:VII` | II, VIII | ✅ |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | ✅ |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | ✅ |
| `zalizniak-1978-sec:35` | II | ✅ |
| `zalizniak-1978-sec:41` | II, VIII | ✅ |
| `zalizniak-1978-sec:50` | II | ✅ |
| `zalizniak-1978-sec:82` | II | ✅ |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | — |
| `frish:pc-95` | XLI, XLIII, X, XLIV, XLVII, XLVIII … (+1) | — |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- —

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 25 |
| Из них `WIRED` (якорь резолвится в файле репо) | 19 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 20 |
| Тем | 5 |
| Лемм в лемма-слое | 11 |
| Деванагарских строк урока | 15 |
| Вердикты провенанса строк | invented 14 |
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
