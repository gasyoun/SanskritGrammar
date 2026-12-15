# Русско-первый конкорданс Бюлера — урок XX: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XX.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XX.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Apte 1885 (синтаксис) | `apte:21`, `apte:22` |
| Sangram | `sangram-article:consonant-stems` |
| Уитни 1889 | `whitney-sec:1042`, `whitney-sec:141`, `whitney-sec:311`, `whitney-sec:380-383` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 17 (buhler-1923.XX.5b3057af, buhler-1923.XX.38093d90, buhler-1923.XX.20d925e6 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| kochergina | 4 | 0 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XX.52a4684b` | `kochergina-1998.XXX.52a4684b` | 1.0 |
| `buhler-1923.XX.83c788d7` | `kochergina-1998.XXX.83c788d7` | 1.0 |
| `buhler-1923.XX.f27bdaf8` | `kochergina-1998.XXX.f27bdaf8` | 1.0 |
| `buhler-1923.XX.8171c98d` | `kochergina-1998.XXX.8171c98d` | 1.0 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-244` | IV, V, XL, IX, XX | ✅ |
| `knauer-fraza:Nr.6` | IX, XX, XXII, XXIV, XXV | ✅ |
| `knauer-fraza:Nr.7` | XX, XXIII, XXIV, XXV, XXXII | ✅ |
| `kochergina-lesson:XXIX` | XX, XXII, XXIII, XXIV, XXXII | ✅ |
| `kochergina-lesson:XXV` | XIX, XX, XXVII, XXVIII, XXX | ✅ |
| `kochergina-lesson:XXVIII` | XX, XXIV, XXV | ✅ |
| `kochergina-lesson:XXXV` | XLVIII, XVIII, XX | ✅ |
| `zalizniak-1978-sec:34` | XX, XXI, XXVII, XXVIII | ✅ |
| `zalizniak-1978-sec:75-76` | XX | ✅ |
| `zalizniak-1978-sec:77-78` | XX | ✅ |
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

- 4 exact-совпадения упражнений с Kochergina (scripts/data/matches.json: buhler-1923.XX.453/457/459/463 ↔ kochergina-1998.XXX.733/736/737/735, exact 1.0 — आपदि सुहृदो ऽस्मान्पालयेयुः, त्वं जीव शरदः शतम्, काश्चित्सरितः समुद्रेण काश्चिदन्याभिः सरिद्भिः संगच्छन्ते, शरदि कासुचित्सरित्सु पद्मानि दृश्यन्ते); Knauer-кластеров у урока нет — у Кнауэра тот же материал р … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 20 |
| Из них `WIRED` (якорь резолвится в файле репо) | 13 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 13 |
| Тем | 5 |
| Лемм в лемма-слое | 2 |
| Деванагарских строк урока | 17 |
| Вердикты провенанса строк | adapted 1, invented 12, quotation 4 |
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
