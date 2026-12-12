import pytest
from pathlib import Path
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse, parse_qs
from types import SimpleNamespace

import recover_buhler_akshara as m


@pytest.fixture(autouse=True)
def _setup(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(m, "KOSHA_RAW", tmp_path / "raw")
    Path(m.CACHE).mkdir(parents=True, exist_ok=True)
    Path(m.KOSHA_RAW).mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(m, "FLOOR", datetime(2000, 1, 1, tzinfo=timezone.utc))
    monkeypatch.setattr(m.time, "sleep", lambda *_: None)
    # ensure requests.get patched at module-global if used via import
    import requests
    monkeypatch.setattr(requests, "get", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("unpatched")))
    yield


@pytest.fixture
def card():
    def _card(q, d):
        return f'<div data-q-slp1="{q}"><article class="dict-entry" data-dict="{d}">пример</article></div>'
    return _card



def test_valid_rules(card):
    html = card("kf", "mw_ru")
    assert m.valid(html, "kf", "mw_ru")
    assert not m.valid(html, "kF", "mw_ru")
    assert not m.valid(html, "kf", "apte_ru")
    assert not m.valid(html.replace("пример", "abc"), "kf", "mw_ru")


def test_ok_twice(tmp_path, monkeypatch, card):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        qs = parse_qs(urlparse(url).query)
        q = qs["q"][0]
        d = qs["dict"][0]
        return SimpleNamespace(status_code=200, content=card(q, d).encode())

    monkeypatch.setattr("requests.get", fake_get)
    assert m.run(fetch=True) == 0
    assert m.run(fetch=True) == 0
    assert len(calls) == 12
    assert set(calls) == {
        f'https://akshara.ru/kosha?q={r}&dict={d}&script=slp1'
        for r in ('kf', 'Sru', 'tap', 'dfS')
        for d in ('mw_ru', 'apte_ru', 'pwg_ru')
    }


def test_403_twice(monkeypatch):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return SimpleNamespace(status_code=403, content=b"")

    monkeypatch.setattr("requests.get", fake_get)
    assert m.run(fetch=True) == 1
    assert m.run(fetch=True) == 1
    assert len(calls) == 1


def test_future_floor_no_call(monkeypatch):
    future = datetime.now(timezone.utc) + timedelta(days=365)
    monkeypatch.setattr(m, "FLOOR", future)
    calls = []
    monkeypatch.setattr("requests.get", lambda *a, **k: calls.append(1))
    assert m.run(fetch=True) == 1
    assert calls == []
