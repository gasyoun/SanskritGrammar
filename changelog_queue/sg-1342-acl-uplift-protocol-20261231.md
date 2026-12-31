### Added
- **#1342 PR3 — acl-uplift протокол 1: поиск по заголовку vs выбор статьи по разбору и контексту (31-12-2026, DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness).** `LessonConcordance/occurrence_links/ACL_UPLIFT_PROTOCOL_2026-12-31.md` — пре-регистрированный дизайн (статус **design only, NOT_RUN**): парное внутри-вхождение A/B на одной выборке; пилот 24 и H8814-контроли **вне** итоговой оценки, итог — на отложенных текстах; страты по произведению и производной цитате; исходы article/sense/rule accuracy, fail rate, verified-route completeness, agreement до арбитража, editor time; Wilson 95% ДИ, точный McNemar, bootstrap-ДИ, кластерные SE по произведению, MDE/power, ASO/multi-prompt для модельного B; два слепых разметчика разных семей + арбитр (human×human NOT_RUN, если людей нет). Порог решения: lower bound 95% ДИ разности > 0 и McNemar p < .05. `scripts/occurrence_compare_mde.py` — дизайн-таблица мощности (при N=96, q=.20: MDE ≈14 п.п.; при N=192 ≈10; N=96 q=.10/.20/.30 = 10/14/17); `tests/test_occurrence_compare_protocol.py` (3 теста, исправленная проверка). Никаких результатов опыта не заявляется.

### Verification
- `python3 scripts/occurrence_compare_mde.py` — детерминированная таблица MDE (design-only, без чтения исходов).
- `python3 -m pytest tests/test_occurrence_compare_protocol.py` → 3 passed; `python3 tools/test_manifest_gate.py --check` → 85 modules; `git diff --check` clean.
- Регресс PR1/PR2: `audit_occurrence_links.py --check`, `select_occurrence_sample.py --check` — PASS.

### Files
- `LessonConcordance/occurrence_links/ACL_UPLIFT_PROTOCOL_2026-12-31.md`
- `scripts/occurrence_compare_mde.py`, `tests/test_occurrence_compare_protocol.py`
- `LessonConcordance/occurrence_links/README.md`, `.test-manifest.json`

_DeepSeek Flash (`deepseek-flash`) · 31-12-2026_
