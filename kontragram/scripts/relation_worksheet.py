#!/usr/bin/env python3
"""Worksheet for the pair judgments: one row per relations.tsv row, with what each side cites and how those rows are rated.
Derived; the empty columns author_relation / author_rationale are for the author. Nothing is read back.
Usage: python scripts/relation_worksheet.py [--data data/contrastive] [--out relation_worksheet.tsv]"""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2
from review_pile import source_name

COLS = ['block', 'category', 'pair', 'relation', 'status', 'side_state', 'russian_side', 'sanskrit_side', 'labels_all_equal', 'author_relation', 'author_rationale']


def build(data):
    rd = lambda n: list(csv.DictReader(open(os.path.join(data, n), encoding='utf-8'), delimiter='\t'))
    places = {p['place_id']: p for p in rd('places.tsv')}
    loci = {b['binding_id']: b for b in rd('loci.tsv')}
    out = []
    for x in rd('relations.tsv'):
        sides, labels = {}, []
        for key in ('ru_loci', 'skt_loci'):
            items = []
            for bid in [i for i in x[key].split(';') if i]:
                b = loci[bid]; lab = b['rule_status'] or 'unrated'; labels.append(lab)
                items.append(f"{source_name(places[b['place_id']])} [{lab}]")
            sides[key] = '; '.join(items)
        state = ('both sides cited' if sides['ru_loci'] and sides['skt_loci'] else 'Russian side empty' if sides['skt_loci'] else 'Sanskrit side empty' if sides['ru_loci'] else 'both sides empty')
        parts = x['cat_id'].split('.')
        out.append({'block': parts[1], 'category': '.'.join(parts[2:]), 'pair': x['pair'], 'relation': x['relation'], 'status': x['status'], 'side_state': state,
                    'russian_side': sides['ru_loci'], 'sanskrit_side': sides['skt_loci'],
                    'labels_all_equal': ('yes' if len(set(labels)) == 1 else 'no') if labels and 'both' in state else '', 'author_relation': '', 'author_rationale': ''})
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--out', default='relation_worksheet.tsv')
    a = ap.parse_args(); rows = build(a.data)
    loci_v2.write_tsv(a.out, COLS, rows)
    import collections
    print(len(rows), 'relation rows;', dict(collections.Counter(r['side_state'] for r in rows)))


if __name__ == '__main__':
    main()
