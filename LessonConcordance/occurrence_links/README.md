# Occurrence links — contract and coverage (проект #1342, PR 1)

_Created: 31-12-2026 · Updated: 31-12-2026 · исполнитель: DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness · по «Исполнимому пакету DeepSeek» в [#1342](https://github.com/gasyoun/SanskritGrammar/issues/1342)._

Первый шаг программы «Корпус ↔ словари ↔ грамматики». Этот слой — **контракт и
счётчик покрытия**, а не новая филологическая разметка. Два контрольных примера
[H8814](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/occurrence_roundtrip/occurrences.tsv)
остаются единственными проверенными вхождениями и лежат в
[`LessonConcordance/occurrence_roundtrip/`](https://github.com/gasyoun/SanskritGrammar/tree/main/LessonConcordance/occurrence_roundtrip);
их файлы, валидатор и тесты не изменены. Наша таблица лишь **ссылается на их ID**.

## Что лежит рядом

| Файл | Что это |
|---|---|
| [`schema.json`](schema.json) | формальное полевое описание всех таблиц, значения перечислений, контракт basis и ID |
| [`candidates.tsv`](candidates.tsv) | строки-кандидаты из `BuhlerLeitfaden_1923/corpus_layer/example_candidates.tsv` (все 48 уроков), с устойчивым `candidate_id` |
| [`links.tsv`](links.tsv) | реестр связей: пока только два control-контроля H8814 (`scope=control`); pilot-строк нет |
| [`coverage.tsv`](coverage.tsv) | 48 строк — по одной на урок Бюлера |
| [`summary.json`](summary.json) | сводка четырёх цветов чисел: кандидаты / уникальные токены / подтверждённые связи / полные маршруты |
| [`inputs.json`](inputs.json) | SHA-256 и размеры всех входов + срез слоя XVIII/XXX |
| [`sampling/`](sampling/) | PR 2: `PREREGISTRATION.md`, `sample_ids.tsv` (24 отобранных), `exclusions.tsv` (56 строк), `sampling_summary.json` |
| [`ACL_UPLIFT_PROTOCOL_2026-12-31.md`](ACL_UPLIFT_PROTOCOL_2026-12-31.md) | acl-uplift, протокол 1: поиск по заголовку vs выбор статьи по разбору/контексту (design only, NOT_RUN) |
| [`proposals/`](proposals/) | PR 4: 24 candidate-ссылки occurrence→MW L (10 target-строк, native-проверка по клону); `status=candidate`, confirmed=0 — не приёмка |
| [`scripts/audit_occurrence_links.py`](../../scripts/audit_occurrence_links.py) | генератор и аудит; `--check` ничего не пишет |

Сгенерированные таблицы **не редактировать руками**: правьте вход и перезапускайте
генератор. Сортировка детерминирована: урок → латинская транслитерация →
произведение → локус → токен → ID. Никакого времени в файлы не пишется.

## Поля контракта

Запись **связи** хранит оба конца (`from_id`, `to_id`), `link_type`, версию источника
(`source_input` + `source_sha256`), точное место (`locus`), основание (`basis`),
`status` и `verifier`. Полезная нагрузка одного конца — не строка и не номер строки:
`candidate_id = occ-<12 hex>` от `(lesson, lemma_slp1, token_iast, locus)`;
`link_id = lk-<12 hex>` от `(scope, link_type, from_id, to_id)`. ID концов:
`occ:<occurrence>` и `mw:<native MW L>`.

Статусы: `candidate`, `confirmed`, `disputed`, `rejected`, `unknown`.
`UNKNOWN` значит «не измерено / не установлено»; `0` — измеренный ноль.

Подтверждённая связь обязана иметь basis с форменным свидетельством
(`form|stem|lemma|derivation`) **и** якорём (`locus|quote`); для
`occurrence_to_mw_entry` нужен также `homonym`. `topic` и `frequency` по
отдельности не являются основанием: частота и тема — только сортировка кандидатов.
Неверный омоним (например `mw:54683` для `karaya-xviii` вместо `mw:54148`)
отклоняется. Сменившийся `source_sha256` инвалидирует связь. Повтор того же ID
отклоняется, но два одинаковых слова в разных локусах остаются разными строками:
в XVIII пять `kārayet` имеют пять разных `candidate_id`.

## Что измерено на 31-12-2026

Срез слоя до PR 2 (493a683c) был: XVIII 5/40/5, XXX 0/0/0. После PR 2 (добавлены 5
лемм XXX: dā, gam, dṛś, bhū, grah — с обоснованием HB в `sampling/PREREGISTRATION.md`):

```
lemmas_selected   XVIII 5   XXX 5
example_candidates XVIII 40  XXX 40
corpus_layer      XVIII 5   XXX 0
```

Сводка (`summary.json`; scope = все 48 уроков, H8814-контроли исключены из pilot-чисел):

| Число | Значение |
|---|---:|
| кандидаты — строки `candidates.tsv` | 264 |
| уникальные токены (все кандидаты) | 156 |
| пригодны после исключений (`open`) | 260 |
| уникальные токены пригодных | 152 |
| подтверждённые связи (pilot) | 0 |
| полные маршруты | 0 |
| H8814 control-ссылки (отдельно, не считаются) | 2 |

Исключено из выборки: 1 `control_repeat` (тот же локус и токен, что у H8814
`karaya-xviii`) и 3 `invalid_locus` со значением `None` в DCS-локус
(XVIII śrāvayiṣyati, XXVIII sanitā, XXXIV apatham) — это дефекты входа, а не
отрицательный филологический вердикт. 40 строк с не-урочной меткой «управление»
в `example_candidates.tsv` в 48-урочную таблицу не входят (выброшены генератором).

Суммы `coverage.tsv`: темы 233 · утверждения 406 · примеры 1412 · кандидаты DCS 264 ·
пригодные 260 · control-ссылки 2 · confirmed · exact_articles · verified_senses · rules · full_routes = 0 ·
missing_links 260.

`missing_links` — рабочий остаток (пригодный кандидат без подтверждённой связи), а не
утверждение, что статьи в словаре нет. Полный маршрут в этой ревизии — 0: пока нет ни
одной подтверждённой pilot-связи.

## Запуск

```sh
python3 scripts/audit_occurrence_links.py
python3 scripts/audit_occurrence_links.py --check
python3 scripts/select_occurrence_sample.py --check
python3 -m pytest -q tests/test_occurrence_links.py tests/test_occurrence_sample.py tests/test_occurrence_roundtrip.py tests/test_concordance_export.py
git diff --check
```

`--check` читает входы и в памяти строит ожидаемые таблицы; он печатает сводку, затем
`PASS (check: in sync)` (код 0) или `FAIL: STALE: …` (код 1). Скрипт заново прогоняет
статический валидатор H8814 (`2 selected entries, 2 occurrences`) и никогда не пишет
в `occurrence_roundtrip/`.

## Следующий шаг

PR 2 ограничился выборкой: 24 замороженных вхождения (по 12 на XVIII и XXX) и журнал исключений — см. [`sampling/PREREGISTRATION.md`](sampling/PREREGISTRATION.md); оба контроля вне 24. PR 3 — пре-регистрированный acl-uplift протокол сравнения «заголовок vs контекст»: [`ACL_UPLIFT_PROTOCOL_2026-12-31.md`](ACL_UPLIFT_PROTOCOL_2026-12-31.md) (design only, NOT_RUN; пилот и контроли исключены из итоговой оценки). Дальше — связи, слепая разметка двух разметчиков → арбитраж, затем отложенная выборка по протоколу.
