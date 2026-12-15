# Русско-первый конкорданс Бюлера — урок XL: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XL.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XL.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:imperfect`, `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:620-641`, `whitney-sec:630-635`, `whitney-sec:631`, `whitney-sec:636` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 27 (buhler-1923.XL.74f95114, buhler-1923.XL.fc0b9e66, buhler-1923.XL.89d76ff5 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 0 | 3 |
| kochergina | 1 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XL.05880dbf` | `kochergina-1998.XXXX.05880dbf` | 1.0 |
| `buhler-1923.XL.05880dbf` | `kochergina-1998.XXXX.1509e005` | 0.923 |
| `buhler-1923.XL.05880dbf` | `kochergina-1998.XXXX.54fcef7c` | 0.833 |
| `buhler-1923.XL.8195d20b` | `knauer-1908.11.3c978f03` | 0.947 |
| `buhler-1923.XL.a88306a7` | `knauer-1908.11.3e94ab83` | 0.915 |
| `buhler-1923.XL.9f181b69` | `knauer-1908.11.2712662c` | 0.878 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | ✅ |
| `frish:pc-132` | XL, XLVII | ✅ |
| `frish:pc-134` | XL, XLIV, XLVII, XXXVI | ✅ |
| `frish:pc-19` | XL | ✅ |
| `frish:pc-244` | IV, V, XL, IX, XX | ✅ |
| `frish:pc-249` | IV, XL, XLIV, XLVII | ✅ |
| `frish:pc-291` | XL, X, XLIV, XLV | ✅ |
| `frish:pc-299` | XL | ✅ |
| `frish:pc-340` | XL, XLIII, X, XLV, XLVIII, XXI | ✅ |
| `frish:pc-38` | V, XL, XLV, XIV, XXIX | ✅ |
| `frish:pc-47` | XL, XIX | ✅ |
| `frish:pc-76` | XL | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | ✅ |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | ✅ |
| `zalizniak-1978-sec:127` | XL, XXXVII, XXXIX | ✅ |
| `zalizniak-1978-sec:129` | XL, XXX, XXXVIII | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | — |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | — |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 2 совпадения упражнений с Knauer Nr. 11 (scripts/data/matches.json: buhler-1923.XL.928 «महोदधिमध्ये शेषनागमधिशयानो विष्णुः सुखं स्वपिति» ↔ knauer-1908.11.244, 0.861 — у Кнауэра उदधौ; XL.931 «सुन्दरि समाश्वसिहि समाश्वसिहीति…» ↔ knauer-1908.11.245, 0.918 — у Кнауэра भीतामुर्वशीं против भयनिमीलिताक्षीमुर्वशीं; оба предложения упражняют i-вставочные корни урока … *(полностью — topics.yml)*
- 2 совпадения словарных строк с Kochergina (buhler-1923.XL.944 «śvas II» ↔ kochergina-1998.XXXIV.1398 exact 1.0 и ↔ XXXIV.1273 «śvas P II», 0.923 — сводная таблица Приложения II, словарный след, не упражнение)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 28 |
| Из них `WIRED` (якорь резолвится в файле репо) | 10 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 22 |
| Тем | 5 |
| Лемм в лемма-слое | 13 |
| Деванагарских строк урока | 27 |
| Вердикты провенанса строк | invented 10, quotation 4 |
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
