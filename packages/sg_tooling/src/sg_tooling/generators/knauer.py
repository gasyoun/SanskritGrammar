"""KnauerFrazy_1908 — registered pipeline generator (Slice B2, staging).

The pre-cutover generation path for this work was three repo scripts run by
hand: ``scripts/build_errata.py <Book>``, ``scripts/build_errata_print_sheet.py
<Book>`` and ``KnauerFrazy_1908/build_parse_audit.py``. Slice B2 moves the
*work's* generation behind the Slice-A extension points, so
``sg pipeline run knauer-frazy-1908`` becomes the one executable path.

Staging scope (H8797, stated rather than implied)
-------------------------------------------------
This module owns the command names and the I/O boundary; the renderers
themselves still live in the repo scripts and are loaded by path. That is a
deliberate staging decision, not an oversight: byte identity of the three
outputs then holds *by construction* (same code, same call order) instead of
being asserted against a rewritten copy that could drift. The full extraction
(moving ``load_book``/``assign_tiers``/``render_book``/``render_sheet`` into
``sg_tooling`` and deleting the script entry points) is the remaining B2 work
and stays with the work's own cutover authorization.

Layer contract (architecture section 5.2): this is not the domain layer —
filesystem access is expected here. Nothing scholarly is re-implemented in this
module: every byte of output comes from the legacy renderer.

Determinism contract: the three outputs embed a generated-date token
(``_Generated: DD-MM-YYYY``), so a same-day double run is byte identical and a
cross-day run may differ ONLY in that token. ``scripts/knauer_b1_b4_rehearsal.py``
owns the proof; the generators themselves add no wall-clock bytes of their own.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

from sg_tooling.contracts.validate import repo_root
from sg_tooling.generators import register

__all__ = [
    "BOOK_DIR",
    "COMMANDS",
    "errata",
    "errata_print_sheet",
    "parse_audit",
]

BOOK_DIR = "KnauerFrazy_1908"

#: Registered command names, in manifest order — the rehearsal cross-checks this
#: against pipelines/knauer-frazy-1908.yml so a step and a generator cannot drift.
COMMANDS = (
    "knauer.errata",
    "knauer.errata_print_sheet",
    "knauer.parse_audit",
)


def _load_legacy(path: Path, name: str) -> ModuleType:
    """Import a repo script by path.

    The legacy renderers import their own siblings (``build_errata.py`` does
    ``from blob_links import absolutize``), so the script's directory is put on
    ``sys.path`` for the duration of the import only — sg_tooling gains no
    permanent path pollution from this.
    """
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:  # pragma: no cover - defensive
        raise RuntimeError(f"cannot load legacy renderer {path}")
    module = importlib.util.module_from_spec(spec)
    script_dir = str(path.parent)
    sys.path.insert(0, script_dir)
    try:
        spec.loader.exec_module(module)
    finally:
        try:
            sys.path.remove(script_dir)
        except ValueError:  # pragma: no cover - defensive
            pass
    return module


def _root(step=None, context=None) -> Path:
    """Repo root, honoring an explicit ``root`` in the step payload (tests)."""
    if isinstance(step, dict) and step.get("root"):
        return Path(step["root"]).resolve()
    return repo_root()


def errata(step=None, context=None) -> dict:
    """``KnauerFrazy_1908/ERRATA.mdx`` from the hand-edited ``errata.yml``."""
    root = _root(step, context)
    legacy = _load_legacy(root / "scripts" / "build_errata.py", "sg_legacy_build_errata")
    work_dir = root / BOOK_DIR
    work, entries = legacy.load_book(work_dir / "errata.yml")
    legacy.assign_tiers(entries, BOOK_DIR)
    versions = {
        **legacy.changelog_versions(root / "CHANGELOG.md"),
        **legacy.changelog_versions(work_dir / "CHANGELOG.md"),
    }
    md, n, openc, fixed = legacy.render_book(work, entries, versions, BOOK_DIR)
    target = work_dir / "ERRATA.mdx"
    target.write_text(md, encoding="utf-8")
    return {"output": target.relative_to(root).as_posix(), "entries": n,
            "open": openc, "fixed": fixed}


def errata_print_sheet(step=None, context=None) -> dict:
    """``KnauerFrazy_1908/ERRATA_PRINT_SHEET.html`` from the same register."""
    root = _root(step, context)
    legacy = _load_legacy(
        root / "scripts" / "build_errata_print_sheet.py", "sg_legacy_errata_print_sheet"
    )
    work_dir = root / BOOK_DIR
    work, entries = legacy.load_book(work_dir / "errata.yml")
    target = work_dir / "ERRATA_PRINT_SHEET.html"
    target.write_text(legacy.render_sheet(work, entries), encoding="utf-8", newline="\n")
    return {"output": target.relative_to(root).as_posix(), "entries": len(entries)}


def parse_audit(step=None, context=None) -> dict:
    """``KnauerFrazy_1908/PARSE_AUDIT.md`` from ``parse_audit.yml``."""
    root = _root(step, context)
    legacy = _load_legacy(
        root / BOOK_DIR / "build_parse_audit.py", "sg_legacy_build_parse_audit"
    )
    # The legacy main() writes beside its own file, which is the right target.
    legacy.main()
    target = root / BOOK_DIR / "PARSE_AUDIT.md"
    return {"output": target.relative_to(root).as_posix(), "bytes": target.stat().st_size}


register("knauer.errata")(errata)
register("knauer.errata_print_sheet")(errata_print_sheet)
register("knauer.parse_audit")(parse_audit)
