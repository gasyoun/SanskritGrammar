#!/usr/bin/env python3
"""Offline extraction script for Buhler-Akshara canonical translations."""
import hashlib
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup
from h8816_acceptance import preflight, json_unique

CACHE = Path.home() / ".cache" / "buhler-akshara" / "canonical"
ROOTS = ("kf", "Sru", "tap", "dfS")
DICTS = ("mw", "apte", "pwg")

CYR = re.compile(r"[\u0400-\u04FF]")
CROSS_REF = {("kf", "pwg"): "kar"}  # root|dict -> actual page head


def _page_head(root, d):
    return CROSS_REF.get((root, d), root)


def extract(html, head, d):
    soup = BeautifulSoup(html, "html.parser")
    slp1 = {el.get("data-q-slp1") for el in soup.find_all(attrs={"data-q-slp1": True})}
    if slp1 != {head}:
        raise ValueError(f"{head}/{d}: data-q-slp1 set mismatch: {slp1!r}")
    articles = soup.select(f'article.dict-entry[data-dict="{d}"]')
    if len(articles) != 1:
        raise ValueError(f"{head}/{d}: expected 1 article, got {len(articles)}")
    panes = articles[0].select('.dict-translation-pane[data-loaded="1"]')
    if not panes:
        raise ValueError(f"{head}/{d}: no loaded translation pane")
    text = panes[0].get_text(" ", strip=True)
    if len(CYR.findall(text)) < 30:
        raise ValueError(f"{head}/{d}: too few Cyrillic letters")
    return text


def _sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def run():
    report_dir = Path(__file__).resolve().parents[1] / 'reports' / 'buhler-2027-first-batch'
    manifest = report_dir / 'akshara_verified.json'
    errors = preflight(manifest, CACHE.parent)
    if errors:
        raise ValueError('; '.join(errors))
    translations = {}
    metadata = {}
    for root in ROOTS:
        for d in DICTS:
            head = _page_head(root, d)
            page_path = CACHE / f"{head}.html"
            if not page_path.is_file():
                raise FileNotFoundError(page_path)
            raw = page_path.read_bytes().decode('utf-8')
            text = extract(raw, head, d)
            if (root, d) == ('kf', 'pwg'):
                if 'kṛ' not in text[:70]:
                    raise ValueError("Expected 'kṛ' in first 70 chars of kf/pwg text")
                if 'совершать' not in text:
                    raise ValueError("Expected 'совершать' in kf/pwg text")
                soup = BeautifulSoup((CACHE / 'kf.html').read_bytes().decode('utf-8'), 'html.parser')
                if soup.select_one('article.dict-entry[data-dict="pwg"] .dict-translation-pane') is not None:
                    raise ValueError("Unexpected dict-translation-pane in kf.html")
            key = f"{root}|{d}_ru"
            translations[key] = text
            relation = "cross_reference" if (root, d) in CROSS_REF else "exact"
            metadata[key] = {
                "root": root,
                "dict": d,
                "head": head,
                "url": f"https://akshara.ru/kosha/w/{head}",
                "relation": relation,
                "chars": len(text),
                "sha256": _sha256(text),
                "page_sha256": _sha256(raw),
            }

    if metadata != json_unique(manifest):
        raise ValueError('Derived metadata differs from immutable reference')
    if translations != json_unique(CACHE.parent / 'verified_ru.json'):
        raise ValueError('Derived text differs from verified cache')
    # Verification only: never rewrite the reference manifest or cache.

    for k, v in translations.items():
        print(k, len(v))


if __name__ == "__main__":
    try:
        run()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
