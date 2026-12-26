"""mw_claims.gender — two statements an article makes before its first gloss: the gender of a
nominal article and whether (and how) it is a verb article (H6058 stage 1)."""
from __future__ import annotations

import re

from .markup import after_bar, labelled

LEX_LABEL = re.compile(r"\s*(?:or\s+|and\s+|,\s*|also\s+)*<lex>(.*?)</lex>", re.S)
PAREN_ALSO = re.compile(r"^\s*\(\s*(?:also\s+)?<lex>(.*?)</lex>\s*\)", re.S)
GENDER_LAB = re.compile(r"^(?P<g>m|f|n|mfn|mf|mn|fn)\.$|^(?P<g1>mf|f|nf|m|n)\((?P<fem>ā|ī)\)(?P<n>n)?\.$")
VARIANT = re.compile(r"^\s*\(?\s*(?P<q>rarely|sometimes|also|often|occasionally|generally|mostly|usually|"
                     r"in later language|in the epics|esp\.)\s+(?:(?:or|and|also)\s+)?(?P<g>m|f|n|mfn|mf|mn|fn)\.")
INFO_LEX = re.compile(r'<info[^>]*\blex="([^"]*)"')
INFO_VERB = re.compile(r'<info[^>]*\bverb=')
VERB_CTX = re.compile(r"\s*cl\.\s*\d")
HEAD_VERB = re.compile(r"^(?P<pre>(?:\S+-\s*)*)√\s*(?:\d+\.\s*)?(?P<root>\S+)")  # 'saṃ- √ 1. gṝ'


def gender_set(label: str):
    """'m.' → ({m}, None); 'mf(ā)n.' → ({m,f,n}, 'ā'); None when the label is not a gender."""
    m = GENDER_LAB.match(label.strip())
    if not m:
        return None
    if m.group("g"):
        return set(m.group("g")), None
    g = set(m.group("g1"))
    if m.group("n"):
        g.add("n")
    return g, m.group("fem")


def info_genders(raw: str):
    """(genders, fem-suffix) from the machine layer <info lex="m:f#A:n"/>, or (set(), None)."""
    info = INFO_LEX.search(raw)
    if not info or INFO_VERB.search(info.group(0)):
        return set(), None
    genders, fem = set(), None
    for part in info.group(1).split(":"):
        if part and part[0] in "mfn":
            genders.add(part[0])
            if "#" in part:
                fem = fem or {"A": "ā", "I": "ī"}.get(part.split("#", 1)[1]) or part.split("#", 1)[1]
    return genders, fem


def parse_gender(raw: str):
    """Gender statement of a nominal article: the leading <lex> labels united with the machine
    layer's set → (genders, fem, [[qualifier, gender], …], source) or None. The leading labels
    alone miss a second gender stated further on ("m. an axle (in this sense also n.)"), which
    is what the 1.5 % lex/info disagreement of the first run measured."""
    s = after_bar(raw)
    pos, genders, fem = 0, set(), None
    while True:
        m = LEX_LABEL.match(s, pos)
        if not m:
            break
        gs = gender_set(labelled(m.group(1)))
        if gs is None:
            break
        genders |= gs[0]
        fem = fem or gs[1]
        pos = m.end()
    v = VARIANT.match(labelled(s[pos:pos + 90])) if genders else None
    variants = [[v.group("q"), v.group("g")]] if v else []
    if not genders:
        m = PAREN_ALSO.match(s)
        if m and gender_set(labelled(m.group(1))):
            genders = gender_set(labelled(m.group(1)))[0]
            variants = [["also", sorted(genders)[0]]]
    ig, ifem = info_genders(raw)
    if not genders and not ig:
        return None
    fem = fem or ifem
    src = "lex+info" if genders and ig else ("info" if ig else "lex")
    return genders | ig, fem, variants, src


def parse_verb(head: str, ctx: str, raw: str, k1_iast: str):
    """(root IAST, [preverbs IAST]) for a verb article: the head 'saṃ- √ 1. gṝ', or a bare root
    recognised by 'cl. N' / the <info verb=…> layer; None for a nominal article."""
    m = HEAD_VERB.match(head)
    if m:
        return m.group("root"), re.findall(r"(\S+)-", m.group("pre"))
    if VERB_CTX.match(ctx) or INFO_VERB.search(raw):
        return k1_iast, []
    return None
