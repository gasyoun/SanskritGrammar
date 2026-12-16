# Русско-первый конкорданс Бюлера — урок XXXIX: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXXIX.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXXIX.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:1020`, `whitney-sec:219-220`, `whitney-sec:226`, `whitney-sec:612-621`, `whitney-sec:620-621`, `whitney-sec:630`, `whitney-sec:637`, `whitney-sec:638`, `whitney-sec:641`, `whitney-sec:676`, `whitney-sec:790` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 32 (buhler-1923.XXXIX.42902f67, buhler-1923.XXXIX.b80fec70, buhler-1923.XXXIX.cbbde7e8 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 0 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXXIX.2abd4394` | `knauer-1908.11.7564b8f6` | 0.961 |
| `buhler-1923.XXXIX.7120d09f` | `knauer-1908.11.211a08d9` | 0.927 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-100` | XXXIX | ✅ |
| `frish:pc-139` | XLIV, XLVIII, XXXIX | ✅ |
| `frish:pc-16` | XLIII, XXXIX | ✅ |
| `frish:pc-227` | XLVIII, XXIV, XXXIX | ✅ |
| `frish:pc-252` | X, XLV, XLVII, XIX, XXX, XXXIX | ✅ |
| `frish:pc-262` | I, XLIV, XLVIII, XIV, XXXIX | ✅ |
| `frish:pc-269` | XLI, XLIII, XII, XVIII, XXIV, XXXIX | ✅ |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | ✅ |
| `frish:pc-54` | XXXIX | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | ✅ |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | ✅ |
| `zalizniak-1978-sec:127` | XL, XXXVII, XXXIX | ✅ |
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

- 1 дословное совпадение, НЕ отражённое в scripts/data/matches.json (кураторская находка прохода): упражнение Бюлера mdx 5853 «यो ऽस्मान्द्वेष्टि यं च वयं द्विष्मस्तमेभिर्मन्त्रैर्हनाम» = yo 'smān dveṣṭi yaṁ ca vayaṁ dviṣmas tam ebhir mantrair hanāma ↔ Knauer Nr.11 п.5 — та же фраза дословно; применяет dviṣmas (1 pl. ind. dviṣ) и hanāma (1 pl. imper. han) урок … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 29 |
| Из них `WIRED` (якорь резолвится в файле репо) | 16 |
| Из них `EXTERNAL` (страница вне репо) | 13 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 16 |
| Тем | 5 |
| Лемм в лемма-слое | 10 |
| Деванагарских строк урока | 32 |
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
