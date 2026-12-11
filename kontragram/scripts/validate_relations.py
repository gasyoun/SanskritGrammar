"""Checks for data/contrastive/relations.tsv, schema v2: one row per LEAF category x source pair.

Called from validate_contrastive.py. Fails closed: nothing here is skipped silently.
"""
import csv, os, re
from collections import defaultdict
from datetime import date

REL_COLS = ['relation_id', 'cat_id', 'pair', 'relation', 'scope', 'ru_analog_hypothesis', 'ru_loci', 'skt_loci',
            'status', 'q', 'rationale', 'reviewed_by', 'reviewed_on', 'note']
# pair -> (Russian-side book, Sanskrit-side book); only primary sources, never commentaries/translations
PAIRS = {
    'ag80~whitney': ('ag80_1980_v1', 'whitney'),
    'ag80~panini': ('ag80_1980_v1', 'panini'),
    'ag80~zalizniak1978': ('ag80_1980_v1', 'zalizniak_ocherk_1978'),
    'ag80~zalizniak2004': ('ag80_1980_v1', 'zalizniak_konspekt_2004'),
}
CORE_PAIRS = ['ag80~whitney', 'ag80~panini', 'ag80~zalizniak1978']
RELATION = {'equivalent', 'partial', 'divergent', 'absent_in_ru', 'absent_in_skt', 'tbd'}
STATUS = {'stub': 0, 'draft': 1, 'reviewed': 2, 'accepted': 3}
LOCUS_STATUS = {'draft': 1, 'reviewed': 2, 'accepted': 3}


def split_ids(s):
    return [x.strip() for x in s.split(';') if x.strip()]


def check(data, idx, cats, parents, errs, warns):
    """idx: {binding_id: loci row merged with its place (book, ref, locator)}; only primary/rule rows are citable."""
    path = os.path.join(data, 'relations.tsv')
    if not os.path.isfile(path):
        errs.append('relations.tsv not found'); return
    with open(path, encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        if reader.fieldnames != REL_COLS:
            errs.append(f'relations.tsv header differs from schema v2: {reader.fieldnames}'); return
        rows = []
        for row in reader:
            if None in row or any(row.get(column) is None for column in REL_COLS):
                errs.append(f'relations.tsv:{reader.line_num}: row has wrong number of columns')
                continue
            rows.append(row)

    non_leaf = set(parents.values())
    seen, rationales = set(), defaultdict(dict)
    for x in rows:
        rid, cat, pair = x['relation_id'], x['cat_id'], x['pair']
        tag = f'relations.tsv {rid}'
        if pair not in PAIRS:
            errs.append(f'{tag}: unknown pair {pair}'); continue
        if rid != f'{cat}|{pair}':
            errs.append(f'{tag}: relation_id must be cat_id|pair ({cat}|{pair})')
        if rid in seen:
            errs.append(f'{tag}: duplicate relation_id')
        seen.add(rid)
        if cat not in cats:
            errs.append(f'{tag}: unknown cat_id {cat}'); continue
        if cat in non_leaf:
            errs.append(f'{tag}: {cat} is not a leaf category; parent verdicts are generated, not stored')
        if x['relation'] not in RELATION: errs.append(f"{tag}: bad relation {x['relation']}")
        if x['status'] not in STATUS: errs.append(f"{tag}: bad status {x['status']}")
        if x['scope'] == 'usage':
            errs.append(f'{tag}: scope=usage is not allowed until the usage evidence gate exists')
        elif x['scope'] != 'normative':
            errs.append(f"{tag}: bad scope {x['scope']}")
        if x['q'] not in ('', '(?)'): errs.append(f'{tag}: q must be empty or (?)')

        cited = {}
        for field, src in zip(('ru_loci', 'skt_loci'), PAIRS[pair]):
            ids = split_ids(x[field])
            if len(ids) != len(set(ids)): errs.append(f'{tag}: duplicate id in {field}')
            cited[field] = []
            for b in ids:
                r = idx.get(b)
                if r is None:
                    errs.append(f'{tag}: {field} {b} is not a primary/rule binding in loci.tsv')
                    continue
                if r['cat_id'] != cat: errs.append(f'{tag}: {field} {b} belongs to another category')
                if r['book'] != src: errs.append(f"{tag}: {field} {b} is {r['book']}, pair {pair} needs {src}")
                cited[field].append(r)

        st, rel = x['status'], x['relation']
        if (rel == 'tbd') != (st == 'stub'):
            errs.append(f'{tag}: relation tbd and status stub must go together')
        if st not in ('stub',) and st in STATUS:
            if not x['rationale'].strip(): errs.append(f'{tag}: rationale required when status is {st}')
            if rel in ('equivalent', 'partial', 'divergent') and not (x['ru_loci'].strip() and x['skt_loci'].strip()):
                errs.append(f'{tag}: {rel} needs loci on both sides')
            if rel == 'absent_in_ru' and x['ru_loci'].strip(): errs.append(f'{tag}: absent_in_ru but ru_loci is filled')
            if rel == 'absent_in_skt' and x['skt_loci'].strip(): errs.append(f'{tag}: absent_in_skt but skt_loci is filled')
            if rel == 'absent_in_ru' and not x['skt_loci'].strip(): errs.append(f'{tag}: absent_in_ru needs skt_loci')
            if rel == 'absent_in_skt' and not x['ru_loci'].strip(): errs.append(f'{tag}: absent_in_skt needs ru_loci')
        if st in ('reviewed', 'accepted'):
            if not x['reviewed_by'].strip(): errs.append(f'{tag}: reviewed_by required for {st}')
            try: date.fromisoformat(x['reviewed_on'])
            except ValueError: errs.append(f"{tag}: reviewed_on must be an ISO date, got {x['reviewed_on']!r}")
            for r in cited['ru_loci'] + cited['skt_loci']:
                if LOCUS_STATUS.get(r['status'], 0) < STATUS[st]:
                    errs.append(f"{tag}: status {st} but cited locus {r['binding_id']} is {r['status']}")
        elif x['reviewed_by'] or x['reviewed_on']:
            errs.append(f'{tag}: review fields must be empty unless status is reviewed/accepted')
        if x['rationale'].strip():
            rationales[cat][pair] = x['rationale'].strip()

    for cat, d in rationales.items():
        vals = list(d.values())
        if len(vals) > len(set(vals)):
            warns.append(f'relations.tsv {cat}: identical rationale in several pairs (pairs must not be inferred from each other)')
    leaves = sorted(c for c in cats if c not in non_leaf)
    missing = [f'{c}|{p}' for c in leaves for p in CORE_PAIRS if f'{c}|{p}' not in seen]
    if missing:
        warns.append(f'relations.tsv: {len(missing)} leaf x core-pair rows missing, e.g. {missing[:3]}')
