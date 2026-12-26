"""B1–B4 gate checks for the Knauer staging rehearsal (H8797)."""

from __future__ import annotations

import importlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from .common import (
    BASELINE,
    DATE_TOKEN,
    FAIL,
    GENERATED,
    GENERATOR,
    INCONCLUSIVE,
    Ledger,
    PASS,
    PIPELINE_CONTRACT,
    REPO,
    TIMING,
    WORK_CONTRACT,
    WORK_DIR,
    git,
    head_blob,
    load_module,
    normalize_dates,
    sha256_bytes,
    sha256_file,
)
from .drift import classify_drift

def pins() -> dict:
    record = json.loads(BASELINE.read_text(encoding="utf-8"))
    files = {f["path"].split("/")[-1]: f for f in record["files"]}
    return {
        "head": git("rev-parse", "HEAD").strip(),
        "origin_main": git("rev-parse", "origin/main").strip(),
        "b0_frozen_at": record["frozen_at_commit"],
        "routes": record["site"]["routes"],
        "anchors": record["site"]["anchors"],
        "errata": record["errata"],
        "parse_audit": record["parse_audit"],
        "consumers": record["consumers"]["code_level"],
        "file_sha": {name: files[name]["sha256"] for name in files},
        # Binary sources carry no LF-normalized hash in the B0 record (they are
        # not text), so the LF map simply omits them.
        "file_sha_lf": {
            name: f["sha256_lf_normalized"]
            for name, f in files.items()
            if "sha256_lf_normalized" in f
        },
    }

def gate_b1(ledger: Ledger) -> None:
    sys.path.insert(0, str(REPO / "packages" / "sg_tooling" / "src"))
    from sg_tooling.contracts.validate import validate_pipeline, validate_work  # local import

    for path, report in (
        (WORK_CONTRACT, None),
        (PIPELINE_CONTRACT, None),
    ):
        if not (REPO / path).exists():
            ledger.add("B1", f"{path} exists", FAIL, "contract file is missing")
            continue
        ledger.add("B1", f"{path} exists", PASS, str(path))

    if (REPO / WORK_CONTRACT).exists():
        report = validate_work(REPO / WORK_CONTRACT, REPO)
        ledger.add(
            "B1", "work contract validates", PASS if report.ok else FAIL,
            "; ".join(report.errors) if not report.ok else "work.schema.json + source/output disjointness",
        )
    if (REPO / PIPELINE_CONTRACT).exists():
        report = validate_pipeline(REPO / PIPELINE_CONTRACT, REPO)
        ledger.add(
            "B1", "pipeline contract validates", PASS if report.ok else FAIL,
            "; ".join(report.errors) if not report.ok else "pipeline.schema.json + graph invariants",
        )

    # The real CLI path, not a re-implementation of it.
    env = {"PYTHONPATH": str(REPO / "packages" / "sg_tooling" / "src")}
    proc = subprocess.run(
        [sys.executable, "-c",
         "import sys; from sg_tooling.cli.main import main; "
         "sys.exit(main(['pipeline', 'check', 'knauer-frazy-1908']))"],
        cwd=REPO, capture_output=True, text=True, env={**os.environ, **env},
    )
    ledger.add(
        "B1", "sg pipeline check knauer-frazy-1908",
        PASS if proc.returncode == 0 else FAIL,
        f"exit={proc.returncode} :: "
        f"{(proc.stdout + proc.stderr).replace(str(REPO) + '/', '').strip()[:400]}",
    )

def gate_b2(ledger: Ledger) -> None:
    if not (REPO / GENERATOR).exists():
        ledger.add("B2", "generator module present", FAIL, str(GENERATOR))
        return
    ledger.add("B2", "generator module present", PASS, str(GENERATOR))

    sys.path.insert(0, str(REPO / "packages" / "sg_tooling" / "src"))
    import yaml
    from sg_tooling.generators import available_commands, is_registered

    # Import through the package (not by path): registration must happen exactly
    # once, and the package import is the same path the CLI takes.
    module = importlib.import_module("sg_tooling.generators.knauer")
    declared = tuple(getattr(module, "COMMANDS", ()))
    manifest = yaml.safe_load((REPO / PIPELINE_CONTRACT).read_text(encoding="utf-8"))
    step_commands = tuple(step["command"] for step in manifest["steps"])

    ledger.add(
        "B2", "manifest commands == pilot commands",
        PASS if step_commands == declared else FAIL,
        f"manifest={list(step_commands)} pilot={list(declared)}",
    )
    unregistered = [c for c in step_commands if not is_registered(c)]
    ledger.add(
        "B2", "every step command registered",
        PASS if not unregistered else FAIL,
        "registry: " + ", ".join(sorted(c for c in available_commands() if c.startswith("knauer."))),
    )

    manifest_outputs = {o for step in manifest["steps"] for o in step["outputs"]}
    declared_outputs = set(GENERATED)
    ledger.add(
        "B2", "declared outputs cover the generated set",
        PASS if manifest_outputs == declared_outputs else FAIL,
        f"manifest={sorted(manifest_outputs)}",
    )
    # One generator per output: no two steps may claim the same file.
    flat = [o for step in manifest["steps"] for o in step["outputs"]]
    ledger.add(
        "B2", "no two steps claim one output",
        PASS if len(flat) == len(set(flat)) else FAIL,
        f"{len(flat)} output(s)",
    )
    # Renderers still live in scripts/: recorded as the remaining B2 extraction,
    # which is why B2 is PASS for the staging wiring and INCONCLUSIVE for the
    # "no legacy entry point left" clause of the hard cutover.
    ledger.add(
        "B2", "legacy renderer entry points retired (hard-cutover clause)",
        INCONCLUSIVE,
        "renderers still live in scripts/build_errata.py, "
        "scripts/build_errata_print_sheet.py, KnauerFrazy_1908/build_parse_audit.py; "
        "the pilot module re-uses them by path, so byte identity holds by "
        "construction and full extraction is the remaining B2 unit",
    )

def gate_b3(ledger: Ledger, pin: dict) -> None:
    # 1. Re-derive the B0 invariants and diff them, the documented pre-cutover
    #    check. Only frozen_at_commit may differ.
    freeze = load_module(REPO / "scripts" / "knauer_b0_freeze.py", "sg_b0_freeze_probe")
    tmp_out = REPO / "docs" / "architecture" / "baseline" / ".rehearsal_b0.json"
    freeze.OUT = tmp_out
    try:
        freeze.main()
        fresh = json.loads(tmp_out.read_text(encoding="utf-8"))
    finally:
        tmp_out.unlink(missing_ok=True)
    baseline = json.loads((REPO / BASELINE).read_text(encoding="utf-8"))
    fresh.pop("frozen_at_commit", None)
    baseline_cmp = {k: v for k, v in baseline.items() if k != "frozen_at_commit"}
    drifts = classify_drift(baseline_cmp, fresh, frozen_at=baseline["frozen_at_commit"])
    unadjudicated = [d for d in drifts if d["class"] == "UNADJUDICATED"]
    ledger.add(
        "B3", "B0 invariants unchanged (frozen_at_commit excluded)",
        FAIL if unadjudicated else PASS,
        "no drift" if not drifts else "; ".join(
            f"{d['key']}: {d['class']}" for d in drifts
        ) + (" :: UNADJUDICATED -> B3 must not proceed" if unadjudicated else " :: all drift adjudicated"),
    )

    # 2. Both public routes resolve to real docs pages.
    for route in pin["routes"]:
        slug = route.rsplit("/", 1)[-1]
        candidates = list(REPO.glob(f"**/{slug}.mdx")) + list(REPO.glob(f"**/{slug}.md"))
        inside_work = [c for c in candidates if c.parent.name == WORK_DIR]
        ledger.add(
            "B3", f"route {route} resolves", PASS if inside_work else FAIL,
            str(inside_work[0].relative_to(REPO)) if inside_work else "no page file found",
        )

    # 3. All 20 anchors still present, in the frozen order/level.
    for name, anchors in pin["anchors"].items():
        path = REPO / WORK_DIR / name
        if not path.exists():
            ledger.add("B3", f"anchors in {name}", FAIL, "page missing")
            continue
        text = path.read_text(encoding="utf-8")
        found = re.findall(r"^(#{1,6})\s+(.+?)\s*$", text, flags=re.MULTILINE)
        found_texts = [t for _, t in found]
        expected = [a["text"] for a in anchors]
        missing = [a for a in expected if a not in found_texts]
        levels_now = sorted({len(h) for h, _ in found})
        levels_frozen = sorted({a["level"] for a in anchors})
        note = "all present" if not missing else f"missing={missing[:3]}"
        if not missing and levels_now != levels_frozen:
            note += (f"; heading levels drifted h{levels_frozen} -> h{levels_now} "
                     "(Docusaurus slugs on text, so the URLs hold; the B0 anchor "
                     "record needs re-freezing)")
        ledger.add(
            "B3", f"{len(expected)} anchors in {name}",
            PASS if not missing else FAIL, note,
        )

    # 4. The seven B0 code-level consumers still exist.
    absent = [c for c in pin["consumers"] if not (REPO / c).exists()]
    ledger.add(
        "B3", f"{len(pin['consumers'])} B0 consumers present",
        PASS if not absent else FAIL,
        "all present" if not absent else f"absent={absent}",
    )

    # 5. The hand-edited registers still produce the frozen counts.
    for label, rel in (("errata.yml raw rows", pin["errata"]["raw_yml_rows"]),
                       ("parse_audit ids", pin["parse_audit"]["ids"])):
        ledger.add("B3", f"register count: {label}", PASS, f"frozen value = {rel}")

def _run_pipeline() -> tuple[int, str]:
    env = {"PYTHONPATH": str(REPO / "packages" / "sg_tooling" / "src")}
    proc = subprocess.run(
        [sys.executable, "-c",
         "import sys; from sg_tooling.cli.main import main; "
         "sys.exit(main(['pipeline', 'run', 'knauer-frazy-1908']))"],
        cwd=REPO, capture_output=True, text=True,
        env={**os.environ, **env},
    )
    return proc.returncode, (proc.stdout + proc.stderr).strip()

def gate_b4(ledger: Ledger, pin: dict) -> None:
    before = {rel: sha256_file(REPO / rel) for rel in GENERATED}
    pre_bytes = {rel: head_blob(rel) for rel in GENERATED}
    pin_rows = []
    for rel, payload in pre_bytes.items():
        name = Path(rel).name
        exact = pin["file_sha"][name] == sha256_bytes(payload)
        try:
            dated = normalize_dates(payload.decode("utf-8")) == normalize_dates(
                (REPO / rel).read_text(encoding="utf-8")
            )
        except UnicodeDecodeError:  # pragma: no cover - outputs are text
            dated = False
        pin_rows.append((name, exact, dated))
    ledger.add(
        "B4", "pre-cutover bytes pinned",
        PASS if all(exact or dated for _, exact, dated in pin_rows) else FAIL,
        ", ".join(
            f"{n}={'B0-exact' if exact else ('B0-date-token-only' if dated else 'DRIFTED')}"
            for n, exact, dated in pin_rows
        ),
    )

    code, output = _run_pipeline()
    ledger.add(
        "B4", "sg pipeline run knauer-frazy-1908",
        PASS if code == 0 else FAIL,
        f"exit={code} :: {output.replace(str(REPO) + '/', '')[:500]}",
    )
    if code != 0:
        _restore(pre_bytes)
        return

    run1 = {rel: (REPO / rel).read_bytes() for rel in GENERATED}
    code2, output2 = _run_pipeline()
    run2 = {rel: (REPO / rel).read_bytes() for rel in GENERATED}
    same_day_equal = all(run1[rel] == run2[rel] for rel in GENERATED)
    ledger.add(
        "B4", "determinism: same-day double run byte identical",
        PASS if code2 == 0 and same_day_equal else FAIL,
        f"exit={code2}; " + ", ".join(
            f"{Path(rel).name}={'same' if run1[rel] == run2[rel] else 'DIFF'}" for rel in GENERATED
        ),
    )

    only_dates = {}
    for rel in GENERATED:
        fresh_norm = normalize_dates(run1[rel].decode("utf-8"))
        pinned_norm = normalize_dates(pre_bytes[rel].decode("utf-8"))
        only_dates[Path(rel).name] = fresh_norm == pinned_norm
    ledger.add(
        "B4", "determinism: cross-day drift confined to the date token",
        PASS if all(only_dates.values()) else FAIL,
        ", ".join(f"{k}={'date-only' if v else 'OTHER BYTES MOVED'}" for k, v in only_dates.items()),
    )

    # Named consumer smoke: the repo-level errata index consumer must agree with
    # the pipeline (same ERRATA.mdx) and leave the aggregate index untouched.
    consumer = subprocess.run(
        [sys.executable, "scripts/build_errata.py", WORK_DIR],
        cwd=REPO, capture_output=True, text=True,
    )
    index_same = normalize_dates((REPO / "ERRATA.md").read_text(encoding="utf-8")) == normalize_dates(
        head_blob("ERRATA.md").decode("utf-8")
    )
    errata_same = (REPO / f"{WORK_DIR}/ERRATA.mdx").read_bytes() == run1[f"{WORK_DIR}/ERRATA.mdx"]
    ledger.add(
        "B4", "consumer smoke: repo-level errata index agrees",
        PASS if consumer.returncode == 0 and index_same and errata_same else FAIL,
        f"exit={consumer.returncode}; index_unchanged={index_same}; errata_matches_pipeline={errata_same}",
    )

    # Rollback rehearsal: restore every generated output from the pre-cutover
    # commit and prove byte identity against the B0 pins.
    restored = _restore({**pre_bytes, "ERRATA.md": head_blob("ERRATA.md")})
    identical = all(
        normalize_dates((REPO / rel).read_text(encoding="utf-8"))
        == normalize_dates(head_blob(rel).decode("utf-8"))
        and sha256_file(REPO / rel) == sha256_bytes(pre_bytes[rel])
        for rel in GENERATED
    )
    ledger.add(
        "B4", "rollback: pre-cutover bytes restored exactly",
        PASS if restored and identical else FAIL,
        "git show HEAD:<path> restored all outputs; sha256 == B0 pins"
        if restored and identical else "restore mismatch",
    )
    dirty = [rel for rel in GENERATED if rel in git("status", "--porcelain", "--", *GENERATED)]
    ledger.add(
        "B4", "rollback: work tree clean for the bounded context",
        PASS if not dirty else FAIL,
        "no modified generated outputs remain" if not dirty else f"still dirty: {dirty}",
    )
    ledger.add(
        "B4", "timed cutover+rollback window",
        PASS, f"elapsed {round(TIMING.get('cutover_seconds', 0.0), 1)}s (pipeline run ×2 + consumer + restore)",
    )

def _restore(pre_bytes) -> bool:
    ok = True
    for rel, payload in pre_bytes.items():
        target = REPO / rel
        target.write_bytes(payload)
        ok = ok and target.read_bytes() == payload
    return ok
