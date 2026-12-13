#!/usr/bin/env python3
"""One-off: root labels follow ONE standard, Whitney's spelling (root_id = root:<whitney>).

Roots Whitney does not list (or that are not roots) leave roots.tsv for roots_outside_whitney.tsv, unchanged and
unlabelled; their old IDs are retired in id_crosswalk.tsv. Two Whitney cells are cleaned: 'spṛh (?)' (the doubt is already
in q and note) and 'rih / lih' (Whitney lists rih no. 650 and lih no. 684 as separate roots; the row kept lih; on 05-12-2026 it was split into root:rih and root:lih by a data edit).
Usage: python scripts/migrate_root_labels_v2.py [--data data/contrastive] [--date YYYY-MM-DD]
"""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2
from ids import IdError, root_id

CLEAN = {'rih / lih': ('lih', 'Whitney lists rih (no. 650) and lih (no. 684) as separate roots; this row covers both'),
         'spṛh (?)': ('spṛh', '')}
ROOT_COLS = ['root_id', 'whitney', 'zalizniak', 'panini_root', 'class_whitney', 'class_zalizniak', 'class_panini', 'derived_luT', 'q', 'note']


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--date', default='2026-12-05')
    a = ap.parse_args(); d = a.data
    rp, cp = os.path.join(d, 'roots.tsv'), os.path.join(d, 'id_crosswalk.tsv')
    rows = list(csv.DictReader(open(rp, encoding='utf-8'), delimiter='\t'))
    cw = list(csv.DictReader(open(cp, encoding='utf-8'), delimiter='\t'))
    keep, parked = [], []
    for r in rows:
        old = r['root_id']
        if r['whitney'] in CLEAN:
            r['whitney'], extra = CLEAN[r['whitney']]
            if extra: r['note'] = (r['note'] + '; ' if r['note'] else '') + extra
        try:
            new = root_id(r)
        except IdError:
            parked.append({'old_root_id': old, **{k: v for k, v in r.items() if k != 'root_id'}}); cw.append({'entity': 'root', 'old_id': old, 'new_id': '', 'date': a.date}); continue
        if new != old: cw.append({'entity': 'root', 'old_id': old, 'new_id': new, 'date': a.date})
        r['root_id'] = new; keep.append(r)
    loci_v2.write_tsv(os.path.join(d, 'roots_outside_whitney.tsv'), ['old_root_id'] + ROOT_COLS[1:], parked)
    loci_v2.write_tsv(cp, ['entity', 'old_id', 'new_id', 'date'], cw)
    loci_v2.write_tsv(rp, ROOT_COLS, keep)  # last: a crash earlier leaves roots.tsv intact
    print(f'{len(keep)} roots kept, {len(parked)} parked:', [p['old_root_id'] for p in parked])


if __name__ == '__main__':
    main()
