#!/usr/bin/env python3
"""Reports from ratings.tsv, all derived (nothing is stored):
  rating_concordance.tsv         per category: the ratings of each source, e.g. 'R3 E1', and whether the sources' majority labels differ
  rating_stats.md                counts by source, by block and by who chose the label (author / draft)
  rating_consistency.tsv         places rated in several categories, and whether the labels differ
  panini_verification_queue.tsv  Pāṇini sūtras whose wording was not read on the mirror, one row per sūtra
Usage: python scripts/rating_report.py [--data data/contrastive] [--out-dir .]"""
import argparse, collections, csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2

SRC = ['whitney', 'panini', 'zalizniak_ocherk_1978', 'ag80_1980_v1']
NAME = {'whitney': 'Whitney', 'panini': 'Pāṇini', 'zalizniak_ocherk_1978': 'Zalizniak 1978', 'ag80_1980_v1': 'АГ-80'}
LAB = ['rule', 'exclusion', 'definition', 'facultative']
ABBR = {'rule': 'R', 'exclusion': 'E', 'definition': 'D', 'facultative': 'F'}
# how a sūtra was checked comes from data/contrastive/panini_checks.tsv
LEVEL_TEXT = {'mirror_text': 'read on the mirror', 'web_source': 'confirmed on a web source', 'wording_only': 'wording checked, function not read'}


def rd(data, n):
    with open(os.path.join(data, n), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def rated_rows(data):
    loci = {b['binding_id']: b for b in rd(data, 'loci.tsv')}
    places = {p['place_id']: p for p in rd(data, 'places.tsv')}
    out = []
    for r in rd(data, 'ratings.tsv'):
        b = loci[r['binding_id']]; p = places[b['place_id']]
        parts = b['cat_id'].split('.')
        out.append(dict(r, book=p['book'], ref=p['ref'], block=parts[1], cat='.'.join(parts[2:])))
    return out


def majority(labels):
    c = collections.Counter(labels).most_common()
    return c[0][0] if len(c) == 1 or c[0][1] > c[1][1] else 'tie'


def concordance(rows):
    cats = collections.OrderedDict()
    for r in rows: cats.setdefault((r['block'], r['cat']), []).append(r)
    out = []
    for (blk, cat), rs in cats.items():
        row = {'block': blk, 'category': cat}; maj = {}
        for s in SRC:
            ls = [x['rule_status'] for x in rs if x['book'] == s]
            c = collections.Counter(ls)
            row[s] = ' '.join(f'{ABBR[l]}{c[l]}' for l in LAB if c[l])
            if ls: maj[s] = majority(ls)
        row['majority_differs'] = 'yes' if len(set(maj.values())) > 1 else ('no' if len(maj) > 1 else 'single source')
        row['rows'] = len(rs); row['draft_rows'] = sum(1 for x in rs if x['rating_source'] == 'draft')
        out.append(row)
    return out


def consistency(rows):
    """The same place (book, ref, locator) rated in several categories: do the labels agree?"""
    by = collections.OrderedDict()
    for r in rows: by.setdefault((r['book'], r['ref'], r['binding_id'].split('|', 2)[2] if r['binding_id'].count('|') >= 2 else ''), []).append(r)
    out = []
    for (book, ref, place), rs in by.items():
        if len(rs) < 2: continue
        labels = [x['rule_status'] for x in rs]
        out.append({'source': f"{NAME.get(book, book)} {ref.split(':', 1)[-1]}", 'place_id': place, 'categories': '; '.join(f"{x['block']}.{x['cat']}={x['rule_status']}" for x in rs),
                    'labels_differ': 'yes' if len(set(labels)) > 1 else 'no', 'author_rows': sum(1 for x in rs if x['rating_source'] == 'author')})
    return out


def stats_md(rows):
    L = ['# Rule / exclusion statistics', '', f'{len(rows)} ratings; {sum(1 for r in rows if r["rating_source"]=="draft")} of them are drafts chosen from the grammar text, '
         f'{sum(1 for r in rows if r["rating_source"]=="author")} are the author\'s. Read the numbers with that in mind: they describe the current ratings, not the grammars. The author\u2019s ratings and the drafted ones cover different blocks (the author\u2019s are concentrated in the root classes, the aspirate transfer and the vowel exceptions), so the two tables differ partly for that reason and not only because of who chose the labels.', '']
    def table(title, subset):
        L.extend([f'## {title}', '', '| source | rows | ' + ' | '.join(LAB) + ' | exclusion share |', '|---|---|' + '---|' * len(LAB) + '---|'])
        for s in SRC:
            rs = [r for r in subset if r['book'] == s]
            if not rs: continue
            c = collections.Counter(r['rule_status'] for r in rs)
            L.append(f'| {NAME[s]} | {len(rs)} | ' + ' | '.join(str(c[l]) for l in LAB) + f' | {100*c["exclusion"]/len(rs):.0f}% |')
        L.append('')
    table('All ratings', rows)
    table("Author's ratings only", [r for r in rows if r['rating_source'] == 'author'])
    table('Drafted ratings only', [r for r in rows if r['rating_source'] == 'draft'])
    L.extend(['## By block', '', '| block | source | rows | rule | exclusion | definition | facultative |', '|---|---|---|---|---|---|---|'])
    for blk in dict.fromkeys(r['block'] for r in rows):
        for s in SRC:
            rs = [r for r in rows if r['block'] == blk and r['book'] == s]
            if rs:
                c = collections.Counter(r['rule_status'] for r in rs)
                L.append(f'| {blk} | {NAME[s]} | {len(rs)} | ' + ' | '.join(str(c[l]) for l in LAB) + ' |')
    return '\n'.join(L) + '\n'


def panini_queue(rows, checks=None):
    checks = checks or {}
    by = collections.OrderedDict()
    for r in rows:
        if r['book'] != 'panini': continue
        s = r['ref'].split(':', 1)[1]
        m = re.match(r'^(\d+\.\d+\.\d+) \(([^)]*)\)', r['argument'])
        d = by.setdefault(s, {'sutra': s, 'wording_given': m.group(2) if m else '', 'rows': 0, 'labels': set(), 'sources': set()})
        d['rows'] += 1; d['labels'].add(r['rule_status']); d['sources'].add(r['rating_source'])
        if not d['wording_given'] and m: d['wording_given'] = m.group(2)
    out = []
    for s, d in sorted(by.items(), key=lambda kv: tuple(int(x) for x in kv[0].split('.'))):
        out.append({'sutra': s, 'status': LEVEL_TEXT[checks[s]['check_level']] if s in checks else 'wording from memory, to verify',
                    'wording_given': d['wording_given'], 'rows': d['rows'], 'labels': ';'.join(sorted(d['labels'])), 'rating_source': ';'.join(sorted(d['sources']))})
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--out-dir', default='.')
    a = ap.parse_args(); rows = rated_rows(a.data)
    conc = concordance(rows)
    loci_v2.write_tsv(os.path.join(a.out_dir, 'rating_concordance.tsv'), ['block', 'category', 'whitney', 'panini', 'zalizniak_ocherk_1978', 'ag80_1980_v1', 'majority_differs', 'rows', 'draft_rows'], conc)
    open(os.path.join(a.out_dir, 'rating_stats.md'), 'w', encoding='utf-8').write(stats_md(rows))
    cons = consistency(rows)
    loci_v2.write_tsv(os.path.join(a.out_dir, 'rating_consistency.tsv'), ['source', 'place_id', 'categories', 'labels_differ', 'author_rows'], cons)
    q = panini_queue(rows, {c['sutra']: c for c in rd(a.data, 'panini_checks.tsv')})
    loci_v2.write_tsv(os.path.join(a.out_dir, 'panini_verification_queue.tsv'), ['sutra', 'status', 'wording_given', 'rows', 'labels', 'rating_source'], q)
    print(sum(1 for c in cons if c['labels_differ'] == 'yes'), 'places with differing labels;', len(rows), 'ratings,', len(conc), 'categories,', len(q), 'sūtras of which', sum(1 for x in q if x['status'].startswith('wording from memory')), 'to verify')


if __name__ == '__main__':
    main()
