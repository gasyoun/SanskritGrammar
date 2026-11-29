"""mw_verify.probes — the corpus evidence behind each family of claims (H6058 stage 2).

A probe turns the token rows of a lemma into counts and shares. It never decides: the verdict
is ruled in verdicts.py against the pre-registered thresholds. Token rows come from db.py:
(lemma, upos, feat_case, prev_case, feat_gender, feat_number, feat_verbform, feat_voice,
feat_tense, feat_mood, feat_person, tail10, text, has_trees).
"""
from __future__ import annotations

import re
from collections import Counter

from .periods import CLAIMED, period_of

GENDER_KEY = {"Masc": "m", "Fem": "f", "Neut": "n"}
NUMBER_KEY = {"Sing": "sg", "Dual": "du", "Plur": "pl"}
NUMBER_OF = {"sg": "Sing", "du": "Dual", "pl": "Plur"}
CASE_KEY = {"Nom": "nom", "Acc": "acc", "Ins": "instr", "Gen": "gen", "Loc": "loc", "Abl": "abl",
            "Dat": "dat", "Voc": "voc"}  # DCS case → the key the harvester writes ('Ins' → 'instr')
ARG_DEPREL = ("obj", "iobj", "nmod", "dislocated")
NON_ARG = ("flat", "compound", "appos", "conj", "nsubj", "acl", "amod", "nummod", "det", "case", "vocative",
           "orphan", "advmod", "cc", "mark", "discourse", "cop")

CAUS_ENDING = re.compile(r"aya(?:ti|te|nti|nte|si|se|tu|ntu|mi|et|eta|yat|yāt|āt|at|ata|an|anta|eyam|eyuḥ|ayat|"
                         r"ayata|āma|āva|adhve|atha)$")
I_ROOT = re.compile(r"[iī]$")


def shares(counter: Counter) -> dict:
    n = sum(counter.values())
    return {k: round(v / n, 4) for k, v in sorted(counter.items())} if n else {}


def grammar_tags(rows) -> tuple[set, set]:
    """(present classes, derived-conjugation tags) from DCS lemma.grammar strings."""
    classes, tags = set(), set()
    for _lid, _lem, grammar, _pre in rows:
        for g in (grammar or "").split(","):
            g = g.strip()
            m = re.match(r"(\d{1,2})\s*\.\s*[PĀ]", g)
            if m:
                classes.add(int(m.group(1)))
            for tag in ("Denom", "Desid", "Int"):
                if g.startswith(tag):
                    tags.add(tag)
    return classes, tags


def voice_of(r) -> str | None:
    """'P' or 'Ā' for a finite token with an unambiguous ending, else None."""
    mood, person, tail = r[9], r[10], r[11]
    if r[6] is not None or person is None or mood not in ("Ind", "Opt", "Imp", "Sub"):
        return None
    t2, t3 = tail[-2:], tail[-3:]
    if t2 in ("ti", "si") or t3 == "nti":  # 3 sg / 2 sg / 3 pl active
        return "P"
    if t2 in ("te", "se") or t3 in ("nte", "ate", "ante", "mhe", "āte", "rte") or \
            tail.endswith(("vahe", "mahi", "vahi", "āmhe")):
        return "Ā"
    return None


def position_counts(rows) -> Counter:
    """compound-internal (first or medial member), final member, free-standing."""
    c = Counter()
    for r in rows:
        case, prev = r[2], r[3]
        if case is None:
            continue
        c["internal" if case == "Cpd" else "final" if prev == "Cpd" else "free"] += 1
    return c


def is_finite(r) -> bool:
    return r[6] is None and r[10] is not None


def ev_gender(rows) -> dict:
    c = Counter(r[4] for r in rows if r[4])
    return {"n": sum(c.values()), "counts": dict(c), "shares": {GENDER_KEY[k]: v for k, v in shares(c).items()}}


def ev_number(rows) -> dict:
    c = Counter(r[5] for r in rows if r[5])
    return {"n": sum(c.values()), "shares": {NUMBER_KEY[k]: v for k, v in shares(c).items()}}


def ev_position(rows, pos: str) -> dict:
    c = position_counts(rows)
    n = sum(c.values())
    hit = {"final-member": c["final"], "in-compound": c["final"] + c["internal"],
           "initial-member": c["internal"]}[pos]
    return {"n": n, "counts": dict(c), "share": round(hit / n, 4) if n else None}


def ev_voice(rows) -> dict:
    c = Counter(v for v in (voice_of(r) for r in rows) if v)
    return {"n": sum(c.values()), "shares": shares(c)}


def ev_class(rows, lrows, root: str) -> dict:
    classes, _tags = grammar_tags(lrows)
    finite = [r for r in rows if is_finite(r)]
    aya = [r for r in finite if CAUS_ENDING.search(r[11])]
    return {"dcs_classes": sorted(classes), "n_finite": len(finite), "aya_tokens": len(aya),
            "aya_share": round(len(aya) / len(finite), 4) if finite else None,
            "aya_usable": not I_ROOT.search(root or "")}


def ev_deriv(rows, lrows, d: str) -> dict:
    _classes, tags = grammar_tags(lrows)
    finite = [r for r in rows if is_finite(r)]
    return {"dcs_tags": sorted(tags), "n": len(rows),
            "pass_tokens": sum(1 for r in rows if r[7] == "Pass"),
            "aya_tokens": sum(1 for r in finite if CAUS_ENDING.search(r[11]))}


def ev_gov(dep_rows, tree_counts: dict, lemmas: list[str]) -> dict:
    """case shares over the argument-like dependents of the lemma's tokens (tree texts only)."""
    c = Counter()
    for lem, _upos, case, deprel, k in dep_rows:
        if lem not in lemmas or case == "Cpd" or deprel == "nmod:appos" or deprel.startswith(NON_ARG):
            continue
        if deprel in ARG_DEPREL or deprel.startswith("obl"):
            c[CASE_KEY.get(case, case)] += k
    return {"n_dep": sum(c.values()), "counts": dict(c), "shares": shares(c),
            "governors": sum(tree_counts.get(l, 0) for l in lemmas)}


def period_kind(c: dict) -> tuple[str, str | None]:
    """The kind of token a PERIOD claim describes."""
    if c.get("form"):
        return "ending", c["form"].lstrip("˚-")
    return {"inf": ("verbform", "Inf"), "Impv": ("mood", "Imp"), "Pot": ("mood", "Pot"),
            "pf": ("defect", None), "aor": ("defect", None), "impf": ("defect", None), "p": ("verbform", "Part"),
            }.get(c.get("label"), ("case", (c.get("label") or "").capitalize() or None))


def ev_period(rows, kind: str, value: str | None, classes: dict) -> dict:
    c = Counter()
    for r in rows:
        if kind == "ending" and r[10] is not None and r[11].endswith(value):
            c[classes.get(r[12], period_of(r[12]))] += 1
        elif kind == "verbform" and r[6] == value:
            c[classes.get(r[12], period_of(r[12]))] += 1
        elif kind == "mood" and r[9] == value:
            c[classes.get(r[12], period_of(r[12]))] += 1
        elif kind == "case" and r[2] == value:
            c[classes.get(r[12], period_of(r[12]))] += 1
    return {"kind": kind, "value": value, "by_class": dict(c), "n": sum(c.values())}


def claimed_classes(c: dict) -> list[str]:
    got = CLAIMED.get(c.get("period", ""), ["classical"])
    return list(got) if isinstance(got, tuple) else [got]


def ev_fem(fem: list[tuple], fem_tokens: int, base_n: int, suffix: str, compound: bool) -> dict:
    return {"fem_lemmas": sorted(lem for _lid, lem in fem)[:12], "fem_lemma_count": len(fem),
            "fem_tokens": fem_tokens, "base_n": base_n, "suffix": suffix, "compound": compound}


MOOD_OF = {"Impv": "Imp", "Pot": "Pot", "Prec": "Prec", "Subj": "Sub", "impf": "Ind", "perf": "Ind", "aor": "Ind",
           "fut": "Fut", "inf": "Inf"}
NAME_OF = {"imperative": ("mood", "Imp"), "infinitive": ("verbform", "Inf"), "potential": ("mood", "Pot"),
           "precative": ("mood", "Prec"), "subjunctive": ("mood", "Sub"), "future": ("tense", "Fut"),
           "gerund": ("verbform", "Conv"), "participle": ("verbform", "Part")}
DEFECT_LABELS = ("perf", "aor", "impf")


def morph_target(c, n: str | None, t: str | None, k: str | None):
    """(feature, value, number|None) the claim asserts — several cases when it lists them —
    or ('defect', None, None) for a past tense the corpus lumps (Д1)."""
    if c:
        return "case", c, NUMBER_OF.get(n) if n else None
    if t:
        return ("defect", None, None) if t in DEFECT_LABELS else ("mood" if t != "inf" else "verbform", MOOD_OF[t], None)
    return NAME_OF.get(k, ("defect", None, None))


def caus_stems(root: str) -> list[str]:
    """causative stems of a root as DCS writes them: guṇa of the last simple vowel + ay
    (budh → bodhay, kṛ → kāray, likh → lekhay), ā-yay / ā-pay for ā-roots (pāyay, sthāpay)."""
    if not root:
        return []
    if root == "cyu":
        return ["cyāvay"]
    if root.endswith("ā"):  # the ā stays: pāyay and pāpay, jñāpay, sthāpay
        return [root + "yay", root + "pay"]
    if root[-1] in "iīūu":
        return [root[:-1] + ("āyay" if root[-1] in "iī" else "sayay"), root + "ay"]
    guna = {"a": "ā", "i": "e", "u": "o", "ṛ": "ār", "ṝ": "ār"}  # kāray, not karay: ṛ takes the vṛddhi grade
    for i in range(len(root) - 1, -1, -1):
        if root[i] in guna:
            # gamayati keeps its a while vac → vācayati takes the grade: both candidates are offered
            return list(dict.fromkeys([root[:i] + guna[root[i]] + root[i + 1:] + "ay", root + "ay"]))
    return [root + "ay"]


def ev_morph(form_rows, target, cases=None) -> dict:
    """share of the tokens of the form that carry the claimed analysis; tokens the corpus
    leaves untagged for the claimed feature are counted apart (a data gap, not a refutation)."""
    feature, value, number = target
    cells, hit, untagged = Counter(), 0, 0
    for case, num, verbform, mood, tense, person, k in form_rows:
        got = {"case": case, "verbform": verbform, "mood": mood, "tense": tense}.get(feature)
        cells["|".join(x for x in (case, num, verbform, mood, tense) if x)] += k
        if got is None:
            untagged += k
            continue
        if (CASE_KEY.get(got) in cases if cases else got == value) and (number is None or num == number):
            hit += k
    tot = sum(cells.values())
    tagged = tot - untagged
    return {"n": tot, "hit": hit if feature != "defect" else None, "untagged": untagged,
            "target": [feature, cases or value, number], "analyses": dict(cells),
            "share": round(hit / tot, 4) if tot and feature != "defect" else None,
            "tagged_share": round(untagged / tot, 4) if tot else None}


def restrict_kind(c: dict) -> tuple[str, str | None]:
    """What a RESTRICT claim restricts the word to; ('non_corpus', reason) when the corpus cannot see it."""
    after = c["quote"].split(c["m"], 1)[1][:60] if c["m"] in c["quote"] else ""
    if c.get("w") in ("followed", "preceded"):
        m = re.search(r"\b(?:by|with)\s+([a-zāīūṛṝḷṃḥṅñṭḍṇśṣ]+)", after)
        return (("next" if c["w"] == "followed" else "prev"), m.group(1)) if m else ("non_corpus", "no neighbour named")
    if re.search(r"\b(pf\.|perf\.|aor\.|impf\.)", after):  # before 'pl.': '3. pl. pf.' is a past tense
        return "non_corpus", "a past tense — defect Д1: DCS Tense=Past lumps the preterites"
    m = re.search(r"\b(RV|AV|MBh|Hariv|R|Bhaṭṭ|VP|BhP)\.", after)
    if m:
        text = TEXT_OF_SIGLUM.get(m.group(1))
        return ("text", text) if text else ("non_corpus", f"the text {m.group(1)} is not in the snapshot")
    m = re.search(r"\b(pr\. p\.|partic\.?)", after)
    if m:
        return "part", None
    m = re.search(r"\b(pl|du|sg)\.", after)
    if m:
        return "number", {"pl": "Plur", "du": "Dual", "sg": "Sing"}[m.group(1)]
    m = re.search(r"\b(?i:(acc|instr|gen|loc|abl|dat|nom|voc))\.", after)
    if m:
        return "case", m.group(1).lower()
    if re.search(r"\bcomp\b|\bifc\b|the following|derivatives", after):
        return "comp", None
    if re.search(r"sense|Pāda|beginning of|end of|titles", after):
        return "non_corpus", "a sense or a position inside a text"
    return "non_corpus", "not a corpus category"


TEXT_OF_SIGLUM = {"RV": "Ṛgveda", "AV": "Atharvaveda (Śaunaka)", "MBh": "Mahābhārata", "Hariv": "Harivaṃśa",
                  "R": "Rāmāyaṇa", "VP": "Viṣṇupurāṇa", "BhP": "Bhāgavatapurāṇa"}
OUR_CASE = {"nom": "Nom", "acc": "Acc", "instr": "Ins", "gen": "Gen", "loc": "Loc", "abl": "Abl", "dat": "Dat",
            "voc": "Voc"}


def ev_restrict(kind: str, value: str | None, rows, nbr_rows=None) -> dict:
    if kind in ("prev", "next"):
        tot = sum(k for _l, k in nbr_rows)
        return {"kind": kind, "neighbour": value, "n": tot,
                "share": round(dict(nbr_rows).get(value, 0) / tot, 4) if tot else None}
    c = Counter()
    for r in rows:
        if kind == "number" and r[5]:
            c["hit" if r[5] == value else "other"] += 1
        elif kind == "part" and r[6]:
            c["hit" if r[6] == "Part" else "other"] += 1
        elif kind == "case" and r[2]:
            c["hit" if r[2] == OUR_CASE[value] else "other"] += 1
        elif kind == "text":
            c["hit" if r[12] == value else "other"] += 1
        elif kind == "comp" and r[2] is not None:
            c["hit" if (r[2] == "Cpd" or r[3] == "Cpd") else "other"] += 1
    n = sum(c.values())
    return {"kind": kind, "value": value, "n": n, "share": round(c["hit"] / n, 4) if n else None}


__all__ = ["CLAIMED", "grammar_tags", "voice_of", "position_counts", "is_finite", "ev_gender", "ev_number",
           "ev_position", "ev_voice", "ev_class", "ev_deriv", "ev_gov", "ev_period", "ev_fem", "ev_morph",
           "ev_restrict", "period_kind", "claimed_classes", "restrict_kind", "morph_target", "caus_stems", "shares"]
