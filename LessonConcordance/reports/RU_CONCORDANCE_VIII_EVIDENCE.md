# Русско-первый конкорданс Бюлера — урок VIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_VIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_VIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:conjugation-overview` |
| Уитни 1889 | `whitney-sec:126-129`, `whitney-sec:131-138`, `whitney-sec:529`, `whitney-sec:547-556` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 37 (buhler-1923.VIII.236d1c1c, buhler-1923.VIII.fd1f3c6b, buhler-1923.VIII.25c34139 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 0 | 1 |
| kochergina | 0 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.VIII.c275de8c` | `knauer-1908.10.d9a6b903` | 0.876 |
| `buhler-1923.VIII.da5b69bf` | `kochergina-1998.XIV.6d093b45` | 0.833 |
| `buhler-1923.VIII.da5b69bf` | `kochergina-1998.XXXX.db6e777a` | 0.833 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-108` | VIII, XL, XLIII, XIII, XLVI, XLVII … (+1) | ✅ |
| `frish:pc-216` | VIII | ✅ |
| `frish:pc-229` | I, VIII, XLIII, XLIV, XVIII, XXX | ✅ |
| `frish:pc-243` | VIII, XLVIII, XXXVIII | ✅ |
| `frish:pc-255` | VIII, X, XLVII | ✅ |
| `frish:pc-292` | VIII | ✅ |
| `frish:pc-318` | VIII, XIX | ✅ |
| `frish:pc-328` | VIII, XLIII, XIII, XLV | ✅ |
| `frish:pc-52` | III, VIII, XLIII, XLV, XLVIII, XVII | ✅ |
| `frish:pc-69` | VIII, X | ✅ |
| `knauer-fraza:Nr.14` | VIII, XLIII, XIII, XLV, XXIX | ✅ |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | ✅ |
| `kochergina-lesson:VII` | II, VIII | ✅ |
| `kochergina-lesson:VIII` | VIII | ✅ |
| `zalizniak-1978-sec:109` | VIII, XIV, XVI | ✅ |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | ✅ |
| `zalizniak-1978-sec:118` | V, VI, VIII | ✅ |
| `zalizniak-1978-sec:41` | II, VIII | ✅ |
| `zalizniak-1978-sec:42` | VIII, IX | ✅ |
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

- 1 совпадение упражнений с Knauer (scripts/data/matches.json: buhler-1923.VIII.179 «śāstre adhunā śikṣāmahe iti patre hariḥ likhati» ↔ knauer-1908.10.212, 0.851 — не exact; śikṣāmahe — Ātm. IV из списка урока)
- 2 совпадения словарных строк с Kochergina (buhler-1923.VIII.210 «ā-rabh I» ↔ kochergina-1998.XIV.301 и XXXIV.1250, 0.833 — совпадения словарных статей, не упражнений)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 27 |
| Из них `WIRED` (якорь резолвится в файле репо) | 21 |
| Из них `EXTERNAL` (страница вне репо) | 6 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 22 |
| Тем | 5 |
| Лемм в лемма-слое | 15 |
| Деванагарских строк урока | 37 |
| Вердикты провенанса строк | invented 16 |
| Лучший containment по строке | 0.556 |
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
