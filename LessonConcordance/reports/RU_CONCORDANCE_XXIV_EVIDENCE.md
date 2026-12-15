# Русско-первый конкорданс Бюлера — урок XXIV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXIV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXIV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:consonant-stems` |
| Уитни 1889 | `whitney-sec:159-163`, `whitney-sec:421-426`, `whitney-sec:451-454`, `whitney-sec:456`, `whitney-sec:457` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 18 (buhler-1923.XXIV.9d0e6a0c, buhler-1923.XXIV.658b39fc, buhler-1923.XXIV.afd7d926 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 2 |
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXIV.afd7d926` | `knauer-1908.7.afd7d926` | 1.0 |
| `buhler-1923.XXIV.e2cfd57d` | `knauer-1908.6.e2cfd57d` | 1.0 |
| `buhler-1923.XXIV.e1886795` | `knauer-1908.6.e1886795` | 1.0 |
| `buhler-1923.XXIV.2865b679` | `knauer-1908.7.b2e899e1` | 0.976 |
| `buhler-1923.XXIV.2fca61b9` | `knauer-1908.7.56f93fd0` | 0.935 |
| `buhler-1923.XXIV.4a48099f` | `kochergina-1998.XIX.db3a4a64` | 0.857 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-227` | XLVIII, XXIV, XXXIX | ✅ |
| `frish:pc-268` | XLI, XXIV | ✅ |
| `frish:pc-269` | XLI, XLIII, XII, XVIII, XXIV, XXXIX | ✅ |
| `knauer-fraza:Nr.6` | IX, XX, XXII, XXIV, XXV | ✅ |
| `knauer-fraza:Nr.7` | XX, XXIII, XXIV, XXV, XXXII | ✅ |
| `kochergina-lesson:XXIX` | XX, XXII, XXIII, XXIV, XXXII | ✅ |
| `kochergina-lesson:XXVIII` | XX, XXIV, XXV | ✅ |
| `zalizniak-1978-sec:43` | VI, VII, XI, XXIV | ✅ |
| `zalizniak-1978-sec:89` | XXIV, XXV | ✅ |
| `zalizniak-1978-sec:91` | XXIII, XXIV | ✅ |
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

- 2 точных совпадения упражнений с Knauer (scripts/data/matches.json, оба exact 1.0): buhler-1923.XXIV.523 ↔ knauer-1908.7.143 (यावन्ति हतस्य पशोश्चर्मणि लोमानि… — yāvant + пять слов словаря урока: carman, loman, varṣa, hantar, naraka), XXIV.533 ↔ knauer-1908.6.125 (ब्रह्मा जगतः स्रष्टा वेदेषु श्रूयते — brahman m. с N.sg. brahmā) — Nr.6/Nr.7 Кнауэра снова упра … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 22 |
| Из них `WIRED` (якорь резолвится в файле репо) | 12 |
| Из них `EXTERNAL` (страница вне репо) | 7 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 16 |
| Тем | 5 |
| Лемм в лемма-слое | 4 |
| Деванагарских строк урока | 18 |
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
