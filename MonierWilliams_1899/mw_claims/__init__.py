"""mw_claims — the frame of grammatical claims in Monier-Williams 1899 (H6058 stage 1).

A dictionary article makes falsifiable statements about the language every time it labels a
word: its gender, the present class and voice of a root, the case a verb or adjective governs,
whether a word stands at the end of compounds, the period a form belongs to. This package
harvests those statements mechanically from the CDSL source, in twelve families, and reports
the count per family and a seeded sample. It emits numbers; it rules nothing — the verdicts
are stage 2 (verify_mw_claims_dcs.py).

Layers: markup.py (source, converter, articles) → gender.py (gender, verb detection)
→ families.py (patterns) → extract.py (claims of one article) → frame.py (one pass over the
source) → cli.py. Entry point: ../harvest_mw_claims.py.
"""
from __future__ import annotations

import sys

from .extract import (depth_at, extract, in_quote, key_of, quote, restrict_is_about_headword,
                      restrict_scope_window, restrict_v1_matches, sanskrit_flags)
from .frame import run_frame, sha256_of, wilson
from .markup import CONVERTER, FAMILIES, GENERATED, after_bar, from_slp1, labelled, mw_source, records
from .gender import gender_set, info_genders, parse_gender, parse_verb

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

__all__ = ["CONVERTER", "FAMILIES", "GENERATED", "after_bar", "depth_at", "extract", "from_slp1", "gender_set",
           "in_quote", "info_genders", "key_of", "labelled", "mw_source", "parse_gender", "parse_verb", "quote",
           "records", "restrict_is_about_headword", "restrict_scope_window", "restrict_v1_matches", "run_frame",
           "sanskrit_flags", "sha256_of", "wilson"]
