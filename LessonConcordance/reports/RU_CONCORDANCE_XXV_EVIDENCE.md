# Русско-первый конкорданс Бюлера — урок XXV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:consonant-stems`, `sangram-article:present-perfect-participles` |
| Уитни 1889 | `whitney-sec:407-410`, `whitney-sec:427-428`, `whitney-sec:430`, `whitney-sec:436`, `whitney-sec:458-462`, `whitney-sec:459` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 16 (buhler-1923.XXV.63dfb599, buhler-1923.XXV.5013a25b, buhler-1923.XXV.f8a5c1a7 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 6 |
| kochergina | 1 | 0 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXV.8be0a4c7` | `knauer-1908.6.8be0a4c7` | 1.0 |
| `buhler-1923.XXV.d2d60ba0` | `knauer-1908.7.d2d60ba0` | 1.0 |
| `buhler-1923.XXV.4564e273` | `knauer-1908.5.4564e273` | 1.0 |
| `buhler-1923.XXV.73f40394` | `knauer-1908.7.b392fe7e` | 0.976 |
| `buhler-1923.XXV.0666f789` | `knauer-1908.6.a19a16e3` | 0.966 |
| `buhler-1923.XXV.437ac8b1` | `knauer-1908.5.7a1ba0cc` | 0.961 |
| `buhler-1923.XXV.ca830ba2` | `knauer-1908.7.cb70b4b7` | 0.938 |
| `buhler-1923.XXV.84822180` | `knauer-1908.6.77132ab2` | 0.921 |
| `buhler-1923.XXV.f8a5c1a7` | `knauer-1908.5.a2b39e2d` | 0.904 |
| `buhler-1923.XXV.73f40394` | `kochergina-1998.XXVIII.73f40394` | 1.0 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-90` | II, V, XLIII, IX, XLIV, XLV … (+5) | ✅ |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | ✅ |
| `knauer-fraza:Nr.6` | IX, XX, XXII, XXIV, XXV | ✅ |
| `knauer-fraza:Nr.7` | XX, XXIII, XXIV, XXV, XXXII | ✅ |
| `kochergina-lesson:XXVI` | XI, XXIII, XXV, XXVIII, XXXI, XXXV | ✅ |
| `kochergina-lesson:XXVIII` | XX, XXIV, XXV | ✅ |
| `kochergina-lesson:XXXI` | XXIII, XXV, XXVI, XXXI | ✅ |
| `zalizniak-1978-sec:101` | XXV | ✅ |
| `zalizniak-1978-sec:155` | XLIII, XXV | ✅ |
| `zalizniak-1978-sec:180` | XII, XXV | ✅ |
| `zalizniak-1978-sec:89` | XXIV, XXV | ✅ |
| `zalizniak-1978-sec:94` | XLIII, XXV | ✅ |
| `zalizniak-1978-sec:95` | XXV | ✅ |
| `frish:pc-135` | II, XLIII, XLIV, XLV, XLVI, XLVII … (+3) | — |
| `frish:pc-155` | II, XLIII, IX, XLIV, XLVI, XLVII … (+3) | — |
| `frish:pc-128` | I, XLI, XLIV, XLV, XLVI, XLVII … (+2) | — |
| `frish:pc-80` | XLIII, XLIV, XLV, XLVI, XLVII, XLVIII … (+2) | — |
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | — |
| `frish:pc-122` | I, II, XLIII, XLIV, XLV, XLVIII … (+1) | — |
| `frish:pc-129` | XLI, XLIV, XLV, XLVI, XLVII, XLVIII … (+1) | — |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 5 совпадений (scripts/data/matches.json): buhler-1923.XXV.548 ↔ kochergina-1998.XXVIII.694, exact 1.0 (vidvāṃso vidvadbhiḥ — vidvaṃs I.pl. + instr.); XXV.543 ↔ knauer-1908.6.127, exact 1.0 (ahanī — дуаль ahan); XXV.545 ↔ knauer-1908.7.146, exact 1.0 (ājagmuṣoḥ — G.du. jagmuṣ); XXV.547 ↔ knauer-1908.5.102, exact 1.0 (tiryakṣu — L.pl. tiryac); XXV.550 ↔ knauer … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 26 |
| Из них `WIRED` (якорь резолвится в файле репо) | 18 |
| Из них `EXTERNAL` (страница вне репо) | 8 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 18 |
| Тем | 5 |
| Лемм в лемма-слое | 2 |
| Деванагарских строк урока | 16 |
| Вердикты провенанса строк | adapted 1, invented 11, quotation 1 |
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
