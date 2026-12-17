# Русско-первый конкорданс Бюлера — урок XLIII

_Created: 06-12-2026 · Last updated: 06-12-2026_

Сгенерировано [`scripts/build_russian_concordance.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_russian_concordance.py) из [`topics.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/topics.yml) + [`typed_link_buhler_lessons.tsv`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/typed_link_buhler_lessons.tsv) + `matches.json` / `sentences.json` / `buhler_provenance.csv` / `corpus_layer.tsv`. **Не править руками.**

[Бюлер, урок XLIII](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L6381) · [Доказательная часть](RU_CONCORDANCE_XLIII_EVIDENCE.md) · [От книги к урокам](BOOK_TO_BUHLER.md)

Ссылки открывают строки источника. Статус отражает исходную проверку, а не наличие ссылки. У Фриша `pc` означает страницу словаря. Если переход не сработал, найдите в тексте метку страницы, например `<pc>034`.

**Локус урока:** BuhlerLeitfaden_1923/Buhler_Unicode.mdx, строки 6381–6735 (заголовок «# УРОК XLIII.»; дальше урок XLIV — обычный заголовок, mdx 6737). Русско-санскритского упражнения нет (прецедентный косой случай 43–47) — вместо него хрестоматийный текст о Харищчандре (mdx 6735), фиксируем честно; corpus_layer возвращает 3 строки топ-100 после лакуны XXXIX–XLII  
**Тем:** 7 · **лемм в лемма-слое:** 53 · **утверждений:** HB-329, HB-330, HB-331, HB-332, HB-333, HB-334, HB-335, HB-336, HB-337, HB-338, HB-339, HB-340, HB-341, HB-342, HB-343, HB-344, HB-345, HB-346, HB-347, HB-348, HB-349, HB-350, HB-351

**О уроке:** Перфект (удвоительный): слог удвоения (краткость гласных, дифтонги — второй частью, конечные e/ai/o и ṛ/ṝ→a; начальный a→ā, i/u→iy/uv, ṛ и a+кластер→ān); сильные/слабые формы (guṇa сильных, 3 sg — удлинение a и vṛddhi конечных); окончания перфекта + aniṭ-октет без i и tha-исключения (ṛ, jāgṛ, svṛ, vṛ, saṅskṛ); корни на i/ī (nināya/niny-), u/ū (tuṣṭāva/tuṣṭuv-, babhūva), ṛ (cakāra/cakṛ), ṝ (cakāra/cakar-); особые слабые основы: e-перфект (pac→pec; tṛ tatāra/teruḥ), va-корни uvāca/ūc, yaj iyāja/īj, jagm/jagr̥h/jakṣ/jajñ/jaghn/vividh/suṣup; ā/e/ai/au-корни (dadhau/jagau, hve jahāva, pyai pipye); неполный перфект ah (āha/āttha) + «неправильное» удвоение ci/ji/hi/vyath/dyut/aś; описательный перфект -ām/-ayām + cakāra/āsa/babhūva/cakre; причастия перфекта vas/uṣī и āna.

## 1. Правила: русские свидетели первыми

Порядок здесь — **читательский**, не доказательный: русский свидетель идёт первым потому, что студент может его открыть, а не потому, что он сильнее. Сила свидетеля отчитывается по [`COMPARISON_METHOD.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/COMPARISON_METHOD.md) § 2 (уровни 1–4) отдельно.

### 1.1. perfect-reduplication-vowels — Слог удвоения перфекта, гласные: долгие/краткие замещаются соответственными краткими, внутренние дифтонги — второй частью; конечны … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. А.1 а–в (mdx 6389–6393)  
**Вердикт по гипотезе об исключениях:** CONFIRMED-WITH-NUANCE

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-113"></a>[`zalizniak-1978-sec:113`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1854) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-113) | ca-kāra, ca-khāna, ja-gāma, ju-hāva |
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-151"></a>[`zalizniak-1978-sec:151`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2382) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-151) | iyeṣa, īṣuḥ (из i-iṣ-ur) |
| Кочергина 1998 | <a name="xref-kochergina-lesson-xxi"></a>[`kochergina-lesson:XXI`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L4918) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-kochergina-lesson-xxi) | (редупликация) корня используется в санскрите |
| Кнауэр, Frazy 1908 | <a name="xref-knauer-fraza-nr-15"></a>[`knauer-fraza:Nr.15`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L126) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-knauer-fraza-nr-15), [XI](RU_CONCORDANCE_XI.md#xref-knauer-fraza-nr-15), [XIII](RU_CONCORDANCE_XIII.md#xref-knauer-fraza-nr-15), [XXXIV](RU_CONCORDANCE_XXXIV.md#xref-knauer-fraza-nr-15) | जगाम स्वनगरं |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K± — Занятие XXI «Правила удвоения» даёт сам принцип редупликации (перфект в списке потребителей), но частные правила слога удвоения перфекта разнесены в Занятие XXII («Особые случаи образования перфе … *(полностью — topics.yml)*
- **Зализняк-1978.** Z± — §113: краткий слог удвоения (перфект в примерах), §151: начальные гласные (iyeṣa/īṣuḥ, ānañja/ānarca; āp āpa) — но З-1978 строже: «корни с начальной долгой гласной перфектной основы не образуют, … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-783-790"></a>[`whitney-sec:783-790`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L21-L39) | 🔗 external | 0.97 |
| Sangram | <a name="xref-sangram-article-perfect"></a>[`sangram-article:perfect`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/perfect/index.mdx?plain=1#L8) | ✅ wired | 0.8 |

_Заметка:_ ukh/uvokh/ūkh (mdx 6401) — erratum-кандидат: у Уитни uh 'pour' даёт uvoha/ūha (§585c) — kh-написание урока ошибка набора; Кнауэр Nr.15: जगाम — живая форма слога удвоения gam; sangram SG-MO-017: перфек … *(полностью — topics.yml)*

### 1.2. perfect-strong-weak-guna — Сильные и слабые формы: сильные — ед.ч. Par.; guṇa подъёмных гласных в сильных (bibheda/bibhid, tutoda/tutud, uvokh/ūkh); внутренн … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. А.2 а–д (mdx 6395–6407)  
**Вердикт по гипотезе об исключениях:** CONFIRMED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-150"></a>[`zalizniak-1978-sec:150`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2376) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-150) | Основа перфекта (у первичных глаголов) состоит из корня с удвоительным слогом |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K± — Занятие XXI/XXII дают сильные/слабые основы списком особых случаев (XXII), person-graded аблаут не эксплицирован — honest gap
- **Зализняк-1978.** Z± — §150 даёт ступень основы перфекта по рядам (guṇa/vṛddhi через §§51-52), но person-graded раскладка конечных гласных (nināya/ninaya/ninetha) отдельно не проговорена — ступени у З-1978 по рядам кор … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-791-793"></a>[`whitney-sec:791-793`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L41-L45) | 🔗 external | 0.97 |
| Sangram | <a name="xref-sangram-article-past-tenses"></a>[`sangram-article:past-tenses`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/sangram/articles/past-tenses/index.mdx?plain=1#L8) | ✅ wired | 0.8 |

_Заметка:_ пapāca/papaca и nināya/ninaya/ninetha — два лица одного принципа (внутренний a vs конечные); формы bibhed-/tutod-/uvokh- из п.2б работают в парадигмах п.10 (тема root-paradigms); sangram-past-tenses: … *(полностью — topics.yml)*

### 1.3. perfect-endings-union-vowel — Окончания перфекта (Par. a/tha/a, va/athuḥ(s)/atuḥ(s), ma/a/uḥ(s); Ātm. e/se(ṣe)/e, vahe/āthe/āte, mahe/dhve(ḍhve)/ire) и присоеди … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. А.3–4 + сноска (mdx 6409–6441)  
**Вердикт по гипотезе об исключениях:** CONFIRMED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-153"></a>[`zalizniak-1978-sec:153`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2390) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-153) | Образцы спряжения |
| Кочергина 1998 | [`kochergina-lesson:XXI`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L4918) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-kochergina-lesson-xxi) | Окончания перфекта |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K+ — Занятие XXI: таблица «Окончания перфекта» + образец kar (cakāra) — окончания как отдельная таблица есть; aniṭ-октет и tha-исключения в занятии не проговорены (список особых случаев перенесён в XX … *(полностью — topics.yml)*
- **Зализняк-1978.** Z± — §153: полные парадигмы √yuj/√kar/√vac/√tan/√dā с окончаниями и дублетами (uvaca и uvāca, cakara и cakāra); aniṭ-октет как закрытый список не сводится (З-1978 строит по §§129/153 через seṭ/aniṭ-де … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-795-798"></a>[`whitney-sec:795-798`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L53-L63) | 🔗 external | 0.97 |

_Заметка:_ октет vṛ «избирать» aniṭ в п.4а и seṭ в tha-исключении п.4б — внутренняя согласованность урока отмечена в HB-335 note как «both statements are made»; сноска-13 — частотностный хедж «самые употребитель … *(полностью — topics.yml)*

### 1.4. perfect-root-paradigms — Корневые парадигмы: jīv/sev (полная таблица, jijīva/siṣeve); i/ī-корни nināya/niny-, cikrāya/cikri-; u/ū-корни tuṣṭāva/tuṣṭuva-, l … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. А.5–10 (mdx 6443–6581)  
**Вердикт по гипотезе об исключениях:** CONFIRMED-WITH-NUANCE

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-154"></a>[`zalizniak-1978-sec:154`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2444) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-154) | У √ah *говорить* имеется только перфект |
| Кочергина 1998 | <a name="xref-kochergina-lesson-xxii"></a>[`kochergina-lesson:XXII`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L5220) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-kochergina-lesson-xxii), [XVIII](RU_CONCORDANCE_XVIII.md#xref-kochergina-lesson-xxii) | Особые случаи образования перфекта |
| Кнауэр, Frazy 1908 | [`knauer-fraza:Nr.15`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L126) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-knauer-fraza-nr-15), [XI](RU_CONCORDANCE_XI.md#xref-knauer-fraza-nr-15), [XIII](RU_CONCORDANCE_XIII.md#xref-knauer-fraza-nr-15), [XXXIV](RU_CONCORDANCE_XXXIV.md#xref-knauer-fraza-nr-15) | न जहौ |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K+ — Занятие XXII «Особые случаи образования перфекта» — параллельный список индивидуальностей; полный match vidāṃ cakāra (XXII.540) живёт именно здесь
- **Зализняк-1978.** Z+ — §154 «Индивидуальные особенности»: vid без удвоения (veda), ah только 2-3 лица (āha/āttha), as единая ās-, bhū аномальная babhū(v)- — четыре особых корня урока закрыты; ṛ/ṝ/i/u-типы рассеяны по § … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-797-798"></a>[`whitney-sec:797-798`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L59-L63) | 🔗 external | 0.9 |

_Заметка:_ Кнауэр Nr.15: न जहौ (hā перфект — слабая основа jah- перед гласной) и बभूव в соседней фразе — живые формы темы; dadarṣṭha — ṣ-вариант 2 sg (тема 3); babhūva — частотнейший перфект нарратива после uvāc … *(полностью — topics.yml)*

### 1.5. perfect-special-weak-allomorphs — Особые слабые основы: e-перфект — pac→pec (papāca/pec-), обязательный tṛ/bhram/phal/bhal (tatāra/teruḥ), факультативный granth/tra … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. А.11–12 + сноски (mdx 6585–6661)  
**Вердикт по гипотезе об исключениях:** CONFIRMED-WITH-NUANCE

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-152"></a>[`zalizniak-1978-sec:152`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2386) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-152) | слабая основа перфекта образуется без удвоения, но с заменой корневого a на e |
| Кнауэр, Frazy 1908 | <a name="xref-knauer-fraza-nr-14"></a>[`knauer-fraza:Nr.14`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L118) | ✅ wired | 0.85 | [VIII](RU_CONCORDANCE_VIII.md#xref-knauer-fraza-nr-14), [XLIII](RU_CONCORDANCE_XLIII.md#xref-knauer-fraza-nr-14), [XIII](RU_CONCORDANCE_XIII.md#xref-knauer-fraza-nr-14), [XLV](RU_CONCORDANCE_XLV.md#xref-knauer-fraza-nr-14), [XXIX](RU_CONCORDANCE_XXIX.md#xref-knauer-fraza-nr-14) | pitā duhitaram avocat |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K± — Занятие XXII особые случаи покрывают часть списка (au-ряд, ā-корни, vid), e-перфект и va-семёрка в поурочной трассе не выделены — honest gap половины алломорфного слоя
- **Зализняк-1978.** Z+ — §152: «слабая основа перфекта образуется без удвоения, но с заменой корневого a на e» (seduḥ, tenuḥ) + «не подчиняются √yaj (√151) и √jan (jajñuḥ)» + вне условий car/tar/tras; jagmuḥ/jahaṣuḥ/rara … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-794"></a>[`whitney-sec:794`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L49) | 🔗 external | 0.97 |
| Уитни 1889 | <a name="xref-whitney-sec-800-801"></a>[`whitney-sec:800-801`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L67-L75) | 🔗 external | 0.97 |

_Заметка:_ Кнауэр Nr.14: «pitā duhitaram avocat» — avocat импфект vac рядом с перфектным uvāca той же фразы — форма-двойник для контраста «перфект vs импфект того же корня»; jagr̥h (grah) — ловушка написания сер … *(полностью — topics.yml)*

### 1.6. periphrastic-perfect-participles — Описательный перфект (B): обязателен у односложных на i/u (по положению долгие), с ī/ū/ṝ/дифтонгами, cakās, X класса, каузативов и … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. B.1–4 + финальное замечание (mdx 6677–6733)  
**Вердикт по гипотезе об исключениях:** CONFIRMED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-155"></a>[`zalizniak-1978-sec:155`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2454) | ✅ wired | 0.97 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-155), [XXV](RU_CONCORDANCE_XXV.md#xref-zalizniak-1978-sec-155) | yuyujvaṁs-, cakṛvaṁs- |
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-156"></a>[`zalizniak-1978-sec:156`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2458) | ✅ wired | 0.97 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-156) | Описательный перфект |
| Зализняк, Очерк 1978 | <a name="xref-zalizniak-1978-sec-94"></a>[`zalizniak-1978-sec:94`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L1510) | ✅ wired | 0.9 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-zalizniak-1978-sec-94), [XXV](RU_CONCORDANCE_XXV.md#xref-zalizniak-1978-sec-94) | vidvaṁs- (m, n) |
| Кочергина 1998 | [`kochergina-lesson:XXII`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L5220) | ✅ wired | 0.97 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-kochergina-lesson-xxii), [XVIII](RU_CONCORDANCE_XVIII.md#xref-kochergina-lesson-xxii) | Описательный перфект образуется из неизменяемой формы на -ām смыслового глагола |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K+ — Занятие XXII: описательный перфект от ī/ū-начальных, производных, ās и vid; -ām + as/bhū(редко)/kar; живая формула vidāṃ cakāra — exact match 1.0 с уроком
- **Зализняк-1978.** Z+ — §156: описательный перфект от производных и «затруднённых» первичных (с начальной долгой гласной), -ām от сильной основы презенса, вспомогательные kar/as/реже bhū + морфологическая привязка к сис … *(полностью — topics.yml)*

| Нерусский / внешний свидетель | Локус | Статус | Уверенность |
|---|---|---|---|
| Уитни 1889 | <a name="xref-whitney-sec-1070-1073"></a>[`whitney-sec:1070-1073`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/15_Periphrastic_and_Compound_Conjugation.mdx?plain=1#L17-L25) | 🔗 external | 0.97 |
| Уитни 1889 | <a name="xref-whitney-sec-802-806"></a>[`whitney-sec:802-806`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/10_The_Perfect_System.mdx?plain=1#L79-L89) | 🔗 external | 0.97 |

_Заметка:_ прич. Ātm. āna [āṇa] — вариант-оговорка урока; Очерк §94: vaṁs-чередование -vāṁs-/-vaṁs-/-vat-/-uṣ- — склонение причастия закрыто в отдельном §; «перфект реже импфекта» урока противоречит корпусу sang … *(полностью — topics.yml)*

### 1.7. lesson-roots — Лемма-слой: 49 корней урока — все несущие правила/парадигмы (удвоение, типы корней, особые слабые основы, au-ряд, ah, «неправильно … *(полностью — topics.yml)*

**Локус Бюлера:** урок XLIII, п. А.1–13, B.1–2 (корни в тексте правил и парадигм, mdx 6389–6703); словарного списка у урока нет — словарь встроен в правила (фиксируем честно)  
**Вердикт по гипотезе об исключениях:** GAP-DOCUMENTED

| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |
|---|---|---|---|---|---|
| Гасунс, Dhātu 2014 | <a name="xref-dhatu-glava7-ukazatel-zaliznyaka"></a>[`dhatu:glava7-ukazatel-zaliznyaka`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx?plain=1#L8) (глава целиком) | 🔗 external | 0.8 | [I](RU_CONCORDANCE_I.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [II](RU_CONCORDANCE_II.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [III](RU_CONCORDANCE_III.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [IV](RU_CONCORDANCE_IV.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [V](RU_CONCORDANCE_V.md#xref-dhatu-glava7-ukazatel-zaliznyaka), [VI](RU_CONCORDANCE_VI.md#xref-dhatu-glava7-ukazatel-zaliznyaka) … [(+41)](BOOK_TO_BUHLER.md#xref-dhatu-glava7-ukazatel-zaliznyaka) | Идея Зализняка проста и мощна |
| Толчельников 2026 (morphoclass) | <a name="xref-talmud-morphoclass-crosswalk-1975-2014-2026"></a>[`talmud:morphoclass-crosswalk-1975-2014-2026`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1) (таблица целиком) | 🔗 external | 0.8 | [I](RU_CONCORDANCE_I.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [II](RU_CONCORDANCE_II.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [III](RU_CONCORDANCE_III.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [IV](RU_CONCORDANCE_IV.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [V](RU_CONCORDANCE_V.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026), [VI](RU_CONCORDANCE_VI.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026) … [(+41)](BOOK_TO_BUHLER.md#xref-talmud-morphoclass-crosswalk-1975-2014-2026) | — |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-104"></a>[`frish:pc-104`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E104%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-104), [XXXV](RU_CONCORDANCE_XXXV.md#xref-frish-pc-104) | ci: собирать, нагромождать, покрывать, наполнять; ci: наблюдать, разведывать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-108"></a>[`frish:pc-108`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E108%3Ck1%3E) | ✅ wired | 0.85 | [VIII](RU_CONCORDANCE_VIII.md#xref-frish-pc-108), [XL](RU_CONCORDANCE_XL.md#xref-frish-pc-108), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-108), [XIII](RU_CONCORDANCE_XIII.md#xref-frish-pc-108), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-108), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-108) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-108) | jan: trans. + caus. плодить, рождать, создавать, причинять; intr. рождаться, возникать, случать…; jakṣ: есть |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-111"></a>[`frish:pc-111`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E111%3Ck1%3E) | ✅ wired | 0.85 | [II](RU_CONCORDANCE_II.md#xref-frish-pc-111), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-111), [IX](RU_CONCORDANCE_IX.md#xref-frish-pc-111), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-111), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-111), [XXXI](RU_CONCORDANCE_XXXI.md#xref-frish-pc-111) | ji: побеждать, преодолевать, приобретать, сопротивляться; imperat. "будь победителем"; jalp: бормотать, говорить |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-112"></a>[`frish:pc-112`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E112%3Ck1%3E) | ✅ wired | 0.85 | [I](RU_CONCORDANCE_I.md#xref-frish-pc-112), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-112) | jīv: жить, быть живым, питаться; imperat. "будь здоров" |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-122"></a>[`frish:pc-122`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E122%3Ck1%3E) | ✅ wired | 0.85 | [I](RU_CONCORDANCE_I.md#xref-frish-pc-122), [II](RU_CONCORDANCE_II.md#xref-frish-pc-122), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-122), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-122), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-122), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-122) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-122) | tyaj: покидать, оставлять, отпускать, класть в сторону, отвергать (жизнь), пренебрегать, нарушат… |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-135"></a>[`frish:pc-135`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E135%3Ck1%3E) | ✅ wired | 0.85 | [II](RU_CONCORDANCE_II.md#xref-frish-pc-135), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-135), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-135), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-135), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-135), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-135) … [(+3)](BOOK_TO_BUHLER.md#xref-frish-pc-135) | dṛś: видящий; f. зрение, взор |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-137"></a>[`frish:pc-137`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E137%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-137) | dyut: блестеть, сиять |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-155"></a>[`frish:pc-155`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E155%3Ck1%3E) | ✅ wired | 0.85 | [II](RU_CONCORDANCE_II.md#xref-frish-pc-155), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-155), [IX](RU_CONCORDANCE_IX.md#xref-frish-pc-155), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-155), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-155), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-155) … [(+3)](BOOK_TO_BUHLER.md#xref-frish-pc-155) | nī: вести, управлять, заведывать; нести, брать, уносить, вести (домой, т. е. жениться), привод… |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-158"></a>[`frish:pc-158`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E158%3Ck1%3E) | ✅ wired | 0.85 | [I](RU_CONCORDANCE_I.md#xref-frish-pc-158), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-158), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-158) | pac: варить, печь, обжигать, дать созреть, созревать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-16"></a>[`frish:pc-16`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E016%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-16), [XXXIX](RU_CONCORDANCE_XXXIX.md#xref-frish-pc-16) | ad: кушать, съедать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-229"></a>[`frish:pc-229`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E229%3Ck1%3E) | ✅ wired | 0.85 | [I](RU_CONCORDANCE_I.md#xref-frish-pc-229), [VIII](RU_CONCORDANCE_VIII.md#xref-frish-pc-229), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-229), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-229), [XVIII](RU_CONCORDANCE_XVIII.md#xref-frish-pc-229), [XXX](RU_CONCORDANCE_XXX.md#xref-frish-pc-229) | yaj: воздавать почет богу, посвящать, приносить жертву; yat: соединять; med. присоединяться, стремиться, стараться |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-263"></a>[`frish:pc-263`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E263%3Ck1%3E) | ✅ wired | 0.85 | [I](RU_CONCORDANCE_I.md#xref-frish-pc-263), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-263), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-263), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-263), [XIV](RU_CONCORDANCE_XIV.md#xref-frish-pc-263) | vas: переночевать, обитать, жить, оставаться; vah: везти, переправлять, вести, приносить, управлять (возом, лошадьми, страной), отнести, огра…; vah: ехать, течь, веять (о ветре) |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-269"></a>[`frish:pc-269`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E269%3Ck1%3E) | ✅ wired | 0.85 | [XLI](RU_CONCORDANCE_XLI.md#xref-frish-pc-269), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-269), [XII](RU_CONCORDANCE_XII.md#xref-frish-pc-269), [XVIII](RU_CONCORDANCE_XVIII.md#xref-frish-pc-269), [XXIV](RU_CONCORDANCE_XXIV.md#xref-frish-pc-269), [XXXIX](RU_CONCORDANCE_XXXIX.md#xref-frish-pc-269) | vid: знать, понимать, узнавать, считать, полагать; vid: найти, приобрести, получить, открыть, совершить; vid: знающий, находящий; vij: букв. "спешный"; (игральная) кость |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-280"></a>[`frish:pc-280`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E280%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-280), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-280), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-280), [XXXV](RU_CONCORDANCE_XXXV.md#xref-frish-pc-280) | — |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-322"></a>[`frish:pc-322`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E322%3Ck1%3E) | ✅ wired | 0.85 | [III](RU_CONCORDANCE_III.md#xref-frish-pc-322), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-322), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-322) | sic: лить, капать, поливать, орошать, издавать (из себя) |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-328"></a>[`frish:pc-328`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E328%3Ck1%3E) | ✅ wired | 0.85 | [VIII](RU_CONCORDANCE_VIII.md#xref-frish-pc-328), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-328), [XIII](RU_CONCORDANCE_XIII.md#xref-frish-pc-328), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-328) | sev: находиться, жить, заботиться, служить, помогать, наслаждаться, посвятиться |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-340"></a>[`frish:pc-340`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E340%3Ck1%3E) | ✅ wired | 0.85 | [XL](RU_CONCORDANCE_XL.md#xref-frish-pc-340), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-340), [X](RU_CONCORDANCE_X.md#xref-frish-pc-340), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-340), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-340), [XXI](RU_CONCORDANCE_XXI.md#xref-frish-pc-340) | svaj: обнимать; svap: спать, засыпать, ложиться |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-343"></a>[`frish:pc-343`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E343%3Ck1%3E) | ✅ wired | 0.85 | [XLI](RU_CONCORDANCE_XLI.md#xref-frish-pc-343), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-343), [XIII](RU_CONCORDANCE_XIII.md#xref-frish-pc-343), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-343), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-343), [XIX](RU_CONCORDANCE_XIX.md#xref-frish-pc-343) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-343) | han: бить, ударить, попасть, повредить, поранить, уничтожить, подавить, утолить, убить; han: убивающий; убийца, разоритель |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-347"></a>[`frish:pc-347`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E347%3Ck1%3E) | ✅ wired | 0.85 | [XLII](RU_CONCORDANCE_XLII.md#xref-frish-pc-347), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-347) | hiṃs: обидеть, убить; hi: то есть, на пример, право; hi: приводить в движение, гнать, бросать, стрелять (стрелу ит.д.) |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-349"></a>[`frish:pc-349`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E349%3Ck1%3E) | ✅ wired | 0.85 | [III](RU_CONCORDANCE_III.md#xref-frish-pc-349), [XLI](RU_CONCORDANCE_XLI.md#xref-frish-pc-349), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-349), [XIX](RU_CONCORDANCE_XIX.md#xref-frish-pc-349) | hvā: звать, призывать, вызывать, взывать; hrī: стыд, робость, боязнь |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-36"></a>[`frish:pc-36`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E036%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-36), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-36), [XVIII](RU_CONCORDANCE_XVIII.md#xref-frish-pc-36), [XXXV](RU_CONCORDANCE_XXXV.md#xref-frish-pc-36), [XXXVII](RU_CONCORDANCE_XXXVII.md#xref-frish-pc-36) | aś: прибыть, дойти, достичь, приобрести, преодолеть; aś: есть или пить, пробовать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-39"></a>[`frish:pc-39`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E039%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-39) | ah: говорить, значить, называть, считать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-43"></a>[`frish:pc-43`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E043%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-43), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-43), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-43), [XXIX](RU_CONCORDANCE_XXIX.md#xref-frish-pc-43), [XXXV](RU_CONCORDANCE_XXXV.md#xref-frish-pc-43) | āp: проникать, достигать, приобретать; совершить (грех) |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-52"></a>[`frish:pc-52`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E052%3Ck1%3E) | ✅ wired | 0.85 | [III](RU_CONCORDANCE_III.md#xref-frish-pc-52), [VIII](RU_CONCORDANCE_VIII.md#xref-frish-pc-52), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-52), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-52), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-52), [XVII](RU_CONCORDANCE_XVII.md#xref-frish-pc-52) | iṣ: приводить в движение, посылать, поощрять; стремиться; iṣ: искать, стремиться, желать, требовать, задумывать; īkṣ: видеть, смотреть, обдумывать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-58"></a>[`frish:pc-58`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E058%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-58), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-58) | — |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-63"></a>[`frish:pc-63`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E063%3Ck1%3E) | ✅ wired | 0.85 | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-63), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-63), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-63) | ṛc: сияние, хвалебная песнь, гимн; pl. Ригведа |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-80"></a>[`frish:pc-80`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E080%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-80), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-80), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-80), [XLVI](RU_CONCORDANCE_XLVI.md#xref-frish-pc-80), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-80), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-80) … [(+2)](BOOK_TO_BUHLER.md#xref-frish-pc-80) | — |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-81"></a>[`frish:pc-81`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E081%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-81) | — |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-83"></a>[`frish:pc-83`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E083%3Ck1%3E) | ✅ wired | 0.85 | [VI](RU_CONCORDANCE_VI.md#xref-frish-pc-83), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-83), [XIII](RU_CONCORDANCE_XIII.md#xref-frish-pc-83) | kram: шагать, итти, двигаться, приближаться (к женщине), переходить, проходить, подниматься, зан… |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-84"></a>[`frish:pc-84`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E084%3Ck1%3E) | ✅ wired | 0.85 | [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-84) | krī: обменивать, покупать |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-90"></a>[`frish:pc-90`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E090%3Ck1%3E) | ✅ wired | 0.85 | [II](RU_CONCORDANCE_II.md#xref-frish-pc-90), [V](RU_CONCORDANCE_V.md#xref-frish-pc-90), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-90), [IX](RU_CONCORDANCE_IX.md#xref-frish-pc-90), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-90), [XLV](RU_CONCORDANCE_XLV.md#xref-frish-pc-90) … [(+5)](BOOK_TO_BUHLER.md#xref-frish-pc-90) | gam: итти, прийти, достичь, уйти, пройти (о времени) |
| Фриш, Словарь к читанке (1956) | <a name="xref-frish-pc-95"></a>[`frish:pc-95`](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E095%3Ck1%3E) | ✅ wired | 0.85 | [XLI](RU_CONCORDANCE_XLI.md#xref-frish-pc-95), [XLIII](RU_CONCORDANCE_XLIII.md#xref-frish-pc-95), [X](RU_CONCORDANCE_X.md#xref-frish-pc-95), [XLIV](RU_CONCORDANCE_XLIV.md#xref-frish-pc-95), [XLVII](RU_CONCORDANCE_XLVII.md#xref-frish-pc-95), [XLVIII](RU_CONCORDANCE_XLVIII.md#xref-frish-pc-95) … [(+1)](BOOK_TO_BUHLER.md#xref-frish-pc-95) | grah: брать, схватывать, захватывать, завладевать; отнимать, относить; брать в жены; взимать; со… |

**Что добавляет русский свидетель (цитаты из topics.yml):**

- **Кочергина.** K: особые случаи — Занятие XXII списком; записей рядов нет
- **Зализняк-1978.** Z: §§113/150-154 дают слог удвоения, ступени и индивидуальные особенности парами форм (jagm/jajñ/jahaṣuḥ; ny-вставка; babhū(v)-; ās-); gai/uh/lu/kṝ/hve/pyai/daridrā вне реестра Очерка

_Заметка:_ Проверка полноты (голос MG D2): crosswalk покрывает 45/53 строк урока; нет строк — gai, uh, lu, kṝ, hve, pyai, jāgṛ, daridrā (фиксируем честно); ловушки написания серии: tṝ→tṛ, grah→grabh, und→ud, vṛ … *(полностью — topics.yml)*

## 2. Русские свидетели без конвенции локуса (честные пробелы)

| Свидетель | Что даст уроку | Цена подключения |
|---|---|---|
| Лихушина, Хрестоматия 2015 (`lihushina`, текст в репо ✅) | тексты для чтения после грамматики; упражнений Бюлера не повторяет | конвенция `lihushina:text-N`; ожидаемая отдача — только уроки чтения (XXXIV+) |
| Миллер, Руководство (переизд. 2021) (`miller`, текст в репо ✅) | иная грамматическая школа (не Бюлер); сравнимы только определения | конвенция `miller:§N`; отдача низкая — вне первых партий |
| Кнауэр, Учебник (переизд. 2021) (`knauer-uchebnik-2021`, текст в репо ✅) | грамматическая часть книги, из которой Frazy 1908 — упражнения; §-нумерация не сверена | `knauer-uch:§N` после сверки §-нумерации с Frazy — ~1 ч разово |

- **Коссович, Учебник (1846; переизд. 2021, Bibliotheca X)** (`kossovich`) — текста в репозитории нет: источник — yadisk:Bibliotheca/X том; локально только словарь KOW; оцифровка тома — дни, вне партии; до неё локусы не цитируемы.
- **Akshara — русские переводы санскритских текстов** (`akshara`) — внешний корпус, в эстейте отсутствует; онбординг корпуса + лицензия; вне партии.

Эти строки **не** попадают в TSV: Type-D требует разрешимого `target_locus`, а придуманный локус дороже его отсутствия (правило нулевого уровня, `COMPARISON_METHOD.md` § 1).
