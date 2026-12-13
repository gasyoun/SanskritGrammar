# Implementation — Grammar Lab anchor-loci registry, wave 2

_Created: 13-12-2026 · Last updated: 13-12-2026_

Second bounded wave over the [wave-1 registry set](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/PLAN_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY_2026H2.md).
Wave 1 made every anchor family fail-closed; this wave closes the three rows the
[architecture](https://github.com/gasyoun/SanskritGrammar/blob/main/docs/ARCHITECTURE_SANSKRITGRAMMAR_GRAMMAR_LAB_ANCHOR_REGISTRY.md)
left open (§3 rule 5 `reserved`, §5 "registry row never used — reported only", and the
plan's risk-table promise that an error names the registry and the accepted set), plus
the discovery and contract checks that keep the registry set from rotting silently.

It does not reopen the W1 plan and does not change Whitney or Zalizniak validation
semantics (architecture §6).

## S1. Registry discovery

**Touches:** `scripts/build_grammar_lab.py`.

`REGISTRY_FILES` (a hand-maintained list) is replaced by
`registry_paths(loci_dir)`: every `*_loci.yml` on disk, Zalizniak first for
deterministic precedence, then name order. A registry file added to the directory is
now loaded instead of silently ignored, and an empty directory is a named error.

## S2. Registry contract validation

**Touches:** `scripts/build_grammar_lab.py`.

`validate_registry(name, data)` checks architecture §3 per file: `schema_version` is
`MAJOR.MINOR.PATCH`, `family` is present, `works` is a non-empty mapping, each
`work_id` equals its key, `native_paragraphs` is a boolean, `source_path` exists in the
repo, `loci` is non-empty, every `order` is an integer and unique inside its work, and
`reserved` is a list of strings. The Zalizniak file keeps its frozen legacy shape and is
exempt beyond the version check.

## S3. Reserved and native ids

**Touches:** `scripts/build_grammar_lab.py`.

A registry entry now carries `ids` (registered rows), `reserved` (legal but unused,
architecture §3 rule 5) and `native` (ids a work's own apparatus accepts by
construction). `accepted_ids()` is the union the validator dispatches on. The 1978
native §§ 1–242 move from `ids` to `native`, so they stay accepted but stop counting as
registered rows. Zalizniak behaviour is unchanged (`known_zalizniak()` is still a thin
view over the union).

## S4. Drift report

**Touches:** `scripts/build_grammar_lab.py`.

`registry_drift(topics, loci)` returns, per family, the registry file, registered /
reserved / native / used counts and the unused registered ids, plus every used anchor id
with no registry. It is exposed as `--registry-report` (stable JSON, exit 0) and as a
non-fatal stderr summary in `--check` for the six non-Zalizniak families. Zalizniak's
long-lived unused rows stay visible in the full report without making every check noisy.

## S5. Error diagnostics

**Touches:** `scripts/build_grammar_lab.py`.

The unknown-locus error keeps its wave-1 prefix and adds the registry file, the accepted
id count, and up to three nearest ids (`difflib`, stdlib). Example:
`unknown dhatu locus dhatu:glava4-kross-uok-omonimya (registry dhatu_section_loci.yml;
4 accepted ids; nearest dhatu:glava4-kross-uok-omonimiya)`.

## S6. Tests

**Touches:** `tests/test_grammar_lab.py`.

15 new cases: discovery covers every file and refuses an empty directory; every
committed registry passes the contract; missing `schema_version`, missing
`source_path`, duplicate order, non-integer order and non-boolean
`native_paragraphs` are refused; two files for one family are refused; reserved ids
are legal and not drift; a reserved id with a foreign prefix is refused; drift reports
unused and unregistered ids; 1978 native sections are not drift; the error names the
file and the nearest id; the CLI report carries every family. The wave-1 negative
control now asserts the enriched message instead of exact equality.

## Decisions log

| Date | Step | Fork encountered | Default applied | Note |
|---|---|---|---|---|
| 13-12-2026 | S1 | Keep the explicit file list or discover from disk | **Discover**, Zalizniak first | A hand list silently ignores a new registry file; the directory is the single source of truth and the loader already refuses a missing family |
| 13-12-2026 | S3 | Count the 1978 native §§ as registered rows | **Separate `native` set** | Keeps accepted behaviour identical while making the unused report honest |
| 13-12-2026 | S4 | Fatal or report-only unused rows | **Report-only**, per architecture §5 | A reserved or native id is legal, so a hard error would contradict the contract |
| 13-12-2026 | S4 | Report Zalizniak drift on every `--check` | **Full report only**; `--check` summarizes the six new families | Zalizniak carries 16 long-lived unused rows; a permanent stderr line would train readers to ignore it |
| 13-12-2026 | S5 | Keep the exact wave-1 error string | **Prefix preserved, details appended** | Verification §3 matches fragments, so the contract still holds |

## Acceptance

| Row | Command | Result |
|---|---|---|
| E1 | `python scripts/build_grammar_lab.py --check` | `check ok`, exit 0 |
| E2 | `python scripts/grammar_lab_source_coverage.py --check` | `coverage report fresh`, exit 0 |
| E3 | `python -m pytest tests/test_grammar_lab.py -q` | 42 passed (27 wave-1 + 15 new) |
| E4 | `git status --porcelain` after the suite | only the intended changes — no diff under `data/grammar_lab/export/` (D7) |
| E5 | `python scripts/build_grammar_lab.py --registry-report` | every family present; `unregistered_used: []` |
| E6 | `ruff check --select=E9,F63,F7,F8 scripts/build_grammar_lab.py tests/test_grammar_lab.py` | all checks passed |

Regression controls: G1 `zalizniak-2004:sandhi` still refuses; G2 `whitney-sec:1317`
still refuses; G3 the 13 original tests pass unchanged; G4 the coverage report is
byte-identical.

## Non-goals

- No new topic anchors and no coverage change.
- No change to Whitney/Zalizniak validation semantics, bundle schema, Type-D fields or
  manifest feeds.
- No 152-FZ corpus read or export; no network at build time; no new dependency.

## Residuals

No GTD residual: the wave is agent-executable and has no human gate. A `ROADMAP_INDEX`
row is not minted for a second bounded wave of the same programme.

_Dr. Mārcis Gasūns_
