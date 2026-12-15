# Русско-первый конкорданс Бюлера — урок XXVIII: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XXVIII.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XXVIII.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | `sangram-article:present-perfect-participles`, `sangram-article:ta-na-participles` |
| Уитни 1889 | `whitney-sec:160`, `whitney-sec:222-224`, `whitney-sec:802-806`, `whitney-sec:952-953`, `whitney-sec:954-955`, `whitney-sec:954-956` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — 6 строк `corpus_layer.tsv`; см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 16 (buhler-1923.XXVIII.5d596a17, buhler-1923.XXVIII.0c0107ee, buhler-1923.XXVIII.7d7309ac …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 3 | 4 |
| kochergina | 0 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.XXVIII.0c0107ee` | `knauer-1908.18.0c0107ee` | 1.0 |
| `buhler-1923.XXVIII.7d7309ac` | `knauer-1908.18.7d7309ac` | 1.0 |
| `buhler-1923.XXVIII.164f5d77` | `knauer-1908.18.164f5d77` | 1.0 |
| `buhler-1923.XXVIII.5d596a17` | `knauer-1908.18.965715c4` | 0.944 |
| `buhler-1923.XXVIII.43f82634` | `knauer-1908.18.0e496307` | 0.937 |
| `buhler-1923.XXVIII.713634b5` | `knauer-1908.18.ac92574b` | 0.932 |
| `buhler-1923.XXVIII.fd8003b4` | `knauer-1908.18.8aa1292b` | 0.853 |
| `buhler-1923.XXVIII.8e65f91d` | `kochergina-1998.XXXX.63867007` | 0.857 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.18` | XXVIII | ✅ |
| `kochergina-lesson:XXV` | XIX, XX, XXVII, XXVIII, XXX | ✅ |
| `kochergina-lesson:XXVI` | XI, XXIII, XXV, XXVIII, XXXV | ✅ |
| `zalizniak-1978-sec:162` | XXVII, XXVIII | ✅ |
| `zalizniak-1978-sec:34` | XX, XXI, XXVII, XXVIII | ✅ |
| `zalizniak-1978-sec:63` | XXVIII | ✅ |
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

- 2 exact + 1 fuzzy с Knauer Nr.18 (scripts/data/matches.json): XXVIII.617 «श्वभिर्गृहीतो हरिणो व्याधैर्व्यापादितः» ↔ knauer-1908.18.386 1.0; XXVIII.619 «क्षेत्रेषु सिक्ताभिर्मेघानामद्भिर्धान्यं प्ररूढम्» ↔ knauer-1908.18.387 1.0; XXVIII.615 «श्रीमतो राज्ञः…» ↔ knauer-1908.18.388 0.936 — у Кнауэра राक्षः (опечатка/чтение), у Бюлера राज्ञः «царя»; вариативный р … *(полностью — topics.yml)*

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 27 |
| Из них `WIRED` (якорь резолвится в файле репо) | 17 |
| Из них `EXTERNAL` (страница вне репо) | 10 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 16 |
| Тем | 6 |
| Лемм в лемма-слое | 17 |
| Деванагарских строк урока | 16 |
| Вердикты провенанса строк | invented 10 |
| Лучший containment по строке | 0.315 |
| Строк `corpus_layer.tsv` | 6 |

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
