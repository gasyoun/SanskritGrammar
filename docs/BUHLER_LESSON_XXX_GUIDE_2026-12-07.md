# Урок XXX Бюлера — как пользоваться всем, что по нему есть

_Created: 07-12-2026 · Last updated: 17-12-2026_

[Все связи урока XXX](../LessonConcordance/reports/RU_CONCORDANCE_XXX.md) · [Доказательная часть](../LessonConcordance/reports/RU_CONCORDANCE_XXX_EVIDENCE.md) · [От книги к урокам I–XLVIII](../LessonConcordance/reports/BOOK_TO_BUHLER.md)

Урок XXX — инфинитив на `-tum` и причастие долженствования (`tavya/anīya/ya`),
`BuhlerLeitfaden_1923/Buhler_Unicode.mdx`, строки [4123–4330](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4123-L4330). Это первый урок,
проведённый целиком по методу «урок-первым» (F1–F13, 02-12-2026), поэтому на нём
проще всего увидеть, из каких слоёв состоит работа, — и те же слои затем
повторяются на остальных уроках. Ниже: что читать в каком порядке, где какая
цифра и как её перепроверить.

## Куда идти в зависимости от роли

| Если вы… | Начните здесь | Зачем |
|---|---|---|
| ученик | [Маршрут чтения](#1-маршрут-чтения-для-ученика) (10 шагов) → [таблицы тем](#2-пять-тем-урока) | порядок «от школьного изложения к механизму и синтаксису», а не сетка вердиктов |
| читаете саму книгу | [Buhler_Unicode.mdx](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4123) | §§1–6в урока, mdx 4123–4330 |
| готовите исправленное издание | [ERRATA.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/ERRATA.mdx) → строки урока XXX | 8 кандидатов на правку набора (5 print + 3 lemma) |
| проверяете грамматические утверждения | [claims.yml](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims.yml) → `loc: "Урок XXX"` | 18 записей HB-*, из них 15 из реестра урока и 3 добавленных 03-12-2026 |
| работаете по Панини | те же HB-записи, поле `ref:` с префиксом `Pāṇini` | 8 записей урока с санскритской привязкой; остальные намеренно без неё |
| собираете частотную статистику | `verify_claims_dcs.py` + `claims_dcs_stats.json` | числа DCS-2021 за `verdict_fact` |
| правите конкорданс | [LessonConcordance/README.md](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/README.md) | `topics.yml` блок `XXX:` + 32 строки TSV |
| хотите внешнюю рецензию | [ASTRA_IMPROVEMENT_PROMPT_BUHLER_LESSON_XXX_2026-12-03.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ASTRA_IMPROVEMENT_PROMPT_BUHLER_LESSON_XXX_2026-12-03.md) | готовый промпт с правилом двух рамок на первом месте |

## Правило, без которого остальное читается неверно

**Панини и Уитни отвечают на разные вопросы, и ранжировать их нельзя.**

- **Панини — генеративная рамка:** выводима ли форма и каким сутры. Порядок сутр
  *и есть* аргумент (анувритти, адхикара, парибхаша).
- **Уитни — дистрибутивная рамка:** как часто лицензированная форма реально
  употребляется.

Номер § у Уитни не может опрокинуть деривацию; сутра не может решить вопрос
частотности. Одно и то же утверждение может быть TRUE в одной рамке и MISLEADING в
другой. В `errata.yml` метка `panini` стоит первой как **ярлык рамки, а не ранг** —
это зафиксировано тестом
`test_evidence_order_labels_frames_it_does_not_rank_them` в
[tests/test_build_errata.py](https://github.com/gasyoun/SanskritGrammar/blob/main/tests/test_build_errata.py).

## 1. Маршрут чтения (для ученика)

Десять шагов ниже основаны на `route:` в [`topics.yml`](../LessonConcordance/topics.yml).
Все локусы и их статусы собраны в [конкордансе урока XXX](../LessonConcordance/reports/RU_CONCORDANCE_XXX.md).
Отдельный генератор каталога проверяет, что каждый шаг маршрута разрешается
в ссылку (`ROUTE-FAIL`).

| # | Локус | Что берёте |
|---|---|---|
| 1 | [Кочергина, Занятие XXIII](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L5547-L5549) | точка входа: термины seṭ/aniṭ/veṭ и ударение инфинитива — то, чего у Бюлера нет |
| 2 | [Уитни §§968–972](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/13_Verbal_Adjectives_and_Nouns_Participles_Infinitives_Gerunds.mdx?plain=1#L59-L75) | инфинитив сведён к одному суффиксу; tu / itu / двоякие — по корням |
| 3 | [Зализняк, Очерк 1978 §164](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2524) | формула на одну строку: guṇa + tum, у seṭ → itum |
| 4 | [Зализняк, Конспект 2004, `infinitiv`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx?plain=1#L395) | та же формула ещё короче — если нужен только ответ |
| 5 | [Зализняк 1975, `pos-2`](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakMorphology_1975/A.%20Zalizniak%20Morphophonological%20Classification%20%28English%29.mdx?plain=1#L111) | механизм: почему `-tum` требует guṇa (инфинитив = позиция 2) |
| 6 | [Кочергина, Занятие XXV](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L6236) | герундив: три суффикса и три граммемы (пассив, модальность, будущее) |
| 7 | [Уитни §§962–965](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/13_Verbal_Adjectives_and_Nouns_Participles_Infinitives_Gerunds.mdx?plain=1#L43-L51) | три суффикса герундива и откуда взялись tavya / anīya |
| 8 | [Зализняк 1978 §173](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx?plain=1#L2590) | ступень герундива «большей частью как в каузативе» — ключ к §6в Бюлера |
| 9 | [Apte §172](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L4368) | что инфинитив значит в предложении: датив цели, не субъект и не объект |
| 10 | [Apte §155](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L3922) | долженствование в синтаксисе: hantavya, vaktavya, vācya в живых фразах |

## 2. Пять тем урока

Каждая тема — блок в `topics.yml` (локус Бюлера, вердикт об исключениях, цитаты
свидетелей, примечание) и таблица строк в каталоге.

| Ключ | Предмет | Строк-связей | Вердикт об исключениях |
|---|---|---:|---|
| `infinitive-tum` | [§§1–2](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4125-L4233): `-tum` при guṇa, дифтонги → ā, d→t / m→n | 8 | CONFIRMED |
| `infinitive-i-insertion` | сноски \*/\*\* + [§§3–5](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4251-L4257): aniṭ-список, veṭ-двойники, ṝ-ряды | 9 | CONFIRMED-WITH-NUANCE |
| `gerundive-inventory` | [§§6–6б](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4259-L4263): инвентарь tavya / anīya / ya | 7 | CONFIRMED |
| `gerundive-ya-exceptions` | [§6в](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4265-L4269): ступени `-ya`, предпоследние гласные, c/j→k/g | 5 | CONFIRMED-WITH-NUANCE |
| `lesson-roots` | [11 глаголов урока](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BuhlerLeitfaden_1923/Buhler_Unicode.mdx?plain=1#L4271-L4293) (10 корней, kṛ дважды) — морфонологическая запись | 3 | CONFIRMED (11/11) |

На дату составления руководства: 32 строки-связи на 10 источников (Уитни, Кочергина, Зализняк 1978/1975/2004,
Кнауэр, Sangram, Apte, dhatu, talmud). Вердикт отвечает на гипотезу МГ «у Бюлера
исключений много, у Зализняка-1978 нет, у Уитни всегда?» — по каждому локусу
отдельно, с цитатой.

Позднее для темы `lesson-roots` добавили три страницы словаря Фриша: [с. 34](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E034%3Ck1%3E), [с. 229](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E229%3Ck1%3E), [с. 252](https://raw.githubusercontent.com/gasyoun/SanskritGrammar/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/BibliothecaSanscritica/FriVocabulary_1956/fri.txt#:~:text=%3Cpc%3E252%3Ck1%3E). [Все 35 строк урока](../LessonConcordance/reports/RU_CONCORDANCE_XXX.md).

## 3. Утверждения (claims): 18 записей

Реестр — `BuhlerLeitfaden_1923/claims.yml`, читаемая версия —
[CLAIMS_VERIFIED.md](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/CLAIMS_VERIFIED.md)
(генерируется, руками не править).

**15 записей реестра урока:** HB-43, 44, 45, 234–245. **3 записи разбора §6в**
добавлены 03-12-2026: HB-404 (`śasya/śaṃsya`, PENDING), HB-405 (`dṛtya` — FALSE,
корня `√dṛ` «чтить» не существует), HB-406 (`mārjanīya` — UNTESTABLE, метка
«исключение» перевёрнута: ṇ даёт 8.4.1, форма регулярна).

Вердикты по факту: **14 TRUE, 1 OVERSTATED** (HB-244 — carve-out jan/yat/śak/sah
подано как исключение, тогда как 3.1.109/3.1.124 дают регулярный путь), плюс три
записи §6в выше: HB-404 PENDING, HB-405 FALSE, HB-406 UNTESTABLE. Итого по факту
**14 TRUE / 1 OVERSTATED / 1 PENDING / 1 FALSE / 1 UNTESTABLE**. По подаче:
**14 JUSTIFIED, 3 MISLEADING** (HB-244, HB-404, HB-405) и **1
ORDER-QUESTIONABLE** (HB-406).

**Шесть записей урока несут привязку к Панини** в `ref:` — проверено подсчётом по
`claims.yml` (`loc` начинается с «Урок XXX» **и** в `ref` есть `Pāṇini`; суффикс
`/ mdx line NNNN` в `loc` не мешает):

| Запись | Сутры | Что доказывают |
|---|---|---|
| HB-244 | 3.1.97 · 3.1.110 · 3.1.124 · 7.2.116 · 7.3.86 | деривация `-ya`-герундива |
| HB-404 | 3.1.97 · 3.1.109 · 3.1.124 | śasya (kyap от √śas) против śaṃsya |
| HB-405 | 3.1.109 · 3.1.124 | dṛtya как kyap-форма без лексемы |
| HB-406 | 3.1.96 · 8.4.1 · 8.4.34 | ṇ в mārjaṇīya предсказан 8.4.1 |
| HB-240 | 7.2.37–38 | долгий `ī` при iṭ у корней на `ṝ` и `grah` |
| HB-245 | 7.3.52 ff. | возврат к гуттуральному в `-ya`-герундиве |

У HB-240 и HB-245 Панини стоит как `cf.` / продолжение после Уитни, то есть сутра
приведена для сверки, а не как основной довод; у HB-244, 404–406 порядок обратный —
Панини первым, Уитни понижен до `(usage distribution — parallel, not a check)`.
**Остальные записи урока намеренно без привязки**: это частотные и педагогические
вопросы, где сутра — неверный инструмент.

> Поправка 07-12-2026: здесь раньше стояло «восемь записей», и в таблице были
> только четыре. Подсчёт по `claims.yml` даёт шесть; список исправлен, число
> приведено в соответствие с реестром.

## 4. Опечатки (errata): 8 строк

Реестр — `BuhlerLeitfaden_1923/errata.yml`, читаемая версия —
[ERRATA.mdx](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/ERRATA.mdx),
печатный лист —
[ERRATA_PRINT_SHEET.html](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/ERRATA_PRINT_SHEET.html).
Все 8 строк найдены чеком H5692 при сверке урока с Панини и [Уитни §968](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/WhitneyGrammar_1889/13_Verbal_Adjectives_and_Nouns_Participles_Infinitives_Gerunds.mdx?plain=1#L59).

| mdx | read (правильно) | instead of | вид |
|---:|---|---|---|
| 4207 | krodhum | kroddhum | print |
| 4209 | bandhum | banddhum | print |
| 4215 | ruh, roḍhum | ruh, roddhum | print |
| 4241 | śaṃs | śaṅs | print |
| 4269 | ālambhya | ālabmbhya | print |
| 4251 | ḍī (корень не засвидетельствован) | ḍī | lemma |
| 4263 | gūhaṇīya / mārjaṇīya (?) | gūhanīya, mārjanīya | lemma |
| 4269 | dṛś — dṛśya | dṛ чтить — dṛtya | lemma |

Пять print-строк — дефект набора (dh+t → ddh даёт два d, не три; лишняя b;
висарга вместо анусвары; лишняя b перед h). Три lemma-строки — не опечатка, а
классификация: форма реальна, неверна лексема за ней.

## 5. Корпус (DCS): как перепроверить числа

```bash
python BuhlerLeitfaden_1923/verify_claims_dcs.py --check   # только отчёт, без записи
python BuhlerLeitfaden_1923/verify_claims_dcs.py           # отчёт + claims_dcs_stats.json
```

Скрипт читает **реляционный экспорт DCS-2021** из соседнего клона VisualDCS:
`../VisualDCS/src/DCS-data-2021/15.csv` (финитные формы) и `12.csv` (нефинитные),
плюс `../VisualDCS/tense_case_data.json`. Корпусных токенов урока, о которых
стоит знать: `-tum` 9 681 (~82 % инфинитивов) против ведийского остатка 571
(~4,9 %); герундив — Gdv 28 260, из них `-ya` 19 901 / `-tavya` 5 740 / `-anīya`
1 280.

**Внимание:** корпусных данных в этой копии нет. `VisualDCS` склонирован
sparse-checkout'ом (`/*`, `!/*/`, `/non-derived/`, `/docs/`), поэтому
`src/DCS-data-2021/` в рабочем дереве отсутствует, хотя 99 файлов в индексе git
есть. Восстановить (из корня `VisualDCS`):

```bash
git sparse-checkout disable          # или: git sparse-checkout set /src/
```

Постоянно корпусной слой урока не заполнен — `corpus_layer: []` в `topics.yml`,
причина названа в `gaps:`. Схема слоя требует пример на каждую строку (31/31 у
Кочергиной, 34/34 у Apte); частоты без примеров ломают инвариант, примеры без
корпуса выдумывают провенанс. Заполнение — когда корпус под рукой:

```bash
python scripts/build_corpus_layer.py extract --book buhler     # → lemma_candidates.tsv
python scripts/build_corpus_layer.py candidates --book buhler  # → example_candidates.tsv
```

## 6. Что с чем связано в остальном репозитории

- **[Кнауэр Nr. 19](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx?plain=1#L159)** — сосед по упражнению: 5 совпадений (XXX.647/.650/.653/.657 ↔
  Nr.19.415–418, score 0.977–1.0), почти половина упражнения урока. Это
  упражнение Кнауэра на инфинитив и герундив.
- **[Кочергина, Занятие XXIII](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/KocherginaUchebnik_1998/Kochergina_unicode.mdx?plain=1#L5531)** — 2 точных совпадения упражнений (XXX.647, XXX.658),
  та же глава seṭ/aniṭ.
- **[Apte §180](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L4458)** — `arh` + инфинитив, сходится с фразой Кнауэра
  `anṛtaṁ vaktuṁ nā 'rhasi`.
- **[Талмуд-кроссволк](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv?plain=1#L1)** — арбитр морфокласса seṭ/aniṭ (роль D-B); покрывает 11/11
  лексем урока.
- **Speyer 1886** — строк нет и быть не может: синтаксис не оцифрован (в репо
  только `claims_harvest.yml`). Синтаксическую половину закрывает Apte [§§155](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L3922), [172](https://github.com/gasyoun/SanskritGrammar/blob/2b9c30bd1e20e052ab1b32114b13cce58451c1ac/ApteSyntax_1885/Apte-unicode.mdx?plain=1#L4368).

## 7. Что перегенерировать и чем проверить

```bash
npm run claims        # CLAIMS_VERIFIED.md + claims.json из claims.yml
npm run errata        # ERRATA.mdx из errata.yml
python scripts/build_lesson_concordance.py   # catalog.mdx + lesson-backlinks.json
python scripts/check_claims_consistency.py   # согласованность реестра
python scripts/claims_schema_validate.py --all
pytest tests/test_build_claims.py tests/test_build_errata.py -q
python <kosha>/scripts/typed_link_lint.py LessonConcordance/typed_link_buhler_lessons.tsv
```

Гейты, которые стоит знать:

- **SUTRA-FAIL** — любая сутра в `ref:` обязана существовать в
  `data/panini_sutra_graph/graph.json`. Проверяется *существование*, не смысл:
  две неверные цитаты во время работы 03-12-2026 пойманы руками (6.1.4/6.1.8 →
  6.1.1; 7.3.36 не правило каузативной vṛddhi).
- **ROUTE-FAIL** — шаг маршрута, не разрешающийся в ссылку, валит сборку.
- **validate_anchors()** — фраза-зацепка `#:~:text=` обязана стоять на объявленной
  строке; дрейф текста валит сборку, а не оставляет тихо мёртвый якорь.
- **token-size-gate** — 20 000 Б на файл; поэтому этот документ и решения
  разложены по файлам, а не лежат одним куском.

## 8. Что осталось открытым

- `corpus_layer` — лакуна названа, не заполнена (нет корпуса в этой копии).
- HB-404 оставлен PENDING: нужен подсчёт DCS śasya/śaṃsya по корням, чтобы решить,
  имел ли Бюлер в виду один корень или два.
- HB-406 — метка «исключение» перевёрнута по Панини, но печатный экземпляр 1923 г.
  решил бы, что значит «но» самого Бюлера («эти два сопротивляются guṇa» —
  защитимо; «эти два неправильны» — нет).
- Зализняк-1975 герундив не классифицирует: строка к `-tavya` есть только в
  сноске [^3] как «регулярная формация».
- Сайт в этой копии не собирался (`node_modules` нет): правки MDX проверены
  статически, не компиляцией Docusaurus.
- Per-lesson overlay-компонент errata (по образцу `src/components/ApteClaims.jsx`)
  — не сделан.

Полные записи решений по методу — [DECISIONS_BUHLER_LESSON_FIRST_2026-12-02/](DECISIONS_BUHLER_LESSON_FIRST_2026-12-02/README.md);
архитектура конкорданса D1–D16 и адденды E1–E13 —
[BUHLER_LESSON_CONCORDANCE_PLAN_2026/](BUHLER_LESSON_CONCORDANCE_PLAN_2026/README.md).

_Гасунс_
