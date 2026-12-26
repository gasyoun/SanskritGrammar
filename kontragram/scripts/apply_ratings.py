#!/usr/bin/env python3
"""Copy rule_status and argument from ratings.tsv into loci.tsv (ratings.tsv is the only place to edit them).
Usage: python scripts/apply_ratings.py [--data data/contrastive]"""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); d = ap.parse_args().data
    lp = os.path.join(d, 'loci.tsv')
    rows = list(csv.DictReader(open(lp, encoding='utf-8'), delimiter='\t'))
    loci_v2.apply_ratings(rows, loci_v2.read_ratings(os.path.join(d, 'ratings.tsv')))
    loci_v2.write_tsv(lp, loci_v2.LOCI_COLS, [{c: r.get(c, '') for c in loci_v2.LOCI_COLS} for r in rows])
    print(sum(1 for r in rows if r['rule_status']), 'rated of', len(rows), 'rows')


if __name__ == '__main__':
    main()
