# Русско-первый конкорданс Бюлера — урок XI: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XI.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XI.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:imperfect` |
| Уитни 1889 | `whitney-sec:210`, `whitney-sec:355-358`, `whitney-sec:620`, `whitney-sec:733-752` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 20 (buhler-1923.XI.5c76244c, buhler-1923.XI.a2235121, buhler-1923.XI.0cbd2876 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 2 | 1 |
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XI.58a3f59a` | `knauer-1908.3.58a3f59a` | 1.0 |
| `buhler-1923.XI.a66dd5e3` | `knauer-1908.3.a66dd5e3` | 1.0 |
| `buhler-1923.XI.9a3f1318` | `knauer-1908.3.2927571f` | 0.877 |
| `buhler-1923.XI.6db38ac2` | `kochergina-1998.XXXX.233e7917` | 0.833 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-274` | III, XI, XXVIII | ✅ |
| `frish:pc-276` | III, XI, XXVIII | ✅ |
| `frish:pc-344` | VI, XI | ✅ |
| `frish:pc-345` | VI, XI | ✅ |
| `frish:pc-72` | III, IV, XI | ✅ |
| `knauer-fraza:Nr.15` | XLIII, XI, XIII, XXXIV | ✅ |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | ✅ |
| `kochergina-lesson:XII` | XI, XIV, XVI, XVII, XXXV | ✅ |
| `kochergina-lesson:XXVI` | XI, XXIII, XXV, XXVIII, XXXI, XXXV | ✅ |
| `zalizniak-1978-sec:112-115` | XI | ✅ |
| `zalizniak-1978-sec:43` | VI, VII, XI, XXIV | ✅ |
| `zalizniak-1978-sec:85` | XI, XIV | ✅ |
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

- 1 совпадение словарной строки с Kochergina (scripts/data/matches.json: buhler-1923.XI.281 «paṭh I P» ↔ kochergina-1998.XXXIV.1232, 0.833 — словарная статья, не упражнение)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 19 |
| Из них `WIRED` (якорь резолвится в файле репо) | 13 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 14 |
| Тем | 4 |
| Лемм в лемма-слое | 4 |
| Деванагарских строк урока | 20 |
| Вердикты провенанса строк | invented 12 |
| Лучший containment по строке | 0.564 |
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
