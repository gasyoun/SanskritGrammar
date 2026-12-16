# FriVocabulary_1956 — словарь Фриша к «Читанке» (Cologne FRI)

_Created: 15-12-2026 · Last updated: 16-12-2026_

**Файл:** [`fri.txt`](https://github.com/gasyoun/SanskritGrammar/blob/main/BibliothecaSanscritica/FriVocabulary_1956/fri.txt) — оцифрованный словарь-указатель к «Санскритской читанке» Олдржиха Фриша (Friš, *Slovník k Sanskrtské čítance*, 1956; 8155 статей, 47 478 строк).

**Источник:** [csl-orig/v02/fri](https://github.com/sanskrit-lexicon/csl-orig/blob/main/v02/fri/fri.txt) (Cologne Digital Sanskrit Dictionaries, проект [FRI](https://github.com/sanskrit-lexicon/FRI)). Лицензия **CC BY-SA 4.0** — хранение и переработка в репозитории разрешены с атрибуцией. sha256: `0a0d5204104f9e2293b1fcc167cadd5308d245a47f27d7a7d620aa226e28e7f3`.

## Семантика `<pc>` — страница словаря, не читанки (коррекция 16-12-2026)

Каждая статья несёт `<pc>N` — **печатную страницу самого словарного тома 1956 г.**, на которой
стоит статья (стандартная конвенция Cologne-дигитализаций). Первичная интерпретация 15-12-2026
(H9061) — «печатная страница читанки т. I» — **опровергнута пробой 16-12-2026** (H9069, пять
независимых линий: у читанки ~176 текстовых страниц против pc max 349; pc 104–106 = алфавитная
c-секция, совпадающая с фолио 104 переиздания словаря 2022 г. (cārvāka|citra); на стр. 105
читанки — «Вор луковицы», а не 30 c-статей; кластер pc 343–349 = «110 добавленных гнёзд» из
DOSLOV; список сканов Cologne `pngfiles.txt` = 349 страниц словарного тома). Переиздание словаря
2022 г. (Bibliotheca Sanscritica, том II) сохраняет пагинацию 1956 г. 1:1, так что адрес
`frish:pc-N` открывается и в печати, и в файле.

## Роль в репозитории

- якорный файл конвенции локуса **`frish:pc-N`** русско-первого конкорданса
  ([методика](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/RU_CONCORDANCE_METHODOLOGY_2026.md));
  проба якоря — `grep '<pc>0*N' fri.txt` (регекс в `scripts/ru_concordance_data.py`);
- вход [`scripts/build_frish_seeds.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_frish_seeds.py):
  `--check` валидирует seeds + строки TSV против этого файла с закреплённым sha256;
- русский глосс Фриша — «фраза-утверждение» frish-строк конкорданса
  ([`scripts/data/frish_vocab_seeds.tsv`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/data/frish_vocab_seeds.tsv)).

## История посадки

- 15-12-2026 (H9061, PR #1288): файл скачан и sha256 закреплён, но в squash **не попал**
  (allow-list `.gitignore` для `BibliothecaSanscritica/*` не был расширен); статусы frish-строк
  честно понижены до `unknown` (H9065, PR #1291), остаток — строка GTD `ZME`.
- 16-12-2026 (H9069, этот файл): посажен с расширенным allow-list, вместе с коррекцией семантики
  `<pc>` и транскрибированным оглавлением читанки
  ([FriReaderVol1_1956/](https://github.com/gasyoun/SanskritGrammar/blob/main/BibliothecaSanscritica/FriReaderVol1_1956/README.md)).

_к.ф.н. М.Ю. Гасунс_
