# Русско-первый конкорданс Бюлера — урок XLIV: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [`RU_CONCORDANCE_XLIV.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/reports/RU_CONCORDANCE_XLIV.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Уитни 1889 | `whitney-sec:921-926`, `whitney-sec:931-940`, `whitney-sec:939`, `whitney-sec:941`, `whitney-sec:942-949` |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — 2 строк `corpus_layer.tsv`; см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 5 (buhler-1923.XLIV.37f10fbb, buhler-1923.XLIV.2f12d685, buhler-1923.XLIV.bc7fd75e …).

_Совпадений в `matches.json` нет._

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| `knauer-fraza:Nr.13` | XLIV | ✅ |
| `kochergina-lesson:XIX` | XLIV, XV, XVI | ✅ |
| `kochergina-lesson:XVIII` | XLIV, XIX | ✅ |
| `zalizniak-1978-sec:149` | XLIV | ✅ |
| `zalizniak-1978-sec:157` | XLIV | ✅ |
| `zalizniak-1978-sec:158` | XLIV | ✅ |
| `zalizniak-1978-sec:159` | XLIV | ✅ |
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

- Кураторская находка (вне матчера): русско-санскритское упражнение урока (калиюга, mdx 6909) имеет живой санскритский стержень в Кнауэре Nr.13 (§§ 152–154): «yadi devo varṣiṣyati vayaṁ bahir na gamiṣyāmaḥ», «kaliyuge balaṁ prāpte pralaye ca samupasthite dharmo vinaçiṣyati», «bahavo brāhmaṇā vedam utsrakṣyanti… ācariṣyanti», «apaṇyāni vikreṣyanti», «abhakṣyaṁ … *(полностью — topics.yml)*
- В самом Nr.13 — весь формальный инвентарь урока одним текстом: varṣiṣyati/gamiṣyāmaḥ/vinaçiṣyati/utsrakṣyanti/ācariṣyanti/vikreṣyanti/bhakṣayiṣyanty/pāsyanti (простое будущее), dātā/yātā (описательное будущее — именной predicative!), abhaviṣyat ×2 (conditionalis) — живая триада будущих времён в одной фразе
- matches.json: 0 совпадений на урок XLIV (честно) — разрежение после плотных XLII–XLIII объяснимо: упражнение русскоязычное

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 17 |
| Из них `WIRED` (якорь резолвится в файле репо) | 10 |
| Из них `EXTERNAL` (страница вне репо) | 7 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 12 |
| Тем | 5 |
| Лемм в лемма-слое | 46 |
| Деванагарских строк урока | 5 |
| Вердикты провенанса строк | — |
| Лучший containment по строке | 0.0 |
| Строк `corpus_layer.tsv` | 2 |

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
