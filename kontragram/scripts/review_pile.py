#!/usr/bin/env python3
"""List the drafted ratings (rating_source = draft in ratings.tsv) as a review pile, grouped by block.
The two empty columns author_label / author_argument are for the author's later verdict; nothing is read back yet.
Usage: python scripts/review_pile.py [--data data/contrastive] [--out review_pile.tsv]"""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2

COLS = ['n', 'block', 'category', 'source', 'binding_id', 'layer', 'draft_label', 'draft_argument', 'author_label', 'author_argument']
READABLE = {'whitney': 'Whitney', 'panini': 'Pāṇini', 'zalizniak_ocherk_1978': 'Zalizniak 1978', 'zalizniak_konspekt_2004': 'Zalizniak 2004', 'ag80_1980_v1': 'АГ-80'}


def source_name(p):
    ref = p['ref'].split(':', 1)[1] if ':' in p['ref'] else p['ref']
    return f"{READABLE.get(p['book'], p['book'])} {ref}" + (f" {p['locator']}" if p['locator'] and p['book'] != 'ag80_1980_v1' else '')


def build(data):
    rd = lambda n: list(csv.DictReader(open(os.path.join(data, n), encoding='utf-8'), delimiter='\t'))
    ratings = {r['binding_id']: r for r in rd('ratings.tsv') if r['rating_source'] == 'draft'}
    places = {p['place_id']: p for p in rd('places.tsv')}
    rows = []
    for b in rd('loci.tsv'):
        r = ratings.get(b['binding_id'])
        if not r: continue
        p = places[b['place_id']]
        src = source_name(p)
        parts = b['cat_id'].split('.')
        rows.append({'block': parts[1], 'category': '.'.join(parts[2:]), 'source': src, 'binding_id': b['binding_id'], 'layer': b['layer'],
                     'draft_label': r['rule_status'], 'draft_argument': r['argument'], 'author_label': '', 'author_argument': ''})
    order = {k: i for i, k in enumerate(dict.fromkeys(r['block'] for r in rows))}
    rows.sort(key=lambda r: order[r['block']])  # stable: keeps the order of loci.tsv inside a block
    for i, r in enumerate(rows, 1): r['n'] = i
    return rows


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--out', default='review_pile.tsv')
    a = ap.parse_args()
    rows = build(a.data)
    loci_v2.write_tsv(a.out, COLS, rows)
    print(len(rows), 'drafted ratings written to', a.out)


if __name__ == '__main__':
    main()
