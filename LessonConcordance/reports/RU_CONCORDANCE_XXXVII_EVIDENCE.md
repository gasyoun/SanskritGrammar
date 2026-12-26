# Русско-первый конкорданс Бюлера — урок XXXVII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXXVII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXXVII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:thematic-present` |
| Уитни 1889 | `whitney-sec:610-615`, `whitney-sec:619-621`, `whitney-sec:717-718`, `whitney-sec:728-729`, `whitney-sec:730-732` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 24 (buhler-1923.XXXVII.ec5eda41, buhler-1923.XXXVII.dc0538c2, buhler-1923.XXXVII.9af824fd …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 1 | 2 |
| kochergina | 0 | 2 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXXVII.aaf90a66` | `knauer-1908.12.aaf90a66` | 1.0 |
| `buhler-1923.XXXVII.ea2e320b` | `knauer-1908.12.f0a85f22` | 0.966 |
| `buhler-1923.XXXVII.cd831af9` | `knauer-1908.12.9abe2c43` | 0.936 |
| `buhler-1923.XXXVII.a661bfc6` | `kochergina-1998.XXXX.b0bad687` | 0.833 |
| `buhler-1923.XXXVII.1b28942b` | `kochergina-1998.XXXX.f94d74b3` | 0.833 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `frish:pc-169` | II, XLIV, XLV, XIX, XXXVII | ✅ |
| `frish:pc-176` | XXXVII | ✅ |
| `frish:pc-191` | XIX, XXXVII | ✅ |
| `frish:pc-205` | XLI, X, XLIV, XLVIII, XXXVII | ✅ |
| `frish:pc-220` | XLI, X, XLIV, XLVIII, XXXVII | ✅ |
| `frish:pc-225` | IV, XLIV, XLV, XVI, XXVIII, XXIX … (+1) | ✅ |
| `frish:pc-337` | III, V, XXXVII | ✅ |
| `frish:pc-36` | XLIII, XLVIII, XVIII, XXXV, XXXVII | ✅ |
| `frish:pc-95` | XLI, XLIII, X, XLIV, XLVII, XLVIII … (+1) | ✅ |
| `knauer-fraza:Nr.12` | XLII, XXXV, XXXVI, XXXVII | ✅ |
| `kochergina-lesson:XVI` | XLII, XXXV, XXXVI, XXXVII, XXXVIII | ✅ |
| `zalizniak-1978-sec:127` | XL, XXXVII, XXXIX | ✅ |
| `zalizniak-1978-sec:128` | XXXVII | ✅ |
| `zalizniak-1978-sec:136` | XXXVII | ✅ |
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

- 2 нечётких совпадения словарных строк (scripts/data/matches.json, score 0.833, exact=false): jñā IX U ↔ Кочергина XXXIV.1217, snā II.-P ↔ XXXIV.1281 — словарный шум, не переиспользование предложений (честно)
- Кураторская находка (вне матчера): упражнения урока текстуально пересекаются с Кнауэром Nr.12 — badhnanti (12.6), vṛṇīṣve/avṛṇīta (12.7), gṛhṇīyāt + lubdham arthena (12.8 — дословно), punantu (дева-половина 12.6-сегмента «सोममध्वर्यवः सुन्वन्तु पुनन्तु») — самое плотное упражнение-пересечение серии

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 30 |
| Из них `WIRED` (якорь резолвится в файле репо) | 23 |
| Из них `EXTERNAL` (страница вне репо) | 7 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 23 |
| Тем | 5 |
| Лемм в лемма-слое | 19 |
| Деванагарских строк урока | 24 |
| Вердикты провенанса строк | adapted 1, invented 7, quotation 4 |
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
