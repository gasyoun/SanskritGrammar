# Implementation — Grammar Lab anchor-loci registry, wave 1

_Created: 12-12-2026 · Last updated: 12-12-2026_

Executes the [plan](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.md)
against the [architecture](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ARCHITECTURE_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md).
Base: `origin/main` `858158d`. One PR, one landing unit.

## S0. Census (done, snapshot 12-12-2026)

Command:

```bash
python3 - <<'EOF'
import yaml, glob, collections
c = collections.Counter(); by = collections.defaultdict(set)
for p in glob.glob('data/grammar_lab/topics/*.yml'):
    d = yaml.safe_load(open(p))
    for s in d['sources']:
        c[s['anchor_type']] += 1; by[s['anchor_type']].add(s['anchor_id'])
for k, v in c.most_common():
    print(k, v, len(by[k]))
EOF
```

| Family | Edges | Distinct ids | Registry in wave 1 |
|---|---:|---:|---|
| `whitney-sec` | 45 | 29 | no — regex + § range already enforced |
| `zalizniak-1978-sec` | 41 | 29 | no — existing registry |
| `zalizniak-1975` | 38 | 19 | no — existing registry |
| `zalizniak-2004` | 34 | 6 | no — existing registry |
| `whitney-root` | 34 | 14 | no — numeric check already enforced |
| `kochergina-lesson` | 21 | 11 | **yes** |
| `buhler-topic` | 20 | 20 | **yes** |
| `dhatu` | 10 | 4 | **yes** |
| `talmud` | 10 | 1 | **yes** |
| `knauer-fraza` | 6 | 6 | **yes** |
| `apte` | 5 | 5 | **yes** |

Total wave-1 registrations: **47 ids in 6 families**.

## S1. Registry files

Create under `data/grammar_lab/loci/`, each in the contract of the architecture §3.
The ids below are copied verbatim from the census, not re-derived.

### `kochergina_lesson_loci.yml`

`kochergina-lesson:XIII`, `XV`, `XVI`, `XVIII`, `XXI`, `XXIII`, `XXIV`, `XXV`,
`XXXV`, `XXXVII`, `XXXVIII` — source
[`KocherginaUchebnik_1998/`](https://github.com/gasyoun/SanskritGrammar/tree/main/KocherginaUchebnik_1998),
`native_paragraphs: false` (tails are the printed lesson numbers), prefix
`kochergina-lesson`.

### `buhler_topic_loci.yml`

`buhler-topic:I.present-class-i`, `II.guna-ladder`, `V.present-class-iv`,
`VII.present-class-x`, `X.passive`, `XLI.class-iii-reduplication-rules`,
`XLII.class-vii-nasal-infix`, `XLIII.perfect-strong-weak-guna`,
`XLIV.future-simple-sya`, `XLV.aorist-root-first`, `XVIII.causative`,
`XXIX.absolutivum-tvaa`, `XXIX.absolutivum-ya`, `XXVII.ppp-ta-na`,
`XXX.infinitive-i-insertion`, `XXX.infinitive-tum`,
`XXXV.athematic-strong-weak`, `XXXV.class-v-nonu`,
`XXXVII.class-ii-suffixless-guna`, `XXXVII.class-ix-nin-insertion` — source
[`BuhlerLeitfaden_1923/`](https://github.com/gasyoun/SanskritGrammar/tree/main/BuhlerLeitfaden_1923),
`native_paragraphs: false`, prefix `buhler-topic`.

### `dhatu_section_loci.yml`

`dhatu:gasuns-dhatu-phd-text2`, `dhatu:glava4-kross-uok-omonimiya`,
`dhatu:glava5-dhatupatha-panini`, `dhatu:glava7-ukazatel-zaliznyaka` — source
[`GasunsDhatu_2014/`](https://github.com/gasyoun/SanskritGrammar/tree/main/GasunsDhatu_2014),
`native_paragraphs: false`, prefix `dhatu`, note: Docusaurus doc id (numeric prefix
stripped, `_` → `-`), the rule fixed by the canonical
`dhatu:glava7-ukazatel-zaliznyaka`.

### `talmud_asset_loci.yml`

`talmud:talmud-2-1-6` — source
[`TolchelnikovTalmud_2026/`](https://github.com/gasyoun/SanskritGrammar/tree/main/TolchelnikovTalmud_2026),
`native_paragraphs: false`, prefix `talmud`, note: asset slug (kebab, no extension).

### `knauer_fraza_loci.yml`

`knauer-fraza:Nr.1`, `Nr.2`, `Nr.6`, `Nr.15`, `Nr.16`, `Nr.19` — source
[`KnauerFrazy_1908/`](https://github.com/gasyoun/SanskritGrammar/tree/main/KnauerFrazy_1908),
`native_paragraphs: false`, prefix `knauer-fraza`, note: the work's own `Nr. n`
heading, copied with its dot.

### `apte_section_loci.yml`

`apte:42-44`, `115`, `158-162`, `172-175`, `206` — source
[`ApteSyntax_1885/`](https://github.com/gasyoun/SanskritGrammar/tree/main/ApteSyntax_1885),
`native_paragraphs: true`, prefix `apte`, note: printed § or § range.

## S2. Loader

In [`scripts/build_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_grammar_lab.py):

1. Replace the single `LOCI` constant with `LOCI_DIR = LAB / "loci"` and keep
   `zalizniak_section_loci.yml` as the first entry of an ordered `REGISTRY_FILES` list.
2. `load_loci()` returns `{family: {"works": {...}, "ids": set()}}`; a `family` field
   that disagrees with the file's anchor type is an error.
3. Keep `known_zalizniak()` as a thin view over the merged result so existing call sites
   and tests do not change.

## S3. Validator

In `lint_edge()` add one branch after the Zalizniak branches:

```python
elif at in FAMILY_REGISTRIES:
    if aid not in FAMILY_REGISTRIES[at]:
        errs.append(f"{topic_id}: unknown {at} locus {aid}")
```

`FAMILY_REGISTRIES` is built once from the loader. No other branch changes.

## S4. Tests

In [`tests/test_grammar_lab.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/tests/test_grammar_lab.py):

| Test | Assertion |
|---|---|
| `test_family_registries_resolve` | every anchor id in the committed bundle resolves (parametrized over the 6 families) |
| `test_family_registry_rejects_unknown` | for each family, `lint_edge` on `<family>:not-a-real-locus` returns exactly one error naming the id |
| `test_registry_ids_unique` | no id appears in two registries |
| `test_registry_family_matches_prefix` | every id starts with `<family>:` |

## S5. Commands and exit criteria

```bash
python scripts/build_grammar_lab.py            # rebuild is a no-op for the bundle
python scripts/build_grammar_lab.py --check    # check ok
python scripts/grammar_lab_source_coverage.py --check
python -m pytest tests/test_grammar_lab.py -q
```

Done when: all four commands are green, `git diff --stat` touches no file under
`data/grammar_lab/export/`, and the negative test fails on a mutated tail for each of the
six families.

## Rollback

Revert the branch. No generated artifact and no consumer state is mutated, so rollback is
the plain revert with no rebuild.

_Dr. Mārcis Gasūns_
