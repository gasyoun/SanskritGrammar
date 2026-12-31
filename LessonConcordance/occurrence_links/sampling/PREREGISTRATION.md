# #1342 · PR 2 · Пре-регистрация выборки 24 вхождений (XVIII + XXX)

_Created / frozen: 31-12-2026 · исполнитель: DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness._
Правило и список ID зафиксированы **до** разметки значения/правила и до сравнения «поиск по
заголовку vs выбор по контексту» (acl-uplift). Сгенерировано из `candidates.tsv` тем же
коммитом: `python3 scripts/select_occurrence_sample.py --check` — PASS.

## Правило (selection_rule version 1)

1. Рамка: уроки XVIII (каузатив) и XXX (инфинитив). Квота — **12 вхождений на урок**, всего 24.
   Два H8814-контроля (`karaya-xviii`, `taptum-c0045`) вне 24; кандидат, совпавший с
   контрольным локусом и токеном, помечен `control_repeat` и исключён.
2. Леммы идут в порядке строк `lemmas_selected.tsv` этого урока; внутри леммы сортировка:
   `(work, естественный locus, position, candidate_id)`. Естественный locus — числа
   дополнены нулями; position = `token_position`, иначе `char_start`, иначе последний.
3. Проходы: в каждом проходе берётся **по одному вхождению на лемму** (в порядке лемм), пока
   квота не заполнена: `pass1` — все 5 лемм, `pass2` — все 5, `pass3` — первые 2 леммы.
4. До выборки исключаются `selection_state != open` и дубликаты идентичности
   (`candidate_id`). После фиксации выборка **не заменяется** при отсутствии статьи или
   неоднозначности: такой случай остаётся видимым `UNKNOWN`/`disputed`, а не получает
   подставное вхождение. Дубликатов в 40 строках XVIII — 0 (40 разных `candidate_id`).
5. Никакого отбора «по одному окончанию»: у XXX морфологический фильтр DCS
   `feat_verbform = Inf` (в `feature` колонке `lemmas_selected.tsv` — `verbform=Inf`);
   генератор `build_corpus_layer.py` читает DCS-разметку, а не суффикс. У XVIII отбор —
   только из уже существующего corpus-layer.

## Выбор лемм XXX (5) — обоснование через HB

| лемма | инфинитив | mdx | HB | почему |
|---|---|---|---|---:|
| dā | dātum | 4133 | HB-235 | односложный гласный корень: прямое tum, guṇa |
| gam | gantum | 4233 | HB-236 | конечный m → n перед -tum |
| dṛś | draṣṭum | 4189 | HB-237 | перед согласным суффиксом r вместо guṇa |
| bhū | bhavitum | 4251 | HB-238 | корень на ū: вставка i |
| grah | grahītum | 4257 | HB-240 | корень на ṝ / grah: всегда долгий ī |

Именительный locus примера — `BuhlerLeitfaden_1923/Buhler_Unicode.mdx`; ссылки HB — на
`BuhlerLeitfaden_1923/claims.yml` (ID записи, не строку). Добавлены 5 строк в
`lemmas_selected.tsv` (порядок: dā, gam, dṛś, bhū, grah) и перегенерированы 40 строк
`example_candidates.tsv` (8 на лемму, `--limit 8`); прежние строки файла побайтно те же.
Внешние входы и их SHA-256 — в теле PR 2.

## Замороженный список ID (24)

| sample_id | candidate_id | lemma | token | locus |
|---|---|---|---|---|
| S1342-XVIII-01 | occ-20a64581f04a | kāray | kāritavān | Hitop, 0, 40 |
| S1342-XVIII-02 | occ-b4134ce850c3 | darśay | darśayiṣyati | Hitop, 1, 3.9 |
| S1342-XVIII-03 | occ-f044fcc564b4 | sthāpay | sthāpitaḥ | Hitop, 4, 61.9 |
| S1342-XVIII-04 | occ-a6709450c319 | śrāvay | śrāvayet | ManuS, 3, 232 |
| S1342-XVIII-05 | occ-f7ff872bb8f2 | pūray | pūryate | Hitop, 2, 10.2 |
| S1342-XVIII-06 | occ-f78fa3a42f00 | kāray | kārayet | Hitop, 1, 81 |
| S1342-XVIII-07 | occ-218e613eba25 | darśay | darśayati | Hitop, 1, 8.3 |
| S1342-XVIII-08 | occ-2f8742396295 | sthāpay | sthāpayituṃ | ManuS, 7, 44.2 |
| S1342-XVIII-09 | occ-bd1f9c716038 | śrāvay | śrāvito | Rām, Ki, 31, 4.2 |
| S1342-XVIII-10 | occ-58a13324254b | pūray | pūrayanti | Hitop, 2, 28.4 |
| S1342-XVIII-11 | occ-726db0126473 | kāray | kārayet | Hitop, 1, 109.3 |
| S1342-XVIII-12 | occ-d0c00ce15370 | darśay | darśayāmi | Hitop, 1, 73.4 |
| S1342-XXX-01 | occ-99cf8c1a0fc5 | dā | dātuṃ | Hitop, 1, 15.2 |
| S1342-XXX-02 | occ-53303ebb5a60 | gam | gantum | Hitop, 1, 103.5 |
| S1342-XXX-03 | occ-2aee30918f64 | dṛś | draṣṭum | Hitop, 2, 89.6 |
| S1342-XXX-04 | occ-ea2f06f35db6 | bhū | bhavitum | Rām, Ay, 47, 6.2 |
| S1342-XXX-05 | occ-0839b8084b94 | grah | grahītuṃ | Hitop, 1, 134 |
| S1342-XXX-06 | occ-bdf6f0ee389d | dā | dātum | Hitop, 3, 29.2 |
| S1342-XXX-07 | occ-640e19cd16bf | gam | gantuṃ | Hitop, 1, 150.3 |
| S1342-XXX-08 | occ-07007788095d | dṛś | draṣṭum | Hitop, 3, 59.3 |
| S1342-XXX-09 | occ-c6e57ac1f430 | bhū | bhavitum | Rām, Ay, 71, 22.2 |
| S1342-XXX-10 | occ-0f8b14b80a95 | grah | grahītuṃ | MBh, 3, 50, 23.2 |
| S1342-XXX-11 | occ-6150dbef1040 | dā | dātum | Hitop, 4, 102.5 |
| S1342-XXX-12 | occ-630db818029c | gam | gantum | Hitop, 3, 142.4 |

## Исключения (файл `exclusions.tsv`, 56 строк)

| класс | строк | смысл |
|---|---:|---|
| control_repeat | 1 | `occ-99e895f97be1` — тот же локус+токен, что у H8814 `karaya-xviii`; контроли вне 24 |
| invalid_locus | 1 | `occ-a83c7f7eb340` (śrāvayiṣyati): `ManuS, 1, None` — дефект входа, не вердикт |
| not_selected_quota | 54 | пригодны, но квота 12 набрана раньше (XVIII 26, XXX 28) |
| duplicate | 0 | измеренный ноль (40 разных candidate_id в XVIII) |

## Состояние

- `candidates.tsv`: 264 строки по 48 урокам (после добавления 40 строк XXX); `candidate_pool_sha256`
  = `3ae965d5f25942c9eec10d0d35571fe8aa592a6bc74ca6eb3f494ce998f5dceb` (см. `sampling_summary.json`).
- 24 отобранных вхождения пока **candidate** (не подтверждённые связи): confirmed_links = 0,
  full_routes = 0; значения/правила не размёчены, статья не назначена.
- Первый независимый код-ревью PR 1 — Gemini via omniroute (другая модельная семья),
  PASS на 47a08dd2 / main 8a458f5b. Два филологических разметчика для 24 мест —
  следующий, отдельный шаг. Код-ревью их не заменяет.
