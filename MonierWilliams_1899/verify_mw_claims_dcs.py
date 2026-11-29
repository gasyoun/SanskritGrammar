#!/usr/bin/env python3
"""verify_mw_claims_dcs.py — H6058 stage 2: corpus verdicts for the grammatical claims of MW.

Runs the pre-registered probes (data/mw_preregistration.json — written and committed before
any probe ran) on the seeded sample of stage 1 (data/mw_claim_sample.jsonl) against the pinned
DCS snapshot (the C3 pin 04e0778 of the Sangram corpus-evidence contract, read through the
VisualDCS SQLite master) and writes data/mw_claim_stats.json: per claim its evidence, its
verdict on the fact axis (TRUE | OVERSTATED | FALSE | UNTESTABLE) and the numbers it rests on,
plus the shares per family with Wilson intervals and the frame-weighted overall share.

Families and what the corpus is asked:
  GEN       gender shares over the lemma's gender-marked tokens
  NUMBER    number shares over the lemma's tokens
  VOICE     active vs middle endings over the lemma's classified finite tokens
  CLASS     the present classes the DCS lemma table lists (a cross-lexicon agreement)
  DERIV     Pass. tokens, a class-10 entry or a -aya- stem for Caus., DCS tags for the rest
  GOV       case shares over the argument-like dependents in the 74 texts with syntax trees
  POSITION  compound-internal / final member / free over the lemma's case-bearing tokens
  PERIOD    tokens of the described kind per text class (veda · sutra · epic · purāṇa · classical)
  FEM       the feminine lemma in -ā / -ī and its tokens
  MORPH     the DCS analysis of tokens with the headword's form
  CITE      nothing: a rule citation is not a corpus question (UNTESTABLE by pre-registration)
  RESTRICT  the restricted category where the corpus has it (number, participle, compound, neighbour)

Usage:
  python verify_mw_claims_dcs.py            # recompute and write data/mw_claim_stats.json
  python verify_mw_claims_dcs.py --check    # recompute; exit 0 iff identical to the committed table

The snapshot is opened read-only and immutable; no fuzzy lemma matching is done anywhere.
Model: GLM-5.4 (glm-5.4), 29-11-2026 (H6058).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mw_verify.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
