#!/usr/bin/env python3
"""Probe: do DCS CoNLL-U files keep surface (sandhied) FORM next to Unsandhied, so sandhi can be checked?
Usage: python scripts/dcs_probe.py DCS_CLONE_DIR OUT BLOCK:N:SEED [BLOCK:N:SEED ...]
  BLOCK = visarga | nasal | stop | vowel;  N = number of random .conllu files;  SEED = random seed.
  e.g.   python scripts/dcs_probe.py ../dcs data/contrastive/evidence.tsv visarga:40:7 nasal:150:11
Needs a (blobless) clone of https://github.com/OliverHellwig/sanskrit. Counts are a SAMPLE, not a verdict;
'Unsandhied' is partly machine-reconstructed (see the share in each note).
"""
import collections, csv, datetime, random, subprocess, sys
repo, out = sys.argv[1], sys.argv[2]; specs = [a.split(':') for a in sys.argv[3:]]
def git(*a): return subprocess.run(['git', '-C', repo, '-c', 'core.quotepath=off', *a], capture_output=True, text=True, encoding='utf-8').stdout
files = [x for x in git('ls-tree', '-r', '--name-only', 'HEAD').split('\n') if x.endswith('.conllu')]
VOW = 'aāiīuūṛṝḷeo'
def cls_vis(u):
    for d in ('kh', 'ch', 'ṭh', 'th', 'ph'):
        if u.startswith(d): return 'voiceless'
    c = u[:1]
    return 'voiceless' if c in 'kcṭtpśṣs' else 'r' if c == 'r' else 'voiced_or_vowel'
def end_vis(f): return 'ḥ' if f.endswith('ḥ') else 'o' if f.endswith('o') else 'r' if f.endswith('r') else 's/ś/ṣ' if f[-1] in 'sśṣ' else 'other'
def cls_nas(u):
    for d, c in (('kh', 'velar'), ('gh', 'velar'), ('ch', 'palatal'), ('jh', 'palatal'), ('ṭh', 'lingual'), ('ḍh', 'lingual'), ('th', 'dental'), ('dh', 'dental'), ('ph', 'labial'), ('bh', 'labial')):
        if u.startswith(d): return c
    c = u[:1]
    for chars, name in (('kgṅ', 'velar'), ('cjñ', 'palatal'), ('ṭḍṇ', 'lingual'), ('tdn', 'dental'), ('pbm', 'labial'), ('yrv', 'semivowel_yrv'), ('l', 'l'), ('śṣs', 'sibilant'), ('h', 'h')):
        if c in chars: return name
    return 'vowel' if c in VOW else 'other'
def end_nas(f):
    f = f.replace('ṁ', 'ṃ')
    return f[-2:] if f[-2:] in ('nn', 'ṃś', 'ṃs', 'ṃṣ', 'ṇṭ', 'ñc', 'ñś', 'll', 'ṃl') else f[-1]
def cls_stop(u):
    for d, c in (('kh', 'voiceless'), ('th', 'voiceless'), ('ph', 'voiceless'), ('ṭh', 'voiceless'), ('ch', 'palatal'), ('jh', 'palatal'), ('gh', 'voiced'), ('dh', 'voiced'), ('bh', 'voiced'), ('ḍh', 'lingual')):
        if u.startswith(d): return c
    c = u[:1]
    for chars, name in (('ś', 'palatal_sibilant'), ('h', 'h'), ('l', 'l'), ('nmṅñṇ', 'nasal'), ('cj', 'palatal'), ('ṭḍ', 'lingual'), ('kptṣs', 'voiceless'), ('gdbyrv', 'voiced')):
        if c in chars: return name
    return 'voiced' if c in VOW else 'other'
today = datetime.date.today().isoformat(); rows = []
for block, n_files, seed in specs:
    n_files, seed = int(n_files), int(seed); random.seed(seed); sample = random.sample(files, n_files)
    cnt = collections.defaultdict(collections.Counter); recon = collections.Counter(); ntok = 0
    for p in sample:
        for sent in git('show', 'HEAD:' + p).split('\n\n'):
            toks = []; ranges = set(); rlist = []
            for l in sent.split('\n'):
                if not l or l[0] == '#': continue
                a = l.split('\t')
                if len(a) < 10: continue
                if '-' in a[0]:
                    s, e = a[0].split('-'); ranges |= set(range(int(s), int(e) + 1)); rlist.append((int(s), int(e))); continue
                m = dict(x.split('=', 1) for x in a[9].split('|') if '=' in x)
                toks.append((int(a[0]), a[1], m.get('Unsandhied'), m.get('UnsandhiedReconstructed') == 'True', a[5]))
            for i, (idx, form, u, rc, feats) in enumerate(toks):
                ntok += 1; recon[rc] += 1
                if block == 'vowel':
                    if u and i + 1 < len(toks) and toks[i + 1][2] and idx + 1 == toks[i + 1][0]:
                        fin = 'ai' if u.endswith('ai') else 'au' if u.endswith('au') else u[-1]
                        n2 = toks[i + 1][2]
                        ini = 'e/ai' if n2[:2] == 'ai' else 'o/au' if n2[:2] == 'au' else {'a': 'a/ā', 'ā': 'a/ā', 'i': 'i/ī', 'ī': 'i/ī', 'u': 'u/ū', 'ū': 'u/ū', 'ṛ': 'ṛ', 'ṝ': 'ṛ', 'e': 'e/ai', 'o': 'o/au'}.get(n2[0])
                        if fin in ('a', 'ā', 'i', 'ī', 'u', 'ū', 'ṛ', 'e', 'o', 'ai', 'au') and ini:
                            merged = any(s <= idx and idx + 1 <= e2 for s, e2 in rlist)
                            key = ('dual -' + fin, 'any vowel') if ('Number=Dual' in (feats or '') and fin in ('ī', 'ū', 'e')) else (fin, ini)
                            cnt[key]['merged' if merged else 'separate'] += 1
                    continue
                if u is None or idx in ranges: continue
                if block == 'visarga' and u.endswith(('s', 'r')):
                    if i + 1 == len(toks): cnt[(u[-1], 'pause')][end_vis(form)] += 1
                    elif toks[i + 1][2]: cnt[(u[-1], cls_vis(toks[i + 1][2]))][end_vis(form)] += 1
                elif block == 'stop' and u.endswith(('k', 'ṭ', 't', 'p')):
                    if i + 1 == len(toks): cnt[(u[-1], 'pause')][form[-1]] += 1
                    elif toks[i + 1][2]: cnt[(u[-1], cls_stop(toks[i + 1][2]))][form[-1]] += 1
                elif block == 'nasal' and u.endswith(('n', 'm')) and not u.endswith(('ṅ', 'ñ', 'ṇ')):
                    if i + 1 == len(toks): cnt[(u[-1], 'pause')][end_nas(form)] += 1
                    elif toks[i + 1][2]: cnt[(u[-1], cls_nas(toks[i + 1][2]))][end_nas(form)] += 1
    share = recon[True] / ntok
    for k in sorted(cnt):
        tot = sum(cnt[k].values())
        if block == 'vowel' and tot < 15: continue
        rows.append(['', f'SANDHI.{block}', 'DCS', (f'sample: token Unsandhied ends -{k[0]}, next = {k[1]}; surface ending of FORM' if block != 'vowel' else f'sample: adjacent words, first ends -{k[0]}, second starts {k[1]}; merged into one token or kept separate'), tot, 'probe_only', '', today, 'probe',
                     ', '.join(f'{e}:{c}' for e, c in cnt[k].most_common(8)) + f'; sample {n_files} files seed {seed}, {ntok} tokens, Unsandhied reconstructed share {share:.2f}'])
import ids
for _r in rows: _r[0] = ids.evidence_id({'cat_id': _r[1], 'corpus': _r[2], 'query': _r[3], 'date': _r[7]})  # semantic ID from the probe stratum
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['evidence_id', 'cat_id', 'corpus', 'query', 'n_hits', 'verdict', 'verifier', 'date', 'status', 'note']); w.writerows(rows)
print(len(rows), 'rows')
