"""Loci schema v2: places.tsv (source places) + loci.tsv (bindings of a place to a category).

convert() takes rows in the v1 layout (positional locus_id) and returns places, bindings and the old-ID crosswalk.
Shared by migrate_loci_v2.py (one-off) and build_loci_sandhi.py (rebuild).
"""
import csv, os, re

from ids import IdError, place_id, binding_id

V1_COLS = ['locus_id', 'cat_id', 'book', 'ref', 'locator', 'layer', 'role', 'rule_status', 'q', 'status', 'note']
PLACE_COLS = ['place_id', 'book', 'ref', 'locator']
LOCI_COLS = ['binding_id', 'cat_id', 'place_id', 'layer', 'role', 'rule_status', 'argument', 'q', 'status', 'note']
RATING_COLS = ['binding_id', 'rule_status', 'legacy_label', 'argument', 'rating_source', 'argument_source', 'date']
RATING_VALUES = ('rule', 'exclusion', 'definition', 'facultative')
ARGUMENT_SOURCES = ('draft', 'author')  # who wrote the argument
RATING_SOURCES = ('draft', 'author')  # who chose rule_status: the author, or Claude from the grammar text (to be reviewed)
OLD_ID = re.compile(r'^PL\d{4}$')


def convert(v1, ag, date):
    problems, old2new = [], {}
    for r in v1:
        try:
            old2new[r['locus_id']] = binding_id(r, ag)
        except IdError as e:
            problems.append(f"{r['locus_id']} ({r['cat_id']}): {e}")
    if problems:
        raise IdError('no stable ID for: ' + '; '.join(problems))
    places, bindings, seen = {}, [], set()
    for r in v1:
        pid, bid = place_id(r, ag), old2new[r['locus_id']]
        if bid in seen:
            raise IdError(f'binding_id collision: {bid}')
        seen.add(bid)
        if pid in places and places[pid]['locator'] != r['locator']:
            raise IdError(f'place {pid} has two locator texts')
        places.setdefault(pid, {'place_id': pid, 'book': r['book'], 'ref': r['ref'], 'locator': r['locator']})
        role = r['role']
        m = re.match(r'^(translation_of|commentary_on):(\S+)$', role)
        if m:
            if m.group(2) not in old2new:
                raise IdError(f"{r['locus_id']}: role points to missing {m.group(2)}")
            role = f'{m.group(1)}:{old2new[m.group(2)]}'
        bindings.append({'binding_id': bid, 'cat_id': r['cat_id'], 'place_id': pid, 'layer': r['layer'], 'role': role,
                         'rule_status': r['rule_status'], 'argument': '', 'q': r['q'], 'status': r['status'], 'note': r['note']})
    crosswalk = [{'entity': 'locus', 'old_id': o, 'new_id': n, 'date': date} for o, n in old2new.items() if OLD_ID.match(o)]
    return list(places.values()), bindings, crosswalk


def write_tsv(path, cols, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)


def write(loci_path, places, bindings):  # rule_status and argument must already be applied (apply_ratings)
    write_tsv(os.path.join(os.path.dirname(os.path.abspath(loci_path)), 'places.tsv'), PLACE_COLS, places)
    write_tsv(loci_path, LOCI_COLS, bindings)


def rating_text(r):
    """The argument as shown in loci.tsv: '[draft rating]' when Claude also chose the value, '[draft]' when only the argument
    was drafted, nothing when both are the author's."""
    prefix = '[draft rating] ' if r['rating_source'] == 'draft' else ('[draft] ' if r['argument_source'] == 'draft' else '')
    return prefix + r['argument']


def read_ratings(path):
    with open(path, encoding='utf-8') as f:
        return {r['binding_id']: r for r in csv.DictReader(f, delimiter='\t')}


def apply_ratings(bindings, ratings):
    """ratings.tsv is the single source of rule_status and argument; loci.tsv only carries them."""
    ids = {b['binding_id'] for b in bindings}
    missing = sorted(set(ratings) - ids)
    if missing:
        raise IdError(f'ratings.tsv rates bindings that do not exist: {missing[:3]}')
    for b in bindings:
        r = ratings.get(b['binding_id'])
        b['rule_status'] = r['rule_status'] if r else ''
        b['argument'] = rating_text(r) if r else ''
