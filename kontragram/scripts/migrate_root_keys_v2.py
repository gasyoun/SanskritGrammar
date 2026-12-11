#!/usr/bin/env python3
"""One-off (05-12-2026, author-approved): 8 roots added to roots.tsv in Whitney spelling, panini_root of snuh / snih set to the
8.2.33 spelling ṣṇuh / ṣṇih, and āh and hṛ parked in roots_outside_whitney.tsv. Then run build_root_lists.py to key root_lists.tsv.
Usage: python scripts/migrate_root_keys_v2.py [--data data/contrastive]"""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loci_v2

COLS = ['root_id', 'whitney', 'zalizniak', 'panini_root', 'class_whitney', 'class_zalizniak', 'class_panini', 'derived_luT', 'q', 'note']
ADD = 'added 05-12-2026 (author-approved) from the root-list rows; only the cells those rows support are filled; Zalizniak cell not filled'
AT = 'aspirate-transfer list (§155 b)'
NEW = [
    ('vraśc', 'vraśc', 'special (§221 b)', 'ṣa (8.2.36)', 'Whitney no. 760 in the morphoclass crosswalk; Pāṇini 8.2.36 names it first; Whitney lists it as a special case, not in the j2 list, per the root-list rows'),
    ('budh', '', AT, 'aspirate transfer (8.2.37), Kāśikā example', 'Whitney no. 497 in the morphoclass crosswalk'),
    ('dagh', '', AT, '', 'Whitney no. 338 in the morphoclass crosswalk'),
    ('bandh', '', AT, '', 'Whitney no. 494 in the morphoclass crosswalk'),
    ('bādh', '', AT, '', 'Whitney no. 496 in the morphoclass crosswalk'),
    ('dabh', '', AT, '', 'not in the morphoclass crosswalk; Whitney spelling taken from his §155 b row in root_lists'),
    ('grah', '', AT, '', 'not in the morphoclass crosswalk; Whitney spelling taken from his §155 b row in root_lists; also in a Kāśikā vārttika on 8.2.35'),
    ('gṛdh', '', '', 'aspirate transfer (8.2.37), Kāśikā example', 'Whitney no. 193 in the morphoclass crosswalk; not in Whitney\'s §155 b list; appears only as a Kāśikā example'),
]
PARK = [
    {'old_root_id': '', 'whitney': '', 'zalizniak': '', 'panini_root': 'āh', 'class_whitney': '', 'class_zalizniak': '', 'class_panini': 'āho ’thaḥ (8.2.35), reading not checked',
     'derived_luT': '', 'q': '(?)', 'note': 'parked 05-12-2026 (author decision): named in 8.2.35; reading not checked; no Whitney entry found in the morphoclass crosswalk'},
    {'old_root_id': '', 'whitney': 'hṛ', 'zalizniak': '', 'panini_root': '', 'class_whitney': '', 'class_zalizniak': '', 'class_panini': 'h → bh vārttika (8.2.35)',
     'derived_luT': '', 'q': '(?)', 'note': 'parked 05-12-2026 (author decision): a Whitney root (nos. 923, 924 in the morphoclass crosswalk) but not a root of the j/h classes; kept only because the Kāśikā vārttika cites it'},
]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--data', default='data/contrastive'); d = ap.parse_args().data
    rp, op = os.path.join(d, 'roots.tsv'), os.path.join(d, 'roots_outside_whitney.tsv')
    rows = list(csv.DictReader(open(rp, encoding='utf-8'), delimiter='\t'))
    if any(r['root_id'] == 'root:budh' for r in rows): sys.exit('already migrated')
    for r in rows:
        if r['root_id'] in ('root:snuh', 'root:snih'):
            f = {'root:snuh': 'ṣṇuh', 'root:snih': 'ṣṇih'}[r['root_id']]
            r['panini_root'] = f; r['note'] = (r['note'] + '; ' if r['note'] else '') + f'Pāṇini 8.2.33 names it {f} (Dhātupāṭha spelling, set 05-12-2026)'
    for form, pan, cw, cp, note in NEW:
        rows.append({'root_id': 'root:' + form, 'whitney': form, 'zalizniak': '', 'panini_root': pan, 'class_whitney': cw, 'class_zalizniak': '',
                     'class_panini': cp, 'derived_luT': '', 'q': '(?)', 'note': note + '; ' + ADD})
    parked = list(csv.DictReader(open(op, encoding='utf-8'), delimiter='\t')) + PARK
    loci_v2.write_tsv(op, ['old_root_id'] + COLS[1:], parked)
    loci_v2.write_tsv(rp, COLS, rows)
    print(len(rows), 'roots;', len(parked), 'parked')


if __name__ == '__main__':
    main()
