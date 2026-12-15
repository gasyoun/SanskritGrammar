# Русско-первый конкорданс Бюлера — урок XXIX: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXIX.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXIX.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Apte 1885 (синтаксис) | `apte:120` |
| Sangram | `sangram-article:absolutive` |
| Уитни 1889 | `whitney-sec:989-991`, `whitney-sec:992`, `whitney-sec:994`, `whitney-sec:995` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 16 (buhler-1923.XXIX.650624d9, buhler-1923.XXIX.317ac7b4, buhler-1923.XXIX.3ef51911 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXIX.7004f030` | `knauer-1908.19.489d48c3` | 0.84 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-103` | XXIX | ✅ |
| `frish:pc-105` | XXIX, XXXV | ✅ |
| `frish:pc-106` | VII, XLIV, XLV, XLVII, XLVIII, XXIX | ✅ |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | ✅ |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | ✅ |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | ✅ |
| `frish:pc-224` | IV, XLIV, XLV, XXIX | ✅ |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | ✅ |
| `frish:pc-286` | XLVI, XXIX | ✅ |
| `frish:pc-38` | V, XL, XLV, XIV, XXIX | ✅ |
| `frish:pc-43` | XLIII, XLV, XLVIII, XXIX, XXXV | ✅ |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | ✅ |
| `knauer-fraza:Nr.14` | VIII, XLIII, XIII, XLV, XXIX | ✅ |
| `knauer-fraza:Nr.19` | XXIX, XXX | ✅ |
| `kochergina-lesson:XXIII` | XXIX, XXX | ✅ |
| `kochergina-lesson:XXXIII` | XXIX, XXXIV | ✅ |
| `zalizniak-1978-sec:165` | XXIX | ✅ |
| `zalizniak-1978-sec:219` | XXIX | ✅ |
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | — |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | — |
| `frish:pc-95` | XLI, XLIII, X, XLIV, XLVII, XLVIII … (+1) | — |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- Knauer Nr.19 ↔ Бюлер XXIX: «भुक्त्वा पीत्वा चैते नराः/नरः सुप्ताः» — общее предложение (scripts/data/matches.json, buhler-1923.XXIX.635 ↔ knauer-1908.19.411, score 0.84)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 30 |
| Из них `WIRED` (якорь резолвится в файле репо) | 12 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 23 |
| Тем | 5 |
| Лемм в лемма-слое | 12 |
| Деванагарских строк урока | 16 |
| Вердикты провенанса строк | adapted 1, invented 11, quotation 1 |
| Лучший containment по строке | 0.833 |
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
