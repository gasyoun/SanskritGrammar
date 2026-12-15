# Русско-первый конкорданс Бюлера — урок XXVI: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXVI.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXVI.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:declension-overview` |
| Уитни 1889 | `whitney-sec:343-366`, `whitney-sec:361`, `whitney-sec:374`, `whitney-sec:393`, `whitney-sec:394-395`, `whitney-sec:397-398`, `whitney-sec:401`, `whitney-sec:402-404`, `whitney-sec:416-419`, `whitney-sec:426`, `whitney-sec:431`, `whitney-sec:432-434` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 41 (buhler-1923.XXVI.4add20fd, buhler-1923.XXVI.d8679df8, buhler-1923.XXVI.ba6ea788 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 1 | 5 |
| kochergina | 0 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXVI.c8573e0a` | `knauer-1908.4.c8573e0a` | 1.0 |
| `buhler-1923.XXVI.f44c3e83` | `knauer-1908.9.43491d4b` | 0.938 |
| `buhler-1923.XXVI.4806635a` | `knauer-1908.5.fdd4f328` | 0.915 |
| `buhler-1923.XXVI.d4511057` | `knauer-1908.9.66eff8cf` | 0.902 |
| `buhler-1923.XXVI.7f9b98f6` | `knauer-1908.3.ab6deec6` | 0.857 |
| `buhler-1923.XXVI.c4341d85` | `knauer-1908.5.928dea2f` | 0.831 |
| `buhler-1923.XXVI.14e84710` | `kochergina-1998.XXXI.b7fbf2d5` | 0.857 |
| `buhler-1923.XXVI.0155fc12` | `kochergina-1998.XXXI.2c6fe13e` | 0.857 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-119` | XXVI | ✅ |
| `frish:pc-31` | XXVI | ✅ |
| `frish:pc-93` | III, IV, XLVII, XXVI | ✅ |
| `knauer-fraza:Nr.3` | II, XIV, XVII, XXVI | ✅ |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | ✅ |
| `kochergina-lesson:XXXI` | XXIII, XXV, XXVI, XXXI | ✅ |
| `zalizniak-1978-sec:100-102` | XXVI | ✅ |
| `zalizniak-1978-sec:89-101` | XXVI | ✅ |
| `zalizniak-1978-sec:98` | XIII, XIV, XXVI | ✅ |
| `zalizniak-1978-sec:99-100` | XXVI | ✅ |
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

- 3 совпадения упражнений с Knauer (scripts/data/matches.json: buhler-1923.XXVI.558 «हृद्येष पुमान्परं ब्रह्म ध्यायति» ↔ knauer-1908.5.99 «हृदि साधुः पुमान्परं ब्रह्म ध्यायति», 0.833 — вариант локатива hṛdi/hṛdye; XXVI.564 «अद्भिः पादौ क्षालयत्येष परिव्राट्» ↔ knauer-1908.5.101 «क्षालयति», 0.912; XXVI.565 «स्त्री पत्ये रूपकाण्यर्पयति» ↔ knauer-1908.3.64 «स्त्र … *(полностью — topics.yml)*
- 2 совпадения парадигм-форм с Kochergina XXXI (XXVI.584 «N. V.sg. panthāḥ» ↔ kochergina-1998.XXXI.769 «N.sg. panthās», 0.857; XXVI.585 «N. pumān» ↔ kochergina-1998.XXXI.772 «N.sg. pumān», 0.857 — лемма-формы гетероклитов совпадают при несовпадении помет: V.sg. у Бюлера отдана panthāḥ, у Кочергиной отдельного V.sg. нет)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 27 |
| Из них `WIRED` (якорь резолвится в файле репо) | 10 |
| Из них `EXTERNAL` (страница вне репо) | 14 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 14 |
| Тем | 5 |
| Лемм в лемма-слое | 3 |
| Деванагарских строк урока | 41 |
| Вердикты провенанса строк | adapted 1, invented 13, quotation 2 |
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
