# Русско-первый конкорданс Бюлера — урок XLVI: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XLVI.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XLVI.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:aorist-types` |
| Уитни 1889 | `whitney-sec:876-884`, `whitney-sec:884`, `whitney-sec:898-904`, `whitney-sec:911-915` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 14 (buhler-1923.XLVI.e044dfeb, buhler-1923.XLVI.503c0194, buhler-1923.XLVI.bc7fd75e …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| kochergina | 1 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XLVI.06a7ec4a` | `kochergina-1998.XVII.06a7ec4a` | 1.0 |
| `buhler-1923.XLVI.06a7ec4a` | `kochergina-1998.XXXX.6e79a10f` | 0.923 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | ✅ |
| `frish:pc-116` | XLVI, XLVIII, XXXVI | ✅ |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | ✅ |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | ✅ |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | ✅ |
| `frish:pc-146` | I, XLVI, XLVII, XVII | ✅ |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | ✅ |
| `frish:pc-161` | IX, XIII, XLVI, XLVIII | ✅ |
| `frish:pc-162` | IX, XIII, XLVI, XLVIII | ✅ |
| `frish:pc-231` | II, XLVI, XLVII | ✅ |
| `frish:pc-232` | XLVI, XLVIII | ✅ |
| `frish:pc-239` | XLVI, XLVII, XVII | ✅ |
| `frish:pc-250` | IV, XLV, XLVI | ✅ |
| `frish:pc-253` | XLVI, XV, XVIII | ✅ |
| `frish:pc-280` | XLIII, XLIV, XLVI, XXXV | ✅ |
| `frish:pc-286` | XLVI, XXIX | ✅ |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | ✅ |
| `kochergina-lesson:XXXVIII` | XLVI, XLVII, XLVIII | ✅ |
| `zalizniak-1978-sec:144` | XLVI | ✅ |
| `zalizniak-1978-sec:145` | XLVI | ✅ |
| `zalizniak-1978-sec:146` | XLVI, XLVII | ✅ |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | — |
| `frish:pc-95` | XLI, XLIII, X, XLIV, XLVII, XLVIII … (+1) | — |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | — |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | — |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 0 настоящих reuse-предложений (scripts/data/matches.json): попадания матчера — шум коротких корневых токенов (darś IV ↔ списки слов Кочергиной XVII, nivart/saṃgam ↔ XLVIII-словарь), не предложения — фиксируем честно. Живой слой урока: хрестоматийный текст (mdx 7133) сам размечает типы IV/V/VI прямо в фабуле; Кнауэр Nr.15 — хронологический сосед серии (Nr.13→ … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 35 |
| Из них `WIRED` (якорь резолвится в файле репо) | 11 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 28 |
| Тем | 5 |
| Лемм в лемма-слое | 23 |
| Деванагарских строк урока | 14 |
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
