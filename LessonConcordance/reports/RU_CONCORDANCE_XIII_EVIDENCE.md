# Русско-первый конкорданс Бюлера — урок XIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:imperfect`, `sangram-article:preverbs` |
| Уитни 1889 | `whitney-sec:1076-1087`, `whitney-sec:180-183`, `whitney-sec:351`, `whitney-sec:620-624` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 20 (buhler-1923.XIII.eb11f143, buhler-1923.XIII.d804bcc2, buhler-1923.XIII.9ffb2453 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 1 | 1 |
| kochergina | 3 | 0 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XIII.bb5af925` | `knauer-1908.3.bb5af925` | 1.0 |
| `buhler-1923.XIII.a20c968c` | `knauer-1908.3.2c214a7b` | 0.836 |
| `buhler-1923.XIII.eb11f143` | `kochergina-1998.IX.eb11f143` | 1.0 |
| `buhler-1923.XIII.d804bcc2` | `kochergina-1998.IX.d804bcc2` | 1.0 |
| `buhler-1923.XIII.bb5af925` | `kochergina-1998.XIV.bb5af925` | 1.0 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | ✅ |
| `frish:pc-148` | V, XIII, XXVIII | ✅ |
| `frish:pc-161` | IX, XIII, XLVI, XLVIII | ✅ |
| `frish:pc-162` | IX, XIII, XLVI, XLVIII | ✅ |
| `frish:pc-237` | I, XIII, XLV | ✅ |
| `frish:pc-328` | VIII, XLIII, XIII, XLV | ✅ |
| `frish:pc-343` | XLI, XLIII, XIII, XLVII, XLVIII, XIX … (+1) | ✅ |
| `frish:pc-83` | VI, XLIII, XIII | ✅ |
| `knauer-fraza:Nr.14` | VIII, XLIII, XIII, XLV, XXIX | ✅ |
| `knauer-fraza:Nr.15` | XLIII, XI, XIII, XXXIV | ✅ |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | ✅ |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | ✅ |
| `kochergina-lesson:XXXIX` | V, IX, XIII | ✅ |
| `zalizniak-1978-sec:112` | XIII | ✅ |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | ✅ |
| `zalizniak-1978-sec:212` | V, IX, XIII | ✅ |
| `zalizniak-1978-sec:45` | XIII, XXI | ✅ |
| `zalizniak-1978-sec:98` | XIII, XIV, XXVI | ✅ |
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

- 4 точных совпадения предложений урока (scripts/data/matches.json): buhler-1923.XIII.304 «लोभात्क्रोधः प्रभवति…» ↔ kochergina-1998.IX.115 и XIII.305 «लोभान्मोहश्च नाशश्च…» ↔ kochergina-1998.IX.116 — стих урока целиком совпадает со стихами Занятия IX Кочергиной (оба score 1.0); buhler-1923.XIII.310 «पद्मं श्रिया वसतिः» ↔ kochergina-1998.XIV.287 и ↔ knauer-1908 … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 26 |
| Из них `WIRED` (якорь резолвится в файле репо) | 20 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 20 |
| Тем | 5 |
| Лемм в лемма-слое | 13 |
| Деванагарских строк урока | 20 |
| Вердикты провенанса строк | adapted 1, invented 12, quotation 2 |
| Лучший containment по строке | 0.815 |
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
