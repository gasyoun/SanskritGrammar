### Added
- **#1342 PR2 — замороженная выборка 24 вхождений (XVIII 12 + XXX 12), 5 XXX-лемм и журнал исключений (31-12-2026, DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness).** `LessonConcordance/occurrence_links/sampling/`: `PREREGISTRATION.md`, `sample_ids.tsv` (24 ID), `exclusions.tsv` (56), `sampling_summary.json`; генератор `scripts/select_occurrence_sample.py --check` в CI; `tests/test_occurrence_sample.py` (9 тестов). Правило до разметки: леммы в порядке `lemmas_selected.tsv`, внутри леммы `(work, natural locus, position, candidate_id)`, по одному вхождению на лемму за проход, квота 12; выборка не заменяется после фиксации; контроли H8814 вне 24. В `lemmas_selected.tsv` добавлены 5 лемм XXX с HB-обоснованием (dā→HB-235, gam→HB-236, dṛś→HB-237, bhū→HB-238, grah→HB-240, `feature=verbform=Inf` — фильтр DCS по морфологии, не по суффиксу); `build_corpus_layer.py candidates --book buhler --limit 8` перегенерировал `example_candidates.tsv` (+40 строк XXX, прежние строки побайтно те же). После PR2: 264 кандидата, 156 уникальных токенов, 260 eligible (152 уникальных), confirmed_links 0, full_routes 0. Исключения: 1 control_repeat, 1 invalid_locus, 54 not_selected_quota; дубликатов 0. Полный пилот не закрыт.

### Verification
- `python3 scripts/audit_occurrence_links.py --check` → PASS; `python3 scripts/select_occurrence_sample.py --check` → PASS; `python3 tools/test_manifest_gate.py --check` → 84 modules.
- `python3 -m pytest tests/test_occurrence_links.py tests/test_occurrence_sample.py tests/test_occurrence_roundtrip.py tests/test_concordance_export.py` → 36 passed, 1 skipped.
- `python3 scripts/check_occurrence_roundtrip.py --native ../csl-orig/v02/mw/mw.txt` → OK: 2 selected occurrences checked; `build_russian_concordance.py --check` → PASS; `git diff --check` clean.
- Внешние входы (SHA-256, в теле PR 2): VisualDCS dcs_full.sqlite 2ba0159e…, kosha lemma_frequency.tsv c07f6a02…, SanskritRussian lemma_glossary.tsv eb0ca16e….

### Files
- `LessonConcordance/occurrence_links/sampling/*` — пре-регистрация, 24 ID, 56 исключений, сводка
- `scripts/select_occurrence_sample.py`, `tests/test_occurrence_sample.py`
- `BuhlerLeitfaden_1923/corpus_layer/lemmas_selected.tsv`, `.../example_candidates.tsv`, regenerated `occurrence_links/{candidates.tsv,coverage.tsv,inputs.json,summary.json}`
- `.github/workflows/ci.yml`, `.test-manifest.json`, `LessonConcordance/occurrence_links/README.md`

_DeepSeek Flash (`deepseek-flash`) · 31-12-2026_
