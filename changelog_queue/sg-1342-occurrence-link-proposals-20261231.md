### Added
- **#1342 PR4 — 24 предложения-кандидата occurrence→MW entry + 10 native-мишеней (31-12-2026, DeepSeek Flash (`deepseek-flash`) via DeepSeek Harness).** `LessonConcordance/occurrence_links/proposals/`: `mw_root_targets.tsv` (10 лемм → корень MW: `mw_L`, `<pc>`, `<h>`, форма-свидетель, HB-claim, formation/exception), `proposal_links.tsv` (24 строки по `sample_ids.tsv`), `proposal_summary.json` (24 / 9 различных MW L; 12 causative + 12 root; 22 formation, 2 exception), README. `scripts/build_occurrence_link_proposals.py --check` в CI + `--native` сверка блока csl-orig; `tests/test_occurrence_link_proposals.py`. **Всё `status=candidate`, `verifier=UNKNOWN`, confirmed=0** — не приёмка: `links.tsv` не менялся, coverage по-прежнему exact_articles 0 / confirmed_links 0 / full_routes 0. Мишени: kāray 54148 (h1, HB-142), darśay 95263 (h1, HB-140), sthāpay 255316 (h1, HB-136), śrāvay 223393 (h1, HB-142), pūray 128909 (unnumbered, HB-142, exception), dā 91212 (h1, HB-235), gam 63409 (h1, HB-236), dṛś 95263 (h1, HB-237), bhū 151456 (h1, HB-238), grah 68591 (unnumbered, HB-240). Native MW sha256 e4641dc4…: `<L>/<pc>/<k1>/<h>/<info verb>/Caus.` и форма-свидетель проходят; без клона native SKIP (как H8814). Смысл/полное правило не размечены; два слепых разметчика впереди.

### Verification
- `python3 scripts/build_occurrence_link_proposals.py --check` PASS; `--check --native …/csl-orig/v02/mw/mw.txt` → native OK: 10 targets verified.
- `python3 -m pytest tests/test_occurrence_link_proposals.py` (7 тестов) + регресс PR1–PR3: см. CI; `test_manifest_gate` — 86 modules; `git diff --check` clean.
- H8814 не тронут; `audit_occurrence_links.py --check`, `select_occurrence_sample.py --check`, `occurrence_compare_mde.py` — PASS.

### Files
- `LessonConcordance/occurrence_links/proposals/{mw_root_targets.tsv,proposal_links.tsv,proposal_summary.json,README.md}`
- `scripts/build_occurrence_link_proposals.py`, `tests/test_occurrence_link_proposals.py`
- `.github/workflows/ci.yml`, `.test-manifest.json`, `LessonConcordance/occurrence_links/README.md`

_DeepSeek Flash (`deepseek-flash`) · 31-12-2026_
