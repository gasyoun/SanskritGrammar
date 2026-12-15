# Русско-первый конкорданс Бюлера — урок XXX: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXX.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXX.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Apte 1885 (синтаксис) | `apte:155`, `apte:172`, `apte:180` |
| Sangram | `sangram-article:gerundive`, `sangram-article:infinitive` |
| Уитни 1889 | `whitney-sec:1213`, `whitney-sec:227`, `whitney-sec:627`, `whitney-sec:961-966`, `whitney-sec:963`, `whitney-sec:964-965`, `whitney-sec:968`, `whitney-sec:972` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 38 (buhler-1923.XXX.c8dc3734, buhler-1923.XXX.e531f9b3, buhler-1923.XXX.e91d10c9 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 5 |
| kochergina | 2 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXX.6e7cdf33` | `knauer-1908.19.6e7cdf33` | 1.0 |
| `buhler-1923.XXX.8b1947b9` | `knauer-1908.19.8b1947b9` | 1.0 |
| `buhler-1923.XXX.ee74f36f` | `knauer-1908.19.ee74f36f` | 1.0 |
| `buhler-1923.XXX.c8dc3734` | `knauer-1908.19.a8bdd0b6` | 0.99 |
| `buhler-1923.XXX.81f5265c` | `knauer-1908.19.65a1b67d` | 0.953 |
| `buhler-1923.XXX.c4b9d65c` | `knauer-1908.18.ed8a5aea` | 0.951 |
| `buhler-1923.XXX.f0849ba4` | `knauer-1908.18.1ec4f2da` | 0.924 |
| `buhler-1923.XXX.0721e059` | `knauer-1908.19.5dec299d` | 0.885 |
| `buhler-1923.XXX.c8dc3734` | `kochergina-1998.XXIII.c8dc3734` | 1.0 |
| `buhler-1923.XXX.bf6a1a71` | `kochergina-1998.XXIII.bf6a1a71` | 1.0 |
| `buhler-1923.XXX.cf028f7d` | `kochergina-1998.XXV.35690dd1` | 0.923 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-229` | I, VIII, XLIII, XLIV, XVIII, XXX | ✅ |
| `frish:pc-252` | X, XLV, XLVII, XIX, XXX, XXXIX | ✅ |
| `frish:pc-34` | XXX | ✅ |
| `knauer-fraza:Nr.19` | XXIX, XXX | ✅ |
| `kochergina-lesson:XXIII` | XXIX, XXX | ✅ |
| `kochergina-lesson:XXV` | XIX, XX, XXVII, XXVIII, XXX | ✅ |
| `zalizniak-1975:pos-2` | XXX | ✅ |
| `zalizniak-1975:set-anit` | XXX | ✅ |
| `zalizniak-1978-sec:129` | XL, XXX, XXXVIII | ✅ |
| `zalizniak-1978-sec:164` | XXX | ✅ |
| `zalizniak-1978-sec:173` | XXX | ✅ |
| `zalizniak-2004:gerundivy` | XXX | ✅ |
| `zalizniak-2004:infinitiv` | XXX | ✅ |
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

- 5 совпадений упражнений с Knauer Nr. 19 (scripts/data/matches.json: buhler-1923.XXX.647/.650/.653/.657 ↔ knauer-1908.19.415–418, score 0.977–1.0) — почти половина упражнения урока (инфинитивы vaktuṁ/draṣṭuṁ/labdhuṁ/ṣṭuma…) — это упражнение Кнауэра Nr. 19 (§§203–205: инфинитив + герундив)
- 2 exact-совпадения с Kochergina: XXX.647 ↔ kochergina-1998.XXIII.564 (1.0), XXX.658 ↔ kochergina-1998.XXIII.572 (1.0) — Занятие XXIII Кочергиной — глава seṭ/aniṭ + инфинитив/деепричастия, ровно тема урока

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 35 |
| Из них `WIRED` (якорь резолвится в файле репо) | 15 |
| Из них `EXTERNAL` (страница вне репо) | 11 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 22 |
| Тем | 5 |
| Лемм в лемма-слое | 10 |
| Деванагарских строк урока | 38 |
| Вердикты провенанса строк | invented 11 |
| Лучший containment по строке | 0.438 |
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
