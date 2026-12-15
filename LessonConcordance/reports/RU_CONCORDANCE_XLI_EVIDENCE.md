# Русско-первый конкорданс Бюлера — урок XLI: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XLI.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XLI.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:589-590`, `whitney-sec:641-643`, `whitney-sec:645`, `whitney-sec:647`, `whitney-sec:652-653`, `whitney-sec:656`, `whitney-sec:661-665`, `whitney-sec:667-668` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 31 (buhler-1923.XLI.c440371a, buhler-1923.XLI.a1e37fe0, buhler-1923.XLI.9526f9d8 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 0 | 3 |
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XLI.35c5b789` | `knauer-1908.11.afddb03b` | 0.976 |
| `buhler-1923.XLI.3b546aa6` | `knauer-1908.11.9a066ab9` | 0.957 |
| `buhler-1923.XLI.9a4207e4` | `knauer-1908.11.c69dfae1` | 0.862 |
| `buhler-1923.XLI.f9cc286e` | `kochergina-1998.XXXX.0a906165` | 0.833 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | ✅ |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | ✅ |
| `frish:pc-205` | XLI, X, XLIV, XLVIII, XXXVII | ✅ |
| `frish:pc-220` | XLI, X, XLIV, XLVIII, XXXVII | ✅ |
| `frish:pc-268` | XLI, XXIV | ✅ |
| `frish:pc-269` | XLI, XLIII, XII, XVIII, XXIV, XXXIX | ✅ |
| `frish:pc-278` | XLI | ✅ |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | ✅ |
| `frish:pc-346` | XLI, X, XLIV | ✅ |
| `frish:pc-348` | XLI | ✅ |
| `frish:pc-349` | III, XLI, XLIII, XIX | ✅ |
| `frish:pc-95` | XLI, XLIII, X, XLIV, XLVII, XLVIII … (+1) | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | ✅ |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | ✅ |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | ✅ |
| `zalizniak-1978-sec:130` | XLI | ✅ |
| `zalizniak-1978-sec:131` | XLI | ✅ |
| `zalizniak-1978-sec:132` | XLI | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | — |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 1 нечёткое совпадение (scripts/data/matches.json, score 0.867, exact=false): buhler-XLI.956 ↔ knauer-1908.11.249 «यस्मान्महिषासुरात्सर्वे ऽपि देवा अबिभयुस्तं…न्यहन्» — реальное текстуальное переиспользование, не шум: अबिभयुस्तं (abibhayuḥ+taṃ) — та самая 3 pl. impf.-форма с guṇa-подъёмом (HB-319); 1 словарный шум честно: «mā III. Ā» ↔ Кочергина XXXIV сводная … *(полностью — topics.yml)*
- Кураторская находка (вне матчера): упражнения урока дублируют Кнауэр Nr.11 п. 9–13: गां दुग्धि पयः (11.9 — duh, деаспирация удвоения), चौराद्बिभेति ^18^ स्त्री (11.10 — bhī), यस्मान्महिषासुरात्सर्वे…अबिभयुस्तं शिवस्य पत्नी पार्वती न्यहन् (11.11 — bhī impf. + han), रुजया जरसा वाक्रान्तं (11.12 ↔ «रुजा जरसा» урока — сандхи-вариант написания), पतिं पत्नी कदापि … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 33 |
| Из них `WIRED` (якорь резолвится в файле репо) | 11 |
| Из них `EXTERNAL` (страница вне репо) | 10 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 24 |
| Тем | 5 |
| Лемм в лемма-слое | 17 |
| Деванагарских строк урока | 31 |
| Вердикты провенанса строк | adapted 1, invented 11, quotation 3 |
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
