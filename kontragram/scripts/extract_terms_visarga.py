#!/usr/bin/env python3
"""Count visarga-related terms per tradition and write data/contrastive/terms.tsv (Sanskrit side; ru labels left empty)."""
import csv, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'
panini_tsv = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, '..', 'ashtadhyayi', 'data', 'sutrANi.tsv')
vasu_json = sys.argv[3] if len(sys.argv) > 3 else os.path.join(root, '..', 'ashdata', 'sutraani', 'vasu_english.txt')
out = sys.argv[4] if len(sys.argv) > 4 else 'data/contrastive/terms.tsv'
PILOT = ['6.1.113','6.1.114','6.1.132','6.1.134','6.3.111','8.2.66','8.3.14','8.3.15','8.3.17','8.3.19','8.3.34','8.3.35','8.3.36','8.3.37','8.3.40','8.3.45','8.3.46','8.4.40','8.4.41','8.3.1','8.3.2','8.3.3','8.3.4','8.3.7','8.3.23','8.3.25','8.3.26','8.3.28','8.3.30','8.3.31','8.3.32','8.4.58','8.4.59','8.4.60','8.4.63','6.1.77','6.1.78','6.1.87','6.1.88','6.1.89','6.1.91','6.1.94','6.1.95','6.1.101','6.1.109','6.1.125','1.1.11','1.1.12','1.1.14','1.1.15','1.1.51','8.3.18','8.2.23','8.2.29','8.2.30','8.2.31','8.2.32','8.2.33','8.2.36','8.2.37','8.2.38','8.2.39','8.2.40','8.4.45','8.4.53','8.4.55','8.4.56','8.4.62']

def whitney():
    d = os.path.join(root, 'WhitneyGrammar_1889'); s = {}
    for fn in sorted(os.listdir(d)):
        if fn.endswith('.mdx') and fn[:2] in ('01', '02', '03'):
            for p in re.split(r'(?=\[\*\*§\d+\*\*\])', open(os.path.join(d, fn), encoding='utf-8').read()):
                m = re.match(r'\[\*\*§(\d+)\*\*\]\([^)]*\)\s*(.*)', p, re.S)
                if m: s[int(m.group(1))] = m.group(2)
    return s

def z78():
    t = open(os.path.join(root, 'ZalizniakOcherk_1978', 'Zalizniak-Ocherk_29-11-20-aligned.mdx'), encoding='utf-8').read()
    parts = re.split(r'<span id="s(\d+)"></span>', t)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}

def z04():
    return open(os.path.join(root, 'ZalizniakKonspekt_2004', 'zalizniak-konspekt-2015-11-X_bd_t.mdx'), encoding='utf-8').read().split('\n')

W, Z, K = whitney(), z78(), z04()
sut = {}
for l in open(panini_tsv, encoding='utf-8'):
    a = l.rstrip('\n').split('\t')
    if len(a) > 1: sut[a[0]] = a[1]
V = json.load(open(vasu_json, encoding='utf-8'))
def vkey(s): a, p, n = s.split('.'); return f'{a}{p}{int(n):03d}'

# term_id, skt_iast, skt_deva, en, {tradition: pattern}
T = [
 ('visarga', 'visarjanīya / visarga', 'विसर्जनीय', 'visarga', {'whitney': r'visarga|visarjan', 'zalizniak_1978': r'висарг', 'zalizniak_2004': r'висарг', 'panini': r'विसर्जनीय', 'vasu_en': r'visarjan|visarga'}),
 ('jihvamuliya_upadhmaniya', 'jihvāmūlīya, upadhmānīya', 'जिह्वामूलीय, उपध्मानीय', 'jihvāmūlīya, upadhmānīya', {'whitney': r'jihvāmūlīya|upadhmānīya', 'zalizniak_1978': r'джихвамул|упадхман|jihvāmūl|upadhmān', 'zalizniak_2004': r'джихвамул|упадхман|jihvāmūl|upadhmān', 'panini': r'जिह्वामूलीय|उपध्मानीय|X[कक]X[पप]', 'vasu_en': r'(?i)jihv[aā]m[uū]l|upadhm[aā]n'}),
 ('avasana_pause', 'avasāna', 'अवसान', 'pause', {'whitney': r'\bpause\b', 'zalizniak_1978': r'пауз', 'zalizniak_2004': r'пауз', 'panini': r'अवसान', 'vasu_en': r'(?i)\bpause\b|avas[aā]na'}),
 ('sonant_voiced', 'ghoṣa / haś', 'हश्', 'sonant, voiced', {'whitney': r'\bsonant', 'zalizniak_1978': r'звонк', 'zalizniak_2004': r'звонк', 'panini': r'हश्|घोष', 'vasu_en': r'(?i)sonant|voiced|\bhas\b'}),
 ('surd_voiceless', 'aghoṣa / khar', 'खर्', 'surd, voiceless', {'whitney': r'\bsurd', 'zalizniak_1978': r'глух', 'zalizniak_2004': r'глух', 'panini': r'खर्', 'vasu_en': r'(?i)surd|unvoiced|voiceless|\bkhar\b'}),
 ('hiatus', '(prakṛtibhāva / hiatus)', '', 'hiatus', {'whitney': r'hiatus', 'zalizniak_1978': r'зияни', 'zalizniak_2004': r'зияни', 'panini': r'', 'vasu_en': r'(?i)hiatus'}),
 ('compensatory_lengthening', 'dīrgha (compensatory)', 'दीर्घ', 'compensatory lengthening', {'whitney': r'compensation', 'zalizniak_1978': r'удлинени', 'zalizniak_2004': r'удлинени', 'panini': r'दीर्घ', 'vasu_en': r'(?i)lengthen'}),
 ('aspirate', 'mahāprāṇa / jhaṣ', 'झष्', 'aspirate', {'whitney': r'aspirat', 'zalizniak_1978': r'придых', 'zalizniak_2004': r'придых', 'panini': r'झष्|झश्|भष्', 'vasu_en': r'(?i)aspirat|jhaṣ|bhaṣ'}),
 ('assimilation', 'jaś / car', 'जश्, चर्', 'assimilation, voicing, devoicing', {'whitney': r'assimilat', 'zalizniak_1978': r'уподобл|ассимил|озвонч|оглуш', 'zalizniak_2004': r'уподобл|ассимил|озвонч|оглуш', 'panini': r'जश्|चर्', 'vasu_en': r'(?i)assimilat|\bjaś\b|\bjas\b|\bcar\b'}),
 ('mute_obstruent', 'jhal / khar', 'झल्', 'mute, obstruent', {'whitney': r'\bmute', 'zalizniak_1978': r'шумн|взрывн|смычн', 'zalizniak_2004': r'шумн|взрывн|смычн', 'panini': r'झल्', 'vasu_en': r'(?i)\bmute|jhal'}),
 ('guna', 'guṇa', 'गुण', 'guṇa', {'whitney': r'(?i)gu[nṇ]a', 'zalizniak_1978': r'(?i)gu[ṇn]a|гун', 'zalizniak_2004': r'(?i)gu[ṇn]a|гун', 'panini': r'गुण', 'vasu_en': r'(?i)gu[nṇ]a'}),
 ('vrddhi', 'vṛddhi', 'वृद्धि', 'vṛddhi', {'whitney': r'(?i)v[ṛr]ddhi', 'zalizniak_1978': r'(?i)v[ṛr]ddhi|вриддх', 'zalizniak_2004': r'(?i)v[ṛr]ddhi|вриддх', 'panini': r'वृद्धि', 'vasu_en': r'(?i)v[ṛr]ddhi|vriddhi'}),
 ('savarna_homogeneous', 'savarṇa', 'सवर्ण', 'homogeneous, similar vowels', {'whitney': r'(?i)\bsimilar vowel|homogene', 'zalizniak_1978': r'однородн', 'zalizniak_2004': r'однородн', 'panini': r'सवर्ण', 'vasu_en': r'(?i)homogene|savar[nṇ]a'}),
 ('pragrhya', 'pragṛhya', 'प्रगृह्य', 'uncombinable vowel (pragṛhya)', {'whitney': r'pragṛhya', 'zalizniak_1978': r'(?i)прагр|pragṛhya', 'zalizniak_2004': r'(?i)прагр|pragṛhya', 'panini': r'प्रगृह्य', 'vasu_en': r'(?i)pragrihya|pragṛhya'}),
 ('avagraha_elision', 'avagraha / pūrvarūpa', 'ऽ, पूर्वरूप', 'avagraha, elision', {'whitney': r'(?i)avagraha|elision', 'zalizniak_1978': r'(?i)avagraha|авагр|элизи', 'zalizniak_2004': r'(?i)avagraha|авагр|элизи', 'panini': r'पूर्वरूप|पररूप', 'vasu_en': r'(?i)purvarupa|pararupa|elision'}),
 ('diphthong', 'ec', 'एच्', 'diphthong', {'whitney': r'(?i)diphthong', 'zalizniak_1978': r'дифтонг', 'zalizniak_2004': r'дифтонг', 'panini': r'एच्', 'vasu_en': r'(?i)diphthong|\bec\b'}),
 ('semivowel_yan', 'yaṇ', 'यण्', 'semivowel (yaṇ)', {'whitney': r'(?i)semivowel', 'zalizniak_1978': r'полугласн', 'zalizniak_2004': r'полугласн', 'panini': r'यण्|यणचि', 'vasu_en': r'(?i)semivowel|\byan\b'}),
 ('neutralization', '—', '', 'neutralization (of the voicing contrast)', {'whitney': r'(?i)neutraliz', 'zalizniak_1978': r'(?i)нейтрализ', 'zalizniak_2004': r'(?i)нейтрализ', 'panini': r'', 'vasu_en': r'(?i)neutraliz'}),
 ('clitic', '—', '', 'enclitic, proclitic', {'whitney': r'(?i)enclitic|proclitic', 'zalizniak_1978': r'(?i)энклитик|проклитик', 'zalizniak_2004': r'(?i)энклитик|проклитик', 'panini': r'', 'vasu_en': r'(?i)enclitic|proclitic'}),
 ('reduction', '—', '', 'reduction, positional change of vowels', {'whitney': r'(?i)reduction', 'zalizniak_1978': r'(?i)редукц', 'zalizniak_2004': r'(?i)редукц', 'panini': r'', 'vasu_en': r'(?i)reduction'}),
 ('ru_substitute', 'ru / rutva', 'रु', 'ru (the substitute r)', {'whitney': r'', 'zalizniak_1978': r'', 'zalizniak_2004': r'', 'panini': r'रुँ|रु\b', 'vasu_en': r'(?i)\bru\b|\bरु'}),
 ('anusvara', 'anusvāra', 'अनुस्वार', 'anusvāra', {'whitney': r'anusv[aā]ra', 'zalizniak_1978': r'ануствар|анусвар', 'zalizniak_2004': r'ануствар|анусвар', 'panini': r'अनुस्वार', 'vasu_en': r'(?i)anusv[aā]ra'}),
 ('anunasika', 'anunāsika', 'अनुनासिक', 'nasalization (nasal vowel)', {'whitney': r'nasaliz|anun[aā]sik', 'zalizniak_1978': r'анунасик|назализ', 'zalizniak_2004': r'анунасик|назализ', 'panini': r'अनुनासिक', 'vasu_en': r'(?i)anun[aā]sik|nasaliz'}),
 ('nasal_class', 'parasavarṇa / yam', 'परसवर्ण', 'nasal of the same class', {'whitney': r'\bnasal', 'zalizniak_1978': r'носов', 'zalizniak_2004': r'носов', 'panini': r'परसवर्ण|यमां|यमि', 'vasu_en': r'(?i)parasavarn|homogeneous|\bnasal'}),
 ('doubling', 'dvitva (ṅamuṭ)', 'ङमुट्', 'doubling', {'whitney': r'doubled|doubling', 'zalizniak_1978': r'удвоен', 'zalizniak_2004': r'удвоен|nn\b', 'panini': r'ङमुण्|ङमुट्', 'vasu_en': r'(?i)doubl'}),
 ('augment_kuk_tuk_dhut', 'kuk / ṭuk / tuk / dhuṭ', 'कुक्, टुक्, तुक्, धुट्', 'inserted stop (augment)', {'whitney': r'inserted|insertion', 'zalizniak_1978': r'вставк|вставл', 'zalizniak_2004': r'вставк|вставл', 'panini': r'कुक्|टुक्|तुक्|धुट्', 'vasu_en': r'(?i)\b(kuk|tuk|dhut|ṭuk)\b|augment'}),
]
rows = []
for tid, iast, deva, en, pats in T:
    for trad, pat in pats.items():
        n = 0; first = ''
        if not pat:
            rows.append([tid, iast, deva, '', en, trad, 0, '', 'no matching term in this tradition (pattern not defined)']); continue
        rx = re.compile(pat)
        if trad == 'whitney':
            for k in sorted(W):
                c = len(rx.findall(W[k]))
                if c: n += c; first = first or f'whitney-sec:{k}'
            scope = 'Whitney chapters I–III'
        elif trad == 'zalizniak_1978':
            for k in sorted(Z):
                c = len(rx.findall(Z[k]))
                if c: n += c; first = first or f'zalizniak-1978-sec:{k}'
            scope = 'whole Ocherk'
        elif trad == 'zalizniak_2004':
            for i, l in enumerate(K):
                c = len(rx.findall(l))
                if c: n += c; first = first or f'zalizniak-2004:line {i+1}'
            scope = 'whole Konspekt'
        elif trad == 'panini':
            for s in PILOT:
                c = len(rx.findall(sut.get(s, '')))
                if c: n += c; first = first or f'panini:{s}'
            scope = 'sutra text of the pilot sutras only'
        else:
            for s in PILOT:
                c = len(rx.findall(str(V.get(vkey(s), ''))))
                if c: n += c; first = first or f'vasu_english:{s}'
            scope = 'Vasu English on the pilot sutras only'
        rows.append([tid, iast, deva, '', en, trad, n, first, scope])

import glob as _glob
def ag80():
    secs = {}
    for fn in sorted(_glob.glob(os.path.join(root, 'rugram', 'derived', 'doc', '*_I.txt'))):
        parts = re.split(r'(?m)^\s*§\s*(\d+)\.\s', open(fn, encoding='utf-8', errors='replace').read())
        for i in range(1, len(parts) - 1, 2): secs.setdefault(int(parts[i]), parts[i + 1])
    return secs
AGP = {'reduction': r'редукц|позиционн.. изменени', 'neutralization': r'нейтрализ', 'clitic': r'проклитик|энклитик', 'avasana_pause': r'в конце слова|пауз', 'sonant_voiced': r'звонк', 'surd_voiceless': r'глух', 'hiatus': r'зияни|гласный \+ гласный', 'compensatory_lengthening': r'компенсатор|удлинен',
       'assimilation': r'уподоблен|ассимил|оглушен|озвончен', 'aspirate': r'придых', 'mute_obstruent': r'шумн|смычн', 'nasal_class': r'носов', 'diphthong': r'дифтонг', 'semivowel_yan': r'полугласн',
       'anusvara': r'ануствар|анусвар', 'guna': r'\bгун[аы]\b', 'vrddhi': r'вриддх', 'visarga': r'висарг', 'pragrhya': r'прагр', 'avagraha_elision': r'элизи|авагр', 'doubling': r'удвоен', 'augment_kuk_tuk_dhut': r'вставк|вставл'}
_ag = ag80()
for tid, pat in AGP.items():
    n = 0; first = ''; rx = re.compile(pat, re.I)
    for k in sorted(_ag):
        txt = _ag[k].replace('\u00ad', '')
        c = len(rx.findall(txt))
        if c: n += c; first = first or f'ag80-1980-v1:{k}'
    rows.append([tid, '', '', '', '', 'ag80_1980_v1', n, first, 'Russkaya grammatika 1980, vol. I (rugram/derived/doc/*_I.txt), Russian terms'])
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['term_id', 'label_skt_iast', 'label_skt_deva', 'label_ru', 'label_en', 'tradition', 'n_hits', 'first_ref', 'scope_note'])
    w.writerows(rows)
for r in rows: print(r[0], r[5], r[6], r[7])
