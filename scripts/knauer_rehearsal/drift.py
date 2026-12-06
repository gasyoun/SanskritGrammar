"""Drift adjudication for the B0 invariant record (H8797 rehearsal)."""

from __future__ import annotations

import re
from pathlib import Path

from .common import REPO, REHEARSAL_FILES, head_blob, normalize_dates

def mdx_site_integration_only(frozen: str, current: str) -> bool:
    """True when two MDX texts differ only by site integration, not content.

    The accepted shape (observed between the B0 freeze and current main): the
    same heading texts promoted h1 -> h2, a frontmatter block, a component
    ``import`` line, and blank lines. Everything substantive — paragraph text,
    footnotes, tables — must match line for line.
    """

    def skeleton(text: str) -> list[str]:
        lines: list[str] = []
        in_frontmatter = False
        for index, raw in enumerate(text.splitlines()):
            line = raw.rstrip()
            if index == 0 and line == "---":
                in_frontmatter = True
                continue
            if in_frontmatter:
                if line == "---":
                    in_frontmatter = False
                continue
            if not line.strip():
                continue
            if line.startswith("import ") or line.startswith("export "):
                continue
            # A single self-closing React component use (e.g. <LessonBacklinks … />)
            # is site furniture, not page content.
            if re.fullmatch(r"<[A-Z][^>]*/>", line):
                continue
            lines.append(line.lstrip("#").strip() if line.startswith("#") else line)
        return lines

    return skeleton(frozen) == skeleton(current)

def classify_drift(baseline: dict, fresh: dict, frozen_at: str | None = None) -> list[dict]:
    """Classify every B0-record diff into an adjudicated class.

    The B0 doc's rule is "any diff other than ``frozen_at_commit`` means an
    invariant moved and B3 must not proceed until the drift is adjudicated". A
    rehearsal therefore may not simply report "drifted": it must name the class,
    because three different things can move this record and only one of them
    blocks a cutover:

    ``generated-date-token``  the only byte difference in a generated output is
                              the ``_Generated: DD-MM-YYYY`` stamp the renderers
                              emit — accepted, it is the documented contract;
    ``repo-bookkeeping``      release versions and repo-wide reference counts
                              advance with unrelated work — recorded, not content;
    ``heading-level-only``    anchor texts identical, heading levels moved
                              (the postprocess normalisation h1 -> h2) — recorded,
                              the URLs still resolve because Docusaurus slugs on
                              text, but the anchor record needs re-freezing;
    ``UNADJUDICATED``         anything else — blocks the cutover.
    """
    drifts: list[dict] = []

    def add(key: str, klass: str, detail: str) -> None:
        drifts.append({"key": key, "class": klass, "detail": detail})

    if baseline.get("files") != fresh.get("files"):
        bf = {f["path"]: f for f in baseline.get("files", [])}
        ff = {f["path"]: f for f in fresh.get("files", [])}
        for path in sorted(set(bf) | set(ff)):
            b, f = bf.get(path), ff.get(path)
            if b == f:
                continue
            if b is None or f is None:
                add(f"files:{path}", "UNADJUDICATED", "file appeared or disappeared")
                continue
            rel = Path(path)
            if b.get("sha256") == f.get("sha256") and b.get("bytes") == f.get("bytes"):
                continue
            if rel.name in {"doc", "docx"} or rel.suffix.lower() in {".doc", ".docx"}:
                add(f"files:{path}", "UNADJUDICATED", "binary source content moved")
                continue
            try:
                frozen_blob = head_blob(path, ref=frozen_at)
                current = (REPO / rel).read_text(encoding="utf-8")
                frozen_text = frozen_blob.decode("utf-8")
            except (OSError, UnicodeDecodeError, RuntimeError) as exc:
                add(f"files:{path}", "UNADJUDICATED", f"cannot compare content: {exc}")
                continue
            if frozen_blob == (REPO / rel).read_bytes():
                # Content never changed since the freeze, yet the recorded hash
                # does not match it: the B0 JSON entry is stale, not the file.
                add(f"files:{path}", "b0-record-stale-hash",
                    "content identical to the freeze commit; the recorded hash is stale")
            elif normalize_dates(frozen_text) == normalize_dates(current):
                add(f"files:{path}", "generated-date-token",
                    "identical except the generated-date stamp")
            elif rel.suffix == ".mdx" and mdx_site_integration_only(frozen_text, current):
                add(f"files:{path}", "site-integration-only",
                    "heading texts identical, h1 -> h2; frontmatter + component import added")
            elif rel.suffix == ".md" and rel.name in {"CHANGELOG.md", "README.md"}:
                add(f"files:{path}", "repo-bookkeeping", "provenance/doc text advanced")
            else:
                add(f"files:{path}", "UNADJUDICATED", "content bytes moved beyond the date stamp")

    if baseline.get("site") != fresh.get("site"):
        b_site, f_site = baseline.get("site", {}), fresh.get("site", {})
        if b_site.get("routes") != f_site.get("routes"):
            add("site.routes", "UNADJUDICATED", "route contract moved")
        for page, anchors in (b_site.get("anchors") or {}).items():
            fresh_anchors = (f_site.get("anchors") or {}).get(page, [])
            b_text = [a["text"] for a in anchors]
            f_text = [a["text"] for a in fresh_anchors]
            if b_text != f_text:
                add(f"site.anchors:{page}", "UNADJUDICATED", "anchor text/list moved")
            elif anchors != fresh_anchors:
                add(f"site.anchors:{page}", "heading-level-only",
                    f"{len(b_text)} texts identical, levels moved "
                    f"h{anchors[0]['level']} -> h{fresh_anchors[0]['level']}")

    if baseline.get("consumers") != fresh.get("consumers"):
        b_cons = baseline.get("consumers", {})
        f_cons = fresh.get("consumers", {})
        if b_cons.get("code_level") != f_cons.get("code_level"):
            before_set = set(b_cons.get("code_level") or [])
            after_set = set(f_cons.get("code_level") or [])
            removed = sorted(before_set - after_set)
            added = sorted(after_set - before_set)
            if removed:
                add("consumers.code_level", "UNADJUDICATED",
                    f"consumer(s) removed: {removed}")
            elif set(added) <= set(REHEARSAL_FILES):
                add("consumers.code_level", "rehearsal-artifact",
                    f"only this rehearsal's own files appear: {added}")
            else:
                # The handoff asks for exactly this reconciliation: the census
                # grew after the B0 freeze, and the new referrers are named here
                # instead of being folded into a stale "7 consumers" claim.
                outside = sorted(set(added) - set(REHEARSAL_FILES))
                add("consumers.code_level", "new-consumers-observed",
                    f"census grew {len(before_set)} -> {len(after_set)}; "
                    f"to reconcile in the cutover: {outside}")
        else:
            add("consumers.repo_files_referencing",
                "repo-bookkeeping",
                f"{b_cons.get('repo_files_referencing_knauer_outside_context')} -> "
                f"{f_cons.get('repo_files_referencing_knauer_outside_context')} referring files")

    if baseline.get("release_provenance") != fresh.get("release_provenance"):
        add("release_provenance", "repo-bookkeeping",
            f"{baseline.get('release_provenance')} -> {fresh.get('release_provenance')}")

    for key in ("errata", "parse_audit", "media_inventory"):
        if baseline.get(key) != fresh.get(key):
            add(key, "UNADJUDICATED", "register counts / media inventory moved")

    return drifts
