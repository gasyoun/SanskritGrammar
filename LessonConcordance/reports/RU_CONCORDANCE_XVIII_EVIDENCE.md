# Русско-первый конкорданс Бюлера — урок XVIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XVIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XVIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Apte 1885 (синтаксис) | `apte:43`, `apte:44` |
| Sangram | `sangram-article:causative`, `sangram-article:passive`, `sangram-article:pronouns` |
| Уитни 1889 | `whitney-sec:1041-1052`, `whitney-sec:490-494`, `whitney-sec:998-999` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — 5 строк `corpus_layer.tsv`; см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 18 (buhler-1923.XVIII.dde1243a, buhler-1923.XVIII.7054953f, buhler-1923.XVIII.a98e6127 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| apte | 2 | 1 |
| knauer | 5 | 4 |
| kochergina | 2 | 0 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XVIII.cdb90169` | `knauer-1908.17.cdb90169` | 1.0 |
| `buhler-1923.XVIII.4b0d4a34` | `knauer-1908.9.4b0d4a34` | 1.0 |
| `buhler-1923.XVIII.4b0d4a34` | `knauer-1908.17.4b0d4a34` | 1.0 |
| `buhler-1923.XVIII.b97875cf` | `knauer-1908.17.b97875cf` | 1.0 |
| `buhler-1923.XVIII.c9a0b832` | `knauer-1908.17.c9a0b832` | 1.0 |
| `buhler-1923.XVIII.215683b7` | `knauer-1908.17.b2d73823` | 0.957 |
| `buhler-1923.XVIII.a98e6127` | `knauer-1908.17.135bee75` | 0.936 |
| `buhler-1923.XVIII.0946aa9a` | `knauer-1908.9.a91b52dc` | 0.921 |
| `buhler-1923.XVIII.72cf62bb` | `knauer-1908.17.bef07935` | 0.893 |
| `buhler-1923.XVIII.72cf62bb` | `kochergina-1998.XXXV.72cf62bb` | 1.0 |
| `buhler-1923.XVIII.c9a0b832` | `kochergina-1998.XXXV.c9a0b832` | 1.0 |
| `buhler-1923.XVIII.7054953f` | `apte-1885.30.7054953f` | 1.0 |
| `buhler-1923.XVIII.a03c6915` | `apte-1885.27.a03c6915` | 1.0 |
| `buhler-1923.XVIII.dde1243a` | `apte-1885.30.2689c4a2` | 0.976 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.17` | V, XLVIII, XVIII | ✅ |
| `knauer-fraza:Nr.9` | XVIII, XIX, XXVII | ✅ |
| `kochergina-lesson:XXII` | XLIII, XVIII | ✅ |
| `kochergina-lesson:XXXV` | XLVIII, XVIII, XX | ✅ |
| `zalizniak-1978-sec:104-107` | XVIII | ✅ |
| `zalizniak-1978-sec:167-168` | XVIII | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | — |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | — |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | — |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | — |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | — |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | — |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 7 совпадений упражнений (scripts/data/matches.json): XVIII.410 «भ्रातरो ऽस्मान्नगरं प्रास्थापयन्» ↔ knauer-1908.9.179 и knauer-1908.17.368 (оба exact 1.0); XVIII.412 «वायोर्बलेन तरवो ऽपात्यन्त» ↔ knauer-1908.17.369 (exact 1.0); XVIII.413 «क्षत्रिया युद्धे ऽरीन्मारयन्ति» ↔ knauer-1908.17.367 (exact) и kochergina-1998.XXXV.864 (exact); XVIII.408 «कालिदासस्य का … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 17 |
| Из них `WIRED` (якорь резолвится в файле репо) | 12 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 9 |
| Тем | 4 |
| Лемм в лемма-слое | 13 |
| Деванагарских строк урока | 18 |
| Вердикты провенанса строк | invented 12, quotation 1 |
| Лучший containment по строке | 1.0 |
| Строк `corpus_layer.tsv` | 5 |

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
