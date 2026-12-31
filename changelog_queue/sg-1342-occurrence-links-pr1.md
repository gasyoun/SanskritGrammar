### Added
- **#1342 PR1 — контракт `occurrence_links`: 224 кандидата, 48-урочный coverage, H8814-контроли только по ID (31-12-2026, DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness).** Новый слой `LessonConcordance/occurrence_links/`: `schema.json`, `candidates.tsv` (224 строки из committed corpus layer), `links.tsv` (два control-контроля H8814, pilot-строк нет), `coverage.tsv` (48 уроков), `summary.json`, `inputs.json` (SHA-256 входов). Генератор/аудит `scripts/audit_occurrence_links.py --check` в CI; 15 тестов `tests/test_occurrence_links.py`; `.test-manifest.json` регистрирует. `candidate_id` — sha256 от (lesson, lemma_slp1, token, locus), не строка. `basis` подтверждённой связи обязан нести form- и anchor-свидетельство плюс homonym для MW L; topic/frequency одни отклоняются; неверный омоним, смена source_sha256, дубль ID — отклоняются; одинаковые токены в разных локусах остаются разными. H8814 (2 selected entries / 2 occurrences) не тронут и не ослаблен. Снимок: 224 кандидата, 147 уникальных токенов, 220 eligible (143), 0 confirmed links, 0 full routes, 2 control-ссылки; 1 control_repeat + 3 invalid_locus (None) исключены; XXX 0/0/0. Полный пилот не закрыт.

### Verification
- `python3 scripts/audit_occurrence_links.py --check` → PASS (in sync), H8814 control OK: 2 selected entries, 2 occurrences.
- `python3 -m pytest -q tests/test_occurrence_links.py tests/test_occurrence_roundtrip.py tests/test_concordance_export.py` → 27 passed, 1 skipped.
- `python3 scripts/check_occurrence_roundtrip.py --native ../csl-orig/v02/mw/mw.txt` → OK: 2 selected occurrences checked.
- `python3 scripts/build_russian_concordance.py --check` → PASS (in sync); `git diff --check` → clean; test-manifest gate → OK 83 modules.
- Pre-existing on the base (not caused here): Systema `grammar_concordance.json` export drift; local `test_verify_mw_claims_dcs` WhitneyRoots-clone byte diff (CI has no clone → skipped).

### Files
- `LessonConcordance/occurrence_links/{README.md,schema.json,candidates.tsv,links.tsv,coverage.tsv,summary.json,inputs.json}` — новый слой
- `scripts/audit_occurrence_links.py`, `tests/test_occurrence_links.py` — генератор/аудит и тесты
- `.github/workflows/ci.yml`, `.test-manifest.json`, `.token-gate-ignore` — CI-шаг, регистрация теста, исключение 224-строчной data-таблицы из гейта размера

_DeepSeek Flash (`deepseek-flash`) · 31-12-2026_
