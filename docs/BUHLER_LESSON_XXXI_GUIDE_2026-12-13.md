# Урок XXXI Бюлера — связи с остальными книгами

_Created: 13-12-2026 · Last updated: 17-12-2026_

[Все связи урока XXXI](../LessonConcordance/reports/RU_CONCORDANCE_XXXI.md) · [Доказательная часть](../LessonConcordance/reports/RU_CONCORDANCE_XXXI_EVIDENCE.md) · [От книги к урокам I–XLVIII](../LessonConcordance/reports/BOOK_TO_BUHLER.md)

Урок XXXI — числительные: количественные, порядковые, их склонение, счётные наречия и
синтаксис (`BuhlerLeitfaden_1923/Buhler_Unicode.mdx`, строки [4331–4578](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4331-L4578)). Первый проход
по уроку сделан 07-10-2026 (пакет H5682: 17 строк связей, 6 тем, 7 утверждений HB-*,
spot-check в [review/](https://github.com/gasyoun/SanskritGrammar/blob/main/review/lesson-xxxi-concordance-h5682-spotcheck-07-10-2026.md)).
Тогда метод «урок-первым» (F1–F13, 02-12-2026) ещё не был принят, и урок получил только
четырёхкнижную сетку (Уитни, Зализняк-1978, Кочергина, Кнауэр). Этот проход подтягивает
XXXI до уровня XXX ([руководство](BUHLER_LESSON_XXX_GUIDE_2026-12-07.md)): добавлены
строки для Апте, Конспекта-2004 и Sangram, недостающие параграфы Уитни и Зализняка и
исправлена одна неверная ссылка.

## Итог в цифрах

| | до | после |
|---|---|---|
| строк связей XXXI в `typed_link_buhler_lessons.tsv` | 17 | 31 |
| строк во всём файле | 904 | 918 |
| источников с хотя бы одной строкой | 6 | 9 |
| тем | 6 | 6 (новых тем нет, см. ниже) |

_Примечание при посадке 16-12-2026 (GLM 5.3): после этого прохода Frish-проход 15-12 (H9061) добавил строку [`frish:pc-111`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E111%3Ck1%3E) — фактические счётчики сейчас: 32 строки XXXI, 1 356 строк данных в файле (без заголовка и пустых строк); соотношение 16/31 ниже зафиксировано на состояние 13-12._

Источники в строках после прохода: Уитни, Зализняк-1978, Зализняк-2004, Кочергина, Кнауэр,
Апте, Sangram и [`dhatu`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx?plain=1#L8)/[`talmud`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1) (через тему корней). У Зализняка-1975 строки нет
намеренно: числительные не его предмет (книга о классах корней).

## 1. Что в уроке (по строкам mdx)

| § урока | Строки | О чём | Тема в `topics.yml` |
|---|---|---|---|
| 1 | [4333–4415](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4333-L4415) | таблица 1–100 000; 19, 80/82/83, 101, 200 несколькими формами | `cardinal-numerals` |
| 2 | [4417–4453](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4417-L4453) | порядковые; ж. р. всех кроме первых трёх на -ī | `ordinal-numerals` |
| 3а–и | [4457–4487](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4457-L4487) | склонение: eka, dvi, tri, catur, pañcan, ṣaṣ, aṣṭan; десятки, śata/sahasra | `numeral-declension` |
| 3к | [4489](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4489) | prathame, dvitīya/tṛtīya с местоименным опционом | `ordinal-numerals` |
| 4а–б | [4491–4513](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4491-L4513) | sakṛt/dviḥ/triḥ/catuḥ, -kṛtvaḥ, -dhā | `numeral-adverbs` |
| 5 | [4515–4519](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4515-L4519) | синтаксис: 1–19 как прилагательные, 20+ как существительные | `numeral-syntax` |
| словарь | [4521–4533](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4521-L4533) | 6 глаголов (saṅ-kal, ati-kram, jalp, bhuj caus., abhi-ṣic, udā-hṛ) | `lesson-roots` |

## 2. Матрица «тема × книга»

Жирным — строки, добавленные 13-12-2026. Остальные были с 07-10-2026.

| Тема | Уитни | Зализняк-1978 | Зализняк-2004 | Кочергина | Кнауэр | Апте | Sangram |
|---|---|---|---|---|---|---|---|
| `cardinal-numerals` | [475–476](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L13-L17), **[477–481](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L21-L31)** | [108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752) | **[chislitelnye](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L251)** | [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8076-L8128) | [Nr. 8](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L70) | — | — |
| `numeral-declension` | [482–484](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L33-L39), **[485](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L43)**, **[524](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L109)** | [108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752), **[106](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1734)** | **[chislitelnye](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L251)** | [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8195-L8241), **[XXVI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L6470-L6492)** | — | — | **[pronouns](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/pronouns/index.mdx?plain=1#L8)** |
| `numeral-syntax` | [486](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L45) | [108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752) | — | — | [Nr. 8](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L70) | **[18](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L464)**, **[104](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2756)** | — |
| `ordinal-numerals` | [487](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L47), **[526](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L113)** | [184](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2662) | — | [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8124) | — | **[19](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L484)** | — |
| `numeral-adverbs` | [489](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L55), **[1104](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/16_Indeclinables.mdx?plain=1#L35)** | [190](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2688) | — | — | — | **[114](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2932)** | — |

Прочерк означает, что в реестре нет связи для этой пары. Для синтаксиса восстановлена уже записанная в [реестре](../LessonConcordance/typed_link_buhler_lessons.tsv) ссылка на Кнауэра, № 8. Корни урока: [указатель Гасунса](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx?plain=1#L8), [таблица Толчельникова](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1), [словарь Фриша, с. 111](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E111%3Ck1%3E).

## 3. Четырнадцать новых строк и чем они подтверждены

Каждая строка проверена по тексту в репозитории; для книг без §-нумерации сверена
дословная фраза-spot (сборщик подтвердил 575 локальных spot-ов, 0 ошибок).

| Тема | Цель | Уверенность | Что подтверждено |
|---|---|---|---|
| cardinal | [`whitney-sec:477-481`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L21-L31) | 0.95 | §478 ékaçatam 101 (у Бюлера ekaśata), §480–481 умножение двойственным/множественным и составным: dviśata / dve śate, aṣṭaśata / aṣṭau śatāni |
| cardinal | [`zalizniak-2004:chislitelnye`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L251) | 0.90 | «Простые числительные», десятки; тот же перечень, что в §1 урока |
| declension | [`whitney-sec:485`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L43) | 0.95 | десятки на -ti/-t склоняются как женские основы, śata/sahasra как средний род — то же, что §3и Бюлера |
| declension | [`whitney-sec:524`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L109) | 0.90 | éka в списке слов с местоименным склонением (в N.A.sg.n. -am, не -at) — основание §3а Бюлера |
| declension | [`zalizniak-1978-sec:106`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1734) | 0.85 | §108 отсылает eka- к sarva- «§ 106»; в §106 eka- прямо в списке слов, склоняющихся как sarva- |
| declension | [`zalizniak-2004:chislitelnye`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L251) | 0.85 | «Числительные склоняются…» — склонение eka, dva, tri, catur по общим моделям |
| declension | [`kochergina-lesson:XXVI`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L6470-L6492) | 0.80 | XXXI §3 Кочергиной отсылает «см. Занятие XXVI,3»; там образец sarva и список местоименных прилагательных |
| declension | [`sangram-article:pronouns`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/pronouns/index.mdx?plain=1#L8) | 0.85 | статья Sangram разбирает eka как числительное с местоименным склонением (Уитни §482a, Кочергина) |
| ordinal | [`whitney-sec:526`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L113) | 0.95 | prathamásyās, tṛtī́yasyām — местоименные формы от порядковых; это основание HB-250 (см. раздел 4) |
| ordinal | [`apte:19`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L484) | 0.80 | Апте §19а: женский род порядковых сохраняется как первая часть композита (pañcamī-bhārya) — оговорка к HB-46 |
| syntax | [`apte:18`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L464) | 0.85 | числительные согласуются как прилагательные (уже была spot-ом, строки не было) |
| syntax | [`apte:104`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2756) | 0.85 | Апте §104а: разделительный генитив с числительными, пример tayos tṛtīyā |
| adverbs | [`whitney-sec:1104`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/16_Indeclinables.mdx?plain=1#L35) | 0.95 | суффикс -dhā от числительных: dvidhā/dvedhā, tridhā/tredhā, ṣaḍḍhā/ṣoḍhā/ṣaḍdhā — буквально ряд Бюлера §4б |
| adverbs | [`apte:114`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2932) | 0.85 | счётные наречия управляют генитивом времени (уже была spot-ом, строки не было) |

## 4. Что нашлось при проверке

**4.1. Неверный параграф Уитни в HB-250 (исправлено в `topics.yml`, `claims.yml` — нет).**
Утверждение HB-250 (prathama N.pl. prathame; dvitīya/tṛtīya с местоименным опционом) в
`claims.yml` ссылается на «[Whitney §525c](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L111)», а примечание темы `ordinal-numerals` — на
«§525c, местоимения». Параграф 525c перечисляет pára, pū́rva, dákṣiṇa, paçcima, ubháya,
néma, svá; числительных в нём нет. Формы prathamásyās, tṛtī́yasyām стоят в **[§526](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L113)**
(«Occasional forms of the pronominal declension are met with from numeral adjectives»).
Spot-check H5682 отметил §525c как подтверждённый — видимо, по заголовку. В этом проходе
исправлено примечание в `topics.yml` и добавлена строка на §526. В `claims.yml` поле
`ref` HB-250 не менялось: оно порождает `CLAIMS_VERIFIED.md` и `claims.json`, правка
нужна владельцу реестра (одна строка: `ref: "Whitney §526"`).

**4.2. Номера строк в `claims.yml` отстают на две строки.** Все семь утверждений урока
указывают на строки mdx на две раньше текущего текста: HB-46 — 4453 (текст на 4455),
HB-247 — 4479 (4481), HB-248 — 4483 (4485), HB-249 — 4485 (4487), HB-250 — 4487 (4489),
HB-251 — 4513 (4515). Содержание утверждений совпадает с текстом; расходится только `loc`.
Темы в `topics.yml` указывают верные строки (4489, 4515–4519). Правку `loc` не делал по
той же причине, что в 4.1.

**4.3. Опечатка набора не в errata.** В mdx [4445](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4445) стоит `triṅśa, trṅśattama`
(следует `triṅśattama`; ср. [Уитни §487](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L47), [Зализняк §184](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2662) triṁçattama). `topics.yml` её
упоминает, а в `errata.yml` записи нет. Предлагаемая запись:

```yaml
- page: '0'
  line: 'Урок XXXI / mdx line 4445'
  read: 'triṅśa, trṅśattama'
  instead: 'triṅśa, triṅśattama'
  found_by: 'проход связей XXXI (13-12-2026)'
  date_added: '2026-12-13'
  note: 'ṅ без предшествующего i; ср. triṅśat, triṅśa в той же строке'
```

Добавлять в `errata.yml` не стал: записи порождают `ERRATA.mdx` и печатный лист
(17 записей в реестре сейчас).

**4.4. Бюлер даёт меньше, чем соседние книги — это пробелы Бюлера, не связи.** Распределительные
наречия на -çaḥ ([Зализняк §190](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2688), [Уитни §1106](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/16_Indeclinables.mdx?plain=1#L41)) у Бюлера отсутствуют; ударения числительных
([Уитни §§475–476](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L13-L17), [Кочергина XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8069)) тоже. Строки на эти места не заводились; пробелы
записаны в `gaps:` урока.

**4.5. Числительные в композитах — не XXXI.** Числительное как первый член (dvigu: Зализняк
[§193](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2714), [§108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752) «dvi- в словосложении») Бюлер учит в уроках о словосложении. Связи принадлежат
тем урокам; XXXI даёт только составные числительные (ekādaśan и т. д.). Записано в `gaps:`.

## 5. Источники урока: статус (F11)

| Источник | Оцифрован | Строки XXXI | Комментарий |
|---|---|---|---|
| Уитни 1889 | да | 10 | [гл. VI «Numerals»](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L13), межглавные [§§524](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L109), [526](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L113) (гл. VII), [1104](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/16_Indeclinables.mdx?plain=1#L35) (гл. XVI) |
| Зализняк-1978 | да | 6 | [§§106](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1734), [108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752), [184](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2662), [190](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2688) |
| Зализняк-1975 | да | 0 | числительные не предмет книги; якоря `ANCHORS.tsv` отсутствуют |
| Конспект-2004 | да | 2 | якорь [`chislitelnye`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L251) |
| Кочергина | да | 4 | [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8069), [XXVI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L6470-L6492) |
| Кнауэр | частично | 2 | оцифрованы «Фразы» ([Nr. 8](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L70)); грамматика Кнауэра не оцифрована |
| Апте 1885 | да | 4 | [§§18](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L464), [19](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L484), [104](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2756), [114](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2932) |
| Speyer | нет | 0 | harvest-only |
| Sangram | да | 1 | статьи о числительных нет; [`pronouns`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/pronouns/index.mdx?plain=1#L8) — единственная о eka |
| [`dhatu`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx?plain=1#L8) / [`talmud`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1) | да | через `lesson-roots` | корни урока |

## 6. Как перепроверить

```bash
python scripts/build_lesson_concordance.py          # якоря и споты: ошибок нет
python -m pytest tests/test_build_lesson_concordance.py tests/test_build_catalog.py \
                 tests/test_render_catalog_mdx.py tests/test_build_lessonpack.py -q
python <kosha>/scripts/typed_link_lint.py LessonConcordance/typed_link_buhler_lessons.tsv
```

Линтер лежит в репозитории kosha и импортирует вспомогательный модуль `sanskrit_util`,
которого в kosha нет; для проверки импорт был закрыт заглушкой (линтер использует только
константы). Результат: `all clean`, как для исходного файла.

## 7. Соответствие пакету H8816 (`reports/buhler-2027-first-batch/`)

Пакет H8816 (13-12-2026) проверяет урок XXXI другим способом: не по темам, а по **позициям
печатного текста** (5 правил, 14 подпунктов, 19 упражнений, строфа 20, словарь — 40
единиц) и по шести потокам (русская грамматика, Уитни, Панини, DCS, параллели учебников,
русский словарь). Итог приёмки XXXI — HOLD: в потоках русской грамматики и Уитни поддержаны
2 из 19 применимых вопросов, остальные 17 не искались.

**Как эти две системы стыкуются.** Темы `topics.yml` — грубая сетка; позиции H8816 — мелкая.

| Позиции H8816 | Тема `topics.yml` | Мои проверенные локусы (строки 13-12-2026 и ранее) |
|---|---|---|
| R1, R1.table | `cardinal-numerals` | Уитни [§§475–481](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L13-L31); Зализняк [§108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752); [Конспект-2004](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L251); Кочергина [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8076-L8128) |
| R2, R2.ordinals, R2.feminine | `ordinal-numerals` | Уитни [§487](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L47); Зализняк [§184](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2662); Кочергина [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8124); Апте [§19](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L484) |
| R3, R3a–R3i | `numeral-declension` | Уитни [§§482–485](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L33-L43), [524](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L109); Зализняк [§§106](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1734), [108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752); Кочергина [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8195-L8241), [XXVI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L6470-L6492) |
| R3k | `ordinal-numerals` | Уитни [§526](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/07_Pronouns.mdx?plain=1#L113) (в русских книгах правила нет) |
| R4, R4a, R4b | `numeral-adverbs` | Уитни [§§489](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L55), [1104](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/16_Indeclinables.mdx?plain=1#L35); Зализняк [§190](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2688); Апте [§114](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2932) |
| R5 | `numeral-syntax` | Уитни [§486](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L45); Зализняк [§108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752); Апте [§§18](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L464), [104](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L2756) |
| SA-RU.1–9, RU-SA, строфа 20 | реюз упражнений | кластеры Кочергина [XXXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8347-L8353), [Кнауэр Nr. 8](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L74) |

**Что изменил мой проход в отчётах H8816.** Строки `typed_link_buhler_lessons.tsv` питают
[`RU_CONCORDANCE_XXXI.md`](../LessonConcordance/reports/RU_CONCORDANCE_XXXI.md); после добавления 14 строк `build_russian_concordance.py --check`
на чистой `origin/main` падает (устарели 5 сгенерированных файлов), поэтому они пересобраны.
Для XXXI: русских локусов 12 → 16, внешних 5 → 15, привязанных (wired) 10 → 17,
внешних ссылок 7 → 12, битых 0. Доля русских локусов в метрике «русские / все» при этом
падает с 12/17 до 16/31: метрика «русский первым» разбавляется нерусскими книгами
(Уитни, Апте), которые метод F требует. Это артефакт метрики, а не потеря.

**Находки в самом пакете** (файлы пакета не менялись, они защищены правилами пакета):

1. *Метки кластеров в пяти строках приёмки.* `acceptance-XXXI.md` и `acceptance-seed.json`
   называют для SA-RU.2, 3, 4, 6, 8 кластеры C0036, C0035, C0044, C0099, C0047. По
   `Concordance/catalog.mdx` это предложения других уроков (XXIII, XIV, X, XIX, XVII; в Бюлере
   строки 3110, 1945, 1411, 2577, 2294). Доказательства (строки Кочергиной [8347–8353](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L8347-L8353) и
   [Кнауэра 74](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L74)) верны; неверны только номера. Правильные по каталогу: C0043, C0042, C0051,
   C0119, C0054 (C0004 для SA-RU.7 верен).
2. *«Исправленный» случай — это C0054, а не C0047.* Независимая проверка: фраза
   «त्रीणि लक्षाणि गवां …» (XXXI.694) в [Кнауэре 74](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L74) целиком совпадает после снятия
   сносок и мягкого переноса. Заметка в `topics.yml` про «0.879, фраза обрывается»
   устарела; исправлена в этом проходе.
3. *Номера строк утверждений.* Инвентарь H8816 фиксирует R3z на 4485, R3i на 4487, R3k на
   4489, R5 на 4515 — ровно те строки, на которых стоят тексты утверждений; `claims.yml`
   отстаёт на две (раздел 4.2). Пакет сам предупреждает об этом классе ошибки (HB-142).
4. *Строки Конспекта-2004 не привязаны.* В русском отчёте `zalizniak-2004:…` стоит как
   «unknown» и для XXX, и для XXXI: якорь есть в `ANCHORS.tsv`, а ссылки у отчёта нет.
5. *Панини.* По XXXI предложена только ветвь aṣṭā → aṣṭau (7.2.84, 7.1.21, `proposed`);
   остальные 18 вопросов не искались. Это закрывает лишь малую часть пробела F13.

**Предложения для 34 вопросов.** `acceptance-proposals-XXXI-unreviewed.json` содержит для
потоков русской грамматики и Уитни строки-кандидаты со статусом `proposed` и точными
строками источников (каждая цитата сверена `lint`: ошибок 0). Ни одна не `supported`: по
правилам пакета нужен отдельный проверяющий. Особые случаи: R3k в русской грамматике —
`unresolved` с причиной (в Очерке [§184](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2662) и у Кочергиной нет правила о местоименных формах
порядковых; искали [§§108](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1752), [184](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2662) и числительный раздел XXXI); в Уитни R3zh опирается на ту же
строку [§483](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/06_Numerals.mdx?plain=1#L37), что и R3e, и нуждается в проверке ṣaṣ-форм отдельно.

## 8. Что осталось открытым

- Владельцу пакета H8816: номера кластеров в пяти строках приёмки (раздел 7, находка 1) и разбор 34 предложений (раздел 7).
- Правки владельца реестра: `ref` HB-250 и `loc` у семи утверждений урока (раздел 4.1–4.2).
- Запись об опечатке `trṅśattama` в `errata.yml` (раздел 4.3).
- Рамка Панини (F13): у утверждений XXXI нет санскритской привязки в `ref:`. Правила
  образования порядковых и местоименного опциона есть в Аштадхьяйи; не добавлялось, потому
  что номера сутр нужно сверять по корпусу, а не по памяти.
- Вердикты по новым свидетелям (F12): Апте и Конспект-2004 входят в строки, но не в
  четырёхсвидетельскую сетку вердиктов; сетка расширяется отдельным решением.
- Корпус-слой урока: числительные не глагольные леммы, поэтому `corpus_layer` содержит только
  6 глаголов словаря.

_Гасунс_
