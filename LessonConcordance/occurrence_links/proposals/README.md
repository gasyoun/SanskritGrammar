# occurrence → MW entry: предложения-кандидаты (PR 4, #1342)

_Created: 31-12-2026 · исполнитель: DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness._

**Статус всех 24 строк — `candidate`, `verifier=UNKNOWN`, `confirmed=0`.** Это не
подтверждённые связи и не филологическая приёмка: два слепых разметчика и арбитр ещё
не работали. `links.tsv` (боевой реестр) не меняется; coverage считает только
`confirmed`, поэтому `exact_articles = 0`, `confirmed_links = 0`, `full_routes = 0`
остаются верными.

## Файлы

| файл | что |
|---|---|
| [`mw_root_targets.tsv`](mw_root_targets.tsv) | 10 строк: lemma → корень MW → native `mw_L`, `<pc>`, `<h>`, форма-свидетель, HB-claim, тип отношения, evidence |
| [`proposal_links.tsv`](proposal_links.tsv) | 24 строки: по одной на замороженное вхождение (`sample_ids.tsv`), с `status=candidate` |
| [`proposal_summary.json`](proposal_summary.json) | 24 / 9 различных MW L; 12 causative + 12 root; formation 22, exception 2; SHA образцов |
| [`../../scripts/build_occurrence_link_proposals.py`](../../../scripts/build_occurrence_link_proposals.py) | генератор + `--check` + необязательный `--native <mw.txt>` |

`basis` = `form;lemma;derivation;homonym;locus` (коды из `schema.json`); `verifier=UNKNOWN`.
Правило `mw_hom=unnumbered` значит: в первой строке блока MW нет `<h>N` (это
единственная статья с данным заголовком). Для остальных — точный `<h>N`.

## Как устроено

1. `mw_root_targets.tsv` — ручные (авторские) мишени: для 5 каузативных основ XVIII
   MW не имеет заголовка `kAray` и т.п.; ссылка идёт на корневую статью, где есть
   раздел `Caus.` с нужной формой. Для 5 инфинитивных лемм XXX мишень — корневая
   статья MW. Омоним выбирается по `<h>` и проверяется по native-блоку.
2. `build_occurrence_link_proposals.py` разворачивает 10 мишеней на 24 вхождения
   (`sample_ids.tsv`), проверяет совпадение lesson/lemma с `candidates.tsv`,
   уникальность, считает summary. `--check` падает при расхождении.
3. `--native` (local, csl-orig `v02/mw/mw.txt`, SHA-256
   `e4641dc4384de459408368a9b34b2a13c90a19b0ecd4671f92c055b7578d0129`) проверяет
   `<L>`, `<pc>`, `<k1>`, `<h>`, `<info verb>`, `Caus.`, наличие формы-свидетеля.
   Без клона (CI) проверка SKIP; в CI гоняется только структурный `--check`.

## Мишени и обоснование

| lemma | kind | MW L | pc | hom | HB | relation |
|---|---|---|---:|---:|---|---|
| kāray | causative | 54148 | 300,3 | 1 | HB-142 | formation (kṛ → kārayati) |
| darśay | causative | 95263 | 491,1 | 1 | HB-140 | formation (guṇa предпоследнего ṛ) |
| sthāpay | causative | 255316 | 1262,2 | 1 | HB-136 | formation (paya после ā) |
| śrāvay | causative | 223393 | 1100,3 | 1 | HB-142 | formation (śru → śrāvayati) |
| pūray | causative | 128909 | 648,1 | unnumbered | HB-142 | **exception** (pṝ → pūrayati) |
| dā | root | 91212 | 473,2 | 1 | HB-235 | formation (dātum) |
| gam | root | 63409 | 346,3 | 1 | HB-236 | formation (gantum) |
| dṛś | root | 95263 | 491,1 | 1 | HB-237 | formation (draṣṭum) |
| bhū | root | 151456 | 760,1 | 1 | HB-238 | formation (bhavitum) |
| grah | root | 68591 | 371,2 | unnumbered | HB-240 | formation (grahītum) |

«exception» у `pūray` — потому что урок Бюлера подаёт pūrayati как исключение из
vṛddhi-ряда (тема `lemmas_selected.tsv`: «pṝ → pūrayati, ūr вместо вриддхи (HB-142)»).
Все HB-ссылки — предложения, а не подтверждённые правила; слепая сверка ещё впереди.

## Что проверено

- `python3 scripts/build_occurrence_link_proposals.py --check` → PASS.
- `--check --native /Users/mac/Documents/GitHub/csl-orig/v02/mw/mw.txt` → `native OK: 10 MW
  targets verified`; 9 различных MW L (dṛś — один и тот же 95263 для двух лемм).
- `tests/test_occurrence_link_proposals.py`: 24/24 покрыты один раз, все candidate,
  ни одного confirmed, ровно 2 exception-строки (pūray), неверный омоним (54683)
  отвергается native-проверкой; без клона native-тест SKIP (как H8814).

## Чего здесь нет

- `sense` и полный `rule`-разбор (Уитни/Зализняк/Кочергина) не размечены; смысл
  остаётся `UNKNOWN`.
- `links.tsv` не пополнялся: там только 2 H8814 control-строки. Полные маршруты = 0.
- Два независимых слепых разметчика и арбитр — следующий шаг; этот файл — входы для них.
