"""mw_verify — corpus verdicts for the grammatical claims of Monier-Williams 1899 (H6058 stage 2).

Stage 1 (mw_claims) harvested the frame and fixed a seeded sample. This package runs the
pre-registered probes of every family against the pinned DCS snapshot and rules each claim on
the fact axis with the pre-registered thresholds. Layers: db.py (read access to the snapshot)
→ periods.py (text classes) → probes.py (counts and shares) → verdicts.py (the rules)
→ cli.py (one pass over the sample). Entry point: ../verify_mw_claims_dcs.py.
"""
from __future__ import annotations

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from .cli import cite_well_formed, load_sample, run  # noqa: E402

__all__ = ["cite_well_formed", "load_sample", "run"]
