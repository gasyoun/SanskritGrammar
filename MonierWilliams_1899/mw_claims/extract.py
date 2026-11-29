"""mw_claims.extract — the claims of one article (H6058 stage 1).

A claim is one labelled statement inside one article. A statement repeated in the same article
is one claim (`key_of`); the number of raw occurrences is returned beside the claims.
"""
from __future__ import annotations

import re

from .families import (C, CITE, CITE_REF, CLASS, DERIV, FEM, GOV_PAREN, GOV_TAIL, GOV_WITH, IFC_NEAR,
                       MORPH_CASE, MORPH_MOOD, MORPH_NAME, NUMBER, PASS, PERIOD_FORM, PERIOD_LABEL,
                       POS_KEY, POSITION, POSITION_PHRASE, RESTRICT, RESTRICT_CONTINUES, RESTRICT_SCOPE,
                       RESTRICT_SCOPE_V1, RESTRICT_SEGMENT, RESTRICT_WINDOW, VOICE, VOICE_Q,
                       VOICE_Q_CLASS, QUAL_CLASS)
from .gender import parse_gender
from .markup import INNER, LEFTOVER, SELF_CLOSING, after_bar, from_slp1

_WHITESPACE = re.compile(r"\s+")
_TIGHT = re.compile(r"\s+([,.;:!?)\]])")


def quote(ctx: str, a: int, b: int, before: int = 55, after: int = 75) -> str:
    """A window of labelled text around [a, b) with an ellipsis at each cut."""
    s, e = max(0, a - before), min(len(ctx), b + after)
    return ("…" if s else "") + ctx[s:e].strip() + ("…" if e < len(ctx) else "")


def depth_at(ctx: str, a: int) -> int:
    """Open parentheses before position a: 0 = main gloss line, ≥ 1 = inside a parenthesis."""
    return ctx[:a].count("(") - ctx[:a].count(")")


def in_quote(ctx: str, a: int) -> bool:
    """Position a lies inside a translated quotation ‘…’ (English words, not Sanskrit statements)."""
    return ctx[:a].count("‘") > ctx[:a].count("’")


def _sub2(pat, s: str, f: str, rep):
    """One substitution over two parallel strings of equal length; rep returns the text and its flags."""
    out_s, out_f, pos = [], [], 0
    for m in pat.finditer(s):
        a, b = m.span()
        rs, rf = rep(m)
        out_s.append(s[pos:a])
        out_f.append(f[pos:a])
        out_s.append(rs)
        out_f.append(rf)
        pos = b
    out_s.append(s[pos:])
    out_f.append(f[pos:])
    return "".join(out_s), "".join(out_f)


def _strip2(s: str, f: str) -> tuple[str, str]:
    a, b = len(s) - len(s.lstrip()), len(s.rstrip())
    return s[a:b], f[a:b]


def sanskrit_flags(rec: dict) -> str:
    """A flag string parallel to rec['ctx']: 'S' where a character came out of a Sanskrit <s> span of
    the CDSL source, ' ' elsewhere. The source keeps Sanskrit and English apart by markup; the
    labelled text loses that boundary, and a translation ('na kadā cana, never at any time') reads
    like a statement. Same steps as markup.labelled, in the same order; the rebuilt text must equal
    the record's own — an article it does not rebuild is not what these rules assume (loud, never
    silent)."""
    s, f = rec["raw"], " " * len(rec["raw"])
    s, f = _sub2(SELF_CLOSING, s, f, lambda _m: (" ", " "))
    m = INNER.search(s)
    while m:
        rep = from_slp1(m.group(2)) if m.group(1) == "s" else m.group(2)
        s = s[:m.start()] + rep + s[m.end():]
        f = f[:m.start()] + ("S" if m.group(1) == "s" else " ") * len(rep) + f[m.end():]
        m = INNER.search(s)
    s, f = _sub2(LEFTOVER, s, f, lambda _m: (" ", " "))
    s, f = _sub2(_WHITESPACE, s, f, lambda _m: (" ", " "))
    s, f = _sub2(_TIGHT, s, f, lambda m: (m.group(1), f[m.end() - 1]))
    s, f = _strip2(s, f)
    head, bar, s = s.partition("¦")
    s, f = _strip2(s, f[len(head) + 1:] if bar else "")
    if s != rec["ctx"]:
        raise ValueError(f"sanskrit_flags: the rebuilt text differs from the record's own "
                         f"(article {rec['L']}, line {rec['line']})")
    return f


def restrict_v1_matches(ctx: str) -> list[str]:
    """The RESTRICT triggers the first frame kept (H6058), one per distinct trigger text inside an
    article, as the harvester deduplicated them. Frozen: frame.py replays their number so the
    published sample of the eleven other families stays reproducible (H8709)."""
    seen, out = set(), []
    for m in RESTRICT.finditer(ctx):
        if in_quote(ctx, m.start()):
            continue
        if m.group("w") not in ("followed", "preceded") and \
                not RESTRICT_SCOPE_V1.search(ctx[m.end():m.end() + RESTRICT_WINDOW]):
            continue
        t = m.group(0).strip()
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def restrict_scope_window(ctx: str, end: int) -> str:
    """The text after a trigger in which its scope is looked for: the trigger's own segment."""
    after = ctx[end:]
    if after.startswith(")"):  # '(only in) Pass. -bhrāmyate': the scope follows the closing bracket
        after = after[1:]
    pos = 0
    while True:
        m = RESTRICT_SEGMENT.search(after, pos)
        if not m:
            break
        if after[m.start()] == "," and RESTRICT_CONTINUES.match(after, m.start()):
            pos = m.end()
            continue
        after = after[:m.start()]
        break
    return after[:RESTRICT_WINDOW]


def restrict_is_about_headword(ctx: str, flags: str | None, m) -> bool:
    """v2 (H8709). A trigger is a claim only when the restriction is a statement about the headword's
    use: it is not predicated of a quoted Sanskrit form standing right before it ('the form nid only
    in 3. pl. pf.'), and its own segment names a grammatical category or a Sanskrit form. A
    translation or a gloss fails the second test ('never at any time, RV.', 'eating only at n˚')."""
    if flags is not None:
        pre = ctx[:m.start()].rstrip()
        k = len(pre[:-1].rstrip()) if pre.endswith("[") else len(pre)
        if k and flags[k - 1] == "S":
            return False
    if m.group("w") in ("followed", "preceded"):
        return True
    win = restrict_scope_window(ctx, m.end())
    if RESTRICT_SCOPE.search(win):
        return True
    a = m.end() + (1 if ctx[m.end():].startswith(")") else 0)
    return flags is not None and "S" in flags[a:a + len(win)]


def key_of(c: dict):
    """Identity of a statement inside one article (repeats are one claim)."""
    f = c["family"]
    if f == "GEN":
        return (f,)
    if f == "CLASS":
        return (f, c["cls"])
    if f == "VOICE":
        return (f, c["voice"], c["q"])
    if f == "DERIV":
        return (f, c["d"], c["voice"])
    if f == "GOV":
        return (f, tuple(c["cases"]), c["comp"], c.get("w"))
    if f == "POSITION":
        return (f, c["pos"], c["q"])
    if f == "PERIOD":
        return (f, c["period"], c.get("form") or c.get("label"))
    if f == "NUMBER":
        return (f, c["num"], c.get("g"), c.get("q"))
    if f == "FEM":
        return (f, c["fem"], c["ifc"])
    return (f, c["m"])


def extract(rec: dict) -> tuple[list[dict], int]:
    """Claims of one article (deduplicated) and the number of raw occurrences before deduplication."""
    ctx, out, seen, raw = rec["ctx"], [], set(), 0

    def add(fam: str, m, **kw):
        nonlocal raw
        raw += 1
        c = {"id": f"MW-{fam}-0", "family": fam, "L": rec["L"], "line": rec["line"], "pc": rec["pc"],
             "k1": rec["k1"], "lemma": rec["lemma"], "root": rec["root"], "preverbs": rec["preverbs"],
             "depth": depth_at(ctx, m.start()),
             "m": m.group(0).strip(), "quote": quote(ctx, m.start(), m.end()), **kw}
        k = key_of(c)
        if k in seen:
            return
        seen.add(k)
        out.append(c)

    if not rec["verb"]:
        g = parse_gender(rec["raw"])
        if g:
            raw += 1
            out.append({"id": "MW-GEN-0", "family": "GEN", "L": rec["L"], "line": rec["line"], "pc": rec["pc"],
                        "k1": rec["k1"], "lemma": rec["lemma"], "root": None, "preverbs": [], "depth": 0,
                        "m": " ".join(sorted(g[0])) + (f"({g[1]})" if g[1] else ""),
                        "quote": quote(ctx, 0, 0, 0, 110),
                        "g": sorted(g[0]), "fem": g[1], "variants": g[2], "src": g[3]})
    for m in CLASS.finditer(ctx):
        for cls in [m.group("cls")] + re.findall(r"\d{1,2}", m.group("more") or ""):
            add("CLASS", m, cls=int(cls))
    for m in VOICE.finditer(ctx):
        q = VOICE_Q.search(ctx[max(0, m.start() - 40):m.start()])
        qc = VOICE_Q_CLASS.get(q.group("q")) if q and not m.group("d") else None
        add("DERIV" if m.group("d") else "VOICE", m, d=m.group("d").rstrip(".") if m.group("d") else None,
            voice=m.group("v"), q=qc)
    for m in DERIV.finditer(ctx):
        add("DERIV", m, d=m.group("d").rstrip("."), voice=None)
    for m in PASS.finditer(ctx):
        add("DERIV", m, d="Pass", voice=None)
    paren = [m.span() for m in GOV_PAREN.finditer(ctx)]
    gov = list(GOV_PAREN.finditer(ctx)) + [m for m in GOV_WITH.finditer(ctx)
                                           if not any(a <= m.start() < b for a, b in paren)]
    for m in gov:
        cases = ([m.group("c1").lower()] if m.group("c1") else []) + \
            [c.lower() for c in re.findall(C, m.group("alt") or "")]
        add("GOV", m, cases=cases,
            comp=bool(m.groupdict().get("cp") or re.search(r"comp\.", m.group("alt") or "")),
            w=m.groupdict().get("w"))
    for m in POSITION.finditer(ctx):
        if m.group("k") == "comp." and GOV_TAIL.search(ctx[max(0, m.start() - 16):m.start()]):
            continue
        if m.group("k") == "comp." and ctx[max(0, m.start() - 2):m.start()].strip() == "(":
            continue  # a parenthesised '(comp.)' is a government statement, harvested by GOV
        q = m.group("q")
        add("POSITION", m, pos=POS_KEY[m.group("k")], q=QUAL_CLASS.get(q.split()[0]) if q else None)
    for m in POSITION_PHRASE.finditer(ctx):
        add("POSITION", m, pos="final-member" if "end" in m.group(0) else "initial-member",
            q=QUAL_CLASS.get(m.group("q").split()[0]) if m.group("q") else None)
    for m in PERIOD_FORM.finditer(ctx):
        add("PERIOD", m, period=m.group("p").rstrip("."), form=m.group("f"))
    for m in PERIOD_LABEL.finditer(ctx):
        add("PERIOD", m, period=m.group("p").rstrip("."), label=m.group("c"))
    for m in NUMBER.finditer(ctx):
        add("NUMBER", m, num=m.group("num") or m.group("num2"), g=m.group("g"), q=m.group("also") or None)
    for m in FEM.finditer(ctx):
        add("FEM", m, fem=m.group("t"), ifc=bool(IFC_NEAR.search(ctx[max(0, m.start() - 8):m.start()])))
    for m in MORPH_CASE.finditer(ctx):
        add("MORPH", m, cases=[c.lower() for c in re.findall(C, m.group("cases"))], n=m.group("n"))
    for m in MORPH_MOOD.finditer(ctx):
        add("MORPH", m, t=m.group("t"), n=m.group("n"))
    for m in MORPH_NAME.finditer(ctx):
        add("MORPH", m, k=m.group("k"))
    prev_end = None
    for m in CITE.finditer(ctx):
        ref = CITE_REF.match(ctx, m.end())
        if not ref:
            continue  # an authority without a sūtra number cites a text, not a rule
        if prev_end is not None and m.start() - prev_end <= 24:
            continue  # 'Pāṇ. viii, 4, 29, Kāś.': the commentary cites the same sūtra, one claim
        add("CITE", m, au=(m.group("au") or "P").rstrip("."), ref=ref.group(1))
        prev_end = m.end()
    flags = None

    def sanskrit():
        """The record's Sanskrit flags, built on the first trigger that needs them."""
        nonlocal flags
        if flags is None:
            flags = sanskrit_flags(rec)
        return flags

    for m in RESTRICT.finditer(ctx):
        if in_quote(ctx, m.start()):
            continue
        if not restrict_is_about_headword(ctx, sanskrit(), m):
            continue
        add("RESTRICT", m, w=m.group("w"))
    return out, raw


__all__ = ["extract", "key_of", "quote", "depth_at", "in_quote", "after_bar", "sanskrit_flags",
           "restrict_is_about_headword", "restrict_scope_window", "restrict_v1_matches"]
