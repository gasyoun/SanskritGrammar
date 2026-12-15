# Русско-первый конкорданс Бюлера — урок XLIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XLIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XLIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:past-tenses`, `sangram-article:perfect` |
| Уитни 1889 | `whitney-sec:1070-1073`, `whitney-sec:783-790`, `whitney-sec:791-793`, `whitney-sec:794`, `whitney-sec:795-798`, `whitney-sec:797-798`, `whitney-sec:800-801`, `whitney-sec:802-806` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — 3 строк `corpus_layer.tsv`; см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 56 (buhler-1923.XLIII.1bd2a36b, buhler-1923.XLIII.bb0fd7eb, buhler-1923.XLIII.8aba980e …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| kochergina | 1 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XLIII.38be7951` | `kochergina-1998.XXII.38be7951` | 1.0 |
| `buhler-1923.XLIII.77b53f0b` | `kochergina-1998.XXXX.f4167bbc` | 0.833 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.14` | VIII, XLIII, XIII, XLV, XXIX | ✅ |
| `knauer-fraza:Nr.15` | XLIII, XI, XIII, XXXIV | ✅ |
| `kochergina-lesson:XXI` | XLIII | ✅ |
| `kochergina-lesson:XXII` | XLIII, XVIII | ✅ |
| `zalizniak-1978-sec:113` | XLIII | ✅ |
| `zalizniak-1978-sec:150` | XLIII | ✅ |
| `zalizniak-1978-sec:151` | XLIII | ✅ |
| `zalizniak-1978-sec:152` | XLIII | ✅ |
| `zalizniak-1978-sec:153` | XLIII | ✅ |
| `zalizniak-1978-sec:154` | XLIII | ✅ |
| `zalizniak-1978-sec:155` | XLIII, XXV | ✅ |
| `zalizniak-1978-sec:156` | XLIII | ✅ |
| `zalizniak-1978-sec:94` | XLIII, XXV | ✅ |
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

- 2 совпадения (scripts/data/matches.json): buhler-1923.XLIII.1050 «vidāṃ cakāra» ↔ kochergina-1998.XXII.540 exact 1.0 — живое текстуальное переиспользование (формула описательного перфекта у Кочергиной, Занятие XXII); buhler-1923.XLIII.1047 «īkṣ Ā. īkṣāṃ cakre» ↔ kochergina-1998.XXXIV.1196 (0.833) — сводная таблица Приложения II, словарный след, не упражнение … *(полностью — topics.yml)*
- Кураторская находка (вне матчера): Кнауэр Nr.14–15 несут плотный перфектный слой: «pitā duhitaram avocat» и «uvāca» (Nr.14 — vac-корень), जगाम (gam), न जहौ (hā), बभूव (bhū), उपचक्रमे (upa-kram) (Nr.15) — пять живых перфектных форм в двух соседних фраах

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 28 |
| Из них `WIRED` (якорь резолвится в файле репо) | 18 |
| Из них `EXTERNAL` (страница вне репо) | 10 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 18 |
| Тем | 7 |
| Лемм в лемма-слое | 53 |
| Деванагарских строк урока | 56 |
| Вердикты провенанса строк | — |
| Лучший containment по строке | 0.0 |
| Строк `corpus_layer.tsv` | 3 |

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
