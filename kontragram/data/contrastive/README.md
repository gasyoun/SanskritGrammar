# data/contrastive — русско-санскритская контрастивная грамматика (каркас)

_Created: 26-11-2026 · Статус: черновик, пилот: сандхи (висарга; конечные носовые; конечные смычные; гласные); русская сторона начата (АГ-80, т. I, §§ 28–35)_

План работ: [`../../ROADMAP_CONTRASTIVE.md`](../../ROADMAP_CONTRASTIVE.md).

Источник истины для сопоставления грамматик по общим категориям. Страницы сайта и экспорт для Grammar Lab генерируются отсюда, руками не правятся.

| Файл | Что это |
|---|---|
| `categories.yml` | общие категории (ось каркаса), дерево через `parent`; `tags: regressive_assimilation` помечает регрессивные уподобления |
| `loci.tsv` | «где это сказано»: одна строка = одно место в книге (Уитни § + буква, Зализняк § + п., сутра, комментарии) |
| `terms.tsv` | термины по традициям с числом вхождений и первым местом (русские эквиваленты пока пусты) |
| `relations.tsv` | отношение категорий между языками (equivalent / partial / divergent / absent_in_ru / absent_in_skt / tbd); пока заготовки |
| `roots.tsv` | корни на j и h: написание у Уитни, Зализняка, Панини, класс в каждой традиции, форма по vidyut |
| `root_lists.tsv` | списки корней по каждому автору и комментатору (кто какие корни относит к классу и как: назван в сутре, пример, закрытый список, умолчание) |
| строки `book = ag80_1980_v1` в `loci.tsv` | русская сторона: `ag80-1980-v1:<§>` + `locator` «начальная фраза абзаца» (проверяется по тексту в `rugram/derived/doc/*_I.txt`) |
| `evidence.tsv` | корпусные проверки (DCS, НКРЯ); пока только выборка DCS со статусом `probe` |
| `panini_sutra_ids.txt` | закреплённый список ID сутр, упомянутых в `loci.tsv`; текста сутр нет |

## Правила

- Идентификаторы: `whitney-sec:<n>` + `locator` с буквой (`a`, `a–b`); `zalizniak-1978-sec:<n>` + `locator` `п.<k>`; `zalizniak-2004:<slug>`; `panini:<a.p.s>`. Форматы совпадают с `data/grammar_lab/loci/IDENTIFIER_AUDIT.md`.
- Знак `(?)` в колонке `q` — спорное соответствие; причина в `note`.
- `rule_status` (в `loci.tsv`): как источник подаёт это место: `rule` (общее правило), `default` (умолчание для открытого класса), `class_property` (свойство отмеченного класса или списка), `exception_rule` (исключение, заданное структурным условием), `special_rule` (отдельное правило для названных единиц), `optional`, `vedic_variant`, `irregularity` (источник сам называет это неправильностью), `scope_definition` (результат следует из определения области правила); пусто = не оценивалось. Оценены пока строки блоков «классы корней на j и h», «перенос придыхания» и «гласные».
- `status`: `draft` → `reviewed` → `accepted`. Всё в этом пакете `draft`.
- `role`: `primary`, `rule` (сутра), `translation_of:<locus_id>`, `commentary_on:<locus_id>`.
- `layer`: `vedic`, `classical`, `both`, `modern_ru`.

## Команды

```
python scripts/build_loci_sandhi.py . ../ashtadhyayi/data/sutrANi.tsv ../ashdata/sutraani ../ashtadhyayi data/contrastive/loci.tsv   # пересобрать loci.tsv из спецификаций
python scripts/build_relations_stubs.py data/contrastive
python scripts/validate_contrastive.py                       # проверка ссылок (CI, exit 1 при ошибках)
python scripts/extract_terms_visarga.py . ../ashtadhyayi/data/sutrANi.tsv ../ashdata/sutraani/vasu_english.txt data/contrastive/terms.tsv
python scripts/dcs_probe.py ../dcs data/contrastive/evidence.tsv visarga:40:7 nasal:150:11 stop:150:5 vowel:150:3   # выборка DCS (долго: запускайте блоками)
python -m pytest ../tests/test_contrastive.py
```

Ссылки на сутры Панини проверяются по списку ID в `panini_sutra_ids.txt` (только
идентификаторы, без текста сутр). Дополнительную проверку по локальному
`sutrANi.tsv` можно запустить через `--panini PATH`; отсутствие внешнего клона
не пропускает проверку и не меняет CI-результат.

_Dr. Mārcis Gasūns_

## Известные проблемы данных

- В `sutraani/balamanorama.txt` под ключом 82031 лежит текст к 8.2.34 («naho dhaḥ», upānah, ṣṇih), а под 82033 и 82034 пусто: ключи Баламанорамы для этой группы сутр, по-видимому, сдвинуты. Сверить с источником перед использованием.
- В `vartika.txt` формат ключей отличается от остальных комментариев, в пакет он не включён.
- Строка `maj` в § 34 «Очерка» Зализняка оставлена как в книге (текст вычитан); см. `roots.tsv`.
- В блоке «гласные» DCS-проба различает только «слито в один токен» и «раздельно»; запись y/v с пробелом (ity āha) и элизию (e’ ’sti) от зияния она не отделяет.
- Уитни §§ 128 и 130 (ударение при слиянии гласных) в блок не включены.
