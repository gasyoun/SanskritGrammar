# ADR: посадка серии files2 (typed edges GrammarRelations + урок XXXI) — рулинги грил-сессии

_Created: 16-12-2026 · Ruling: MG, интерактив, 16-12-2026 19:2x МСК · Session: OpenCode GLM 5.3 (glm-5.3-flash)_

## Контекст

Серия из трёх патчей (`files2`, автор Claude Sonnet 5.5, 12–14.12.2026, экспорт format-patch с Mac-клона) поверх закрытой линейки H8816 (PR #1238 закрыт без merge; линейка ушла в переработку #1287–#1291):

1. **0001** GrammarRelations: типизированные рёбра `relations.yml` + `scripts/build_relations.py` (+тесты, CI-строка), §12–14 карты.
2. **0002** LessonConcordance: урок XXXI до уровня XXX (+14 строк TSV, topics.yml, гайд, бэклинки, changelog).
3. **0003** регенерация RU-отчётов, фикс stale-0.879, `acceptance-proposals-XXXI-unreviewed.json` (34 кандидата).

Серия писалась **до** Z9V phase 2 (15-12, D9/H8849): публичный `catalog.mdx` теперь генерируется с `public_lessons = I–V`, уроки 6–48 отдаёт клубный сервис (`Systema-Sanscriticum resources/data/grammar_concordance.json`, канонический генератор `scripts/export_grammar_concordance.py`, H9062). Ручные правки §XXXI в `catalog.mdx` из патчей структурно устарели (конфликт 3-way на 4000-строчном до-Z9V контексте).

Под этот заход хэндофф не минтился (grep реестра Uprava: пусто); исполнено по прямой команде MG в чате.

## Рулинги (MG, 16-12-2026)

- **Q1 — маршрут посадки: «Данные + регенерация».** В PR идут данные (TSV +14, topics.yml), рукописные поверхности (гайд, changelog, README-указатели, proposals JSON) и новый подсистемный код 0001. `catalog.mdx`, `src/lesson-backlinks.json`, RU-отчёты и coverage JSON **не патчатся руками** — перегенерированы генераторами. Публичный слой остаётся I–V по Z9V; XXXI доезжает до студентов клуба через проекцию `grammar_concordance.json`.
- **Q2 — proposals-ревью: «Залить + GTD-строка».** `acceptance-proposals-XXXI-unreviewed.json` (34 строки, все `reviewed:false`, `status:proposed`, «none is supported») заливается как данные без публичной поверхности; ревью MG не блокирует посадку — заводится GTD `@DO`-строка тем же проходом.

Отклонённые варианты: «вернуть XXXI в публичный каталог» (пересмотр Z9V D9 — отклонён MG-рулингом Q1), «патчи как есть с ручным разрешением конфликтов» (вернул бы до-Z9V каталог).

## Что изменилось в работе (дельта)

- **GrammarRelations — derive-don't-store:** карта связей десяти книг теперь данные (`relations.yml`, 12 узлов / 25 рёбер, основание+локус+статус проверки) + генератор таблиц §1/§12 с `--check` в CI (строка в `.github/workflows/ci.yml`). Новые связи добавляются строкой YAML, таблицы и байт-паритет держит CI.
- **Урок XXXI — паритет с XXX:** 14 новых typed-связей (Уитни §§475–489, 524–526, 1104; Зализняк-1978 §§106, 184, 190; Зализняк-2004; Кочергина XXVI/XXXI; Апте; Sangram), 8 spots, 4 gaps, фикс §526 (порядковые местоименные формы — §526, не §525c; `ref` HB-250 для владельца `claims.yml`), леченный stale-0.879 (Кнауэр 8.162 exact после нормализации).
- **Очередь ревью buhler-2027-first-batch:** proposals JSON открывает кандидатный слой уроков «первой партии 2027» — ревью-поверхность MG (34 кандидата, `lint --ledger` без ошибок).
- **Кросс-репо хвост:** проекция для клуба (`grammar_concordance.json`) живёт в Systema-Sanscriticum и после этой посадки подлежит регенерации `export_grammar_concordance.py --out` — заведено отдельной GTD-строкой (агент).

## Посадочные receipts (16-12-2026, этот PR)

- 0001 `git apply` чисто; 0002 3-way: конфликты только в `catalog.mdx` / `typed_link_buhler_lessons.tsv` / `src/lesson-backlinks.json` — все три по рулингу Q1 взяты с main и перегенерированы; 0003 наложен выборочно (гайд/changelog/topics.yml), отчёты взяты регеном.
- TSV: 1344 → 1358 (+14, 0 дублей на main, вставка в XXXI-блок после строки 1305).
- Регены: `build_lesson_concordance.py` (48 уроков, 1356 связей), `build_russian_concordance.py` + `--check` IN SYNC, `build_relations.py` + `--check` OK (LF нормализован вручную — Windows text-mode CRLF, класс D129).
- Stale-0.879: вылечен через topics.yml + реген (в отчётах теперь «exact после нормализации; прежнее 0.879 устарело»).
- Счётчики гайда (13-12) — 31 строка/918 в файле; на 16-12 фактические 32/1358 (+`frish:pc-111`, H9061 15-12) — датированная сноска в гайде, нарративная метрика 13-12 не тронута.
- Тесты: целевые 51/51 (build_relations, relations_schema, build_lesson_concordance, concordance_export, check_generated_outputs); полный сьют — см. CI этого PR.
- `uv run` на этом боксе не работает (пин репо `>=0.11,<0.12` против uv 0.13.13) — регены и тесты исполнены системным Python 3.12 (yaml есть); CI гоняет свои пины на runner'е.
- PR #1238 закрыт без merge — H8816-линейка переработана в #1287–#1291; эта серия наследует её данные, не её дифф.

## Глоссарий

- **typed edges (типизированные рёбра)** — связи между книгами как строки `relations.yml` с типом, основанием, локусом и статусом проверки; таблицы карты — проекция.
- **russian-first слой** — RU-конкорданс Бюлера (H8816): отчёты `RU_CONCORDANCE_*.md` из topics.yml+TSV+matches; публичной поверхности нет, отдаётся клубом.
- **proposals JSON** — кандидатные связи (`reviewed:false`, `status:proposed`) для потоков `russian_grammar`/`whitney`; кандидат в `lint --ledger`, не замена леджера.
