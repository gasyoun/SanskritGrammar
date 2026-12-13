#!/usr/bin/env python3
"""Validate data/contrastive/loci.tsv (and categories.yml) against the digitized sources.

Usage:  python scripts/validate_contrastive.py [--root .] [--data data/contrastive]
        [--panini-ids FILE] [--panini PATH]
Exit 1 on errors. Panini references must exist in the checked-in ID snapshot;
--panini optionally checks them against a local sutrANi.tsv as an additional source check.
"""
import argparse, csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_relations

from loci_v2 import LOCI_COLS, PLACE_COLS, RATING_COLS, RATING_VALUES, ARGUMENT_SOURCES, RATING_SOURCES, rating_text
from ids import IdError, place_id, evidence_id, list_id, root_id, form_index, key_roots
RULE_STATUS = {''} | set(RATING_VALUES)  # rule, exclusion, definition, facultative; each rating needs an argument (ratings.tsv)
STATUS = {'draft', 'reviewed', 'accepted'}
LAYER = {'vedic', 'classical', 'both', 'modern_ru'}
ROLE_RE = re.compile(r'^(primary|rule|(translation_of|commentary_on):(\S+))$')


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


def read_tsv(path, cols, errs):
    name = os.path.basename(path)
    if not os.path.isfile(path):
        errs.append(f'{name} not found'); return []
    with open(path, encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        if reader.fieldnames != cols:
            errs.append(f'{name} header differs: {reader.fieldnames}'); return []
        rows = []
        for row in reader:
            if None in row or any(row.get(column) is None for column in cols):
                errs.append(f'{name}:{reader.line_num}: row has wrong number of columns')
                continue
            rows.append(row)
        return rows


ENTITIES = ('locus', 'evidence', 'root', 'rootlist')
EVIDENCE_COLS = ['evidence_id', 'cat_id', 'corpus', 'query', 'n_hits', 'verdict', 'verifier', 'date', 'status', 'note']
ROOT_COLS = ['root_id', 'whitney', 'zalizniak', 'panini_root', 'class_whitney', 'class_zalizniak', 'class_panini', 'derived_luT', 'q', 'note']
LIST_COLS = ['list_id', 'class', 'source', 'source_kind', 'root', 'root_id', 'role', 'locator', 'note']


def check_crosswalk(path, cur, baseline, errs):
    """id_crosswalk.tsv records every ID that was renamed (new_id) or retired (new_id empty).
    cur: {entity: set of current IDs}. baseline: IDs of an earlier loci.tsv; each one that is gone must be an old_id.
    Returns {entity: {old_id: new_id}}."""
    rows = read_tsv(path, ['entity', 'old_id', 'new_id', 'date'], errs)
    old = {e: {} for e in ENTITIES}
    for x in rows:
        e, o, tag = x['entity'], x['old_id'], f"id_crosswalk.tsv {x['entity']} {x['old_id']}"
        if e not in old: errs.append(f'{tag}: unknown entity'); continue
        if o in old[e]: errs.append(f'{tag}: duplicate old_id')
        old[e][o] = x['new_id']
        if o in cur[e]: errs.append(f'{tag}: old_id is still in use')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', x['date']): errs.append(f"{tag}: bad date {x['date']!r}")
    for e in ENTITIES:
        for o, n in old[e].items():
            seen = set()
            while n and n in old[e] and n not in seen:
                seen.add(n); n = old[e][n]
            if n in seen: errs.append(f'id_crosswalk.tsv {e} {o}: rename cycle')
            elif n and n not in cur[e]: errs.append(f'id_crosswalk.tsv {e} {o}: new_id {n} does not resolve')
    if baseline is not None:
        for i in sorted(baseline):
            if i not in cur['locus'] and i not in old['locus']: errs.append(f'ID {i} disappeared without an id_crosswalk.tsv entry')
    return old


def check_ledger(path, cur, old, errs, update):
    """id_ledger.tsv lists every ID ever issued and is append-only: each current ID must be registered, and each
    registered ID that is gone must have a crosswalk entry. This makes the crosswalk rule checkable without git history."""
    if update and not os.path.isfile(path):
        with open(path, 'w', encoding='utf-8', newline='') as f: f.write('entity\tid\n')
    rows = read_tsv(path, ['entity', 'id'], errs)
    led = {(r['entity'], r['id']) for r in rows}
    missing = [(e, i) for e in ENTITIES for i in sorted(cur[e]) if (e, i) not in led]
    if update and missing:
        with open(path, 'a', encoding='utf-8', newline='') as f:
            f.write(''.join(f'{e}\t{i}\n' for e, i in missing))
        print(f'id_ledger.tsv: registered {len(missing)} new IDs'); missing = []
    for e, i in missing: errs.append(f'{e} ID {i} is not registered in id_ledger.tsv (run with --update-ledger)')
    for e, i in sorted(led):
        if e in cur and i not in cur[e] and i not in old.get(e, {}): errs.append(f'{e} ID {i} is gone but has no id_crosswalk.tsv entry')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.'); ap.add_argument('--data', default='data/contrastive'); ap.add_argument('--panini', default=None)
    ap.add_argument('--panini-ids', default=None)
    ap.add_argument('--update-ledger', action='store_true', help='register new IDs in id_ledger.tsv (append-only)')
    ap.add_argument('--baseline-loci', default=None, help='loci.tsv of an earlier revision (any layout; first column = IDs): every ID gone since must be in id_crosswalk.tsv')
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
    # places: one row per source place, checked against the digitized sources
    pl = {}
    for p in read_tsv(os.path.join(data, 'places.tsv'), PLACE_COLS, errs):
        pid = p['place_id']; lid = f'places.tsv {pid}'
        if pid in pl: errs.append(f'{lid}: duplicate place_id')
        pl[pid] = p
        try:
            derived = place_id(p, AG)
        except IdError as e:
            errs.append(f'{lid}: {e}'); derived = None
        if derived is not None and derived != pid:
            errs.append(f'{lid}: place_id differs from its fields (derived {derived}); renaming needs id_crosswalk.tsv entries')
        ref = p['ref']; loc = p['locator']
        if p['book'] == 'whitney':
            n = int(ref.split(':')[1]) if re.match(r'^whitney-sec:\d+$', ref) else None
            if n is None or n not in W: errs.append(f'{lid}: Whitney ref {ref} not found in WhitneyGrammar_1889')
            elif loc:
                ls = letters(loc)
                if ls is None: errs.append(f'{lid}: bad Whitney locator {loc}')
                else:
                    for L in ls:
                        if not re.search(r'(?:^|\s)%s\.\s' % L, W[n]): warns.append(f'{lid}: letter {L}. not found in whitney §{n}')
        elif p['book'] == 'zalizniak_ocherk_1978':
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
        elif p['book'] == 'ag80_1980_v1':
            pass  # section and phrase are verified by the derived place_id above (unique paragraph, fail-closed)
        elif p['book'] == 'zalizniak_konspekt_2004':
            mm = re.match(r'^zalizniak-2004:([A-Za-z0-9_\-]+)$', ref)
            if not mm or mm.group(1) not in Z4: errs.append(f'{lid}: Zalizniak 2004 locus {ref} not in registry')
        elif p['book'] == 'panini' or ref.startswith('panini:'):
            mm = re.fullmatch(r'panini:(\d+\.\d+\.\d+)', ref)
            if not mm:
                errs.append(f'{lid}: invalid Panini reference {ref}')
            else:
                s = mm.group(1)
                if s not in pan_ids: errs.append(f'{lid}: sutra {s} not in pinned Panini ID snapshot')
                if live_pan_ids is not None and s not in live_pan_ids:
                    errs.append(f'{lid}: sutra {s} not in {a.panini}')
    # panini_checks.tsv: how each cited sūtra was checked against a text
    seen_s = set()
    for x in read_tsv(os.path.join(data, 'panini_checks.tsv'), ['sutra', 'wording_checked', 'check_level', 'source', 'effect', 'note', 'checked_on'], errs):
        s = x['sutra']; tag = f'panini_checks.tsv {s}'
        if s in seen_s: errs.append(f'{tag}: duplicate sutra')
        seen_s.add(s)
        if s not in pan_ids: errs.append(f'{tag}: sutra not in the pinned Panini ID snapshot')
        if x['check_level'] not in ('mirror_text', 'web_source', 'wording_only'): errs.append(f"{tag}: bad check_level {x['check_level']!r}")
        if not x['wording_checked'].strip() or not x['source'].strip(): errs.append(f'{tag}: wording_checked and source are required')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', x['checked_on']): errs.append(f"{tag}: bad checked_on {x['checked_on']!r}")
    # loci.tsv: a place bound to a category
    bnd = read_tsv(os.path.join(data, 'loci.tsv'), LOCI_COLS, errs)
    ids = {}
    for r in bnd:
        if r['binding_id'] in ids: errs.append(f"duplicate binding_id {r['binding_id']}")
        ids[r['binding_id']] = r
    used = set()
    for r in bnd:
        lid = r['binding_id']
        if r['cat_id'] not in cats: errs.append(f'{lid}: unknown cat_id {r["cat_id"]}')
        if r['place_id'] not in pl: errs.append(f'{lid}: unknown place_id {r["place_id"]}')
        elif lid != f"{r['cat_id']}|{r['place_id']}":
            errs.append(f"{lid}: binding_id differs from its fields (derived {r['cat_id']}|{r['place_id']}); renaming needs id_crosswalk.tsv entries")
        used.add(r['place_id'])
        if r['status'] not in STATUS: errs.append(f'{lid}: bad status {r["status"]}')
        if r['layer'] not in LAYER: errs.append(f'{lid}: bad layer {r["layer"]}')
        if r['q'] not in ('', '(?)'): errs.append(f'{lid}: q must be empty or (?)')
        if r['rule_status'] not in RULE_STATUS: errs.append(f'{lid}: bad rule_status {r["rule_status"]}')
        if r['rule_status'] and not r['argument']: errs.append(f'{lid}: rule_status without an argument')
        if r['argument'] and not r['rule_status']: errs.append(f'{lid}: argument without a rule_status')
        if r['q'] == '(?)' and not r['note']: warns.append(f'{lid}: (?) without note')
        m = ROLE_RE.match(r['role'])
        if not m: errs.append(f'{lid}: bad role {r["role"]}')
        elif m.group(3):
            tgt = ids.get(m.group(3))
            if not tgt: errs.append(f'{lid}: role points to missing {m.group(3)}')
            elif tgt['role'] != 'rule': errs.append(f'{lid}: role points to non-rule {m.group(3)}')
    # ratings.tsv is the only place where rule_status and argument are edited; loci.tsv carries a copy of them
    rt = {}
    for x in read_tsv(os.path.join(data, 'ratings.tsv'), RATING_COLS, errs):
        bid = x['binding_id']; tag = f'ratings.tsv {bid}'
        if bid in rt: errs.append(f'{tag}: duplicate rating')
        rt[bid] = x
        b = ids.get(bid)
        if b is None: errs.append(f'{tag}: binding does not exist'); continue
        if b['role'] not in ('primary', 'rule'): errs.append(f'{tag}: only primary/rule rows are rated')
        if x['rule_status'] not in RATING_VALUES: errs.append(f"{tag}: bad rule_status {x['rule_status']!r}")
        if not x['argument'].strip(): errs.append(f'{tag}: argument is empty')
        if x['argument_source'] not in ARGUMENT_SOURCES: errs.append(f"{tag}: bad argument_source {x['argument_source']!r}")
        if x['rating_source'] not in RATING_SOURCES: errs.append(f"{tag}: bad rating_source {x['rating_source']!r}")
        if x['rating_source'] == 'draft' and x['argument_source'] != 'draft': errs.append(f'{tag}: a drafted rating cannot carry an argument marked as the author\'s')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', x['date']): errs.append(f"{tag}: bad date {x['date']!r}")
        if (b['rule_status'], b['argument']) != (x['rule_status'], rating_text(x)):
            errs.append(f'{tag}: loci.tsv differs from ratings.tsv (run scripts/apply_ratings.py)')
    for b in bnd:
        if b['binding_id'] not in rt and (b['rule_status'] or b['argument']):
            errs.append(f"{b['binding_id']}: rated in loci.tsv but missing from ratings.tsv")
    for pid in sorted(set(pl) - used): warns.append(f'places.tsv {pid}: place is not used by any binding')
    rows = [dict(r, **{k: pl[r['place_id']][k] for k in ('book', 'ref', 'locator')}) for r in bnd if r['place_id'] in pl]
    baseline = None
    if a.baseline_loci:
        with open(a.baseline_loci, encoding='utf-8') as f:
            baseline = {l.rstrip('\r\n').split('\t', 1)[0] for l in list(f)[1:] if l.strip()}
    cur = {'locus': set(ids), 'evidence': set(), 'root': set(), 'rootlist': set()}
    for e in read_tsv(os.path.join(data, 'evidence.tsv'), EVIDENCE_COLS, errs):
        eid = e['evidence_id']
        if eid in cur['evidence']: errs.append(f'evidence.tsv {eid}: duplicate evidence_id')
        cur['evidence'].add(eid)
        try:
            if evidence_id(e) != eid: errs.append(f'evidence.tsv {eid}: evidence_id differs from its fields (derived {evidence_id(e)}); renaming needs id_crosswalk.tsv entries')
        except IdError as ex: errs.append(f'evidence.tsv {eid}: {ex}')
    rr = read_tsv(os.path.join(data, 'roots.tsv'), ROOT_COLS, errs)
    for x in rr:
        rid = x['root_id']
        if rid in cur['root']: errs.append(f'roots.tsv: duplicate root_id {rid}')
        cur['root'].add(rid)
        try:
            if root_id(x) != rid: errs.append(f'roots.tsv {rid}: root_id must be root:<Whitney form> (derived {root_id(x)}); renaming needs id_crosswalk.tsv entries')
        except IdError as ex: errs.append(f'roots.tsv {rid}: {ex}; roots outside Whitney belong in roots_outside_whitney.tsv')
        if x['q'] not in ('', '(?)'): errs.append(f"roots.tsv {rid}: q must be empty or (?)")
        if x['q'] == '(?)' and not x['note']: warns.append(f"roots.tsv {rid}: (?) without note")
    outside_rows = read_tsv(os.path.join(data, 'roots_outside_whitney.tsv'), ['old_root_id'] + ROOT_COLS[1:], errs)
    ridx, oidx = form_index(rr, 'root_id'), set(form_index(outside_rows, 'old_root_id'))
    validate_relations.check(data, {r['binding_id']: r for r in rows if r['role'] in ('primary', 'rule')}, cats, parents, errs, warns)
    ROLES = {'named_in_rule', 'open_class', 'example_form', 'restriction', 'identified_in_dhatupatha', 'closed_list', 'vartika_addition',
             'class_member', 'special', 'unassigned', 'default', 'derived_output', 'counterexample'}
    for x in read_tsv(os.path.join(data, 'root_lists.tsv'), LIST_COLS, errs):
        lid = x['list_id']
        if lid in cur['rootlist']: errs.append(f'root_lists.tsv: duplicate list_id {lid}')
        cur['rootlist'].add(lid)
        if list_id(x) != lid: errs.append(f'root_lists.tsv {lid}: list_id differs from its fields (derived {list_id(x)}); renaming needs id_crosswalk.tsv entries')
        try:
            k = key_roots(x['root'], ridx, oidx)
            if k != x['root_id']: errs.append(f"root_lists.tsv {lid}: root_id differs from the derived key {k!r}")
        except IdError as ex: errs.append(f'root_lists.tsv {lid}: {ex}')
        if x['role'] not in ROLES: errs.append(f"root_lists.tsv {lid}: bad role {x['role']}")
    old = check_crosswalk(os.path.join(data, 'id_crosswalk.tsv'), cur, baseline, errs)
    check_ledger(os.path.join(data, 'id_ledger.tsv'), cur, old, errs, a.update_ledger)
    # info: merged Whitney sections
    missing = [n for n in range(1, 1317) if n not in W]
    cited = {int(r['ref'].split(':')[1]) for r in rows if r['book'] == 'whitney'}
    print(f'Whitney: {len(missing)} sections without a marker (merged by the OCR build); cited sections affected: {sorted(cited & set(missing)) or "none"}')
    print(f'{len(rows)} loci, {len(pl)} places, {len(cur["evidence"])} evidence, {len(cur["root"])} roots, {len(cur["rootlist"])} root-list rows, {len(cats)} categories, {len(errs)} errors, {len(warns)} warnings')
    for w in warns[:40]: print('WARN', w)
    for e in errs[:80]: print('ERROR', e)
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
