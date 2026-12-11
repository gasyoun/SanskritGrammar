"""Derived semantic IDs for contrastive data.

place_id   = <book>|<ref>[|<locator key>]      (a place in a source, independent of any category)
binding_id = <cat_id>|<place_id>                (a place bound to one category: one row of loci.tsv)
locator key:
  whitney / zalizniak: the locator itself (whitespace -> '_')
  АГ-80:               ¶<n>@<offset>: ordinal of the paragraph that contains the quoted phrase, and the
                       phrase's character offset in it (one paragraph can carry several claims)
The phrase stays in loci.tsv as a verified text locator. A phrase that matches zero or several
paragraphs gives no stable ID (IdError).
"""
import csv, os, re


class IdError(ValueError):
    pass


def norm_ru(s):
    return re.sub(r'\s+', ' ', s.replace('\u00ad', '')).strip()


def ag_paragraphs(text):
    """A paragraph of the digitized АГ-80 starts at a line with 2+ leading blanks."""
    return [p for p in re.split(r'\n(?=[ \t]{2,}\S)', text) if p.strip()]


def locator_key(row, ag):
    loc = row['locator'].strip()
    if row['book'] != 'ag80_1980_v1':
        return re.sub(r'\s+', '_', loc)
    m = re.fullmatch(r'ag80-1980-v1:(\d+)', row['ref'])
    if not m:
        raise IdError(f"bad АГ-80 ref {row['ref']}")
    n = int(m.group(1))
    if not ag or n not in ag:
        raise IdError(f'АГ-80 §{n} text is not available')
    phrase = norm_ru(loc.strip('«»'))
    if not phrase:
        raise IdError(f'АГ-80 §{n}: empty locator phrase')
    hits = [i for i, p in enumerate(ag_paragraphs(ag[n]), 1) if phrase in norm_ru(p)]
    if len(hits) != 1:
        raise IdError(f'АГ-80 §{n}: phrase matches paragraphs {hits or "none"}; lengthen the phrase')
    return f'¶{hits[0]}@{norm_ru(ag_paragraphs(ag[n])[hits[0] - 1]).find(phrase)}'


def place_id(row, ag=None):
    """Category-independent identity of a source place: <book>|<ref>[|<key>]."""
    key = locator_key(row, ag)
    return '|'.join([row['book'], row['ref']] + ([key] if key else []))


def binding_id(row, ag=None):
    """A place bound to one category: <cat_id>|<place_id>."""
    return row['cat_id'] + '|' + place_id(row, ag)


def slug(s):
    return re.sub(r'\s+', '_', s.strip())


def evidence_id(row):
    """<cat_id>|<corpus>|<date>|<final>+<next>: a dated DCS probe stratum (final sound + what follows)."""
    q = row['query']
    m = re.search(r'ends -(.+?), next = (\S+?);', q) or re.search(r'first ends -(.+?), second starts (.+?);', q)
    if not m:
        raise IdError(f'cannot read the stratum from query {q[:60]!r}')
    return '|'.join([row['cat_id'], row['corpus'], row['date'], slug(m.group(1)) + '+' + slug(m.group(2))])


def list_id(row):
    """<class>|<source>|<root>|<role>[|<locator>]"""
    parts = [row['class'], row['source'], slug(row['root']), row['role']]
    if row['locator'].strip():
        parts.append(slug(row['locator']))
    return '|'.join(parts)


PLAIN_ROOT = re.compile(r'[^\s/\u2014()?|;]+')


def root_id(row):
    """root:<Whitney spelling>. One standard for every label; a root Whitney does not list gets no label."""
    w = row['whitney'].strip()
    if not PLAIN_ROOT.fullmatch(w):
        raise IdError(f'whitney form {w!r} is not a plain root')
    return 'root:' + w


# ---- keys from list cells to root identities -------------------------------------------------------------
DESCRIPTOR_CELLS = frozenset({
    'all h-roots', 'all other j-roots', 'all roots in h not in the h2 list', 'ch-final and ś-final roots', 'class h2',
    'd-initial h-roots', 'monosyllabic root parts ending in an aspirate, initial b/g/ḍ/d', 'other j-roots',
    'roots b/d/g … bh/dh/gh/h1/h2', 'vraśc … (seven roots)'})
_FORM = re.compile(r"[a-zA-Zāīūṛṝḷṅñṭḍṇśçṣṃḥṁ]{2,}")


def root_forms(cell):
    """Root spellings in a cell of roots.tsv / root_lists.tsv; ç is read as ś, ṁ as ṃ, subscripts and § refs dropped."""
    s = re.sub(r'[₀-₉]', '', cell)
    s = re.sub(r'§\d+(, §\d+)*', '', s)
    s = re.sub(r'\(.*?\)', lambda m: ', ' + m.group(0)[1:-1] + ',', s)
    return [x.strip().replace('ṁ', 'ṃ').replace('ç', 'ś') for x in re.split(r'[/,;]|\bor\b', s) if _FORM.fullmatch(x.strip())]


def form_index(rows, key):
    idx = {}
    for r in rows:
        for c in ('whitney', 'zalizniak', 'panini_root'):
            for f in root_forms(r[c]):
                idx.setdefault(f, set()).add(r[key])
    return idx


def load_root_index(data):
    def tsv(name):
        with open(os.path.join(data, name), encoding='utf-8') as f:
            return list(csv.DictReader(f, delimiter='\t'))
    return form_index(tsv('roots.tsv'), 'root_id'), set(form_index(tsv('roots_outside_whitney.tsv'), 'old_root_id'))


def key_roots(cell, idx, outside):
    """root_id of a root-list row: root IDs joined by ';', or 'descriptor' (a class condition, not a root),
    or 'outside_table' (roots parked in roots_outside_whitney.tsv). Anything else is an error."""
    if cell in DESCRIPTOR_CELLS:
        return 'descriptor'
    forms = root_forms(cell)
    if not forms:
        raise IdError(f'no root form in {cell!r}')
    ids, out = [], []
    for f in forms:
        if f in idx:
            if len(idx[f]) > 1:
                raise IdError(f'form {f!r} in {cell!r} matches several roots {sorted(idx[f])}')
            ids += sorted(idx[f])
        elif f in outside:
            out.append(f)
        else:
            raise IdError(f'form {f!r} in {cell!r} matches no root')
    if ids and out:
        raise IdError(f'{cell!r} mixes keyed roots and roots outside the table')
    return ';'.join(dict.fromkeys(ids)) if ids else 'outside_table'
