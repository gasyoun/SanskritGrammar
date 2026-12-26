# Русско-первый конкорданс Бюлера — урок I: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_I.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_I.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:conjugation-overview` |
| Уитни 1889 | `whitney-sec:170-178`, `whitney-sec:733-750` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 13 (buhler-1923.I.c4f15326, buhler-1923.I.fba0ce13, buhler-1923.I.242eaa85 …).

_Совпадений в `matches.json` нет._

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-102` | I, VI, XV, XVI | ✅ |
| `frish:pc-112` | I, XLIII | ✅ |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | ✅ |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | ✅ |
| `frish:pc-146` | I, XLVI, XLVII, XVII | ✅ |
| `frish:pc-158` | I, XLIII, XLVIII | ✅ |
| `frish:pc-160` | I, XLV, XLVIII | ✅ |
| `frish:pc-229` | I, VIII, XLIII, XLIV, XVIII, XXX | ✅ |
| `frish:pc-237` | I, XIII, XLV | ✅ |
| `frish:pc-262` | I, XLIV, XLVIII, XIV, XXXIX | ✅ |
| `frish:pc-263` | I, XLIII, XLIV, XLVIII, XIV | ✅ |
| `frish:pc-287` | I, XLIV, XLV, XLVIII, XVI, XXXV | ✅ |
| `knauer-fraza:Nr.1` | I, IX | ✅ |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | ✅ |
| `kochergina-lesson:VI` | I, IV, V, XIX | ✅ |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | ✅ |
| `zalizniak-1978-sec:114-121` | I | ✅ |
| `zalizniak-1978-sec:31` | I | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | — |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- —

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 24 |
| Из них `WIRED` (якорь резолвится в файле репо) | 20 |
| Из них `EXTERNAL` (страница вне репо) | 4 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 21 |
| Тем | 3 |
| Лемм в лемма-слое | 13 |
| Деванагарских строк урока | 13 |
| Вердикты провенанса строк | invented 12, unknown 1 |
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
