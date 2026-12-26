#!/usr/bin/env python3
"""build_mw_claims.py — H6058 stage 2: the register and the report of the MW audit, generated
from the verdict table (data/mw_claim_stats.json) and the sample it was computed on.

Writes, never hand-edited:
  MonierWilliams_1899/claims.yml                              the register (the programme's schema)
  MonierWilliams_1899/REPORT_MW_GRAMMAR_CLAIMS_AUDIT_2026.md  the report with the shares, CIs and examples

Usage:
  python build_mw_claims.py            # write both
  python build_mw_claims.py --check    # exit 0 iff both files are what the script would write

Model: GLM-5.4 (glm-5.4), 29-11-2026 (H6058).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mw_register import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
