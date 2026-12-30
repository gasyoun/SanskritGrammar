### Added
- **Тест на pre-push гейт «правдоподобия main» + закрытый пересчёт H7967 (30-12-2026, DeepSeek V4.1 Flash `deepseek-v4.1-flash`).** Новый `tests/test_pre_push_main_line_gate.py` пиннит гейт (7) из `.githooks/pre-push` (`scripts/pre_push_main_line_gate.py`, вендорен в #1316): собственный `--selftest` чекера, наличие файла по ссылке из хука, ЖИВУЮ проводку через настоящий хук (`core.hooksPath`) — чистый fast-forward push в `main` проходит и пишет `logs/main_line_witness.json`, а force-rewrite `main` отбивается гейтом. Пересчёт H7967 (просрочен ≤17-11): открытых `chore/ledger-refresh` PR — 0, новых датированных PR после раскатки 17-11 — 0, все 15 rolling-PR #1187→#1339 слиты (последний — авто-мердж бота 29-12 11:01Z); три базовых датированных PR #1169/#1171/#1172 закрыты — цель (≤1 открытый rolling PR, 0 новых датированных) достигнута.

### Fixed
- **Поправка к премиссе прохода:** main-line гейт НЕ отсутствовал — `scripts/pre_push_main_line_gate.py` приземлён в #1316 (md5 блоба `cb8d3a2a…`), хук не печатает `WARNING main-line gate SKIPPED`. Реальным пробелом было отсутствие теста на проводку — закрыто этим PR.

### Verification
- `python scripts/pre_push_main_line_gate.py --selftest` → `selftest: OK`, exit 0.
- `python -m pytest tests/test_pre_push_main_line_gate.py -q` → 4 passed (локально, Windows, Git Bash; хук исполняется через sh).
- `python tools/test_manifest_gate.py --check` → `OK  82 test module(s), all registered`.
- H7967: `gh pr list --state all --search "chore/ledger-refresh in:title" --limit 200` → 15 PR с head `chore/ledger-refresh` после 18-11: 15 MERGED, 0 OPEN; `gh pr list --state open` → #1334/#1330 (не ledger); `git ls-remote --heads origin 'refs/heads/chore/ledger-refresh*'` → rolling + 6 старых датированных 20261105..20261110 (вне скоупа, только отчёт); `gh run list --workflow=consolidation-ledger-nightly.yml` → 12/12 success, 18–29-12.

### Risks
- Тест проводки копирует `tools/_msk.py` и `tools/pyfloor.py` в фикстуру-клон; при переезде этих модулей тест упадёт громко (это и есть цель — пиннинг, не тишина). В CI (ubuntu-latest) `sh` есть; на боксе без POSIX-шелла тест честно скипается по `shutil.which("sh")`.

### Files
- `tests/test_pre_push_main_line_gate.py` — новый тест (4 функции)
- `.test-manifest.json` — +1 строка (`tests/test_pre_push_main_line_gate.py`)
- `.ai_state.md` — дата 30-12-2026, дневниковая запись, H7967 закрыт с числами

_H7967 recount + main-line gate test · DeepSeek V4.1 Flash (`deepseek-v4.1-flash`) · 30-12-2026_
