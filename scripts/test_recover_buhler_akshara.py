import pytest

import recover_buhler_akshara as m


def _head(marker="dict-entry", dict_name="mw", loaded="1", cyrillic=30, article_class="dict-entry"):
    letters = "абвгдежзиклмнопрстуфхцчшщэюя" * 2
    return (
        '<html><head><meta data-q-slp1="%s"></head><body>'
        '<article class="%s" data-dict="%s">'
        '<div class="dict-translation-pane" data-loaded="%s">%s</div>'
        '</article></body></html>'
    ) % (marker, article_class, dict_name, loaded, letters[:cyrillic])


def test_constants():
    assert m.ROOTS == ("kf", "Sru", "tap", "dfS")
    assert m.DICTS == ("mw", "apte", "pwg")
    assert m.CROSS_REF == {("kf", "pwg"): "kar"}


def test_extract_success():
    html = _head()
    head = "dict-entry"
    result = m.extract(html, head, "mw")
    assert isinstance(result, str)
    assert len(result) >= 30


def test_extract_wrong_head_case():
    html = _head()
    head = "DICT-ENTRY"
    with pytest.raises(ValueError):
        m.extract(html, head, "mw")


def test_extract_wrong_dictionary():
    html = _head(dict_name="apte")
    head = "dict-entry"
    with pytest.raises(ValueError):
        m.extract(html, head, "mw")


def test_extract_unloaded_pane():
    html = _head(loaded="0")
    head = "dict-entry"
    with pytest.raises(ValueError):
        m.extract(html, head, "mw")


def test_extract_too_few_cyrillic():
    html = _head(cyrillic=10)
    head = "dict-entry"
    with pytest.raises(ValueError):
        m.extract(html, head, "mw")
