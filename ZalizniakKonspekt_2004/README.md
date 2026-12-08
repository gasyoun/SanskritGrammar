# Зализняк 2004 — «Конспект грамматических сведений о санскрите»: цифровое издание и исследовательские слои

_Created: 15-07-2026 · Last updated: 15-07-2026_

Папка книги: А. А. Зализняк, конспект грамматических сведений о санскрите (2004) —
**конспект**, а не полная грамматика: весь язык в сжатом изложении (~657 строк) с
заметным диахроническим/индоевропейским планом и куррированным инвентарём ≈218 корней
с и.-е. когнатами (жанровая калибровка по Уитни 1889 — в
[ZALIZNIAK_1975_1978_2004_COMPARISON.md](https://github.com/gasyoun/SanskritGrammar/blob/main/ZALIZNIAK_1975_1978_2004_COMPARISON.md)).
Исходники — [zalizniak-konspekt-2015-11-X_bd_t.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx)
(читательская страница сайта; грамматической прозы ~65 строк) и `.doc`/`.docx`; система
опечаток — [errata.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/errata.yml)
(пока пуст — ждёт печатного листа) →
[ERRATA.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/ERRATA.mdx);
журнал изменений — [CHANGELOG.md](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/CHANGELOG.md).
Написание фамилии в латинице — **Zalizniak** (i-написание; решение D2, 10-07-2026).

## Реестр якорей — [ANCHORS.tsv](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/ANCHORS.tsv)

**Нумерация наша, не автора.** У конспекта нет §-аппарата (подтверждено и профилем
квантификаторов: «§-ссылок нет вовсе»), поэтому адресуемый локус вводится реестром:
`id · строка · фраза-зацепка · название · тип` (43 якоря — разделы и отдельные правила:
`infinitiv`, `gerundivy`, `sandhi-vnutrennie`, `h-spryazhenie`…). Ссылка собирается как
`.../zalizniak-konspekt-2015-11-X_bd_t#:~:text=<фраза>` — браузер сам подсвечивает место;
текст книги при этом не правится. Решения F5–F6:
[DECISIONS_BUHLER_LESSON_FIRST_2026-12-02/](https://github.com/gasyoun/SanskritGrammar/tree/main/docs/DECISIONS_BUHLER_LESSON_FIRST_2026-12-02).
Реестр потребляет `scripts/build_lesson_concordance.py` (локус `zalizniak-2004:<id>`) и
валидирует его на сборке: фраза обязана стоять на объявленной строке, иначе сборка падает.

В конце страницы книги — блок обратных ссылок на поурочный конкорданс Бюлера
(`<LessonBacklinks page="zalizniak-2004" />`, F3 02-12-2026): ученик, пришедший сюда из
грамматики, видит, какие уроки Бюлера опираются на этот текст.


## Что уже исследовано (существующие слои)

### Слой 1 — профиль квантификаторов метаязыка (H800)

Реестр градационных слов конспекта:
[quantifiers.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/quantifiers.yml)
→ генерируемый [QUANTIFIER_PROFILE.md](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/QUANTIFIER_PROFILE.md)
(`npm run quantifiers`), с ручной калибровочной выборкой
[quantifiers.sample.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/quantifiers.sample.yml).
Числа конспекта: **92 квантификатора** в грамматической прозе, плотность **1,42 на
строку**; заякоренность по авто-прокси 50,0 % в окне ±8 токенов (79,3 % при ±40); тип
якоря — **аффикс 63 %** (§-ссылок нет вовсе: конспект, в отличие от очерка 1978, не несёт
собственного параграфного аппарата). Межкнижный вывод H800: заякоренность у трёх
описательных грамматик близка (~83–88 % при ручной проверке); различают их плотность и
*тип* якоря.

### Слой 2 — три модели Зализняка (1975 / 1978 / 2004)

[ZALIZNIAK_1975_1978_2004_COMPARISON.md](https://github.com/gasyoun/SanskritGrammar/blob/main/ZALIZNIAK_1975_1978_2004_COMPARISON.md):
конспект 2004 — **одноуровневый** (без двухуровневой записи I/II очерка 1978 и без
нумерованных морфологических позиций статьи 1975), без буквенного исчисления типов
корней, зато с выдвинутой вперёд диахронией, цифрой презентного класса как тегом корня и
куррированными ≈218 корнями. Родословная: Уитни *(описывает)* → Зализняк
*(абстрагирует)* → Толчельников-Талмуд 2026 *(порождает)*; учебная лестница в систему
Ряд/Тип/seṭ для начинающих — в
[TolchelnikovTalmud_2026/onramp/](https://github.com/gasyoun/SanskritGrammar/tree/main/TolchelnikovTalmud_2026/onramp).

## Проверка утверждений (реестр `claims.yml`) — ПОЛНОСТЬЮ ВЫРАБОТАН, ВСЕ 17 TRUE (15-07-2026)

Предсказание масштаба выше подтвердилось почти дословно: полное чтение всех 657 строк
дало **17 falsifiable-кандидатов** (не сотни) —
[`claims.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/claims.yml)
(**KZ-1..KZ-2**, оба TRUE) +
[`claims_harvest.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/claims_harvest.yml)
(15 в очереди) +
[`verify_claims_dcs.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/verify_claims_dcs.py).
Найдена настоящая инфраструктурная брешь: пять из очередных утверждений — это
**точные дроби по Ригведе** («в 1/3 случаев», «в 7/8 случаев», «в Ригведе в 5/6
случаев»), которым нужны данные корпуса, изолированные по периоду; проверено —
[`VisualDCS/non-derived/Rigveda/`](https://github.com/gasyoun/VisualDCS) содержит
только текстовые документы, не данные по токенам. Это закрывает тот же открытый
вопрос, что был отмечен у очерка 1978 (§207) — теперь подтверждено, а не только
предположено. KZ-1 (классификация seṭ/aniṭ/veṭ действительно смешанная) — TRUE
по перекрёстной ссылке на уже установленный результат Кочергиной HK-4 (доля seṭ
у основы будущего времени 56,8 % — почти пополам, не чистое правило). KZ-2
(медиум футурума 2 редок) — TRUE, но слабо доказано: в кодовой книге DCS-2021
попросту нет отдельного тега для медиума перифрастического будущего — это
согласуется с редкостью, но не даёт точного отношения. **Полный слив (KZ-3..KZ-17, Fable 5 `claude-fable-5`, H797):** сначала 10 неблокированных
кандидатов, затем — после ПОСТРОЙКИ недостающего инструмента — и пять ригведских дробей:
реестр теперь **17 проверенных, все 17 TRUE** (0 OVERSTATED · 0 FALSE · 0 UNTESTABLE),
очередь пуста. Новый инструмент периодной изоляции —
[rigveda_kz_fractions.py](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakKonspekt_2004/rigveda_kz_fractions.py)
поверх закреплённого SQLite-мастера VisualDCS (снимок dcs-conllu `04e0778`, тот же, что у
пилота H953) — измерил дроби Зализняка **поразительно точно**: заявлено 1/3 — измерено
33,2 % (-āsas, до десятой доли процента); 7/8 — 84,9 %; 3/5 — 65,6 %; 1/2 — 42,3 %;
5/6 — 76,9 %. Дроби ручного подсчёта ведологической эпохи воспроизведены тредбанком
2026 года. Тот же инструмент перевёл из UNTESTABLE в измеренное TRUE и оба утверждения
веды-vs-эпос: инъюнктив — 7,3 % личных форм Ригведы против 0,5 % Махабхараты (≈ в 15 раз;
оптатив — зеркально; KZ-11), причастная предикация — 1,7 % глагольных вершин предложения
в Ригведе против 11,8–18,4 % в эпических выборках (KZ-12) — **первая измеренная точка на
дуге «стиль I → стиль II»**, которую очерк 1978 формулирует с классического конца (§207).
Нуль-флаговый профиль Зализняка теперь охватывает обе его книги: **91 проверенное
утверждение, ни одного фактического флага** (пары вердиктов KZ-5=OCH-43, KZ-2=OCH-42,
KZ-6=OCH-64; прецедент судимой без разметки диахронии — KZ-7 по Уитни §§1246-1247). Методику см. в README соседей:
[Кочергина](https://github.com/gasyoun/SanskritGrammar/blob/main/KocherginaUchebnik_1998/README.md) ·
[Бюлер](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/README.md) ·
[Кнауэр](https://github.com/gasyoun/SanskritGrammar/blob/main/KnauerFrazy_1908/README.md) ·
[очерк 1978](https://github.com/gasyoun/SanskritGrammar/blob/main/ZalizniakOcherk_1978/README.md).

### Как воспроизвести числа

```bash
npm run quantifiers        # перегенерация QUANTIFIER_PROFILE.md + quantifiers.json
npm run claims              # перегенерация CLAIMS_VERIFIED.md + claims.json
python ZalizniakKonspekt_2004/verify_claims_dcs.py   # пересчёт проверки KZ-2
```

### Что дальше

Слив оставшихся 15 кандидатов `claims_harvest.yml` (10 годны к проверке уже сейчас,
5 ждут изоляции корпуса по периоду Ригведы); печатный лист опечаток для
`errata.yml`; закрытие открытого `@DECIDE` по окну якоря N=8 квантификаторного слоя.

_Dr. Mārcis Gasūns_
