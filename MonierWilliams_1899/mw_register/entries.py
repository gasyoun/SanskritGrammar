"""mw_register.entries — the register file claims.yml of the MW audit, generated from the
verdict table (H6058 stage 2). Never hand-edited: rerun build_mw_claims.py.

Schema (the five-register programme's, validated by scripts/claims_schema_validate.py):
work · synthesis · entries[id, loc, claim_ru, kind, verdict_fact, verdict_pedagogy,
falsifiable_as?, sources?, number?, ref?, note?]. `claim_ru` carries the English original —
the convention Whitney's register set for an English-language source.
"""
from __future__ import annotations

import yaml

WORK = "Monier-Williams, A Sanskrit-English Dictionary (Oxford 1899) — grammatical labels of the articles"
KIND = {"GEN": "rule", "CLASS": "rule", "VOICE": "rule", "DERIV": "rule", "GOV": "government",
        "POSITION": "typology", "PERIOD": "typology", "NUMBER": "rule", "FEM": "rule", "MORPH": "rule",
        "CITE": "rule", "RESTRICT": "rule"}
FALSIFIABLE = {
    "GEN": "do the gender-marked tokens of the lemma in DCS include a gender the label does not name",
    "CLASS": "does the DCS lemma table (and, as the systemic witness, Whitney) list the claimed present class",
    "VOICE": "do the lemma's finite tokens carry the claimed voice ending (active -ti / middle -te)",
    "DERIV": "does the corpus show the derived conjugation (Pass. tokens, a class-10 or -aya- causative lemma, a DCS tag)",
    "GOV": "do the lemma's argument-like dependents in the parsed texts carry the claimed case",
    "POSITION": "does the lemma stand where the label says (compound-internal, final member, free)",
    "PERIOD": "do the tokens of the described kind occur in the claimed text class",
    "NUMBER": "do the lemma's tokens carry the claimed number",
    "FEM": "does the feminine lemma in the claimed suffix exist in the corpus",
    "MORPH": "do the tokens of the headword's form carry the claimed analysis",
    "CITE": "not falsifiable on a corpus — the witness is the Aṣṭādhyāyī",
    "RESTRICT": "does the lemma occur only in the restricted category (number, participle, compound, neighbour, text)",
}
VOICE_Q = {"rarely": " (rarely)", "also": " (also)", "ep-also": " (in the epics also)", "Ved": " (in the Veda also)",
           "mostly": " (mostly)", "sometimes": " (sometimes)", "only": " (only)", None: ""}
DERIV_NAME = {"Caus": "causative", "Pass": "passive", "Desid": "desiderative", "Intens": "intensive", "Int": "intensive",
              "Denom": "denominative"}
PERIOD_NAME = {"Ved": "Vedic", "Vedic": "Vedic", "ep": "epic", "Class": "classical", "in later language": "late",
               "later": "late", "in the Brāhmaṇas": "Brāhmaṇa", "in the epics": "epic", "in the Purāṇas": "purāṇic"}
POS_NAME = {"final-member": "at the end of compounds (ifc.)", "in-compound": "in compounds",
            "initial-member": "at the head of compounds (ibc.)"}
NUM_NAME = {"pl": "plural", "du": "dual", "sg": "singular"}
NUM_ABBR = {"pl": "pl.", "du": "du.", "sg": "sg."}
REASON_TEXT = {
    "lemma-not-in-dcs": "lemma not in the DCS lemma table", "below-exposure": "below the pre-registered exposure",
    "kind-not-attested": "the described kind of token does not occur", "not-a-corpus-question": "not a corpus question",
    "known-defect-d1": "defect Д1", "known-defect-d2": "defect Д2", "no-relation": "no parser relation for a compound complement",
    "non-corpus-category": "the restriction is not a corpus category", "untagged": "untagged in the corpus",
    "probe-gap": "probe gap", "harvest-fp": "harvester false positive",
}


def ru(n: int) -> str:
    """286525 → '286 525'."""
    return f"{n:,}".replace(",", "\u202f")


def pc(x, d: int = 1) -> str:
    """0.0633 → '6,3 %'."""
    return "—" if x is None else f"{100 * x:.{d}f}".replace(".", ",") + " %"


def harvester_precision(per: dict, frame: dict, total_frame: int) -> str:
    """Rule П4: the harvester's false-positive share of a family is not above 10 %. The sentence is
    written from the table — a family above it is called a draft, otherwise none is (H8709)."""
    by = {f: (v["harvest_fp"], v["sampled"]) for f, v in per.items()}
    worst = max(by, key=lambda f: by[f][0] / max(by[f][1], 1))
    share = by[worst][0] / max(by[worst][1], 1)
    if share > 0.10:
        return (f"Доля ложных срабатываний сборщика по семьям не выше 10 % (П4), кроме {worst}: {by[worst][0]} из "
                f"{by[worst][1]} — паттерн этой семьи ({pc(frame[worst] / total_frame)} рамки) остаётся черновым.")
    return (f"Доля ложных срабатываний сборщика не выше 10 % (П4) ни в одной семье; самая высокая — {worst}: "
            f"{by[worst][0]} из {by[worst][1]} ({pc(share, 0)}).")


RESTRICT_STREAM_NOTE = ("С 29-11-2026 (H8709) семья RESTRICT перевыбрана из своего потока `random.Random(6060)` при "
                        "перекрытом шаблоне; общий поток расходует розыгрыши рамки первой версии, поэтому выборки "
                        "остальных 11 семей байт в байт равны опубликованным (поправка — в `amendments`, прочтение — "
                        "в `_readings` файла адъюдикации).")


def root_of(c: dict) -> str:
    return c.get("root") or c["lemma"]


def gender_label(c: dict) -> str:
    g, fem = c["g"], c.get("fem")
    if fem and set(g) == {"m", "f", "n"}:
        return f"mf({fem})n."
    if fem:
        return " ".join(g) + f"({fem})."
    return " ".join(g) + "."


def statement(c: dict) -> str:
    f, lem, root = c["family"], c["lemma"], root_of(c)
    if f == "GEN":
        s = f"{lem} is {gender_label(c)}"
        for q, g in c.get("variants") or []:
            s += f" ({q} {g}.)"
        return s
    if f == "CLASS":
        return f"√{root} forms its present according to class {c['cls']}"
    if f == "VOICE":
        return f"{lem} (√{root}) takes the {c['voice']} voice{VOICE_Q.get(c.get('q'), '')}"
    if f == "DERIV":
        return f"{lem} (√{root}) has a {DERIV_NAME[c['d']]}" + (f" in the {c['voice']} voice" if c.get("voice") else "")
    if f == "GOV":
        return f"{lem} governs " + ("a compound as its complement" if not c["cases"] else " or ".join(c["cases"]) + ".")
    if f == "POSITION":
        q = {"only": "only ", "always": "always ", "mostly": "mostly ", "sometimes": "sometimes ",
             "rarely": "rarely "}.get(c.get("q"), "")
        return f"{lem} stands {q}{POS_NAME[c['pos']]}"
    if f == "PERIOD":
        what = f"the ending {c['form']}" if c.get("form") else f"the {c['label']} form"
        return f"{what} of {lem} is {PERIOD_NAME.get(c['period'], c['period'])}"
    if f == "NUMBER":
        also = c.get("q") == "also" or c.get("g") is None
        return f"{lem} is used in the {NUM_NAME[c['num']]}" + (" (also)" if also else "")
    if f == "FEM":
        return f"{lem} forms a feminine in -{c['fem']}" + (" in compounds" if c.get("ifc") else "")
    if f == "MORPH":
        if c.get("cases"):
            return f"{lem} is {' or '.join(x + '.' for x in c['cases'])} {NUM_ABBR.get(c.get('n'), '')} of its base"
        return f"{lem} is the {c.get('t') or c.get('k')} of its base"
    if f == "CITE":
        return f"the formation of {lem} is referred to {c['au']} {c.get('ref') or '(no number)'}"
    scope = c["quote"].split(c["m"], 1)[1][:48] if c["m"] in c["quote"] else ""
    scope = scope.split(")")[0].split(";")[0].split(",")[0].strip()
    return f"{lem} occurs {c['m']} {scope}"  # RESTRICT


def note_of(c: dict, r: dict, official: bool = False) -> str:
    """official: the window reading is the GOV verdict (its validation passed), so the tree reading is reported."""
    parts = ["«" + c["quote"].strip("…") + "»"]
    if r.get("verdict_fact") == "UNTESTABLE" and r.get("reason"):
        parts.append("UNTESTABLE — " + REASON_TEXT.get(r["reason"], r["reason"]))
    if r.get("window"):  # GOV is read twice (H8710); the reading that does not rule is reported beside the verdict
        other = r["tree"] if official else r["window"]
        parts.append(f"{'tree' if official else 'window (draft)'} reading: {other['verdict_fact']}"
                     + (f" — {REASON_TEXT.get(other['reason'], other['reason'])}" if other["reason"] else ""))
    if r.get("window_period"):
        parts.append("window by text class (draft): " + ", ".join(f"{x['class']} {x['verdict_fact']}"
                                                                for x in r["window_period"]["classes"]))
    if r.get("note"):
        parts.append("Adjudication: " + r["note"])
    if r.get("whitney"):
        parts.append(f"Whitney's class: {r['whitney']}")
    if r.get("attested_in_claimed_class"):
        parts.append("attested in the claimed class under the literal reading")
    if r.get("proxy_root"):
        parts.append("judged on the bare root as a proxy — the prefixed verb has no DCS lemma")
    if r.get("lemma_fix"):
        parts.append(f"DCS lemma/form used: {r['lemma_fix']}")
    return " · ".join(parts)


def entries(sample: list[dict], stats: dict, pin: str) -> list[dict]:
    by_id = {r["id"]: r for r in stats["claims"]}
    official = (stats["summary"].get("gov_window") or {}).get("status") == "official"
    out = []
    for c in sample:
        r = by_id[c["id"]]
        e = {"id": c["id"], "loc": f"col. {c['pc']} (article {c['L']})", "claim_ru": statement(c),
             "kind": "universality" if c["family"] == "RESTRICT" and c.get("w") in ("only", "always", "never")
             else KIND[c["family"]],
             "falsifiable_as": FALSIFIABLE[c["family"]],
             "verdict_fact": r["verdict_fact"], "verdict_pedagogy": r["verdict_pedagogy"]}
        if c["family"] != "CITE":
            e["sources"] = ["dcs"]
        if r.get("number"):
            e["number"] = r["number"]
        e["ref"] = f"DCS pin {pin[:12]} · verify_mw_claims_dcs.py · data/mw_claim_stats.json"
        e["note"] = note_of(c, r, official)
        out.append(e)
    return out


def tally(stats: dict) -> dict:
    """The numbers the synthesis and the report both speak from."""
    s = stats["summary"]
    per = s["per_family"]
    cnt = {k: sum(v["counts"][k] for v in per.values()) for k in ("TRUE", "OVERSTATED", "FALSE", "UNTESTABLE")}
    tested = cnt["TRUE"] + cnt["OVERSTATED"] + cnt["FALSE"]
    w = s.get("class_under_whitney") or {}
    return {"cnt": cnt, "tested": tested, "judged": stats["meta"]["judged_claims"],
            "sampled": stats["meta"]["sampled_claims"],
            "class_dcs": (per["CLASS"]["counts"]["TRUE"],
                          sum(per["CLASS"]["counts"][k] for k in ("TRUE", "FALSE"))),
            "class_whitney": (w.get("TRUE", 0), w.get("TRUE", 0) + w.get("FALSE", 0)),
            "gen": s["supplementary_pooled_tokens"]["GEN"], "fw": s["frame_weighted"]}


def synthesis(stats: dict, frame: dict) -> str:
    t = tally(stats)
    cnt, tested, g = t["cnt"], t["tested"], t["gen"]
    reasons = {}
    for v in stats["summary"]["per_family"].values():
        for k, x in v["untestable_reasons"].items():
            reasons[k] = reasons.get(k, 0) + x
    d_t, d_n = t["class_dcs"]
    w_t, w_n = t["class_whitney"]
    par = [
        f"{t['judged']} grammatical labels of Monier-Williams (1899), a seeded stratified sample of "
        f"{t['sampled']} drawn from a mechanical frame of {sum(frame.values()):,} claims in {len(frame)} families, "
        f"were run against the Digital Corpus of Sanskrit (pin {stats['meta']['pin'][:12]}, "
        f"{stats['meta']['n_tokens']:,} tokens) under thresholds committed before the first probe ran. "
        f"{tested} labels could be tested: {cnt['TRUE']} are confirmed ({100 * cnt['TRUE'] / tested:.0f} % of the "
        f"testable), {cnt['OVERSTATED']} are overstated and {cnt['FALSE']} are false. The other {cnt['UNTESTABLE']} "
        f"({100 * t['fw']['UNTESTABLE']:.0f} % frame-weighted) the corpus cannot address — the word is not a DCS "
        f"lemma ({reasons.get('lemma-not-in-dcs', 0)}) or occurs too seldom ({reasons.get('below-exposure', 0)}), the "
        f"label is a rule citation and not a question of usage ({reasons.get('not-a-corpus-question', 0)}), or the "
        f"corpus does not index the category (syntax trees cover 3.9 % of the tokens; desideratives and intensives "
        f"are not lemmatised as such).",
        "Where the corpus sees the word, the gender labels hold almost perfectly — pooled over the sampled gender "
        f"claims, {g['tokens_outside_the_label']} of {g['pooled_tokens']:,} gender-marked tokens "
        f"({100 * g['outside_share']:.1f} %, 95 % CI {g['wilson95'][0]:.1f}–{g['wilson95'][1]:.1f}) carry a gender "
        "the label does not name — and so do the one-off analyses of inflected forms and the passive and causative "
        "wherever MW lists them. The weak labels are the usage labels: 'ifc.' and 'in comp.' for words that mostly "
        "stand free, 'm. pl.' for words the corpus also uses in the singular, and the Ā. half of 'P. Ā.', the middle "
        "voice thinning out after the Vedic period. Present classes disagree with the DCS lemma table in "
        f"{d_n - d_t} of {d_n} testable cases and with Whitney in {w_n - w_t} of {w_n}.",
        "A dictionary is a reference, not a course: verdict_pedagogy is JUSTIFIED wherever the fact holds or the "
        "corpus is silent, FREQUENCY-HIDDEN where the label overstates, MISLEADING where the corpus contradicts it.",
    ]
    return "\n\n".join(par)


def register_yaml(sample: list[dict], stats: dict, frame: dict, pin: str) -> str:
    doc = {"work": WORK, "synthesis": synthesis(stats, frame), "entries": entries(sample, stats, pin)}
    head = ("# claims.yml — verifiable-assertion register for MonierWilliams_1899\n"
            "# @generated by build_mw_claims.py (H6058) — do not edit; rerun the script.\n"
            "# Source of every entry: data/mw_claim_sample.jsonl (stage 1) × data/mw_claim_stats.json (stage 2).\n"
            "# ids MW-<family>-<n> are append-only and fixed by the harvester's text order.\n")
    return head + yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=1000)
