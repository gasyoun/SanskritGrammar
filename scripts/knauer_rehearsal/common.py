"""Shared plumbing for the Knauer B1–B4 rehearsal (H8797)."""

from __future__ import annotations

import hashlib
import importlib.util
import re
import subprocess
from pathlib import Path
from types import ModuleType

REPO = Path(__file__).resolve().parents[2]

WORK_DIR = "KnauerFrazy_1908"
BASELINE = Path("docs/architecture/baseline/h1912_b0_invariants.json")
WORK_CONTRACT = Path("content/works/knauer-frazy-1908/work.yml")
PIPELINE_CONTRACT = Path("pipelines/knauer-frazy-1908.yml")
GENERATOR = Path("packages/sg_tooling/src/sg_tooling/generators/knauer.py")
GENERATED = (
    f"{WORK_DIR}/ERRATA.mdx",
    f"{WORK_DIR}/ERRATA_PRINT_SHEET.html",
    f"{WORK_DIR}/PARSE_AUDIT.md",
)
# Every generated output stamps the generation date in one of these forms. Any
# other date-shaped byte is content, never normalised away.
DATE_TOKEN = re.compile(
    r"(?:_Generated: |_Auto-generated[^\n]*? on |Лист сгенерирован )\d{2}-\d{2}-\d{4}"
)

# Files this rehearsal itself introduces. The B0 freezer counts every repo file
# mentioning "knauer" outside the work directory, so its own audit trail shows up
# as a consumer-count drift; naming them keeps that an artefact, not a finding.
REHEARSAL_FILES = (
    "content/works/knauer-frazy-1908/work.yml",
    "pipelines/knauer-frazy-1908.yml",
    "packages/sg_tooling/src/sg_tooling/generators/knauer.py",
    "scripts/knauer_b1_b4_rehearsal.py",
)

PASS, FAIL, INCONCLUSIVE = "PASS", "FAIL", "INCONCLUSIVE"


# --------------------------------------------------------------------- plumbing --


class Ledger:
    """Ordered gate results: one row per check, three-valued verdict."""

    def __init__(self) -> None:
        self.rows: list[dict] = []

    def add(self, gate: str, check: str, verdict: str, detail: str) -> None:
        self.rows.append({"gate": gate, "check": check, "verdict": verdict, "detail": detail})

    def gate_verdict(self, gate: str) -> str:
        verdicts = [r["verdict"] for r in self.rows if r["gate"] == gate]
        if not verdicts:
            return INCONCLUSIVE
        if FAIL in verdicts:
            return FAIL
        if INCONCLUSIVE in verdicts:
            return INCONCLUSIVE
        return PASS

    def overall(self) -> str:
        gates = {r["gate"] for r in self.rows}
        verdicts = [self.gate_verdict(g) for g in sorted(gates)]
        if FAIL in verdicts:
            return FAIL
        if INCONCLUSIVE in verdicts:
            return INCONCLUSIVE
        return PASS


TIMING: dict[str, float] = {}


def git(*args: str, check: bool = True) -> str:
    proc = subprocess.run(
        ["git", *args], cwd=REPO, capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()}")
    return proc.stdout

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())

def sha256_lf(path: Path) -> str:
    return sha256_bytes(path.read_bytes().replace(b"\r\n", b"\n"))

def normalize_dates(text: str) -> str:
    """Collapse the generated-date token so a cross-day comparison is meaningful."""
    return DATE_TOKEN.sub(lambda m: m.group(0).split(" ")[0] + " <DATE>", text)

def head_blob(rel: str, ref: str = "HEAD") -> bytes:
    proc = subprocess.run(
        ["git", "show", f"{ref}:{rel}"], cwd=REPO, capture_output=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git show {ref}:{rel} failed: {proc.stderr.decode('utf-8', 'replace')}")
    return proc.stdout

def load_module(path: Path, name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
