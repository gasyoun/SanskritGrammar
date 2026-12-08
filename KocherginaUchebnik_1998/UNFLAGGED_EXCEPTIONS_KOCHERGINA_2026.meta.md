# Metadoc — UNFLAGGED_EXCEPTIONS_KOCHERGINA_2026.md

_Created: 09-12-2026 · Last updated: 09-12-2026_

Companion record for
[`UNFLAGGED_EXCEPTIONS_KOCHERGINA_2026.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/KocherginaUchebnik_1998/UNFLAGGED_EXCEPTIONS_KOCHERGINA_2026.md).

## Purpose & audience

Methodichka slice (ii) (grill v2, Q5+Q8): harvests exceptions that Kochergina
presents as ordinary cases. Two questions: does the corpus confirm the 11
«Заметьте» notes, and where does a rule with no marker fail the corpus? Audience:
methodichka authors, the exercise-parse playbook's corpus-probe step (Q4), and anyone
deciding what deserves an overlay badge or a print-companion comment. Russian,
scholarly register.

## Provenance

- Created 09-12-2026 under **H7826** (SubQ Savant 1.4 Free,
  `opencode-go/subq-savant-1.4-free`), continued from the WIP on
  `salvage/SanskritGrammar-h7826-drain`: the probe script and a draft stats JSON
  were rescued from that branch, then the stats were re-run against a live DCS
  snapshot and the script gained a `--sqlite` mode (the CSV DCS-2021 mode stays).

## Data & tooling backing the claims

- DCS source for the numbers: local sqlite snapshot of
  [dcs-conllu](https://github.com/gasyoun/dcs-conllu) @ `04e0778` (DCS data by
  Oliver Hellwig, CC BY), imported 2026-06-06; 270 texts, 5 688 416 tokens,
  4 233 747 sandhied surface tokens. The DCS-2021 CSV layout is still supported via
  `DCS_2021_DIR` (same slice as `claims.yml` / `GRADATION_METALANGUAGE_KOCHERGINA.md`).
- Textbook source: `Kochergina_unicode.mdx` (15 760 lines); every candidate carries its
  line.
- Probe: `unflagged_exceptions_probe.py` → `unflagged_exceptions_stats.json`
  (`TOKEN_PROBES` on the sandhied surface, `FORM_PROBES` on type tables where the
  snapshot allows).

## Key numbers (what a future session should not re-derive)

- ("corpus", "4 233 747 surface tokens; 5 688 416 tokens in the snapshot; ḷ 1, ḹ 0"),
- ("Заметьте", "11 notes: 5 confirmed, 3 over-cautious, 3 partial"),
- ("candidates", "12 rows: 8 «исключение без пометы», 4 «рядовое»"),
- ("hk16", "masculine ī/ū attested: sakhī 350, ahī 158, sudhī 155, rathī 138, senānī 69, prāśū 7"),
- ("hk108", "no-guṇa future ordinary: likhiṣy- 29, jīviṣy- 24; guṇa control lekhiṣy- 1; ukṣiṣy- 0"),
- ("hk31", "final clusters: ūrk 7, suhārd 5, control bhavan 216 (Whitney §150 «in general»)"),
- ("hk14", "masculine ā-stems: pathā/panthā 340, mahā 121, gopā 89"),
- ("hk174", "kurvantī 44 (11 types) vs kurvatī 30 (42 types), gacchantī 37"),
- ("precative", "deyās- 1, stheyās- 0 beside marked pīyās- 0, pāyās- 1; 577 precative tokens corpus-wide"),
- ("cross-table", "11 of the 26 claims DISAGREE rows enter the dossier; 15 are out of scope with a reason"),

## Verdicts (one line each)

- Keep the «Заметьте» notes as the marked control group: they are honest for rare forms,
  over-cautious for ordinary ones (jaghān 465, dīvyá- 78 / śiṣyá- 916), and incomplete
  for precative examples.
- The strongest unflagged exceptions are universality claims with ordinary counter-classes
  (HK-16, HK-14, HK-108, HK-174) and absolute phonotactics with rare residue (HK-31).
- Probes are lower bounds (open stem regexes) and homonym-noisy (vāyus «ветер»); type-coded
  aorist/perfect probes are skipped on the sqlite snapshot, never guessed.

## Related

- `TOPIC_ORDER_FREQUENCY_KOCHERGINA_2026.md` — sibling slice (i)
- `claims.yml` → `CLAIMS_VERIFIED.md` — per-claim two-axis register
- `WHITNEY_CONCORDANCE_SANGRAM_KOCHERGINA_2026.md` — the 26 DISAGREE rows
- `PLAYBOOK_KOCHERGINA_EXERCISE_PARSE_2026-11-07.md` §6 — the DCS heuristic this dossier informs
