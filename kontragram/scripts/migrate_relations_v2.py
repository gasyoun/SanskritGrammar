#!/usr/bin/env python3
"""One-off migration: relations.tsv v1 (one row per category) -> v2 (one row per LEAF category x pair).

No verdict is carried over: a v1 judgment was category-level, and a pair must not be inferred from it.
Old rows are kept verbatim in relations_legacy.tsv; the new rows are stubs whose loci are filled
mechanically from loci.tsv (the already recorded primary/rule loci of that category and book).
HISTORICAL: ran once on the v1 loci layout; run it before migrate_loci_v2.py (which refreshes the stubs afterwards).
Usage: python scripts/migrate_relations_v2.py [--root .] [--data data/contrastive]
"""
import argparse, csv, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ids import IdError, binding_id
from validate_relations import REL_COLS, PAIRS, CORE_PAIRS
import validate_contrastive as vc


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--root', default='.'); ap.add_argument('--data', default='data/contrastive')
    a = ap.parse_args()
    data = a.data if os.path.isabs(a.data) else os.path.join(a.root, a.data)
    rp, lp = os.path.join(data, 'relations.tsv'), os.path.join(data, 'relations_legacy.tsv')
    old = list(csv.DictReader(open(rp, encoding='utf-8'), delimiter='\t'))
    if old and 'pair' in old[0]:
        sys.exit('relations.tsv is already schema v2')
    shutil.copyfile(rp, lp)
    cats, order, parents, cur = set(), [], {}, None
    for l in open(os.path.join(data, 'categories.yml'), encoding='utf-8'):
        m = re.match(r'-\s*cat_id:\s*(\S+)', l)
        if m: cur = m.group(1); cats.add(cur); order.append(cur)
        m = re.match(r'\s+parent:\s*(\S+)', l)
        if m and cur: parents[cur] = m.group(1)
    leaves = [c for c in order if c not in set(parents.values())]
    loci = list(csv.DictReader(open(os.path.join(data, 'loci.tsv'), encoding='utf-8'), delimiter='\t'))
    ag = vc.ag80_sections(a.root)
    legacy = {r['cat_id']: r for r in old}
    out, skipped = [], []
    for c in leaves:
        lg = legacy.get(c, {})
        for pair in CORE_PAIRS:
            ru_b, skt_b = PAIRS[pair]
            cols = {}
            for field, book in (('ru_loci', ru_b), ('skt_loci', skt_b)):
                ids = []
                for r in loci:
                    if r['cat_id'] != c or r['book'] != book or r['role'] not in ('primary', 'rule'): continue
                    try: ids.append(binding_id(r, ag))
                    except IdError as e: skipped.append((r['locus_id'], c, str(e)))
                cols[field] = ';'.join(dict.fromkeys(ids))
            note = ''
            if lg:
                note = (f"legacy category-level judgment (not pair-specific, not carried as a verdict): "
                        f"{lg['relation']}{' (?)' if lg['q'] else ''}; ag80_ref: {lg['ag80_ref'] or '-'}; see relations_legacy.tsv")
            out.append({'relation_id': f'{c}|{pair}', 'cat_id': c, 'pair': pair, 'relation': 'tbd', 'scope': 'normative',
                        'ru_analog_hypothesis': lg.get('ru_analog_hypothesis', ''), **cols, 'status': 'stub', 'q': '',
                        'rationale': '', 'reviewed_by': '', 'reviewed_on': '', 'note': note})
    with open(rp, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=REL_COLS, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(out)
    print(f'{len(old)} legacy rows -> {len(out)} stub rows ({len(leaves)} leaf categories x {len(CORE_PAIRS)} pairs)')
    print('legacy rows on non-leaf categories (verdict not migrated):', [r['cat_id'] for r in old if r['cat_id'] not in leaves])
    for s in skipped: print('not cited (no stable binding ID):', s)


if __name__ == '__main__':
    main()
