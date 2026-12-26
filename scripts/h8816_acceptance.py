"""H8816 offline acceptance gates; source text and private snapshots never exported."""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = Path("reports/buhler-2027-first-batch")
SOURCE = Path("BuhlerLeitfaden_1923/Buhler_Unicode.mdx")
SIBLING_REV = "f9073a84e2daf4134797507ce0fa026c2b4d24c7"
SOURCE_SHA = "adcece46e2fa44e5eb83ab7855a195804a2d1a21b9fcdef3562a20fe45b2d0a9"
MANIFEST_SHA = "066ee2e2bd9b9e56a08abfca0c02240973cb2366b874cdfea340f1d90e1529e5"
LESSONS = {
 "XVIII": {"bounds": (2300,2427), "rules": [(2302,2302),(2304,2306),(2308,2322),(2324,2326),(2328,2328),(2330,2349)], "subs": [("2a",2304,2306),("3a",2310,2312),("3b",2314,2316),("3c",2318,2318),("3d",2320,2322),("6.paradigm",2332,2349)], "vocab": (2352,2418), "verse": (7,2420,2422), "sa":2424,"ru":2426,"counts":(13,13)},
 "XXX": {"bounds": (4123,4330), "rules": [(4125,4125),(4127,4249),(4251,4251),(4253,4255),(4257,4257),(4259,4269)], "subs": [("2a",4129,4143),("2b",4145,4249), *[(f"2b.{i}",4145+2*i,4145+2*i) for i in range(1,6)], *[(f"2b.note.{i}",4235+2*i,4235+2*i) for i in range(1,6)], ("6a",4261,4261),("6b",4263,4263),("6c",4265,4269)], "vocab": (4271,4325), "verse":None,"sa":4327,"ru":4329,"counts":(11,11)},
 "XXXI": {"bounds": (4331,4578),"rules":[(4335,4415),(4417,4455),(4457,4489),(4491,4513),(4515,4519)], "subs":[("1.table",4337,4415),("2.ordinals",4419,4453),("2.feminine",4455,4455),("3a",4459,4459),("3b",4461,4461),("3c",4463,4469),("3d",4471,4479),("3e",4481,4481),("3zh",4483,4483),("3z",4485,4485),("3i",4487,4487),("3k",4489,4489),("4a",4493,4501),("4b",4503,4513)], "vocab":(4521,4569),"verse":(20,4571,4573),"sa":4575,"ru":4577,"counts":(9,10)},
}
STREAMS = ("russian_grammar","whitney","panini","dcs","textbook_parallel","russian_lexical")
SELECTED = {
 "XVIII":[("R3d",2322,"kārayati"),("R3d",2322,"śrāvayati")],
 "XXX":[("SA-RU.4",4327,"तप्तुं"),("SA-RU.1",4327,"द्रष्टुमागच्छन्")],
 "XXXI":[("R5",4517,"viṅśatir"),("R3z",4485,"aṣṭau")],
}
def sha(b): return hashlib.sha256(b).hexdigest()
def fail(msg): raise ValueError(msg)
def json_unique(path):
    def hook(pairs):
        out={}
        for k,v in pairs:
            if k in out: fail("duplicate JSON key: "+k)
            out[k]=v
        return out
    return json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=hook)

def preflight(manifest, cache, pinned_sha=MANIFEST_SHA):
    if not manifest.is_file() or sha(manifest.read_bytes()) != pinned_sha:
        fail("immutable manifest missing or modified")
    m=json_unique(manifest)
    expected={f"{r}|{d}_ru" for r in ("kf","Sru","tap","dfS") for d in ("mw","apte","pwg")}
    if set(m)!=expected or len({x["page_sha256"] for x in m.values()})!=5:
        fail("manifest key/page count mismatch")
    try: texts=json_unique(cache/"verified_ru.json")
    except (OSError,ValueError): texts={}
    errors=[]
    for key,row in sorted(m.items()):
        page=cache/"canonical"/(row["head"]+".html")
        if not page.is_file() or sha(page.read_bytes())!=row["page_sha256"]: errors.append(key+": page absent/changed")
        text=texts.get(key)
        if not isinstance(text,str) or sha(text.encode("utf-8"))!=row["sha256"]: errors.append(key+": text absent/changed")
    for key in sorted(set(texts)-expected): errors.append(key+": unexpected text key")
    return errors

def split_ru(text):
    items=[]; depth=0; buf=""
    for c in text:
        if c=="(": depth+=1
        elif c==")": depth-=1
        if depth<0: fail("unbalanced Russian exercise parentheses")
        if c in ".!?" and depth==0:
            if buf.strip(): items.append(buf.strip())
            buf=""
        else: buf+=c
    if depth: fail("unbalanced Russian exercise parentheses")
    if buf.strip(): items.append(buf.strip())
    return items

def inventory(root=ROOT):
    path=root/SOURCE
    if sha(path.read_bytes())!=SOURCE_SHA: fail("pinned edition altered")
    lines=path.read_text(encoding="utf-8").splitlines()
    rows=[]
    for lesson,c in LESSONS.items():
        def add(suffix,kind,lo,hi,direction="-",ordinal="-",span=None,_lesson=lesson,_c=c):
            if not _c["bounds"][0]<=lo<=hi<=_c["bounds"][1]: fail("out of lesson")
            text=span if span is not None else "\n".join(lines[lo-1:hi])
            rows.append(dict(id=_lesson+"."+suffix,lesson=_lesson,kind=kind,direction=direction,ordinal=ordinal,
                             line_start=lo,line_end=hi,span_sha256=sha(text.encode("utf-8"))))
        for i,(lo,hi) in enumerate(c["rules"],1):
            if not re.match(rf"^{i}\\?\.",lines[lo-1]): fail("top-level numbering drift")
            add("R"+str(i),"rule",lo,hi,ordinal=str(i))
        for s,lo,hi in c["subs"]: add("R"+s,"subitem",lo,hi,ordinal=s)
        if c["verse"]:
            n,lo,hi=c["verse"]; add(f"verse.{n}","reading",lo,hi,"SA",str(n))
        add("vocab","vocabulary",*c["vocab"])
        sa=[x.strip() for x in re.split("[।॥]",lines[c["sa"]-1]) if x.strip()]
        ru=split_ru(lines[c["ru"]-1])
        if (len(sa),len(ru))!=c["counts"]: fail("exercise denominator drift: "+lesson)
        for d,items,ln in (("SA-RU",sa,c["sa"]),("RU-SA",ru,c["ru"])):
            for i,t in enumerate(items,1): add(f"{d}.{i}","exercise",ln,ln,d,str(i),t)
    if len({r["id"] for r in rows})!=len(rows): fail("duplicate item ID")
    return rows

def selected_rows(root=ROOT):
    lines=(root/SOURCE).read_text(encoding='utf-8').splitlines()
    out=[]
    for lesson,items in SELECTED.items():
        for i,(suffix,ln,form) in enumerate(items,1):
            if form not in lines[ln-1]: fail('selected surface span missing: '+lesson+' '+form)
            out.append(dict(id=f'{lesson}.lex.{i}',item_id=lesson+'.'+suffix,line=ln,surface=form,selection_reason='Instantiates the lesson rule or contextual distinction',source=str(SOURCE.as_posix())))
    return out


def question_ids(rows):
    ids={}
    for row in rows:
        kind=row["kind"]; item=row["id"]
        # Rule parents are rollups where subitems exist, but remain separately searchable as printed claims.
        for stream in STREAMS[:5]:
            if stream in ("russian_grammar","whitney","panini") and kind in ("rule","subitem"):
                ids[(item,stream)] = None
            elif stream in ("dcs","textbook_parallel") and kind=="exercise" and row["direction"]=="SA-RU":
                ids[(item,stream)] = None
            else:
                ids[(item,stream)] = "Not a rule question or Sanskrit exercise witness in this stream"
    for lesson,selected in SELECTED.items():
        for i,(item,ln,form) in enumerate(selected,1):
            ids[(f"{lesson}.lex.{i}","russian_lexical")]=None
    return ids

def seed(rows):
    return [dict(item_id=i,stream=s,status="excluded" if reason else "unsearched",reason=reason or "",evidence=[],reviewed=False)
            for (i,s),reason in question_ids(rows).items()]

def lint(rows, ledger, root=ROOT, reviews=None):
    reviews = reviews or {}
    expected=question_ids(rows); seen=set(); errors=[]
    for row in ledger:
        k=(row.get("item_id"),row.get("stream"))
        if k not in expected or k in seen: errors.append(f"unknown/duplicate question {k}"); continue
        seen.add(k); status=row.get("status"); reason=row.get("reason",""); evidence=row.get("evidence",[])
        if status not in {"unsearched","unresolved","proposed","supported","excluded"}: errors.append(f"{k}: invalid status")
        if expected[k] and (status!="excluded" or reason!=expected[k]): errors.append(f"{k}: fixed exclusion changed")
        if status in {"excluded","unresolved","proposed","supported"} and not reason.strip(): errors.append(f"{k}: reason required")
        if status=="supported":
            receipt=reviews.get('|'.join(k),{})
            if not row.get('reviewed') or not evidence or receipt.get('verdict')!='PASS' or not receipt.get('reviewer') or receipt.get('evidence_sha256')!=sha(dump(evidence).encode('utf-8')):
                errors.append(f'{k}: supported requires separate verifier receipt bound to evidence')
        if status=="excluded" and not expected[k]:
            receipt=reviews.get('|'.join(k),{})
            if not row.get('reviewed') or receipt.get('verdict')!='EXCLUDE' or not receipt.get('reviewer') or receipt.get('reason_sha256')!=sha(reason.encode('utf-8')):
                errors.append(f'{k}: discretionary exclusion requires separate review')
        if row.get('reviewed') and status not in {'supported','excluded'}: errors.append(f'{k}: review only on supported/excluded')
        if status in {"unsearched","excluded"} and evidence: errors.append(f"{k}: unexpected evidence")
        if status in {"proposed","supported"} and not evidence: errors.append(f"{k}: missing evidence")
        for e in evidence:
            if not isinstance(e,dict): errors.append(f"{k}: malformed evidence"); continue
            path=e.get("path",""); lo=e.get("line"); excerpt=e.get("excerpt",""); relation=e.get("relation")
            if relation!=k[1]: errors.append(f"{k}: evidence stream mismatch")
            prefixes={'whitney':('WhitneyGrammar_1889/',),'dcs':('BuhlerLeitfaden_1923/corpus_layer/',),'textbook_parallel':('KnauerFrazy_1908/','KocherginaUchebnik_1998/'),'panini':('Panini/','reports/buhler-2027-first-batch/panini-evidence/'),'russian_grammar':('KocherginaUchebnik_1998/','Zalizniak','KnauerFrazy_1908/'),'russian_lexical':('reports/buhler-2027-first-batch/akshara-review-ru.md','reports/buhler-2027-first-batch/lexical-receipts/')}
            if not path.startswith(prefixes[k[1]]): errors.append(f'{k}: wrong evidence source class')
            if not path or Path(path).is_absolute() or ".." in Path(path).parts or not isinstance(lo,int) or lo<1 or not excerpt:
                errors.append(f"{k}: invalid evidence locator"); continue
            loc=(root/path).resolve()
            if not loc.is_relative_to(root.resolve()) or not loc.is_file() or loc.suffix not in {".md",".mdx",".tsv",".yml",".json"}:
                errors.append(f"{k}: evidence source unavailable"); continue
            ls=loc.read_text(encoding="utf-8").splitlines()
            if lo>len(ls) or excerpt not in ls[lo-1]: errors.append(f"{k}: evidence excerpt mismatch")
    if missing:=set(expected)-seen: errors.append(f"missing {len(missing)} questions")
    return errors

def summarize(ledger):
    out={}
    for r in ledger:
        key=(r["item_id"].split(".")[0],r["stream"]); out.setdefault(key,Counter())[r["status"]]+=1
    return {f"{lesson}/{stream}":dict(applicable=sum(c.values())-c["excluded"],searched=c["unresolved"]+c["proposed"]+c["supported"],supported=c["supported"],unresolved=c["unsearched"]+c["unresolved"]+c["proposed"],excluded=c["excluded"]) for (lesson,stream),c in out.items()}

def dump(v): return json.dumps(v,ensure_ascii=False,indent=2,sort_keys=True)+"\n"
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("mode",choices=["preflight","generate","check","lint","batch"]); ap.add_argument("--root",type=Path,default=ROOT); ap.add_argument("--cache",type=Path,default=Path.home()/".cache/buhler-akshara"); ap.add_argument("--ledger",type=Path); ap.add_argument("--reviews",type=Path); ap.add_argument("--sibling",type=Path); ap.add_argument("--lesson",choices=LESSONS); ap.add_argument("--stream",choices=STREAMS); ap.add_argument("--limit",type=int,default=4); ap.add_argument("--offset",type=int,default=0)
    a=ap.parse_args(); root=a.root.resolve(); report=root/REPORT
    try:
        if a.mode=="preflight":
            errors=preflight(report/"akshara_verified.json",a.cache)
            if errors: fail("\n".join(errors))
            if a.sibling:
                rev=subprocess.check_output(['git','-C',str(a.sibling),'rev-parse','HEAD'],text=True).strip()
                if rev!=SIBLING_REV: fail('SamudraManthanam revision mismatch')
            print("PASS: 12 keys, 12 text hashes, 5 unique page hashes; no writes"); return 0
        rows=inventory(root); selected=selected_rows(root); inv=report/"acceptance-inventory.json"; sel=report/"acceptance-selected.json"; ledger_path=a.ledger or report/"acceptance-ledger.json"
        if a.mode=="generate":
            # Never overwrite an edited ledger or immutable source.
            inv.write_text(dump(rows),encoding="utf-8",newline="\n"); sel.write_text(dump(selected),encoding="utf-8",newline="\n")
            if not ledger_path.exists():
                base=seed(rows); overlay=report/'acceptance-seed.json'
                if overlay.exists():
                    mapping={(r['item_id'],r['stream']):r for r in base}
                    for entry in json_unique(overlay):
                        key=(entry['item_id'],entry['stream'])
                        if key not in mapping: fail('unknown seed question')
                        mapping[key]=entry
                    base=list(mapping.values())
                ledger_path.write_text(dump(base),encoding='utf-8',newline='\n')
        elif inv.read_text(encoding="utf-8")!=dump(rows) or sel.read_text(encoding="utf-8")!=dump(selected): fail("inventory stale or altered")
        ledger=json_unique(ledger_path); review_path=a.reviews or report/"acceptance-reviews.json"; reviews=json_unique(review_path) if review_path.exists() else {}; errors=lint(rows,ledger,root,reviews)
        if errors: fail("\n".join(errors))
        if a.mode=="batch":
            if not a.lesson or not a.stream or not 1<=a.limit<=8 or a.offset<0: fail('batch requires lesson, stream, limit 1..8, nonnegative offset')
            ids={r['id']:r for r in rows}; ids.update({r['id']:r for r in selected})
            tasks=[r for r in ledger if r['item_id'].split('.')[0]==a.lesson and r['stream']==a.stream and r['status'] in ('unsearched','unresolved','proposed')]
            packet=[dict(question=r,locator=ids[r['item_id']]) for r in tasks[a.offset:a.offset+a.limit]]
            print(dump(dict(source_sha256=SOURCE_SHA,lesson=a.lesson,stream=a.stream,total_pending=len(tasks),offset=a.offset,limit=a.limit,tasks=packet)),end='');return 0
        print(dump(summarize(ledger)),end='')
        if a.mode=="check":
            cov=json_unique(root/'LessonConcordance/reports/ru_concordance_coverage.json')['coverage']
            # The shared report now includes all 48 lessons. Require every
            # pilot lesson and keep the report-wide broken-locus check.
            if not set(LESSONS).issubset(cov) or any(c['broken'] for c in cov.values()):
                print('HOLD: missing lesson coverage or broken concordance loci'); return 2
        if a.mode=="check" and any(r["status"] not in {"supported","excluded"} for r in ledger):
            print("HOLD: unresolved questions; lint PASS is not scholarly acceptance"); return 2
        print("PASS: inventory and ledger shape"); return 0
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(f"FAIL: {e}",file=sys.stderr); return 1
if __name__=="__main__": sys.exit(main())
