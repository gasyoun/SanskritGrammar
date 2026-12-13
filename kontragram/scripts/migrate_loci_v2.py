#!/usr/bin/env python3
"""One-off migration: loci.tsv v1 (positional PL#### rows) -> places.tsv + loci.tsv v2 (bindings) + id_crosswalk.tsv.

Two АГ-80 loci had a phrase that matches several paragraphs, so they could not get a stable ID; they are fixed here
(and in the builder specs): PL1825 gets the full opening of the paragraph it quotes; PL1827 is split into the two
items it quotes ([ыи] and [ыу]). Stub rows of relations.tsv are then refilled from the bindings (judged rows are not touched).
Usage: python scripts/migrate_loci_v2.py [--root .] [--data data/contrastive] [--date YYYY-MM-DD]
"""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2, validate_contrastive as vc
from validate_relations import PAIRS

P25_OLD = '\u00abПозиционные изменения гласных в заударных слогах\u00bb'
P25_NEW = '\u00abПозиционные изменения гласных в заударных слогах представлены в следующих положениях\u00bb'
P27_OLD = '\u00abпредставлено только на стыке ударного преф. вы с безударными корнями\u00bb'
P27_NEW = ['\u00abСочетание [ыи] представлено только на стыке ударного преф. вы с безударными корнями\u00bb',
           '\u00abСочетание [ыу] представлено только на стыке ударного преф. вы с безударными корнями\u00bb']


def fix(v1):
    out = []
    for r in v1:
        if r['locus_id'] == 'PL1825':
            assert r['locator'] == P25_OLD, r['locator']; r = dict(r, locator=P25_NEW)
        if r['locus_id'] == 'PL1827':
            assert r['locator'] == P27_OLD, r['locator']
            out.append(dict(r, locator=P27_NEW[0])); out.append(dict(r, locus_id='NEW0001', locator=P27_NEW[1])); continue
        out.append(r)
    return out


def refill_stubs(data, bindings, places):
    path = os.path.join(data, 'relations.tsv')
    rows = list(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'))
    if not rows or 'pair' not in rows[0]: return 0
    book = {p['place_id']: p['book'] for p in places}
    n = 0
    for x in rows:
        if x['status'] != 'stub': continue
        for field, b in zip(('ru_loci', 'skt_loci'), PAIRS[x['pair']]):
            ids = [r['binding_id'] for r in bindings if r['cat_id'] == x['cat_id'] and book[r['place_id']] == b and r['role'] in ('primary', 'rule')]
            if ';'.join(ids) != x[field]: x[field] = ';'.join(ids); n += 1
    loci_v2.write_tsv(path, list(rows[0].keys()), rows)
    return n


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--root', default='.'); ap.add_argument('--data', default='data/contrastive')
    ap.add_argument('--date', default='2026-12-05'); a = ap.parse_args()
    data = a.data if os.path.isabs(a.data) else os.path.join(a.root, a.data)
    lp = os.path.join(data, 'loci.tsv')
    with open(lp, encoding='utf-8') as f:
        if f.readline().rstrip('\n').split('\t') != loci_v2.V1_COLS: sys.exit('loci.tsv is not in the v1 layout')
    v1 = fix(list(csv.DictReader(open(lp, encoding='utf-8'), delimiter='\t')))
    places, bindings, cw = loci_v2.convert(v1, vc.ag80_sections(a.root), a.date)
    loci_v2.write(lp, places, bindings)
    loci_v2.write_tsv(os.path.join(data, 'id_crosswalk.tsv'), ['entity', 'old_id', 'new_id', 'date'], cw)
    print(f'{len(v1)} v1 rows -> {len(bindings)} bindings, {len(places)} places, {len(cw)} crosswalk rows')
    print('relation stub loci fields refreshed:', refill_stubs(data, bindings, places))


if __name__ == '__main__':
    main()
