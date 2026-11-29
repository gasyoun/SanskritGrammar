#!/usr/bin/env python3
"""harvest_mw_claims.py — H6058 stage 1: the frame of grammatical claims in Monier-Williams.

A dictionary article makes falsifiable statements about the language every time it labels a
word: its gender, the present class and voice of a root, the case a verb or adjective
governs, whether a word stands at the end of compounds, the period a form belongs to. This
entry point reads the CDSL source of MW 1899 (SLP1 inside CDSL markup, one record per
<L>…<LEND>), extracts those statements mechanically into twelve families, and reports the
count per family. It emits numbers; it rules nothing — verdicts are stage 2
(verify_mw_claims_dcs.py). The code lives in the package mw_claims/ beside this file.

Families (one claim = one labelled statement inside one article; a statement repeated in the
same article is counted once):
  GEN      gender of a nominal article ("m.", "m. n.", "mf(ā)n."), with variant qualifiers
  CLASS    present class of a root ("cl. 4.")
  VOICE    parasmaipada / ātmanepada of a simple present ("P.", "Ā.", "rarely Ā.")
  DERIV    derived conjugation ("Caus.", "Pass.", "Desid.", "Intens.", "Denom.")
  GOV      case government ("(acc.)", "with instr.", "(gen. or loc.)", "(two acc.)", "(comp.)")
  POSITION compound position ("ifc.", "ibc.", "in comp.", "at the end of compounds")
  PERIOD   period or register attached to a form or a grammatical label ("Ved. inf.",
           "ep. also ˚te", "Ved. loc. ˚man")
  NUMBER   number restriction ("m. pl.", "n. du.", "(also pl.)")
  FEM      feminine formation ("f(ā).", "f(ī).")
  MORPH    form analysis ("instr. pl. of …", "Impv. 2. sg. of …")
  CITE     a grammatical statement carried by a rule citation with a sūtra number
           ("Pāṇ. vii, 3, 74"); a bare authority as attestation ("Nir. v, 21") is a text
           citation and is not harvested
  RESTRICT absolute restriction of a word to a grammatical environment ("only in pr. p.",
           "always preceded by ha", "occurs only in du.")

Usage:
  python harvest_mw_claims.py                       # counts to stdout
  python harvest_mw_claims.py --counts data/mw_claim_frame_counts.json
  python harvest_mw_claims.py --alloc data/mw_sample_alloc.json \
         --sample data/mw_claim_sample.jsonl [--seed 6058]
  python harvest_mw_claims.py --frame /tmp/frame.jsonl    # full frame (not committed)
  python harvest_mw_claims.py --examples 10              # random examples per family

Source (read-only): MW  ~/Documents/GitHub/csl-orig/v02/mw/mw.txt   (env MW_TXT)
SLP1 → IAST goes through the canonical CDSL converter sanskrit_util.from_slp1
(../../sanskrit-util/py; env SANSKRIT_UTIL_PY), else the declared dependency
indic-transliteration; the two are cross-checked in tests/test_harvest_mw_claims.py.

Model: GLM-5.4 (glm-5.4), 29-11-2026 (H6058).
"""
import sys

from mw_claims.cli import main

if __name__ == "__main__":
    sys.exit(main())
