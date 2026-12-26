#!/usr/bin/env python3
"""HISTORICAL for roots: root labels were later standardised on Whitney spelling only (migrate_root_labels_v2.py).
One-off migration: positional IDs of evidence.tsv (E####), roots.tsv (R####) and root_lists.tsv (RL####) -> semantic IDs;
appends the old IDs to id_crosswalk.tsv and creates id_ledger.tsv (every ID ever issued).

evidence_id and list_id are derived from the row (ids.py). root_id is an assigned label root:<form>: the Whitney form if it is a plain
root, else the Panini form (a label only, not a claim about which tradition is right); R0042 gets root:vah-weak-stem.
Usage: python scripts/migrate_ids_v2.py [--data data/contrastive] [--date YYYY-MM-DD]
"""
import argparse, csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2
from ids import evidence_id, list_id

ROOT_OVERRIDE = {'R0042': 'root:vah-weak-stem'}


def root_label(r):
    if r['root_id'] in ROOT_OVERRIDE: return ROOT_OVERRIDE[r['root_id']]
    for f in (r['whitney'], r['panini_root']):
        if re.fullmatch(r'[^\s/\u2014()?|;]+', f): return 'root:' + f
    sys.exit(f"{r['root_id']}: no plain root form")


def read(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t')), f.name


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--date', default='2026-12-05')
    a = ap.parse_args(); d = a.data
    cw = list(csv.DictReader(open(os.path.join(d, 'id_crosswalk.tsv'), encoding='utf-8'), delimiter='\t'))
    current = {'locus': [r['binding_id'] for r in csv.DictReader(open(os.path.join(d, 'loci.tsv'), encoding='utf-8'), delimiter='\t')]}
    for entity, name, col, make in (('evidence', 'evidence.tsv', 'evidence_id', evidence_id),
                                    ('root', 'roots.tsv', 'root_id', root_label),
                                    ('rootlist', 'root_lists.tsv', 'list_id', list_id)):
        rows, path = read(os.path.join(d, name))
        old = [r[col] for r in rows]
        if any(not (o[:1] in 'ER' and o.lstrip('ERL')[:4].isdigit()) for o in old):
            sys.exit(f'{name}: IDs are not all positional; already migrated?')
        new = [make(r) for r in rows]
        if len(set(new)) != len(new): sys.exit(f'{name}: derived IDs collide')
        for r, n in zip(rows, new): r[col] = n
        loci_v2.write_tsv(path, list(rows[0].keys()), rows)
        cw += [{'entity': entity, 'old_id': o, 'new_id': n, 'date': a.date} for o, n in zip(old, new)]
        current[entity] = new
        print(f'{name}: {len(rows)} IDs migrated')
    loci_v2.write_tsv(os.path.join(d, 'id_crosswalk.tsv'), ['entity', 'old_id', 'new_id', 'date'], cw)
    loci_v2.write_tsv(os.path.join(d, 'id_ledger.tsv'), ['entity', 'id'],
                      [{'entity': e, 'id': i} for e, ids in current.items() for i in ids])
    print('crosswalk rows:', len(cw), '| ledger rows:', sum(len(v) for v in current.values()))


if __name__ == '__main__':
    main()
