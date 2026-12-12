# Grammar Lab source coverage

_Created: 12-12-2026 · Last updated: 12-12-2026_

Одна нейтральная тема → десять оцифрованных грамматик: у какой книги есть якорь в каждой теме Grammar Lab. Генерируется [`scripts/grammar_lab_source_coverage.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/grammar_lab_source_coverage.py) из [`grammar_lab.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/data/grammar_lab/export/grammar_lab.json); `--check` сверяет этот файл. Не редактировать руками.

## Сводка

- Опубликованных тем: **33**; книг: **10**.
- Распределение по числу книг с якорем: 4 кн. × 11 · 5 кн. × 3 · 6 кн. × 8 · 7 кн. × 5 · 8 кн. × 5 · 9 кн. × 1.
- Тем без единого якоря из десяти: нет.
- Книги без единой темы: Gasūns 2014.

## Матрица тема × книга

| Тема | Apte | Whitney | Knauer | Bühler | Z-1975 | Z-1978 | Kochergina | Z-2004 | Gasūns | Talmud | Книг |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| `ablaut-grades` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 7 |
| `absolutive` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 9 |
| `alternation-series` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | ✓ | 5 |
| `aorist-systems` | ✓ | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 8 |
| `attested-vs-predicted` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `causative-grade` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 8 |
| `future-sya` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `infinitive-tum` | ✓ | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 8 |
| `morphological-positions` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | ✓ | 5 |
| `nasal-alternation` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `open-vs-closed-roots` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `passive-ya` | · | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 7 |
| `perfect-strong-weak` | · | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 7 |
| `ppp-ta-na` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | · | ✓ | 8 |
| `present-aya-class` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `present-na-class` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `present-nasal-infix` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `present-nu-class` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `present-reduplicating` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 7 |
| `present-root-class` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `present-thematic-a` | · | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 8 |
| `present-thematic-vs-athematic` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `present-ya-class` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | · | 6 |
| `quasi-roots` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-designation` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-homonymy` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-i` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-ii` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-iii` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-type-iv` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `root-variants` | · | ✓ | · | · | ✓ | ✓ | · | ✓ | · | · | 4 |
| `samprasarana` | · | ✓ | · | · | ✓ | ✓ | ✓ | ✓ | · | · | 5 |
| `set-anit-vet` | · | ✓ | · | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | 7 |

## Покрытие по книгам

| Книга | Тем с якорем | Доля |
|---|---:|---:|
| Apte 1885 | 5 | 5/33 |
| Whitney 1889 | 33 | 33/33 |
| Knauer 1908 | 6 | 6/33 |
| Bühler 1923 | 19 | 19/33 |
| Zalizniak 1975 | 33 | 33/33 |
| Zalizniak 1978 | 33 | 33/33 |
| Kochergina 1998 | 19 | 19/33 |
| Zalizniak 2004 | 33 | 33/33 |
| Gasūns 2014 | 0 | 0/33 |
| Talmud 2026 | 10 | 10/33 |

## Примечания

- `whitney-root` — корневой ростер WhitneyRoots, не отдельная книга: 33 рёбер вне матрицы.
- `root:<slp1>` — голый корень без книги: 0 рёбер.
- Speyer 1886 знает тот же Type-D префикс, но в темах не используется и в десятку книг сайта не входит.

_к.ф.н. М.Ю. Гасунс_
