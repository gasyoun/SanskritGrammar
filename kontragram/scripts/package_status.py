#!/usr/bin/env python3
"""A status snapshot of the contrastive package, computed from the data (no dates, nothing stored).
Usage: python scripts/package_status.py [--data data/contrastive] [--out package_status.md]"""
import argparse, collections, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rating_report as rr


def build(data):
    rd = lambda n: list(csv.DictReader(open(os.path.join(data, n), encoding='utf-8'), delimiter='\t'))
    places, loci, ratings, rel = rd('places.tsv'), rd('loci.tsv'), rd('ratings.tsv'), rd('relations.tsv')
    terms, ev, roots, lists = rd('terms.tsv'), rd('evidence.tsv'), rd('roots.tsv'), rd('root_lists.tsv')
    pb = {p['place_id']: p['book'] for p in places}
    prim = [b for b in loci if b['role'] in ('primary', 'rule')]
    unrated = [b for b in prim if not b['rule_status']]
    queue = rr.panini_queue(rr.rated_rows(data), {c['sutra']: c for c in rd('panini_checks.tsv')})
    L = ['# Package status', '', 'Computed from the data files; regenerate with `python scripts/package_status.py`.', '']
    L += ['## Loci', '', f'- places: {len(places)}; bindings: {len(loci)} (primary/rule rows: {len(prim)}, supporting rows: {len(loci) - len(prim)})',
          f"- bindings with status draft: {sum(1 for b in loci if b['status'] == 'draft')} of {len(loci)}; marked (?): {sum(1 for b in loci if b['q'] == '(?)')}", '']
    L += ['## Ratings', '', f"- rated: {len(ratings)} of {len(prim)} primary/rule rows (author {sum(1 for r in ratings if r['rating_source'] == 'author')}, draft {sum(1 for r in ratings if r['rating_source'] == 'draft')})",
          '- by value: ' + ', '.join(f'{k} {v}' for k, v in collections.Counter(r['rule_status'] for r in ratings).most_common()),
          '- unrated: ' + (', '.join(f'{k} {v}' for k, v in collections.Counter(pb[b['place_id']] for b in unrated).most_common()) or 'none'),
          f"- Pāṇini sūtras rated: {len(queue)}, of which wording from memory: {sum(1 for q in queue if q['status'].startswith('wording'))}", '']
    L += ['## Relations', '', '- ' + ', '.join(f'{k[0]}/{k[1]} {v}' for k, v in collections.Counter((r['relation'], r['status']) for r in rel).most_common()),
          f"- leaf categories: {len({r['cat_id'] for r in rel})}; rows: {len(rel)}", '']
    L += ['## Other tables', '', f"- roots: {len(roots)} (Whitney spelling); root-list rows: {len(lists)} (keyed to roots: {sum(1 for r in lists if r['root_id'].startswith('root:'))})",
          f"- evidence: {len(ev)} rows, verdicts: " + ', '.join(f'{k} {v}' for k, v in collections.Counter(r['verdict'] for r in ev).items()),
          f"- terms: {len(terms)}, with an empty label_ru: {sum(1 for t in terms if not t['label_ru'])}", '']
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--out', default='package_status.md')
    a = ap.parse_args(); open(a.out, 'w', encoding='utf-8').write(build(a.data)); print('written', a.out)


if __name__ == '__main__':
    main()
