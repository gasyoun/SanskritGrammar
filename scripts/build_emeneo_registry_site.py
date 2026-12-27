#!/usr/bin/env python3
"""Build the static public learner/editorial projection from existing public sources."""
from pathlib import Path
import argparse
import csv
import json
import re

ROOT = Path(__file__).resolve().parent.parent
ED = ROOT / "data" / "emeneo_sandhi" / "editorial"
OUT = ROOT / "static" / "emeneau" / "registry.json"

def table(name):
    with (ED / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def build_registry():
    groups = [r for name in ("groups-01-05.tsv","groups-06-14.tsv","groups-15-21.tsv","groups-22-29.tsv") for r in table(name)]
    crosswalk = {r["group_id"]:r for r in table("crosswalk.tsv")}
    rules = table("rules.tsv")
    supplemental = {r["rule"]:r for r in table("supplemental-rules.tsv")}
    concordance = {r["rule"]:r for r in table("rule-concordance.tsv")}
    feedback = json.loads((ED / "feedback.json").read_text(encoding="utf8"))
    findings = table("findings.tsv")
    cards = table("cards.tsv")
    ids = [g["group_id"] for g in groups]
    assert ids == [str(n) for n in range(1,537)]
    assert [int(r["rule"]) for r in rules] == list(range(1,72))
    assert len(findings)==38 and len(cards)==7
    assert set(crosswalk) <= set(ids) and len(crosswalk)==57
    assert len(feedback)==97 and len(set(f["id"] for f in feedback))==97
    assert set(concordance)=={r["rule"] for r in rules}
    assert set(supplemental)=={r["rule"] for r in rules if r["role"]=="не найдено"}
    mapped = {did for row in crosswalk.values() for did in row["drill_ids"].split(",") if did}
    assert mapped == {f["id"] for f in feedback}
    out_groups=[]
    for g in groups:
        link=crosswalk.get(g["group_id"])
        text=link["group_rules"] if link else ""
        # Mentions are not guaranteed positive rule applications (some say "не §54").
        mentions=sorted({int(n) for n in re.findall(r"\d+",text) if 1<=int(n)<=71})
        out_groups.append({**g, "rule_mentions":mentions,"rules_note":text,
                           "mapping_known":link is not None,
                           "drill_ids":link["drill_ids"].split(",") if link and link["drill_ids"] else [],
                           "line_2019":link["line_2019"] if link else "",
                           "mapping_note":link["note"] if link else ""})
    out_rules=[]
    for r in rules:
        key=r["rule"]
        c=concordance[key]
        out_rules.append({**r,"supplemental":supplemental.get(key),
            "concordance":{"status":c["status"],"whitney":c["whitney_verified"],"whitney_urls":c["whitney_urls"].split(";"),
                           "panini":c["panini_links"].split(";"),"panini_urls":c["panini_urls"].split(";"),
                           "scope":c["scope_note"]}})
    lookup={g["group_id"]:g for g in out_groups}
    practice=[]
    for f in feedback:
        g=lookup[f["group_id"]]
        assert f["id"] in g["drill_ids"]
        practice.append({**f,"exercise":int(g["exercise"]),"ru_items":g["ru_items"]})
    return {"schema":1,"source":"Emeneau editorial registry; source groups and learner projection",
            "counts":{"groups":len(out_groups),"crosswalk_groups":len(crosswalk),"mapped_groups":sum(bool(g["drill_ids"]) for g in out_groups),
                      "rules":len(out_rules),"findings":len(findings),"cards":len(cards),"supplemental":len(supplemental),
                      "practice":len(practice)},
            "groups":out_groups,"rules":out_rules,"findings":findings,"cards":cards,"practice":practice}

def render_registry(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(",",":"))+"\n"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    data=render_registry(build_registry())
    if args.check:
        if not OUT.is_file() or OUT.read_text(encoding="utf8")!=data:
            raise SystemExit("CHECK FAIL: missing or stale Emeneau registry")
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(data,encoding="utf8")
    print("Emeneau registry is current")

if __name__=="__main__":
    main()
