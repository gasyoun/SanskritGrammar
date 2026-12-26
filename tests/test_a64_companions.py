#!/usr/bin/env python3
"""Unit and integrity checks for A64 companion builders (blind sheet + Croissant)."""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_a64_croissant as cr
import build_a64_review_sheet as rs


def test_review_sheet_rejects_model_label_columns() -> None:
    leaked = [{"cpd_token_id": "1", "coarse": "tatpurusa", "fine": "upapada"}]
    with pytest.raises(ValueError, match="forbidden columns"):
        rs.build_html(leaked, "leaked.tsv")


def test_review_sheet_matches_committed_html_and_is_blind() -> None:
    assert rs.OUT_HTML.exists()
    html_text = rs.OUT_HTML.read_text(encoding="utf-8")
    assert "32 items" in html_text
    assert "deepseek" not in html_text.lower()
    assert "opus" not in html_text.lower()
    assert "sonnet" not in html_text.lower()
    assert "glm-5" not in html_text.lower()


def test_croissant_jsonld_real_sha256_digests() -> None:
    assert cr.OUT_JSONLD.exists()
    data = json.loads(cr.OUT_JSONLD.read_text(encoding="utf-8"))
    assert data["conformsTo"] == "http://mlcommons.org/croissant/1.0"
    assert data["@type"] == "sc:Dataset"
    assert len(data["distribution"]) >= 7
    repo_prefix = cr.REPO_RAW + "/"
    for fo in data["distribution"]:
        rel = fo["contentUrl"].removeprefix(repo_prefix)
        disk = ROOT / rel
        assert disk.exists(), f"Missing file referenced in Croissant: {rel}"
        assert fo["sha256"] == hashlib.sha256(disk.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
