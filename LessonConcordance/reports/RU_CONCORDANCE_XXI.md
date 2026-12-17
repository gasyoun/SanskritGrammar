# Русско-первый конкорданс Бюлера — урок XXI

_Created: 06-12-2026 · Last updated: 06-12-2026_

Сгенерировано [`scripts/build_russian_concordance.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_russian_concordance.py) из [`topics.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/topics.yml) + [`typed_link_buhler_lessons.tsv`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/typed_link_buhler_lessons.tsv) + `matches.json` / `sentences.json` / `buhler_provenance.csv` / `corpus_layer.tsv`. **Не править руками.**

[Бюлер, урок XXI](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L2715) · [Доказательная часть](RU_CONCORDANCE_XXI_EVIDENCE.md) · [От книги к урокам](BOOK_TO_BUHLER.md)

Ссылки открывают строки источника. Статус отражает исходную проверку, а не наличие ссылки. У Фриша `pc` означает страницу словаря. Если переход не сработал, найдите в тексте метку страницы, например `<pc>034`.

**Локус урока:** BuhlerLeitfaden_1923/Buhler_Unicode.mdx, строки 2715–2862 (заголовок «# УРОК XXI», без точки — нормализованный реестр)  
**Тем:** 5 · **лемм в лемма-слое:** 7 · **утверждений:** HB-32, HB-159, HB-160, HB-161, HB-162, HB-163

**О уроке:** Имена на c/j, dṛś/diś/spṛś (велярная группа k/g); имена на ṣ/ś/h и производные mṛj/rāj/yaj/sṛj (церебральная группа ṭ/ḍ); расщепление h-корней; s → ṣ после k, r, l.

## 1. Правила: русские свидетели первыми

Порядок здесь — **читательский**, не доказательный: русский свидетель идёт первым потому, что студент может его открыть, а не потому, что он сильнее. Сила свидетеля отчитывается по [`COMPARISON_METHOD.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/COMPARISON_METHOD.md) § 2 (уровни 1–4) отдельно.

### 1.1. cj-velar-stems — Велярная группа: имена на c и большая часть на j, производные dṛś/diś/spṛś/mṛś → k/g (vāc→vāk, vāgbhiḥ); su → ṣu после k (vākṣu)

**Локус Бюлера:** урок XXI, §1 и таблицы (mdx 2717–2743): vācam/vācā/vāci, vāgbhyām/vācoḥ, vācaḥ/vāgbhiḥ/vākṣu — тройка vāc/ruj/diś  
**Вердикт по гипотезе об исключениях:** CONFIRMED-WITH-ROLE-REVERSAL (на этом локусе)

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-34"></a>[`zalizniak-1978-sec:34`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L472) | ✅ wired | 0.9 | [XX](RU_CONCORDANCE_XX.md#xref-zalizniak-1978-sec-34), [XXI](RU_CONCORDANCE_XXI.md#xref-zalizniak-1978-sec-34), [XXVII](RU_CONCORDANCE_XXVII.md#xref-zalizniak-1978-sec-34), [XXVIII](RU_CONCORDANCE_XXVIII.md#xref-zalizniak-1978-sec-34) | Особые случаи: вопреки правилу, именные основы diç |
| Кнауэр, Frazy 1908 | <a name="xref-knauer-fraza-nr-5"></a>[`knauer-fraza:Nr.5`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L46) | ✅ wired | 0.85 | [VII](RU_CONCORDANCE_VII.md#xref-knauer-fraza-nr-5), [XIII](RU_CONCORDANCE_XIII.md#xref-knauer-fraza-nr-5), [XXI](RU_CONCORDANCE_XXI.md#xref-knauer-fraza-nr-5), [XXII](RU_CONCORDANCE_XXII.md#xref-knauer-fraza-nr-5), [XXV](RU_CONCORDANCE_XXV.md#xref-knauer-fraza-nr-5), [XXVI](RU_CONCORDANCE_XXVI.md#xref-knauer-fraza-nr-5) | समेताः शिष्या गुरुं नोपतिष्ठेरन् |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K− — Занятие XXX §1 формулирует только ṭ/ḍ-правило (ś, ṣ, ch, j, h → ṭ/ḍ; samrāj → samrāṭ); велярная подстановка (vāc → vāk) правилом не названа — vākṣu/dikṣu стоят в таблице и упражнениях (dikṣu, viṭ … *(полностью — topics.yml)*
- **Зализняк-1978.** Z+ — §34 А: таблица конечных шумных (k/kh/g/gh/c/j₁/h₁ → k; ç/ṣ/ch/j₂/h₂ → k перед s, но ṭ в конце словоформы) + «Особые случаи»: diç-, dṛç-, spṛç- дают dik/dṛk/spṛk вопреки правилу — та же группа, но … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-217-219"></a>[`whitney-sec:217-219`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/03_Rules_of_Euphonic_Combination.mdx?plain=1#L307-L311) (в MDX нет метки: [§218 на Wikisource](https://en.wikisource.org/wiki/Sanskrit_Grammar_%28Whitney%29/Chapter_III#218)) | 🔗 external | 0.97 |
| Sangram | <a name="xref-sangram-article-consonant-stems"></a>[`sangram-article:consonant-stems`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/consonant-stems/index.mdx?plain=1#L8) | ✅ wired | 0.8 |

_Заметка:_ Развилка «правило vs исключение»: одна и та же диc-группа у Бюлера — заголовочное правило §1, у Уитни (§218a) и Зализняка (§34 А «особые случаи») — реверсия-исключение; паниниевская перспектива (ṣ-кла … *(полностью — topics.yml)*

### 1.2. ssh-retroflex-stems — Церебральная группа: имена на ṣ/ś и большинство на h, производные mṛj/rāj/bhrāj/yaj/sṛj/parivrāj → ṭ/ḍ (dviṭ, dviḍbhiḥ, liṭsu); ис … *(полностью — topics.yml)*

**Локус Бюлера:** урок XXI, §2а + сноски и таблица (mdx 2745–2763): dviṣam/liham, dviṣā/lihā, dviḍbhyām/liḍbhyām, dviṭsu/viṭsu/liṭsu, dviḍbhiḥ/viḍbhiḥ/liḍbhiḥ  
**Вердикт по гипотезе об исключениях:** CONFIRMED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | [`zalizniak-1978-sec:34`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L472) | ✅ wired | 0.9 | [XX](RU_CONCORDANCE_XX.md#xref-zalizniak-1978-sec-34), [XXI](RU_CONCORDANCE_XXI.md#xref-zalizniak-1978-sec-34), [XXVII](RU_CONCORDANCE_XXVII.md#xref-zalizniak-1978-sec-34), [XXVIII](RU_CONCORDANCE_XXVIII.md#xref-zalizniak-1978-sec-34) | дают k перед s, но ṭ в конце словоформы |
| Кочергина 1998 | <a name="xref-kochergina-lesson-xxx"></a>[`kochergina-lesson:XXX`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L7602) | ✅ wired | 0.9 | [XXI](RU_CONCORDANCE_XXI.md#xref-kochergina-lesson-xxx), [XXII](RU_CONCORDANCE_XXII.md#xref-kochergina-lesson-xxx) | в конце словоформы и перед s дают ṭ |
| Кнауэр, Frazy 1908 | [`knauer-fraza:Nr.5`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L46) | ✅ wired | 0.85 | [VII](RU_CONCORDANCE_VII.md#xref-knauer-fraza-nr-5), [XIII](RU_CONCORDANCE_XIII.md#xref-knauer-fraza-nr-5), [XXI](RU_CONCORDANCE_XXI.md#xref-knauer-fraza-nr-5), [XXII](RU_CONCORDANCE_XXII.md#xref-knauer-fraza-nr-5), [XXV](RU_CONCORDANCE_XXV.md#xref-knauer-fraza-nr-5), [XXVI](RU_CONCORDANCE_XXVI.md#xref-knauer-fraza-nr-5) | parivrāḍ |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K+ — Занятие XXX §1: «Стоящие в конце корня ś, ṣ, ch и (в некоторых случаях) j, h в конце словоформы и перед s дают ṭ, а перед окончаниями на bh- дают ḍ» + samrāj → samrāṭ/samrāḍbhis/samrāṭsu — samrāj … *(полностью — topics.yml)*
- **Зализняк-1978.** Z+ — §34 А: ç/ṣ/ch/j₂/h₂ → k перед s, но ṭ в конце словоформы; дифференциация j₁/j₂ и h₁/h₂ (морфонологические единицы) — механизм, которого у Бюлера нет

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-218-219"></a>[`whitney-sec:218-219`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/03_Rules_of_Euphonic_Combination.mdx?plain=1#L311) (в MDX нет метки: [§218 на Wikisource](https://en.wikisource.org/wiki/Sanskrit_Grammar_%28Whitney%29/Chapter_III#218)) | 🔗 external | 0.97 |

_Заметка:_ Паниниевский ṣ-класс (8.2.36) — системный каркас §2а (HB-159: «почти все»/«большинство» — загрузочные кванторы); у Бюлера — единственный в уроке случай явных исключений в сносках. Кнауэр Nr.5: «parivr … *(полностью — topics.yml)*

### 1.3. h-final-split — Расщепление h-корней: dah/duh/uṣṇih → k/g (kāmadhuk), druh-класс → ṭ/ḍ или k/g (mitradhruṭ~mitradhruk), nah → t/d (upānat, upānadb … *(полностью — topics.yml)*

**Локус Бюлера:** урок XXI, §2б (mdx 2765–2771): kāṣṭhadah → kāṣṭhadhak (со ссылкой на перенос придыхания, урок XX, 4), kāmaduh → kāmadhuk, mitradruh → mitradhruṭ/mitradhruk, upānah → upānat  
**Вердикт по гипотезе об исключениях:** CONFIRMED-WITH-NUANCE (на этом локусе)

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | [`zalizniak-1978-sec:34`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L472) | ✅ wired | 0.9 | [XX](RU_CONCORDANCE_XX.md#xref-zalizniak-1978-sec-34), [XXI](RU_CONCORDANCE_XXI.md#xref-zalizniak-1978-sec-34), [XXVII](RU_CONCORDANCE_XXVII.md#xref-zalizniak-1978-sec-34), [XXVIII](RU_CONCORDANCE_XXVIII.md#xref-zalizniak-1978-sec-34) | перенос придыхания |
| Кочергина 1998 | [`kochergina-lesson:XXX`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L7602) | ✅ wired | 0.9 | [XXI](RU_CONCORDANCE_XXI.md#xref-kochergina-lesson-xxx), [XXII](RU_CONCORDANCE_XXII.md#xref-kochergina-lesson-xxx) | изменяется в зубные -t- и -d- |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K+ — Занятие XXX: kāma-duh → kāmadhuk (I.pl kāmadhugbhis, L.pl kāmadhukṣu) и upā-nah → зубные upā-nat/upānadbhis/upānatsu; druh-опциональность не упомянута — неполнота свидетеля
- **Зализняк-1978.** Z+ — §34 Б «перенос придыхания»: в корнях на bh/dh/gh/h₁/h₂ после пункта А начальная согласная становится придыхательной (√duh₁ → adhok, √budh → -bhut, √bandh, √guh₂) — сопутствующее правило, у Бюлера … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-222-223"></a>[`whitney-sec:222-223`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/03_Rules_of_Euphonic_Combination.mdx?plain=1#L317-L319) | 🔗 external | 0.97 |

_Заметка:_ Оси классификации расходятся: Бюлер делит по деклинационному рефлексу (k/g против ṭ/ḍ против t/d), Уитни §222–223 — по внутреннему (adhok против līḍha/buddha); lih у Бюлера и Кнауэра склоняется с ṭ/ḍ … *(полностью — topics.yml)*

### 1.4. s-retroflex-su — Руки-ретрофлексия суффиксального s после k, r, l (vāk + su = vākṣu; gir + su = gīrṣu — мост к уроку XXII)

**Локус Бюлера:** урок XXI, §3 (mdx 2773): «После k, r и l суффиксальный s… превращается в ṣ»  
**Вердикт по гипотезе об исключениях:** CONFIRMED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-45"></a>[`zalizniak-1978-sec:45`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L652) | ✅ wired | 0.95 | [XIII](RU_CONCORDANCE_XIII.md#xref-zalizniak-1978-sec-45), [XXI](RU_CONCORDANCE_XXI.md#xref-zalizniak-1978-sec-45) | регулярно в окончании su |
| Кочергина 1998 | <a name="xref-kochergina-lesson-x"></a>[`kochergina-lesson:X`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L1871) | ✅ wired | 0.9 | [II](RU_CONCORDANCE_II.md#xref-kochergina-lesson-x), [III](RU_CONCORDANCE_III.md#xref-kochergina-lesson-x), [VI](RU_CONCORDANCE_VI.md#xref-kochergina-lesson-x), [IX](RU_CONCORDANCE_IX.md#xref-kochergina-lesson-x), [XI](RU_CONCORDANCE_XI.md#xref-kochergina-lesson-x), [XIII](RU_CONCORDANCE_XIII.md#xref-kochergina-lesson-x) … [(+1)](BOOK_TO_BUHLER.md#xref-kochergina-lesson-x) | начальное -s следующей морфемы изменяется в -ṣ |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K+ — Занятие X: правило начального -s → -ṣ после -k/-r/гласных (кроме ā) с контрпримером sutāsu/rathyāsu; vākṣu/dikṣu — в таблице и упражнениях Занятия XXX
- **Зализняк-1978.** Z+ — §35 п. 1 (после k, r и любой гласной, кроме a/ā — без l!) + §45 «Вопреки §§ 24, 31»: церебрализация «регулярно в окончании su» (vāksu → vākṣu), не вполне регулярно после преверба (niṣīdati), изре … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-180-183"></a>[`whitney-sec:180-183`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/03_Rules_of_Euphonic_Combination.mdx?plain=1#L215-L223) | 🔗 external | 0.97 |

_Заметка:_ Триггер l у Бюлера есть, у Зализняка §35 и Уитни §§180–183 не назван — редкий случай, где школьник шире академиков (паниниевский iṣṭa-объект iṇ-koḥ, HB-163 number); применение правила к gir — мост к у … *(полностью — topics.yml)*

### 1.5. lesson-roots — Лемма-слой: 7 глаголов урока (3 с каузативами, 3 префиксальных) — морфонологическая запись

**Локус Бюлера:** урок XXI, список «Глаголы:» (mdx 2775–2789)  
**Вердикт по гипотезе об исключениях:** GAP-DOCUMENTED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Гасунс, Dhātu 2014 | <a name="xref-dhatu-glava7-ukazatel-zaliznyaka"></a>[`dhatu:glava7-ukazatel-zaliznyaka`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx?plain=1#L8) (глава целиком) | 🔗 external | 0.8 | [I](RU_CONCORDANCE_I.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [II](RU_CONCORDANCE_II.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [III](RU_CONCORDANCE_III.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [IV](RU_CONCORDANCE_IV.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [V](RU_CONCORDANCE_V.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [VI](RU_CONCORDANCE_VI.md#xref-dhatu-glava7-ukazatel-zaliznyaka) … [(+41)](BOOK_TO_BUHLER.md#xref-dhatu-glava7-ukazatel-zaliznyaka) | Идея Зализняка проста и мощна |
| Толчельников 2026 (morphoclass) | <a name="xref-talmud-morphoclass-crosswalk-1975-2014-2026"></a>[`talmud:morphoclass-crosswalk-1975-2014-2026`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1) (таблица целиком) | 🔗 external | 0.8 | [I](RU_CONCORDANCE_I.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [II](RU_CONCORDANCE_II.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [III](RU_CONCORDANCE_III.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [IV](RU_CONCORDANCE_IV.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [V](RU_CONCORDANCE_V.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [VI](RU_CONCORDANCE_VI.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026) … [(+41)](BOOK_TO_BUHLER.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026) | — |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-126"></a>[`frish:pc-126`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E126%3Ck1%3E) | ✅ wired | 0.85 | [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-126), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-126), [XXI](RU_CONCORDANCE_XXI.md#xref-frish-pc-126) | dam: быть смирным или спокойным; приручать, усмирять, подчинять, обладать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-138"></a>[`frish:pc-138`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E138%3Ck1%3E) | ✅ wired | 0.85 | [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-138), [XXI](RU_CONCORDANCE_XXI.md#xref-frish-pc-138) | druh: питать ненависть к кому-нибудь, обижать; dru: бежать, убегать, нападать; растекаться |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-340"></a>[`frish:pc-340`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E340%3Ck1%3E) | ✅ wired | 0.85 | [XL](RU_CONCORDANCE_XL.md#xref-frish-pc-340), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-340), [X](RU_CONCORDANCE_X.md#xref-frish-pc-340), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-340), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-340), [XXI](RU_CONCORDANCE_XXI.md#xref-frish-pc-340) | svaj: обнимать; svap: спать, засыпать, ложиться |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K: класс даётся при глаголе, записи нет
- **Зализняк-1978.** Z: запись через ряды (§66–67); dam — M₂ по §66-списку, остальные по §66-правилу

_Заметка:_ Проверка полноты (голос MG D2): crosswalk покрывает 6/7 глаголов урока — sṛj отсутствует (повтор пробоины урока III, пойманной DeepSeek-спот-чеком 06-10: sarj-строка — ложное покрытие другим корнем). … *(полностью — topics.yml)*

## 2. Русские свидетели без конвенции локуса (честные пробелы)

| Свидетель | Что даст уроку | Цена подключения |
|---|---|---|
| Лихушина, Хрестоматия 2015 (`lihushina`, текст в репо ✅) | тексты для чтения после грамматики; упражнений Бюлера не повторяет | конвенция `lihushina:text-N`; ожидаемая отдача — только уроки чтения (XXXIV+) |
| Миллер, Руководство (переизд. 2021) (`miller`, текст в репо ✅) | иная грамматическая школа (не Бюлер); сравнимы только определения | конвенция `miller:§N`; отдача низкая — вне первых партий |
| Кнауэр, Учебник (переизд. 2021) (`knauer-uchebnik-2021`, текст в репо ✅) | грамматическая часть книги, из которой Frazy 1908 — упражнения; §-нумерация не сверена | `knauer-uch:§N` после сверки §-нумерации с Frazy — ~1 ч разово |

- **Коссович, Учебник (1846; переизд. 2021, Bibliotheca X)** (`kossovich`) — текста в репозитории нет: источник — yadisk:Bibliotheca/X том; локально только словарь KOW; оцифровка тома — дни, вне партии; до неё локусы не цитируемы.
- **Akshara — русские переводы санскритских текстов** (`akshara`) — внешний корпус, в эстейте отсутствует; онбординг корпуса + лицензия; вне партии.

Эти строки **не** попадают в TSV: Type-D требует разрешимого `target_locus`, а придуманный локус дороже его отсутствия (правило нулевого уровня, `COMPARISON_METHOD.md` § 1).
