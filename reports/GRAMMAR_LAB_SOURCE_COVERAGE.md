# Grammar Lab source coverage

_Created: 12-12-2026 · Last updated: 12-12-2026_

Одна нейтральная тема → десять оцифрованных грамматик: у какой книги есть якорь в каждой теме Grammar Lab. Генерируется [`scripts/grammar_lab_source_coverage.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/grammar_lab_source_coverage.py) из [`grammar_lab.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/export/grammar_lab.json); `--check` сверяет этот файл. Не редактировать руками.

## Сводка

- Опубликованных тем: **33**; книг: **10**.
- Распределение по числу книг с якорем: 4 кн. × 13 · 5 кн. × 16 · 6 кн. × 3 · 9 кн. × 1.
- Тем без единого якоря из десяти: нет.
- Книги без единой темы: Gasūns 2014.

## Матрица тема × книга

| Тема | Apte | Whitney | Knauer | Bühler | Z-1975 | Z-1978 | Kochergina | Z-2004 | Gasūns | Talmud | Книг |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| `ablaut-grades` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `absolutive` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 9 |
| `alternation-series` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `aorist-systems` | ✓ | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `attested-vs-predicted` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `causative-grade` | ✓ | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `future-sya` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `infinitive-tum` | ✓ | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `morphological-positions` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `nasal-alternation` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `open-vs-closed-roots` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `passive-ya` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `perfect-strong-weak` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `ppp-ta-na` | ✓ | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 5 |
| `present-aya-class` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-na-class` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-nasal-infix` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-nu-class` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-reduplicating` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-root-class` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-thematic-a` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-thematic-vs-athematic` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `present-ya-class` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `quasi-roots` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-designation` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-homonymy` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-i` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-ii` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-iii` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-iv` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-variants` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `samprasarana` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `set-anit-vet` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |

## Покрытие по книгам

| Книга | Тем с якорем | Доля |
|---|---:|---:|
| Apte 1885 | 5 | 5/33 |
| Whitney 1889 | 33 | 33/33 |
| Knauer 1908 | 1 | 1/33 |
| Bühler 1923 | 1 | 1/33 |
| Zalizniak 1975 | 33 | 33/33 |
| Zalizniak 1978 | 33 | 33/33 |
| Kochergina 1998 | 19 | 19/33 |
| Zalizniak 2004 | 33 | 33/33 |
| Gasūns 2014 | 0 | 0/33 |
| Talmud 2026 | 1 | 1/33 |

## Примечания

- `whitney-root` — корневой ростер WhitneyRoots, не отдельная книга: 33 рёбер вне матрицы.
- `root:<slp1>` — голый корень без книги: 0 рёбер.
- Speyer 1886 знает тот же Type-D префикс, но в темах не используется и в десятку книг сайта не входит.

_к.ф.н. М.Ю. Гасунс_
