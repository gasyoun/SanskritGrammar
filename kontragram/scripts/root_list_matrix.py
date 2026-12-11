#!/usr/bin/env python3
"""Root-list matrix, derived from root_lists.tsv (root_id column) and roots.tsv:
  root_list_matrix.tsv  one row per root, one column per source group, each cell the class:role pairs that source gives the root
  root_list_matrix.md   per class and primary source: how many roots are named as members, and whether the source gives a closed list or an open class
Usage: python scripts/root_list_matrix.py [--data data/contrastive] [--out-dir .]"""
import argparse, collections, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2

GROUPS = [('whitney', ['whitney']), ('zalizniak_1978', ['zalizniak_1978']), ('panini', ['panini']), ('kashika', ['kashika']),
          ('other_commentaries', ['nyaas', 'sutrartha', 'laghukaumudi', 'bhashya', 'balamanorama', 'kaumudi', 'padamanjari']), ('vidyut_derived', ['vidyut_derived'])]
MEMBER = {'class_member', 'named_in_rule', 'identified_in_dhatupatha', 'closed_list', 'special', 'default', 'restriction'}
PRIMARY = ['whitney', 'zalizniak_1978', 'panini']


def build(data):
    rd = lambda n: list(csv.DictReader(open(os.path.join(data, n), encoding='utf-8'), delimiter='\t'))
    roots, lists = rd('roots.tsv'), rd('root_lists.tsv')
    group_of = {s: g for g, ss in GROUPS for s in ss}
    cell = collections.defaultdict(lambda: collections.defaultdict(set))
    for r in lists:
        ids = [i for i in r['root_id'].split(';') if i.startswith('root:')] or ([r['root_id']] if r['root_id'] == 'outside_table' else [])
        for i in ids: cell[i][group_of[r['source']]].add(f"{r['class']}:{r['role']}")
    rows = []
    for rt in roots + [{'root_id': 'outside_table'}]:
        i = rt['root_id']
        if i not in cell and i == 'outside_table': continue
        row = {'root_id': i}
        for g, _ in GROUPS: row[g] = '; '.join(sorted(cell[i][g])) if i in cell else ''
        row['sources_naming'] = sum(1 for g, _ in GROUPS if row[g]); rows.append(row)
    # class summary
    md = ['# Root lists by class and primary source', '', 'A root counts as named when the source gives it as member, named in a rule, identified in the Dhātupāṭha, in a closed list, as special, default or restriction. '
          'The last two columns show whether the source has a row of role closed_list or open_class for the class. Counts depend on how the list rows were entered.', '',
          '| class | source | roots named | closed_list row | open_class row |', '|---|---|---|---|---|']
    for cls in dict.fromkeys(r['class'] for r in lists):
        for s in PRIMARY:
            rs = [r for r in lists if r['class'] == cls and r['source'] == s]
            if not rs: continue
            named = {i for r in rs if r['role'] in MEMBER for i in r['root_id'].split(';') if i.startswith('root:')}
            md.append(f"| {cls} | {s} | {len(named)} | {'yes' if any(r['role'] == 'closed_list' for r in rs) else 'no'} | {'yes' if any(r['role'] == 'open_class' for r in rs) else 'no'} |")
    return rows, '\n'.join(md) + '\n'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--out-dir', default='.')
    a = ap.parse_args(); rows, md = build(a.data)
    loci_v2.write_tsv(os.path.join(a.out_dir, 'root_list_matrix.tsv'), ['root_id'] + [g for g, _ in GROUPS] + ['sources_naming'], rows)
    open(os.path.join(a.out_dir, 'root_list_matrix.md'), 'w', encoding='utf-8').write(md)
    print(len(rows), 'rows;', sum(1 for r in rows if r['sources_naming'] == 0), 'roots named by no list')


if __name__ == '__main__':
    main()
