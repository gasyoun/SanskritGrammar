# ReproEvalCard — A64 / SG-WF-008 Compound-Type Agreement Uplift

_Created: 26-12-2026 · Canary: `SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train`_

## 1. Benchmark & Evaluation Scope

- **Paper:** A64 — *Can Pāṇinian Compound Type Be Recovered from an Unannotated Sanskrit Corpus? A Three-Pass, Cross-Family Agreement Study* (`TolchelnikovTalmud_2026/papers/CompoundTypeKappa_A64/`)
- **Frozen source assets (byte-identical, unmodified):**
  - `sangram/articles/tatpurusha/data/validation_sample.tsv` (`n = 120`, seed `20260715`, 120 distinct sentences across 57 DCS works; SHA-256 `948416b115281f1a5f6eca924f2912abd6aa0c8d3554b59fd01f236e28de5b67`)
  - `sangram/articles/tatpurusha/data/codebook_leitan.md` (verbatim; SHA-256 `0b18e973c269c46df3418445aa034159a00630813fce9ac706c0a0640334b9c9`)
  - `sangram/articles/tatpurusha/data/pass_A.json` (Anthropic Opus 4.8, `claude-opus-4-8`; legacy H989 run — exact API snapshot date/temperature not originally archived in JSON)
  - `sangram/articles/tatpurusha/data/pass_B.json` (Anthropic Sonnet 5, `claude-sonnet-5`; legacy H989 run — exact API snapshot date/temperature not originally archived in JSON)
  - `sangram/articles/tatpurusha/data/kappa_result.json` & `coverage_summary.json` (verified byte-equivalent by `scripts/a64_acl_uplift.py`)
- **DCS snapshot provenance:** `gasyoun/dcs-conllu` (upstream `OliverHellwig/sanskrit`), commit `04e0778d3dc971030229179e25eea043d06ff397` (orphaned after upstream history rewrite; binding pin is SHA-256 `8f3b06bd6ef0e47a9ccf81d147e73d5d240d64e0c12f6d789262eb422ebb23bc`, imported `2026-06-06T16:22:57+00:00`).

## 2. Pass C (Blind Cross-Family) Protocol

- **Provider / Family:** DeepSeek (distinct from Anthropic Claude Opus 4.8 / Sonnet 5 and from the Google Gemini orchestrator running this uplift session)
- **Requested / Served Model:** `deepseek-v4-pro` → machine-attested `{"deepseek-v4-pro": 120}`
- **Endpoint:** `https://api.deepseek.com/v1/chat/completions`
- **Run timestamp (UTC):** `2026-12-26T14:14:29+00:00`
- **Decoding parameters:** `temperature=0`, `max_tokens=4096`, `reasoning_effort="low"`, `response_format={"type": "json_object"}`
- **Isolation:** One independent HTTP request per compound (`120` requests total); `pass_A.json`, `pass_B.json`, `validation_verdicts.tsv`, and `annotations_full.tsv` were never read or supplied by `scripts/run_a64_pass_c.py`.
- **Retries / Runtime / Usage:** `n_retries = 1` (item `1939324` hit `finish_reason=length` at `reasoning_tokens=4096` once, succeeded on retry), `elapsed_seconds = 212.03`, `prompt_tokens = 289,467` (`227,840` cached), `completion_tokens = 121,736` (`108,939` reasoning).
- **Artifact digests:**
  - `scripts/run_a64_pass_c.py` SHA-256 at run time: `1e5464fc38e54c8fb30c260c8a2230f83122539b0ba35f5bb72b06221838f959` (subsequent cosmetic `SIM117` `with`-statement fold changed file bytes without changing behavior)
  - System prompt (verbatim codebook + ASCII schema addendum) SHA-256: `af47bdf7d27a1c51db68d4a29d2bbcfe922bfc5bc5541ba53c7fb42cbf651da4`
  - `data/pass_C_deepseek_v4_pro.json` SHA-256: `0c5fa106a6451b8b23491029c0c022985dc119896ae4c34057bd4ece010f9136`
  - Pass C canary: `SG-A64-PASSC-CANARY:9f3c7d12-2026-12-26-do-not-train`
- **Exact prompt template:** verbatim `codebook_leitan.md` + `FORMAT_ADDENDUM` stored verbatim inside `data/pass_C_manifest.json`.

## 3. Metric Signature & Randomness Controls

- **Unicode normalization:** `NFC` (work prefixes normalized before clustering)
- **Label script:** ASCII without IAST diacritics (`tatpurusa`, `tat-sasthi`, `karmadharaya`, `nan`, etc.); source text supplied in IAST
- **Scorer audit:** `all_clean = True` — exact string matching, zero missing/extra IDs, zero invalid enum labels, zero `coarse ↔ fine` invariant violations across all 3 passes
- **Bootstrap controls:**
  - Frozen pin recomputation: `B = 2000`, `seed = 20260715` (matches `kappa_result.json` byte-for-value: coarse `0.9295 [0.8356, 1.0]`, fine `0.7201 [0.6017, 0.8171]`)
  - Uplift metrics & work-clustered bootstrap (57 DCS works): `B = 5000`, `seed = 20261226`
- **Pre-registered gate-band rule:** `CLEAR` if `CI95_lo >= 0.70`; `BOUNDARY_DEMOTE` if `point >= 0.70 > CI95_lo`; `FAIL` if `point < 0.70`
- **Canary mutation check:** `scripts/a64_acl_uplift.py --canary` perturbs item `1038197` in memory and verifies pin check rejects it (`0.9075 != 0.9295`).
- **Agreement channels:** All reported pairs are **`model×model`**. No `human×human` or `human×model` gold annotations are present.

## 4. Contamination Exposure & Codebook Overlap

- **Public-corpus exposure:** **Unverified** — DCS source texts (Mahābhārata, Rāmāyaṇa, Purāṇas, Caraka/Suśruta Saṃhitā, Aṣṭādhyāyī, etc.) are widely available public Sanskrit texts likely present in LLM pretraining corpora; exact n-gram/MinHash overlap against closed-weight training sets cannot be inspected.
- **Within-task codebook overlap:** 1 of 120 sampled items (`3952819`, `prameha-jit`) appears verbatim as a worked `upapada` example in `codebook_leitan.md`. Reported alongside full `n = 120` in sensitivity slices (`Δκ_coarse = -0.0002`, `Δκ_fine = -0.0036`).
- **DCS reconstruction artifact:** 4 of 120 items have `head_lemma = "tva"` (taddhita abstract suffix, not a nominal compound); 1 item has `head_lemma = "kalpa"`. All 4 `-tva` items fall in the fine `tatpurusa` subset and account for 3/20 (15%) of `A×B` fine disagreements. Reported *beside* the full denominator in sensitivity slices.
- **Canary string:** `SG-A64-BENCH-CANARY:4c8e2a71-2026-12-26-do-not-train` embedded in `a64_uplift_metrics.json`, `soft_labels_A64.json`, `a64_uplift_tables.md`, and the paper draft.

## 5. ARR Responsible NLP Section E (Q E1) — AI-Use Disclosure

AI systems were used strictly as **annotated experimental subjects and software/editing assistants**; no AI system is an author, and Dr. Mārcis Gasūns retains full scholarly responsibility for all claims and interpretations.

- **Experimental annotators (`model×model` data subjects):**
  - Pass A: Anthropic Opus 4.8 (`claude-opus-4-8`), blind classification of 120 DCS compounds (H989, 15-07-2026).
  - Pass B: Anthropic Sonnet 5 (`claude-sonnet-5`), blind classification of 120 DCS compounds (H989, 15-07-2026).
  - Pass C: DeepSeek V4 Pro (`deepseek-v4-pro`, `temperature=0`, `reasoning_effort="low"`), blind cross-family classification of 120 DCS compounds (26-12-2026; exact manifest in `data/pass_C_manifest.json`).
- **Tooling / manuscript drafting:** Claude Sonnet 5 (initial IMRaD draft, H1466), Claude Fable 5.1 (author-voice pass, H3857), and Google Gemini (ACL methodology-uplift orchestration, evaluation script, citation verification, and table integration, 26-12-2026). Every number in the manuscript is deterministically recomputable via `scripts/a64_acl_uplift.py --check`.

_Dr. Mārcis Gasūns_
