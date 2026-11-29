"""mw_claims.extract — the claims of one article (H6058 stage 1).

A claim is one labelled statement inside one article. A statement repeated in the same article
is one claim (`key_of`); the number of raw occurrences is returned beside the claims.
"""
from __future__ import annotations

import re

from .families import (C, CITE, CITE_REF, CLASS, DERIV, FEM, GOV_PAREN, GOV_TAIL, GOV_WITH, IFC_NEAR,
                       MORPH_CASE, MORPH_MOOD, MORPH_NAME, NUMBER, PASS, PERIOD_FORM, PERIOD_LABEL,
                       POS_KEY, POSITION, POSITION_PHRASE, RESTRICT, RESTRICT_SCOPE, VOICE, VOICE_Q,
                       VOICE_Q_CLASS, QUAL_CLASS)
from .gender import parse_gender
from .markup import after_bar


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
    for m in RESTRICT.finditer(ctx):
        if in_quote(ctx, m.start()):
            continue
        if m.group("w") not in ("followed", "preceded") and not RESTRICT_SCOPE.search(ctx[m.end():m.end() + 45]):
            continue
        add("RESTRICT", m, w=m.group("w"))
    return out, raw


__all__ = ["extract", "key_of", "quote", "depth_at", "in_quote", "after_bar"]
