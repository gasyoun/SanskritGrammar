#!/usr/bin/env python3
"""Validate data/contrastive/loci.tsv (and categories.yml) against the digitized sources.

Usage:  python scripts/validate_contrastive.py [--root .] [--data data/contrastive]
        [--panini-ids FILE] [--panini PATH]
Exit 1 on errors. Panini references must exist in the checked-in ID snapshot;
--panini optionally checks them against a local sutrANi.tsv as an additional source check.
"""
import argparse, csv, os, re, sys

LOCI_COLS = ['locus_id', 'cat_id', 'book', 'ref', 'locator', 'layer', 'role', 'rule_status', 'q', 'status', 'note']
ROOT_COLS = ['root_id', 'whitney', 'zalizniak', 'panini_root', 'class_whitney', 'class_zalizniak', 'class_panini', 'derived_luT', 'q', 'note']
RELATION_COLS = ['cat_id', 'relation', 'direction', 'ru_analog_hypothesis', 'ag80_ref', 'status', 'q', 'note']
ROOT_LIST_COLS = ['list_id', 'class', 'source', 'source_kind', 'root', 'role', 'locator', 'note']
RULE_STATUS = {'', 'rule', 'default', 'class_property', 'exception_rule', 'special_rule', 'optional', 'vedic_variant', 'irregularity', 'scope_definition'}
STATUS = {'draft', 'reviewed', 'accepted'}
LAYER = {'vedic', 'classical', 'both', 'modern_ru'}
ROLE_RE = re.compile(r'^(primary|rule|(translation_of|commentary_on):(PL\d+))$')


def whitney_sections(root):
    d = os.path.join(root, 'WhitneyGrammar_1889'); secs = {}
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.mdx'):
            continue
        t = open(os.path.join(d, fn), encoding='utf-8').read()
        for p in re.split(r'(?=\[\*\*§\d+\*\*\])', t):
            m = re.match(r'\[\*\*§(\d+)\*\*\]\([^)]*\)\s*(.*)', p, re.S)
            if m:
                secs[int(m.group(1))] = m.group(2)
    return secs


def zal1978_sections(root):
    """Sections start at <span id="sN"></span> or at a heading anchor {#sN}."""
    t = open(os.path.join(root, 'ZalizniakOcherk_1978', 'Zalizniak-Ocherk_29-11-20-aligned.mdx'), encoding='utf-8').read()
    parts = re.split(r'<span id="s(\d+)"></span>|\{#s(\d+)\}', t)
    secs = {}
    for i in range(1, len(parts) - 2, 3):
        secs[int(parts[i] or parts[i + 1])] = parts[i + 2]
    return secs


def ag80_sections(root, vol='I'):
    """Sections of Russkaya grammatika 1980 from rugram/derived/doc/*_<vol>.txt; a section starts with '§ N.' at line start."""
    d = os.path.join(root, 'rugram', 'derived', 'doc'); secs = {}
    if not os.path.isdir(d): return secs
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(f'_{vol}.txt'): continue
        t = open(os.path.join(d, fn), encoding='utf-8', errors='replace').read()
        parts = re.split(r'(?m)^\s*§\s*(\d+)\.\s', t)
        for i in range(1, len(parts) - 1, 2):
            secs.setdefault(int(parts[i]), parts[i + 1])
    return secs


def norm_ru(s):
    return re.sub(r'\s+', ' ', s.replace('\u00ad', '')).strip()


def zal2004_slugs(root):
    slugs = set()
    base = os.path.join(root, 'data', 'grammar_lab')
    for dp, _, fns in os.walk(base):
        for fn in fns:
            if fn.endswith(('.json', '.yml', '.yaml', '.tsv', '.md')):
                try:
                    slugs |= set(re.findall(r'zalizniak-2004:([A-Za-z0-9_\-]+)', open(os.path.join(dp, fn), encoding='utf-8').read()))
                except Exception:
                    pass
    return slugs


def letters(loc):
    m = re.match(r'^([a-z])(?:[–-]([a-z]))?$', loc)
    if not m:
        return None
    a, b = m.group(1), m.group(2) or m.group(1)
    if ord(b) < ord(a):
        return None
    return [chr(c) for c in range(ord(a), ord(b) + 1)]


def read_tsv(path, expected_cols, label, errs):
    with open(path, encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        if reader.fieldnames != expected_cols:
            errs.append(f'{label} header differs: {reader.fieldnames}')
            return []
        rows = []
        for row in reader:
            if None in row or any(row.get(column) is None for column in expected_cols):
                errs.append(f'{label}:{reader.line_num}: row has wrong number of columns')
                continue
            rows.append(row)
        return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.'); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--panini', default=None)
    ap.add_argument('--panini-ids', default=None)
    a = ap.parse_args()
    data = a.data if os.path.isabs(a.data) else os.path.join(a.root, a.data)
    errs, warns = [], []
    # categories
    cats, parents = set(), {}
    cur = None
    for l in open(os.path.join(data, 'categories.yml'), encoding='utf-8'):
        m = re.match(r'-\s*cat_id:\s*(\S+)', l)
        if m:
            cur = m.group(1)
            if cur in cats: errs.append(f'categories: duplicate cat_id {cur}')
            cats.add(cur)
        m = re.match(r'\s+parent:\s*(\S+)', l)
        if m and cur: parents[cur] = m.group(1)
    for c, p in parents.items():
        if p not in cats: errs.append(f'categories: parent {p} of {c} is not defined')
    # loci
    rows = read_tsv(os.path.join(data, 'loci.tsv'), LOCI_COLS, 'loci.tsv', errs)
    ids = {}
    for r in rows:
        if r['locus_id'] in ids: errs.append(f"duplicate locus_id {r['locus_id']}")
        ids[r['locus_id']] = r
    W = whitney_sections(a.root); Z = zal1978_sections(a.root); Z4 = zal2004_slugs(a.root); AG = ag80_sections(a.root)
    pan_ids_path = a.panini_ids or os.path.join(data, 'panini_sutra_ids.txt')
    pan_ids = set()
    if not os.path.isfile(pan_ids_path):
        errs.append(f'Panini ID snapshot not found: {pan_ids_path}')
    else:
        with open(pan_ids_path, encoding='utf-8') as f:
            for line_no, line in enumerate(f, 1):
                value = line.strip()
                if not value or value.startswith('#'):
                    continue
                if not re.fullmatch(r'\d+\.\d+\.\d+', value):
                    errs.append(f'{pan_ids_path}:{line_no}: invalid sutra ID {value!r}')
                elif value in pan_ids:
                    errs.append(f'{pan_ids_path}:{line_no}: duplicate sutra ID {value}')
                else:
                    pan_ids.add(value)
    live_pan_ids = None
    if a.panini:
        if not os.path.isfile(a.panini):
            errs.append(f'Panini source file not found: {a.panini}')
        else:
            with open(a.panini, encoding='utf-8') as f:
                live_pan_ids = {line.split('\t', 1)[0] for line in f if '\t' in line}
    seen = set()
    for r in rows:
        lid = r['locus_id']
        if r['cat_id'] not in cats: errs.append(f'{lid}: unknown cat_id {r["cat_id"]}')
        if r['status'] not in STATUS: errs.append(f'{lid}: bad status {r["status"]}')
        if r['layer'] not in LAYER: errs.append(f'{lid}: bad layer {r["layer"]}')
        if r['q'] not in ('', '(?)'): errs.append(f'{lid}: q must be empty or (?)')
        if r['rule_status'] not in RULE_STATUS: errs.append(f'{lid}: bad rule_status {r["rule_status"]}')
        if r['q'] == '(?)' and not r['note']: warns.append(f'{lid}: (?) without note')
        m = ROLE_RE.match(r['role'])
        if not m: errs.append(f'{lid}: bad role {r["role"]}')
        elif m.group(3):
            tgt = ids.get(m.group(3))
            if not tgt: errs.append(f'{lid}: role points to missing {m.group(3)}')
            elif tgt['role'] != 'rule': errs.append(f'{lid}: role points to non-rule {m.group(3)}')
        key = (r['cat_id'], r['book'], r['ref'], r['locator'], r['role'].split(':')[0])
        if r['role'] in ('primary', 'rule'):
            if key in seen: warns.append(f'{lid}: duplicate (cat, book, ref, locator)')
            seen.add(key)
        ref = r['ref']; loc = r['locator']
        if r['book'] == 'whitney':
            n = int(ref.split(':')[1]) if re.match(r'^whitney-sec:\d+$', ref) else None
            if n is None or n not in W: errs.append(f'{lid}: Whitney ref {ref} not found in WhitneyGrammar_1889')
            elif loc:
                ls = letters(loc)
                if ls is None: errs.append(f'{lid}: bad Whitney locator {loc}')
                else:
                    for L in ls:
                        if not re.search(r'(?:^|\s)%s\.\s' % L, W[n]): warns.append(f'{lid}: letter {L}. not found in whitney §{n}')
        elif r['book'] == 'zalizniak_ocherk_1978':
            mm = re.match(r'^zalizniak-1978-sec:(\d+)$', ref)
            if not mm or int(mm.group(1)) not in Z: errs.append(f'{lid}: Zalizniak 1978 ref {ref} not found')
            elif loc:
                txt = Z[int(mm.group(1))]
                pm = re.match(r'^п\.(\d+)(?: ([аб])\))?$', loc)
                if pm:
                    if not re.search(r'^\s*%s\\?\.\s' % pm.group(1), txt, re.M):
                        warns.append(f'{lid}: point {loc} not found as numbered line in §{mm.group(1)}')
                    elif pm.group(2) and not re.search(r'(?:^|\s)[%s]\)' % ('aа' if pm.group(2) == 'а' else 'б'), txt):
                        warns.append(f'{lid}: sub-item {pm.group(2)}) not found in §{mm.group(1)}')
                elif re.match(r'^[А-Я]$', loc):
                    if '**%s.**' % loc not in txt: warns.append(f'{lid}: heading {loc}. not found in §{mm.group(1)}')
                else:
                    errs.append(f'{lid}: bad locator {loc}')
        elif r['book'] == 'ag80_1980_v1':
            mm = re.match(r'^ag80-1980-v1:(\d+)$', ref)
            if not AG: warns.append('АГ-80 check skipped: rugram/derived/doc not found'); continue
            if not mm or int(mm.group(1)) not in AG: errs.append(f'{lid}: АГ-80 section {ref} not found')
            elif loc:
                phrase = norm_ru(loc.strip('«»'))
                if phrase not in norm_ru(AG[int(mm.group(1))]): warns.append(f'{lid}: phrase not found in АГ-80 §{mm.group(1)}: {phrase[:50]}')
        elif r['book'] == 'zalizniak_konspekt_2004':
            mm = re.match(r'^zalizniak-2004:([A-Za-z0-9_\-]+)$', ref)
            if not mm or mm.group(1) not in Z4: errs.append(f'{lid}: Zalizniak 2004 locus {ref} not in registry')
        elif r['book'] == 'panini' or ref.startswith('panini:'):
            mm = re.fullmatch(r'panini:(\d+\.\d+\.\d+)', ref)
            if not mm:
                errs.append(f'{lid}: invalid Panini reference {ref}')
            else:
                s = mm.group(1)
                if s not in pan_ids: errs.append(f'{lid}: sutra {s} not in pinned Panini ID snapshot')
                if live_pan_ids is not None and s not in live_pan_ids:
                    errs.append(f'{lid}: sutra {s} not in {a.panini}')
    rp = os.path.join(data, 'roots.tsv')
    if os.path.exists(rp):
        rr = read_tsv(rp, ROOT_COLS, 'roots.tsv', errs)
        rids = [x['root_id'] for x in rr]
        if len(rids) != len(set(rids)): errs.append('roots.tsv: duplicate root_id')
        for x in rr:
            if x['q'] not in ('', '(?)'): errs.append(f"roots.tsv {x['root_id']}: q must be empty or (?)")
            if x['q'] == '(?)' and not x['note']: warns.append(f"roots.tsv {x['root_id']}: (?) without note")
    rlp = os.path.join(data, 'relations.tsv')
    if os.path.exists(rlp):
        for x in read_tsv(rlp, RELATION_COLS, 'relations.tsv', errs):
            for ref in [s.strip() for s in x['ag80_ref'].split(';') if s.strip()]:
                mm = re.match(r'^ag80-1980-v1:(\d+)$', ref)
                if AG and (not mm or int(mm.group(1)) not in AG): errs.append(f"relations.tsv {x['cat_id']}: bad ag80_ref {ref}")
    lp = os.path.join(data, 'root_lists.tsv')
    if os.path.exists(lp):
        ROLES = {'named_in_rule', 'open_class', 'example_form', 'restriction', 'identified_in_dhatupatha', 'closed_list', 'vartika_addition',
                 'class_member', 'special', 'unassigned', 'default', 'derived_output', 'counterexample'}
        ll = read_tsv(lp, ROOT_LIST_COLS, 'root_lists.tsv', errs)
        if len({x['list_id'] for x in ll}) != len(ll): errs.append('root_lists.tsv: duplicate list_id')
        for x in ll:
            if x['role'] not in ROLES: errs.append(f"root_lists.tsv {x['list_id']}: bad role {x['role']}")
    # info: merged Whitney sections
    missing = [n for n in range(1, 1317) if n not in W]
    cited = {int(r['ref'].split(':')[1]) for r in rows if r['book'] == 'whitney'}
    print(f'Whitney: {len(missing)} sections without a marker (merged by the OCR build); cited sections affected: {sorted(cited & set(missing)) or "none"}')
    print(f'{len(rows)} loci, {len(cats)} categories, {len(errs)} errors, {len(warns)} warnings')
    for w in warns[:40]: print('WARN', w)
    for e in errs[:80]: print('ERROR', e)
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
