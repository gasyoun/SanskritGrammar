"""mw_verify.verdicts — the pre-registered rules that turn a probe's evidence into a verdict.

verdict_fact TRUE | OVERSTATED | FALSE | UNTESTABLE (with a reason code when untestable);
verdict_pedagogy for a descriptive reference: TRUE → JUSTIFIED, OVERSTATED → FREQUENCY-HIDDEN
(the label hides the frequency of what it omits or overstates), FALSE → MISLEADING,
UNTESTABLE → JUSTIFIED. Every threshold comes from the 'thresholds' block of the
pre-registration; nothing is tuned here.
"""
from __future__ import annotations

from .probes import grammar_tags

UNTESTABLE_REASONS = {
    "lemma-not-in-dcs": "the MW lemma has no exact match in the DCS lemma table",
    "below-exposure": "fewer classifiable tokens than the pre-registered minimum",
    "kind-not-attested": "the described kind of token does not occur in the corpus",
    "not-a-corpus-question": "a rule citation — the witness is the Aṣṭādhyāyī, not a corpus",
    "known-defect-d1": "a past tense — defect Д1: DCS Tense=Past lumps the preterites",
    "known-defect-d2": "the corpus does not index this category — defect Д2",
    "no-relation": "the parser has no relation for a compound complement",
    "non-corpus-category": "the restriction names a sense or a position inside a text",
    "untagged": "the corpus leaves the claimed feature untagged on most tokens of the form",
    "probe-gap": "the corpus cannot see this phenomenon — a documented gap of the probe",
}


def _out(vf, reason=None, number="", note=""):
    ped = {"TRUE": "JUSTIFIED", "OVERSTATED": "FREQUENCY-HIDDEN", "FALSE": "MISLEADING"}.get(vf, "JUSTIFIED")
    return {"verdict_fact": vf, "verdict_pedagogy": ped, "reason": reason, "number": number, "note": note}


def untestable(code, number=""):
    return _out("UNTESTABLE", code, number, UNTESTABLE_REASONS[code])


def pct(x):
    return "—" if x is None else f"{100 * x:.1f} %"


def by_share_low(s, true_at, over_at, number):
    """A claim that a share is high: TRUE at or above true_at, OVERSTATED down to over_at, FALSE below."""
    return _out("TRUE" if s >= true_at else "OVERSTATED" if s >= over_at else "FALSE", None, number)


def by_share_high(s, true_max, over_max, number):
    """A claim that a share is low: TRUE up to true_max, OVERSTATED up to over_max, FALSE above."""
    return _out("TRUE" if s <= true_max else "OVERSTATED" if s <= over_max else "FALSE", None, number)


def v_gen(c, ev, T, exposure):
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} gender-marked tokens")
    sh, mw = ev["shares"], set(c["g"])
    number = (f"DCS {ev['n']} gender-marked tokens: " + ", ".join(f"{g} {pct(s)}" for g, s in sh.items())
              + f"; MW claims {' '.join(sorted(mw))}")
    outside = max((s for g, s in sh.items() if g not in mw), default=0.0)
    v = _out("FALSE" if outside >= T["false_min"] else "OVERSTATED" if outside >= T["attested_min"] else "TRUE",
             None, number)
    for q, g in c.get("variants") or []:
        if q not in ("rarely", "occasionally"):
            continue
        s = sh.get(g, 0.0)
        if ev["n"] >= T["variant_n_min"]:
            vv = by_share_low(s, T["variant_true_max"], T["variant_false_min"], number + f"; variant '{q} {g}' at {pct(s)}")
            if vv["verdict_fact"] in ("FALSE", "OVERSTATED") and (s == 0 or outside < T["attested_min"]):
                vv["note"] = "verdict from the qualified variant"
                v = vv
        break
    return v


def v_number(c, ev, T, exposure):
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} tokens")
    s, num = ev["shares"].get(c["num"], 0.0), c["num"]
    number = f"DCS {ev['n']} tokens: " + ", ".join(f"{k} {pct(x)}" for k, x in ev["shares"].items()) + f"; MW '{c['m']}'"
    if c.get("g") is None:  # a parenthesised '(pl. …)' / '(also pl.)' note attests the number
        return _out("TRUE" if s >= T["also_true"] else "OVERSTATED" if s >= T["also_over"] else "FALSE", None, number)
    return by_share_low(s, T["main_true"], T["main_over"], number)


def v_voice(c, ev, T, exposure, both_claimed, period=None, Tperiod=None):
    v, q = c["voice"], c.get("q")
    if q in ("ep-also", "Ved") and period is not None:
        return v_period(c, period, Tperiod or {}, 1)
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} finite tokens with an unambiguous ending")
    s = ev["shares"].get(v, 0.0)
    number = (f"DCS {ev['n']} classified finite tokens: P {pct(ev['shares'].get('P', 0))}, "
              f"Ā {pct(ev['shares'].get('Ā', 0))}; MW '{c['m']}'{' ' + q if q else ''}")
    if q == "rarely":
        return _out("TRUE" if 0 < s <= T["rarely_true_max"] else
                    "OVERSTATED" if s <= T["rarely_false_min"] else "FALSE", None, number)
    if q == "also":
        return _out("TRUE" if s >= T["also_true"] else "OVERSTATED" if s >= T["also_over"] else "FALSE", None, number)
    if both_claimed:
        return _out("TRUE" if s >= T["both_true"] else "OVERSTATED" if s >= T["both_over"] else "FALSE", None, number)
    return by_share_low(s, T["single_true"], T["single_over"], number)


def v_class(c, ev, T, found, whitney=None):
    if not found:
        return untestable("lemma-not-in-dcs")
    if not ev["dcs_classes"]:
        return untestable("below-exposure", "no class information in the DCS lemma table")
    ok = c["cls"] in ev["dcs_classes"]
    number = f"DCS lemma.grammar classes {ev['dcs_classes']}; MW cl. {c['cls']}"
    if ev["aya_share"] is not None and ev["aya_usable"]:
        number += f"; causative -aya- stem in {pct(ev['aya_share'])} of {ev['n_finite']} finite tokens"
    out = _out("TRUE" if ok else "FALSE", None, number)
    if whitney:  # the systemic-fact witness of rule D-B, reported beside the pre-registered one
        out["whitney"] = ("UNTESTABLE" if not whitney["classes"] else
                          "TRUE" if c["cls"] in whitney["classes"] else "FALSE")
        out["number"] += f"; Whitney {sorted(whitney['classes']) or '—'}"
    return out


def v_deriv(c, ev, T, exposure, found):
    d = c["d"]
    if not found:
        return untestable("lemma-not-in-dcs")
    if d == "Pass":
        w = ev["pass_tokens"]
        number = f"DCS {w} tokens with feat_voice = Pass of {ev['n']}"
        if w >= T["tokens_true"]:
            return _out("TRUE", None, number)
        if ev["n"] >= T["false_base_min"]:
            return _out("OVERSTATED" if w else "FALSE", None, number)
        return untestable("below-exposure", number)
    if d == "Caus":
        aya_ok = ev["aya_usable"] and ev["aya_tokens"] >= T["tokens_true"]
        caus_ok = ev.get("caus_tokens", 0) >= T["tokens_true"]
        number = (f"DCS class-10 entry {'present' if 10 in ev['dcs_classes'] else 'absent'}; "
                  f"{ev.get('caus_tokens', 0)} tokens of the causative lemma(s) {ev.get('caus_lemmas') or '—'}; "
                  f"{ev['aya_tokens']} finite tokens with a -aya- stem under the root lemma of {ev['n']}"
                  + ("" if ev["aya_usable"] else " (an i/ī root: -aya- is its own class-1 present, not used)"))
        if 10 in ev["dcs_classes"] or caus_ok or aya_ok:
            return _out("TRUE", None, number)
        if ev.get("caus_tokens", 0) or ev["aya_tokens"]:
            return _out("OVERSTATED", None, number + " — attested once or twice")
        if ev["n"] >= T["false_base_min"]:
            return _out("FALSE", None, number)
        return untestable("below-exposure", number)
    tag = {"Desid": "Desid", "Intens": "Int", "Int": "Int", "Denom": "Denom"}[d]
    number = f"DCS lemma.grammar tags {ev['dcs_tags'] or '—'}"
    if tag in ev["dcs_tags"]:
        return _out("TRUE", None, number)
    return untestable("known-defect-d2", number)


def v_gov(c, ev, T, exposure, found):
    if not found:
        return untestable("lemma-not-in-dcs")
    if not c["cases"]:
        return untestable("no-relation", "'(comp.)'")
    if ev["n_dep"] < exposure:
        return untestable("below-exposure", f"{ev['n_dep']} argument-like dependents in the 74 tree texts")
    sh = ev["shares"]
    number = (f"DCS {ev['governors']} tokens in tree texts, {ev['n_dep']} argument-like dependents: "
              + ", ".join(f"{k} {pct(s)}" for k, s in sh.items()) + f"; MW '{c['m']}'")
    if len(c["cases"]) == 1:
        return by_share_low(sh.get(c["cases"][0], 0.0), T["single_true"], T["single_over"], number)
    union = sum(sh.get(x, 0.0) for x in c["cases"])
    each = min(sh.get(x, 0.0) for x in c["cases"])
    if union >= T["single_true"]:
        return _out("TRUE" if each >= T["alt_each_min"] else "OVERSTATED", None, number)
    return _out("OVERSTATED" if union >= T["single_over"] else "FALSE", None, number)


def v_gov_window(c, ev, W, exposure, found):
    """The window rule of GOV — the pre-registered block gov_window (H8710): the share of the claimed
    case in the windows against the class baseline, read as the excess over it."""
    if not found:
        return untestable("lemma-not-in-dcs")
    if not c["cases"]:
        return untestable("no-relation", "'(comp.)'")
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} cased tokens in the windows")
    u = ev["union"]
    number = (f"DCS {ev.get('tokens', '—')} tokens, {ev['n']} cased tokens in their windows (±{ev['window']}): "
              + ", ".join(f"{x} {pct(s['share'])} against baseline {pct(s['baseline'])}" for x, s in ev["each"].items())
              + f"; excess {pct(u['excess'])}; MW '{c['m']}'")
    if not u["significant"] or u["excess"] < W["over"]:
        return _out("FALSE", None, number)
    if u["excess"] < W["true"] or (len(c["cases"]) > 1 and not all(s["significant"] and s["excess"] >= W["alt_each_min"]
                                                                   for s in ev["each"].values())):
        return _out("OVERSTATED", None, number)
    return _out("TRUE", None, number)


def v_position(c, ev, T, exposure, found):
    if not found:
        return untestable("lemma-not-in-dcs")
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} case-bearing tokens")
    s, q = ev["share"], c.get("q")
    number = (f"DCS {ev['n']} tokens: compound-internal {ev['counts'].get('internal', 0)}, final member "
              f"{ev['counts'].get('final', 0)}, free {ev['counts'].get('free', 0)}; share {pct(s)}; MW '{c['m']}'")
    if q == "rarely":
        return _out("TRUE" if s <= T["rarely_max"] else "OVERSTATED" if s <= T["true"] else "FALSE", None, number)
    if q == "sometimes":
        return _out("TRUE" if s >= T["sometimes"] else "OVERSTATED" if s >= 0.05 else "FALSE", None, number)
    return by_share_low(s, T["only"] if q in ("only", "always") else T["mostly"] if q == "mostly" else T["true"],
                        T["over"], number)


def v_period(c, ev, T, exposure, found=True):
    if ev["kind"] == "defect":
        return untestable("known-defect-d1", c.get("label"))
    if not found or ev["n"] < exposure:
        return untestable("kind-not-attested", f"kind {ev['kind']} '{ev['value']}'")
    claimed = c["_claimed"]
    inside = sum(v for k, v in ev["by_class"].items() if k in claimed)
    s = inside / ev["n"]
    number = (f"DCS {ev['n']} tokens of the kind: " + ", ".join(f"{k} {v}" for k, v in sorted(ev["by_class"].items()))
              + f"; claimed class {'/'.join(claimed)} holds {pct(s)}")
    out = _out("TRUE", None, number) if s >= T["share_true"] else _out("OVERSTATED" if inside else "FALSE", None, number)
    # the literal reading beside the pre-registered one: 'also in the epics' only claims occurrence
    out["attested_in_claimed_class"] = bool(inside)
    return out


def v_fem(c, ev, T, exposure, found):
    if not found:
        return untestable("lemma-not-in-dcs")
    number = (f"DCS {ev['fem_tokens']} Fem tokens of {ev['fem_lemma_count']} feminine lemma(s) in -{ev['suffix']}"
              f"{' ending in the word' if ev['compound'] else ''} {ev['fem_lemmas'][:4]}; base word {ev['base_n']} tokens")
    if ev["fem_tokens"] >= T["tokens_true"]:
        return _out("TRUE", None, number)
    if ev["fem_tokens"]:
        return _out("OVERSTATED", None, number)
    if ev["base_n"] >= T["false_base_min"]:
        return _out("FALSE", None, number)
    return untestable("below-exposure", number)


def v_morph(c, ev, T, exposure):
    if ev["target"][0] == "defect":
        return untestable("known-defect-d1", c["m"])
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} tokens of the form")
    tagged = ev["n"] - ev["untagged"]
    if tagged < exposure or ev.get("tagged_share", 0) >= 0.5:
        return untestable("untagged", f"{ev['untagged']} of {ev['n']} tokens carry no {ev['target'][0]} tag")
    share = ev["hit"] / tagged
    number = (f"DCS {ev['n']} tokens of the form ({ev['untagged']} untagged for {ev['target'][0]}): "
              + ", ".join(f"{k} {v}" for k, v in sorted(ev["analyses"].items()))
              + f"; claimed {':'.join(str(x) for x in ev['target'] if x)} covers {pct(share)} of the tagged")
    return by_share_low(share, T["true"], T["over"], number)


def v_restrict(c, ev, T, exposure, found):
    kind = ev.get("kind")
    if kind == "non_corpus":
        return untestable("non-corpus-category", ev.get("value") or "")
    if not found:
        return untestable("lemma-not-in-dcs")
    if ev["n"] < exposure:
        return untestable("below-exposure", f"{ev['n']} tokens")
    number = f"DCS share {pct(ev['share'])} over {ev['n']} tokens ({kind}{', ' + str(ev.get('value') or ev.get('neighbour')) if ev.get('value') or ev.get('neighbour') else ''}); MW '{c['m']}'"
    if kind in ("prev", "next"):
        return by_share_low(ev["share"], T["neighbour_true"], T["neighbour_over"], number)
    return by_share_low(ev["share"], T["only_true"], T["only_over"], number)


def v_cite(c, ref_ok):
    roman = {"i": 1, "v": 5, "x": 10}
    return untestable("not-a-corpus-question",
                      f"sūtra reference {c.get('ref') or '—'} {'well-formed' if ref_ok else 'MALFORMED'}")


__all__ = ["untestable", "v_gen", "v_number", "v_voice", "v_class", "v_deriv", "v_gov", "v_gov_window", "v_position",
           "v_period", "v_fem", "v_morph", "v_restrict", "v_cite", "UNTESTABLE_REASONS"]
