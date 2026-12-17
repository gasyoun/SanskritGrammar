# Русско-первый конкорданс Бюлера — урок VI: доказательная часть

_Created: 06-12-2026 · Last updated: 06-12-2026_

Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. Читательская часть — [урок VI](RU_CONCORDANCE_VI.md). [От книги к урокам](BOOK_TO_BUHLER.md).

## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели

| Свидетель | Локусы урока |
|---|---|
| Sangram | [`sangram-article:thematic-present`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/thematic-present/index.mdx?plain=1#L8) |
| Уитни 1889 | [`whitney-sec:202-208`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/03_Rules_of_Euphonic_Combination.mdx?plain=1#L269-L283), [`whitney-sec:335-344`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/05_Nouns_and_Adjectives.mdx?plain=1#L51-L77) (в MDX нет метки: [§339 на Wikisource](https://en.wikisource.org/wiki/Sanskrit_Grammar_%28Whitney%29/Chapter_V#339)), [`whitney-sec:761-765`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/09_The_Present_System.mdx?plain=1#L409-L419) |

**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет.

**DCS.** Корпусная сторона урока — строк `corpus_layer.tsv` нет (записано честно); см. § 5.

## 4. Упражнения — оба направления

**Деванагарских строк урока в корпусе:** 35 (buhler-1923.VI.59c69a6c, buhler-1923.VI.e82fed48, buhler-1923.VI.4c390da1 …).

### 4.1. Прямое: строка Бюлера → свидетель

| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |
|---|---|---|
| knauer | 5 | 3 |
| kochergina | 3 | 1 |

| Строка Бюлера | Свидетель | Score |
|---|---|---|
| `buhler-1923.VI.59c69a6c` | `knauer-1908.2.59c69a6c` | 1.0 |
| `buhler-1923.VI.e82fed48` | `knauer-1908.10.e82fed48` | 1.0 |
| `buhler-1923.VI.50c6853c` | `knauer-1908.10.50c6853c` | 1.0 |
| `buhler-1923.VI.a9f72ded` | `knauer-1908.10.a9f72ded` | 1.0 |
| `buhler-1923.VI.997d72a9` | `knauer-1908.2.997d72a9` | 1.0 |
| `buhler-1923.VI.c2584bb2` | `knauer-1908.10.3bac351a` | 0.973 |
| `buhler-1923.VI.dcf759d8` | `knauer-1908.2.3f3e081b` | 0.967 |
| `buhler-1923.VI.9256059d` | `knauer-1908.2.9c11d4a0` | 0.96 |
| `buhler-1923.VI.e82fed48` | `kochergina-1998.XIII.e82fed48` | 1.0 |
| `buhler-1923.VI.9256059d` | `kochergina-1998.XIII.9256059d` | 1.0 |
| `buhler-1923.VI.997d72a9` | `kochergina-1998.XIII.997d72a9` | 1.0 |
| `buhler-1923.VI.42cb8e3b` | `kochergina-1998.XXXX.b8fa12bd` | 0.923 |

### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)

| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |
|---|---|---|
| [`frish:pc-102`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E102%3Ck1%3E) | [I](RU_CONCORDANCE_I.md#xref-frish-pc-102), [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-102), [XV](RU_CONCORDANCE_XV.md#xref-frish-pc-102), [XVI](RU_CONCORDANCE_XVI.md#xref-frish-pc-102) | ✅ |
| [`frish:pc-118`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E118%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-118), [IX](RU_CONCORDANCE_IX.md#xref-frish-pc-118) | ✅ |
| [`frish:pc-121`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E121%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-121), [XXXVIII](RU_CONCORDANCE_XXXVIII.md#xref-frish-pc-121) | ✅ |
| [`frish:pc-131`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E131%3Ck1%3E) | [III](RU_CONCORDANCE_III.md#xref-frish-pc-131), [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-131), [XII](RU_CONCORDANCE_XII.md#xref-frish-pc-131), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-131), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-131), [XIV](RU_CONCORDANCE_XIV.md#xref-frish-pc-131) | ✅ |
| [`frish:pc-212`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E212%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-212) | ✅ |
| [`frish:pc-213`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E213%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-213) | ✅ |
| [`frish:pc-289`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E289%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-289) | ✅ |
| [`frish:pc-296`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E296%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-296), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-296), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-296), [XV](RU_CONCORDANCE_XV.md#xref-frish-pc-296) | ✅ |
| [`frish:pc-344`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E344%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-344), [XI](RU_CONCORDANCE_XI.md#xref-frish-pc-344) | ✅ |
| [`frish:pc-345`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E345%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-345), [XI](RU_CONCORDANCE_XI.md#xref-frish-pc-345) | ✅ |
| [`frish:pc-63`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E063%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-63), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-63), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-63) | ✅ |
| [`frish:pc-83`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E083%3Ck1%3E) | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-83), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-83), [XIII](RU_CONCORDANCE_XIII.md#xref-frish-pc-83) | ✅ |
| [`knauer-fraza:Nr.10`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L86) | [IV](RU_CONCORDANCE_IV.md#xref-knauer-fraza-nr-10), [VI](RU_CONCORDANCE_VI.md#xref-knauer-fraza-nr-10), [XIV](RU_CONCORDANCE_XIV.md#xref-knauer-fraza-nr-10), [XVI](RU_CONCORDANCE_XVI.md#xref-knauer-fraza-nr-10), [XVII](RU_CONCORDANCE_XVII.md#xref-knauer-fraza-nr-10) | ✅ |
| [`knauer-fraza:Nr.2`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L22) | [I](RU_CONCORDANCE_I.md#xref-knauer-fraza-nr-2), [IV](RU_CONCORDANCE_IV.md#xref-knauer-fraza-nr-2), [V](RU_CONCORDANCE_V.md#xref-knauer-fraza-nr-2), [VI](RU_CONCORDANCE_VI.md#xref-knauer-fraza-nr-2), [VIII](RU_CONCORDANCE_VIII.md#xref-knauer-fraza-nr-2), [XII](RU_CONCORDANCE_XII.md#xref-knauer-fraza-nr-2) | ✅ |
| [`kochergina-lesson:X`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L1871) | [II](RU_CONCORDANCE_II.md#xref-kochergina-lesson-x), [III](RU_CONCORDANCE_III.md#xref-kochergina-lesson-x), [VI](RU_CONCORDANCE_VI.md#xref-kochergina-lesson-x), [IX](RU_CONCORDANCE_IX.md#xref-kochergina-lesson-x), [XI](RU_CONCORDANCE_XI.md#xref-kochergina-lesson-x), [XIII](RU_CONCORDANCE_XIII.md#xref-kochergina-lesson-x) … [(+1)](BOOK_TO_BUHLER.md#xref-kochergina-lesson-x) | ✅ |
| [`kochergina-lesson:XIII`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L2585) | [II](RU_CONCORDANCE_II.md#xref-kochergina-lesson-xiii), [IV](RU_CONCORDANCE_IV.md#xref-kochergina-lesson-xiii), [V](RU_CONCORDANCE_V.md#xref-kochergina-lesson-xiii), [VI](RU_CONCORDANCE_VI.md#xref-kochergina-lesson-xiii), [IX](RU_CONCORDANCE_IX.md#xref-kochergina-lesson-xiii), [XII](RU_CONCORDANCE_XII.md#xref-kochergina-lesson-xiii) … [(+1)](BOOK_TO_BUHLER.md#xref-kochergina-lesson-xiii) | ✅ |
| [`kochergina-lesson:XV`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L3195) | [I](RU_CONCORDANCE_I.md#xref-kochergina-lesson-xv), [III](RU_CONCORDANCE_III.md#xref-kochergina-lesson-xv), [IV](RU_CONCORDANCE_IV.md#xref-kochergina-lesson-xv), [V](RU_CONCORDANCE_V.md#xref-kochergina-lesson-xv), [VI](RU_CONCORDANCE_VI.md#xref-kochergina-lesson-xv), [VII](RU_CONCORDANCE_VII.md#xref-kochergina-lesson-xv) … [(+1)](BOOK_TO_BUHLER.md#xref-kochergina-lesson-xv) | ✅ |
| [`zalizniak-1978-sec:118`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1970) | [V](RU_CONCORDANCE_V.md#xref-zalizniak-1978-sec-118), [VI](RU_CONCORDANCE_VI.md#xref-zalizniak-1978-sec-118), [VIII](RU_CONCORDANCE_VIII.md#xref-zalizniak-1978-sec-118) | ✅ |
| [`zalizniak-1978-sec:43`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L610) | [VI](RU_CONCORDANCE_VI.md#xref-zalizniak-1978-sec-43), [VII](RU_CONCORDANCE_VII.md#xref-zalizniak-1978-sec-43), [XI](RU_CONCORDANCE_XI.md#xref-zalizniak-1978-sec-43), [XXIV](RU_CONCORDANCE_XXIV.md#xref-zalizniak-1978-sec-43) | ✅ |
| [`zalizniak-1978-sec:84`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1150) | [IV](RU_CONCORDANCE_IV.md#xref-zalizniak-1978-sec-84), [V](RU_CONCORDANCE_V.md#xref-zalizniak-1978-sec-84), [VI](RU_CONCORDANCE_VI.md#xref-zalizniak-1978-sec-84), [XII](RU_CONCORDANCE_XII.md#xref-zalizniak-1978-sec-84) | ✅ |
| [`frish:pc-90`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E090%3Ck1%3E) | [II](RU_CONCORDANCE_II.md#xref-frish-pc-90), [V](RU_CONCORDANCE_V.md#xref-frish-pc-90), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-90), [IX](RU_CONCORDANCE_IX.md#xref-frish-pc-90), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-90), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-90) … [(+5)](BOOK_TO_BUHLER.md#xref-frish-pc-90) | — |
| [`frish:pc-135`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E135%3Ck1%3E) | [II](RU_CONCORDANCE_II.md#xref-frish-pc-135), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-135), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-135), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-135), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-135), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-135) … [(+3)](BOOK_TO_BUHLER.md#xref-frish-pc-135) | — |
| [`frish:pc-155`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E155%3Ck1%3E) | [II](RU_CONCORDANCE_II.md#xref-frish-pc-155), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-155), [IX](RU_CONCORDANCE_IX.md#xref-frish-pc-155), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-155), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-155), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-155) … [(+3)](BOOK_TO_BUHLER.md#xref-frish-pc-155) | — |
| [`frish:pc-128`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E128%3Ck1%3E) | [I](RU_CONCORDANCE_I.md#xref-frish-pc-128), [XLI](RU_CONCORDANCE_XLI.md#xref-frish-pc-128), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-128), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-128), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-128), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-128) … [(+2)](BOOK_TO_BUHLER.md#xref-frish-pc-128) | — |
| [`frish:pc-80`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E080%3Ck1%3E) | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-80), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-80), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-80), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-80), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-80), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-80) … [(+2)](BOOK_TO_BUHLER.md#xref-frish-pc-80) | — |
| [`frish:pc-108`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E108%3Ck1%3E) | [VIII](RU_CONCORDANCE_VIII.md#xref-frish-pc-108), [XL](RU_CONCORDANCE_XL.md#xref-frish-pc-108), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-108), [XIII](RU_CONCORDANCE_XIII.md#xref-frish-pc-108), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-108), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-108) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-108) | — |
| [`frish:pc-122`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E122%3Ck1%3E) | [I](RU_CONCORDANCE_I.md#xref-frish-pc-122), [II](RU_CONCORDANCE_II.md#xref-frish-pc-122), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-122), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-122), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-122), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-122) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-122) | — |
| [`frish:pc-129`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E129%3Ck1%3E) | [XLI](RU_CONCORDANCE_XLI.md#xref-frish-pc-129), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-129), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-129), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-129), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-129), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-129) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-129) | — |

Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель бесполезны): [`dhatu:glava7-ukazatel-zaliznyaka`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx?plain=1#L8) (глава целиком), [`talmud:morphoclass-crosswalk-1975-2014-2026`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1) (таблица целиком). [Полный обратный индекс](BOOK_TO_BUHLER.md).

### 4.3. Кластеры переиспользования (из topics.yml)

- 3 совпадения упражнений с Kochergina XIII (scripts/data/matches.json: buhler-1923.VI.109 ↔ kochergina-1998.XIII.267, VI.115 ↔ XIII.266, VI.122 ↔ XIII.265 — exact 1.0)
- 3 совпадения упражнений с Knauer (buhler-1923.VI.113 ↔ knauer-1908.10.209, VI.118 ↔ knauer-1908.10.210, VI.122 ↔ knauer-1908.2.27 — exact 1.0)

## 5. Покрытие и цена

### 5.1. Измерено (пересчитывается этим скриптом)

| Величина | Значение |
|---|---|
| Строк-локусов урока | 27 |
| Из них `WIRED` (якорь резолвится в файле репо) | 22 |
| Из них `EXTERNAL` (страница вне репо) | 5 |
| Из них `BROKEN` (якорь не резолвится) | 0 |
| Русских локусов | 23 |
| Тем | 4 |
| Лемм в лемма-слое | 12 |
| Деванагарских строк урока | 35 |
| Вердикты провенанса строк | invented 15 |
| Лучший containment по строке | 0.565 |
| Строк `corpus_layer.tsv` | 0 |

### 5.2. Не измерено (и не должно подаваться как результат)

| Величина | Почему |
|---|---|
| Точность русских переводов | Слепого второго прохода не было |
| Маршрут заимствования (Бюлер ↔ Кнауэр ↔ Кочергина) | Уровни 1–2 дают тождество текста, не историю передачи |
| Полнота русских свидетелей | Ссылки Фриша ведут на страницы словаря и не означают независимой проверки полноты. Остальные неподключённые свидетели перечислены в § 2. |
| Сверка с печатной страницей 1923 г. | Дефекты отнесены к оцифровке по второму свидетелю |

## 6. Остатки урока

- — разрывов якорей не найдено.

---

_Гасунс_
