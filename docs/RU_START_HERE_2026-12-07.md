# С чего начать — вся русская документация репозитория

_Created: 07-12-2026 · Last updated: 07-12-2026_

Одна страница, из которой видно, **какой документ открывать**, если вы ученик, преподаватель,
составитель или планировщик. Ниже — только то, что реально лежит в репозитории и
пересекается с Бюлером-1923 и педагогическим направлением; ссылки ведут либо на страницу
сайта (если она есть), либо на файл в GitHub.

## Куда идти в зависимости от роли

| Если вы… | Откройте | Почему именно это |
|---|---|---|
| учитесь по Бюлеру и хотите разобрать **один урок** | [Урок XXX — как пользоваться всем, что по нему есть](BUHLER_LESSON_XXX_GUIDE_2026-12-07.md) | единственный документ, который собирает все слои одного урока: маршрут чтения, темы, утверждения, опечатки, корпус; для числительных — [Урок XXXI](BUHLER_LESSON_XXXI_GUIDE_2026-12-13.md) |
| учитесь по Бюлеру **с начала** | [Методичка, раздел I: комментарий](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_KOMMENTARII_2026.md) | читается параллельно с книгой, урок за уроком |
| хотите **упражнений** | [Методичка, раздел IV: упражнения](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_UPRAZHNENIIA_2026.md) | задания из самой книги + ключи (⟦MG-виза⟧) |
| выбираете, **по какому учебнику** заниматься | [`LEARNER_MATERIALS.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LEARNER_MATERIALS.md) | лестница: Кочергина → Конспект → Кнауэр → Очерк/Талмуд → Бюлер → Apte |
| **преподаёте** и готовите программу | [COMPANION Бюлера](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_COMPANION_2026.md) | последовательность, темп, что можно пропустить |
| готовите **исправленное издание** | [`ERRATA.mdx`](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/ERRATA/) | 8 строк по уроку XXX из 17 по репозиторию |
| проверяете **грамматические утверждения** | [`claims.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/claims.yml) → `loc: "Урок XXX"` | 18 записей HB-*, 6 из них с привязкой к Панини || планируете **развитие направления** | [ROADMAP_DIGITAL_SANSKRIT_PEDAGOGY_2026_2028.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ROADMAP_DIGITAL_SANSKRIT_PEDAGOGY_2026_2028.md) | волны 0–4 и что осталось открытым |

## Правило, без которого остальное читается неверно

**Панини и Уитни отвечают на разные вопросы, и ранжировать их нельзя.** Панини —
генеративно: выводима ли форма, по какой сутре, и порядок сутр *сам является доводом*
(анувритти, адхикара, парибхаша). Уитни — дистрибутивно: как часто разрешённая форма
употребляется. Номер § у Уитни не может опровергнуть вывод, а сутра не может решить
вопрос о частотности. В `EVIDENCE_ORDER` порядок `panini`-первым — **метка рамки, не ранг**
(это закреплено тестом `test_evidence_order_labels_frames_it_does_not_rank_them`).

## 1. Методичка — учебное пособие (пять документов на каждую линию)

Форма задана конвенцией: [CONVENTION_METODICHKA_ARTIFACT_SHAPE_2026.md](CONVENTION_METODICHKA_ARTIFACT_SHAPE_2026.md).
Каждый из пяти документов отвечает на свой вопрос и своему читателю.

| Документ | Отвечает | Читатель | Бюлер |
|---|---|---|---|
| **COMPANION** | как эту книгу преподают — последовательность, темп, что пропустить | преподаватель до курса | [да](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_COMPANION_2026.md) |
| **CORPUS_LAYER** | где материал книги стоит в корпусе | составитель, связывающий книгу с DCS | [да](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_CORPUS_LAYER_2026.md) |
| **KOMMENTARII** | что этот пассаж на самом деле говорит и где книга ошибается или устарела | преподаватель во время урока | [да](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_KOMMENTARII_2026.md) |
| **OTSYLKI** | где это искать — словарь и корпус | ученик, идущий по ссылке наружу | [да](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_OTSYLKI_2026.md) |
| **UPRAZHNENIIA** | что ученик *делает* | ученик, практикующийся | [да](https://github.com/gasyoun/SanskritGrammar/blob/main/BuhlerLeitfaden_1923/METODICHKA_BUHLER_V1_UPRAZHNENIIA_2026.md) |

Готовы все три линии: **Кочергина** (`KocherginaUchebnik_1998/`, эталонная реализация),
**Apte** (`ApteSyntax_1885/`), **Бюлер** (`BuhlerLeitfaden_1923/`). Два правила, которые
не видны из имён файлов: упражнения **берутся** из книги, а не придумываются (каждое
ссылается на свой параграф); каждый `s.v.` — живая ссылка на Cologne.

**Чего в методичке пока нет:** урок XXX. Разделы покрывают уроки I, III, V, XVII, XVIII,
XXV, XXVI, XXVIII, XXXIV, XXXVIII, XLIII–XLV, XLVIII. Для XXX есть отдельный справочник
(§3 ниже), но не глава методички.

## 2. Дорожные карты

| Документ | Объём | О чём |
|---|---|---|
| [ROADMAP_DIGITAL_SANSKRIT_PEDAGOGY_2026_2028.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ROADMAP_DIGITAL_SANSKRIT_PEDAGOGY_2026_2028.md) | 90 строк | педагогическое направление: волны 0–4 |
| [ROADMAP_SANSKRITGRAMMAR_2026H2.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ROADMAP_SANSKRITGRAMMAR_2026H2.md) | 237 строк | программа репозитория на 2-е полугодие: редакционный долг → управление → пилот |
| [ROADMAP_SANSKRITGRAMMAR_ARCHITECTURE_2026_2027.md](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ROADMAP_SANSKRITGRAMMAR_ARCHITECTURE_2026_2027.md) | 256 строк | архитектура |
| [ROADMAP_GRAMMAR_CORPUS_ACL_2026_2027.md](https://github.com/gasyoun/SanskritGrammar/blob/main/ROADMAP_GRAMMAR_CORPUS_ACL_2026_2027.md) | 678 строк | корпусная и ACL-программа |

Дорожные карты написаны **по-английски** (русские решения внутри — вкрапления). По
педагогической карте: волны 0, 1 и 2 (кроме RQ4) закрыты; открыты пять пунктов — RQ4
(нужна живая группа учащихся), поверхность «Панини ↔ корпус», машинный индекс
`pedagogy_assets.tsv`, интерфейс чтения комментариев и вся волна 4 (аудио, адаптивность,
корпус ошибок). У каждого открытого пункта названо, что его разблокирует.

## 3. Справочник по уроку XXX

[Урок XXX Бюлера — как пользоваться всем, что по нему есть](BUHLER_LESSON_XXX_GUIDE_2026-12-07.md)
(234 строки). Урок XXX — инфинитив на `-tum` и герундив `tavya/anīya/ya`,
`BuhlerLeitfaden_1923/Buhler_Unicode.mdx`, строки 4123–4330. Первый урок, проведённый
целиком по методу «урок-первым», поэтому на нём видны все слои сразу. Внутри: маршрут
чтения из 10 шагов, пять тем конкорданса (32 строки-связи), 18 записей реестра (6 из
них с привязкой к Панини), 8 строк опечаток, корпусные числа и команды их
перепроверки, раздел «что осталось открытым».

Маршрут чтения отрендерен на сайте:
[каталог конкорданса](https://gasyoun.github.io/SanskritGrammar/grammars/LessonConcordance/catalog),
раздел «Урок XXX» → «Маршрут чтения». Тот же порядок слоёв повторяется на остальных
47 уроках — всего в конкордансе 48 уроков и 895 строк-связей.

## 4. Документы, на которых стоит метод

| Документ | Зачем |
|---|---|
| [План конкорданса, урок I–XLVIII](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/BUHLER_LESSON_CONCORDANCE_PLAN_2026/README.md) | архитектура D1–D16 и адденды E1–E13 |
| [Записи решений F1–F13](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/DECISIONS_BUHLER_LESSON_FIRST_2026-12-02/README.md) | почему метод «урок-первым» устроен именно так |

## 5. Что читается на сайте, а что только в GitHub

Сайт публикует **только `*.mdx`** (`src/discovery.mjs`), поэтому:

- **есть страницы:** [Buhler_Unicode](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/Buhler_Unicode/)
  (сама книга, §§1–6в урока = mdx 4123–4330), [ERRATA](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/ERRATA/),
  [каталог конкорданса](https://gasyoun.github.io/SanskritGrammar/grammars/LessonConcordance/catalog);
- **только GitHub:** всё в `docs/` — включая справочник по уроку XXX, методичку и
  дорожные карты. Каталог `build/docs` не создаётся: `docs/` не является маршрутом.

## 6. Чем проверяется

Правки в этом наборе проверяются так (подробности — в §7 справочника по уроку XXX):

```bash
python scripts/build_claims.py                  # 406 утверждений, индекс по 7 книгам
python scripts/check_claims_consistency.py      # ни одна устаревшая цифра не цитируется
python scripts/build_errata.py                  # 17 опечаток, индекс по 8 книгам
python scripts/build_lesson_concordance.py      # 48 уроков, 895 строк-связей
python -m pytest tests/test_build_claims.py tests/test_build_errata.py -q
npm run build                                   # onBrokenLinks: 'throw' — единственный гейт,
                                                # который ловит битые ссылки
```

Оговорка: `npm run test:site` и `npm run typecheck` битую ссылку **не видят** — их
прохождение не означает, что страница соберётся.

---

_Гасунс_
