"""H9064: build-time book anchors — injection + ANCHORS.tsv contract tests.

The source mdx is NEVER touched (Q3); lessons outside the rendered scope
(Q8: public I–V) get no injection — the honest D4 fallback.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import inject_book_anchors as iba  # noqa: E402


@pytest.fixture(scope="module")
def lessons():
    return iba.book_lessons()


def test_book_lessons_found(lessons):
    romans = [rn for rn, _h, _no in lessons]
    assert romans[:5] == ["I", "II", "III", "IV", "V"]
    assert "Present indicativus" in lessons[0][1]


def test_anchors_tsv_deterministic_and_scoped():
    a = iba.build_anchors_tsv()
    b = iba.build_anchors_tsv()
    assert a == b
    assert a.endswith("\n")
    header = a.splitlines()[0].split("\t")
    assert header[:2] == ["id", "line"]
    ids = [row.split("\t")[0] for row in a.splitlines()[1:]]
    # lessons I–V present…
    for rn in iba.RENDERED_LESSONS:
        assert f"lesson-{rn.lower()}" in ids
    # …and nothing outside the rendered scope (Q8/D4)
    assert "lesson-vi" not in ids
    assert "lesson-xviii" not in ids
    # topic ranges carry topic keys
    topic_rows = [r for r in a.splitlines()[1:] if r.split("\t")[4] == "topic-range"]
    assert topic_rows, "topics.yml carries mdx ranges for I–V"
    assert all(r.split("\t")[6] for r in topic_rows)


def _fake_page() -> str:
    parts = ["<html><body>"]
    for rn, heading, _no in iba.book_lessons():
        parts.append(f'<h2 id="lesson-{rn.lower()}">УРОК {rn}. {heading}</h2>')
        parts.append("<p>body</p>")
    parts.append("</body></html>")
    return "".join(parts)


def test_injection_hits_only_rendered_lessons():
    page = _fake_page()
    injected, count = iba.inject_into_html(page)
    assert count == len(iba.RENDERED_LESSONS)
    for rn in iba.RENDERED_LESSONS:
        assert iba.CATALOG_URL in injected
        assert injected.count(f"УРОК {rn}.") >= 1
    # VI exists on the fake page but must stay chipless (scope)
    after_vi = injected.split("УРОК VI.")[1]
    assert iba.CHIP_CLASS not in after_vi


def test_injection_is_idempotent():
    page = _fake_page()
    once, c1 = iba.inject_into_html(page)
    twice, c2 = iba.inject_into_html(once)
    assert c1 == len(iba.RENDERED_LESSONS)
    assert c2 == 0
    assert once == twice


def test_chip_is_text_fragment_link():
    page = _fake_page()
    injected, _ = iba.inject_into_html(page)
    assert "#:~:text=" in injected
    assert iba.CHIP_CLASS in injected


def test_injection_survives_docusaurus_inner_anchor():
    # Docusaurus renders <h2 id=…>text<a aria-hidden …>#</a></h2> — the chip
    # must still land after the heading element.
    rn, heading, _no = iba.book_lessons()[0]
    page = (
        f'<h2 id="x">УРОК {rn}. {heading}'
        f'<a class="hash-link" aria-hidden="true" tabindex="-1">#</a></h2><p>b</p>'
    )
    injected, count = iba.inject_into_html(page)
    assert count == 1
    assert injected.index(iba.CHIP_CLASS) > injected.index("hash-link")
    assert injected.count("</h2>") == 1
