# Русско-первый конкорданс Бюлера — урок IX: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_IX.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_IX.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:preverbs` |
| Уитни 1889 | `whitney-sec:1076-1087`, `whitney-sec:132-134`, `whitney-sec:189-195`, `whitney-sec:227`, `whitney-sec:347-348` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 33 (buhler-1923.IX.38cb4661, buhler-1923.IX.76ecbe50, buhler-1923.IX.f9fcd3fc …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| kochergina | 0 | 3 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.IX.573db658` | `kochergina-1998.X.7dc25f9b` | 0.933 |
| `buhler-1923.IX.3fd0fd4b` | `kochergina-1998.XXXX.2c216c65` | 0.833 |
| `buhler-1923.IX.7dab0aab` | `kochergina-1998.XXXX.aab44977` | 0.833 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.1` | I, IX | ✅ |
| `knauer-fraza:Nr.16` | IX, X, XLVII | ✅ |
| `knauer-fraza:Nr.6` | IX, XX, XXII, XXIV, XXV | ✅ |
| `kochergina-lesson:X` | II, III, VI, IX, XI, XIII … (+1) | ✅ |
| `kochergina-lesson:XIII` | II, IV, V, VI, IX, XII … (+1) | ✅ |
| `kochergina-lesson:XXXIX` | V, IX, XIII | ✅ |
| `zalizniak-1978-sec:212` | V, IX, XIII | ✅ |
| `zalizniak-1978-sec:38` | IX | ✅ |
| `zalizniak-1978-sec:42` | VIII, IX | ✅ |
| `zalizniak-1978-sec:83` | IX | ✅ |
| `knauer-fraza:Nr.11` | VII, XL, XLI, XXIII, XXXIII, XXXVIII … (+1) | — |
| `kochergina-lesson:XV` | I, III, IV, V, VI, VII … (+1) | — |
| `kochergina-lesson:XVII` | XL, XLI, XIX, XXXV, XXXVI, XXXVIII … (+1) | — |
| `knauer-fraza:Nr.2` | I, IV, V, VI, VIII, XII | — |
| `knauer-fraza:Nr.5` | VII, XIII, XXI, XXII, XXV, XXVI | — |
| `zalizniak-1978-sec:115` | VIII, XIII, XIV, XV, XVI, XXVII | — |
| `knauer-fraza:Nr.10` | IV, VI, XIV, XVI, XVII | — |
| `knauer-fraza:Nr.14` | VIII, XLIII, XIII, XLV, XXIX | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): `dhatu:glava7-ukazatel-zaliznyaka`, `talmud:morphoclass-crosswalk-1975-2014-2026`. Полный обратный индекс — `reports/ru_concordance_coverage.json`.

### 4.3. Кластеры переиспользования (из topics.yml)

- 3 совпадения словарных строк с Kochergina (scripts/data/matches.json: buhler-1923.IX.236 «saṃ-gam I Ā» ↔ kochergina-1998.X.184 «saṃgam Ā», 0.93; IX.240 «śubh I Ā» ↔ XXXIV.1269; IX.241 «vart I Ā» ↔ XXXIV.1259 — совпадения словарных статей, не упражнений)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 20 |
| Из них `WIRED` (якорь резолвится в файле репо) | 13 |
| Из них `EXTERNAL` (страница вне репо) | 7 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 14 |
| Тем | 5 |
| Лемм в лемма-слое | 11 |
| Деванагарских строк урока | 33 |
| Вердикты провенанса строк | invented 15 |
| Лучший containment по строке | 0.65 |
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
