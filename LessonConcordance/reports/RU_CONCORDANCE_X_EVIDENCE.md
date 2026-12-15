# Русско-первый конкорданс Бюлера — урок X: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_X.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_X.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Apte 1885 (синтаксис) | `apte:28`, `apte:50` |
| Sangram | `sangram-article:passive` |
| Уитни 1889 | `whitney-sec:768-774`, `whitney-sec:769-772` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 20 (buhler-1923.X.0bd840ef, buhler-1923.X.a485614b, buhler-1923.X.84595ea0 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 7 | 5 |
| kochergina | 3 | 0 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.X.84595ea0` | `knauer-1908.16.84595ea0` | 1.0 |
| `buhler-1923.X.e82d5a3d` | `knauer-1908.16.e82d5a3d` | 1.0 |
| `buhler-1923.X.d88414f3` | `knauer-1908.16.d88414f3` | 1.0 |
| `buhler-1923.X.742e39e1` | `knauer-1908.16.742e39e1` | 1.0 |
| `buhler-1923.X.f4a2d0b2` | `knauer-1908.16.f4a2d0b2` | 1.0 |
| `buhler-1923.X.5cd4e0bd` | `knauer-1908.16.5cd4e0bd` | 1.0 |
| `buhler-1923.X.ea312707` | `knauer-1908.16.ea312707` | 1.0 |
| `buhler-1923.X.0bd840ef` | `knauer-1908.16.0db50f03` | 0.971 |
| `buhler-1923.X.a485614b` | `knauer-1908.16.ea6c6d10` | 0.96 |
| `buhler-1923.X.095a8aac` | `knauer-1908.16.27190fa9` | 0.96 |
| `buhler-1923.X.3dee5d5f` | `knauer-1908.16.65faa5c4` | 0.933 |
| `buhler-1923.X.fb30bcfa` | `knauer-1908.16.8ae27da9` | 0.93 |
| `buhler-1923.X.902acaad` | `kochergina-1998.XXIV.902acaad` | 1.0 |
| `buhler-1923.X.2e92b776` | `kochergina-1998.XXIV.2e92b776` | 1.0 |
| `buhler-1923.X.ea312707` | `kochergina-1998.XXIV.ea312707` | 1.0 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-124` | X, XLV | ✅ |
| `frish:pc-205` | XLI, X, XLIV, XLVIII, XXXVII | ✅ |
| `frish:pc-220` | XLI, X, XLIV, XLVIII, XXXVII | ✅ |
| `frish:pc-252` | X, XLV, XLVII, XIX, XXX, XXXIX | ✅ |
| `frish:pc-255` | VIII, X, XLVII | ✅ |
| `frish:pc-291` | XL, X, XLIV, XLV | ✅ |
| `frish:pc-297` | X, XLIV, XLVII, XLVIII, XXXV | ✅ |
| `frish:pc-332` | X, XLIV, XXXV, XXXVIII | ✅ |
| `frish:pc-340` | XL, XLIII, X, XLV, XLVIII, XXI | ✅ |
| `frish:pc-346` | XLI, X, XLIV | ✅ |
| `frish:pc-69` | VIII, X | ✅ |
| `frish:pc-71` | X | ✅ |
| `frish:pc-91` | X | ✅ |
| `frish:pc-92` | X | ✅ |
| `frish:pc-95` | XLI, XLIII, X, XLIV, XLVII, XLVIII … (+1) | ✅ |
| `knauer-fraza:Nr.16` | IX, X, XLVII | ✅ |
| `kochergina-lesson:XXIV` | X, XXVII | ✅ |
| `zalizniak-1978-sec:160` | X | ✅ |
| `zalizniak-1978-sec:55` | X | ✅ |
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

- 10 совпадений упражнений (scripts/data/matches.json): X.247/251/252/256/259/260 ↔ knauer-1908.16.347/355/349/356/354/352 (все exact 1.0); X.250 ↔ knauer-1908.16.348 (0.93); X.249/254/260 ↔ kochergina-1998.XXIV.587/581/580 (exact) — Кнауэр Nr.16 (пассивный набор) и Кочергина Занятие XXIV дублируют упражнения урока, вплоть до дословных «घटौ घृतेन पूर्येते» и « … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 30 |
| Из них `WIRED` (якорь резолвится в файле репо) | 10 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 23 |
| Тем | 4 |
| Лемм в лемма-слое | 20 |
| Деванагарских строк урока | 20 |
| Вердикты провенанса строк | invented 18 |
| Лучший containment по строке | 0.612 |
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
