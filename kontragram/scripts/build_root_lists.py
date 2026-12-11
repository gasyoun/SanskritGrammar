#!/usr/bin/env python3
"""Write data/contrastive/root_lists.tsv: which roots each author or commentator assigns to a class, and how.
Rows were compiled by hand from sutraani/*.txt (ashtadhyayi-com/data), Whitney §155, 219-224, Zalizniak 1978 §34-36
and the vidyut-derived forms; the 'derived' rows are computed from vidyut forms and cover only roots whose class is visible
in the luṭ form (aniṭ roots). The root_id column is derived from roots.tsv and roots_outside_whitney.tsv in the same directory. Usage: python scripts/build_root_lists.py data/contrastive"""
import csv, sys
import ids  # scripts/ is on sys.path when run as python scripts/build_root_lists.py
out = sys.argv[1] + '/root_lists.tsv'
rows = []
def add(cls, source, kind, root, role, loc='', note=''):
    rows.append(['', cls, source, kind, root, role, loc, note])
def many(cls, source, kind, roots, role, loc='', note=''):
    for r in roots: add(cls, source, kind, r, role, loc, note)

SA = 'j2_sa_class'
many(SA, 'panini', 'rule', ['vraśc', 'bhrasj', 'sṛj', 'mṛj', 'yaj', 'rāj', 'bhrāj'], 'named_in_rule', '8.2.36')
add(SA, 'panini', 'rule', 'ch-final and ś-final roots', 'open_class', '8.2.36', 'chaśām ṣaḥ')
kf = {'vraśc': 'vraṣṭā, mūlavṛṭ', 'bhrasj': 'bhraṣṭā, dhānābhṛṭ', 'sṛj': 'sraṣṭā, rajjusṛṭ', 'mṛj': 'mārṣṭā, kaṃsaparimṛṭ', 'yaj': 'yaṣṭā, upayaṭ', 'rāj': 'samrāṭ, svarāṭ, virāṭ', 'bhrāj': 'vibhrāṭ'}
for r, f in kf.items(): add(SA, 'kashika', 'commentary', r, 'example_form', '8.2.36', f)
add(SA, 'kashika', 'commentary', 'rāj, bhrāj', 'restriction', '8.2.36', 'named for the pada-final case; before jhal they are seṭ; some accept kti forms rāṣṭi, bhrāṣṭi')
dp = {'vraśc': '1292', 'bhrasj': '1284', 'sṛj': '1178', 'mṛj': '1066', 'yaj': '1002', 'rāj': '822', 'bhrāj': '823–825 (bhrāj, bhrāś, bhlāś: three Dhātupāṭha entries)'}
for r, n in dp.items(): add(SA, 'nyaas', 'commentary', r, 'identified_in_dhatupatha', '8.2.36', 'Dhātupāṭha ' + n)
add(SA, 'balamanorama', 'commentary', 'vraśc … (seven roots)', 'closed_list', '8.2.36', 'states that the list has seven roots; chaśau varṇau → tadantavidhi')
add(SA, 'kaumudi', 'commentary', 'vraśc … (seven roots)', 'closed_list', '8.2.36', 'vraścādīnāṃ saptānām')
many(SA, 'laghukaumudi', 'commentary', ['rāj', 'bhrāj', 'yaj', 'sṛj'], 'example_form', '8.2.36', 'rāṭ; vibhrāṭ; deveṭ; viśvasṛṭ')
add(SA, 'laghukaumudi', 'commentary', 'vraj', 'vartika_addition', '8.2.36', 'vārttika: after pari, in pada-final position only (parivrāṭ)')
many(SA, 'sutrartha', 'modern_commentary', ['vraśc', 'bhrasj', 'sṛj', 'mṛj', 'yaj', 'rāj', 'bhrāj'], 'class_member', '8.2.36')
many(SA, 'whitney', 'grammar', ['yaj', 'bhrajj', 'vraj', 'rāj', 'bhrāj', 'mṛj', 'sṛj'], 'class_member', '§219 b', 'mṛj-class: “about one third as many” as the yuj-class')
add(SA, 'whitney', 'grammar', 'vraçc', 'special', '§221 b', 'single anomalous root: çc follows ç; vrakṣyati, vṛṣṭvā (AV), vṛktvī (RV), vṛkṇá')
add(SA, 'whitney', 'grammar', 'other j-roots', 'unassigned', '§219 c', 'many j-roots do not show the distinction; assigned by comparison with related languages where possible')
many(SA, 'zalizniak_1978', 'grammar', ['yaj', 'vraj', 'rāj', 'bhrāj', 'maj', 'sarj', 'bharjj (bhrajj)'], 'class_member', '§34', 'list of j2; spelling as in the book (maj, sarj, bharjj)')
add(SA, 'zalizniak_1978', 'grammar', 'vraj', 'restriction', 'root-type section', 'listed as seṭ: the j2 behaviour shows only in pada-final position')
add(SA, 'zalizniak_1978', 'grammar', 'vraśc', 'special', 'notes to §§34, 36', 'çc behaves as simple c, i.e. unlike Pāṇini 8.2.36 (ṣa)')
add(SA, 'zalizniak_1978', 'grammar', 'all other j-roots', 'default', '§30', 'j1')
many(SA, 'vidyut_derived', 'derived', ['yaj', 'sṛj', 'bhrasj'], 'derived_output', 'luṭ', 'ṣṭ-type; the other members are seṭ or have no form in the data')

GD = 'h_gha_d_initial'
add(GD, 'panini', 'rule', 'd-initial h-roots', 'open_class', '8.2.32', 'dādeḥ dhātor ghaḥ')
many(GD, 'kashika', 'commentary', ['dah', 'duh'], 'example_form', '8.2.32', 'dagdhā, kāṣṭhadhak; dogdhā, godhuk')
add(GD, 'kashika', 'commentary', 'lih', 'counterexample', '8.2.32', 'leḍhā, guḍaliṭ: not d-initial; also denominative dāmalihyati: upadeśa condition')
many(GD, 'nyaas', 'commentary', ['dah', 'duh'], 'example_form', '8.2.32', 'dagdhā, kāṣṭhadhak; adhok discussed')
add(GD, 'bhashya', 'commentary', 'duh', 'example_form', '8.2.32', 'dogdhā, adhok: the scope of dādeḥ (root part vs whole word)')
many(GD, 'whitney', 'grammar', ['dah', 'dih', 'duh', 'druh', 'snuh', 'snih'], 'class_member', '§223 a', 'duh-class (6 roots); muh both (§223 c)')
add(GD, 'zalizniak_1978', 'grammar', 'all roots in h not in the h2 list', 'default', '§34', 'h1; examples dah₁, duh₁, doh₁')
many(GD, 'vidyut_derived', 'derived', ['dah', 'dih', 'druh', 'duh'], 'derived_output', 'luṭ', 'gdh-type')

GO = 'h_gha_optional'
many(GO, 'panini', 'rule', ['druh', 'muh', 'ṣṇuh', 'ṣṇih'], 'named_in_rule', '8.2.33', 'vā druhamuhaṣṇuhaṣṇihām')
many(GO, 'kashika', 'commentary', ['druh', 'muh', 'ṣṇuh', 'ṣṇih'], 'example_form', '8.2.33', 'drogdhā/droḍhā; unmogdhā/unmoḍhā; utsnogdhā/utsnoḍhā; snegdhā/sneḍhā; druh would have obligatory gh by 8.2.32, the others get a new option')
for r, n in (('druh', '1197'), ('muh', '1198'), ('ṣṇuh', '1199'), ('ṣṇih', '1200')): add(GO, 'nyaas', 'commentary', r, 'identified_in_dhatupatha', '8.2.33', 'Dhātupāṭha ' + n)
add(GO, 'padamanjari', 'commentary', 'druh, muh, ṣṇuh, ṣṇih', 'closed_list', '8.2.33', 'read together in the divādi section; named one by one so that yaṅluk forms (dodhruk, dodhruṭ) work')
many(GO, 'laghukaumudi', 'commentary', ['druh', 'muh'], 'example_form', '8.2.33', 'dhruk, dhrug, dhruṭ, dhruḍ; muk, mug')
add(GO, 'whitney', 'grammar', 'muh', 'class_member', '§223 c', 'both mūḍha and mugdha')
many(GO, 'whitney', 'grammar', ['snuh', 'snih'], 'class_member', '§223 a', 'put in the duh-class without the option')
add(GO, 'zalizniak_1978', 'grammar', 'muh', 'class_member', '§34', 'h1 and h2 both')
many(GO, 'vidyut_derived', 'derived', ['druh', 'muh', 'ṣṇuh', 'ṣṇih'], 'derived_output', 'luṭ', 'first form gdh-type; the optional ḍh form not recorded as first form')

NH = 'h_dha_nah'
add(NH, 'panini', 'rule', 'nah', 'named_in_rule', '8.2.34', 'naho dhaḥ')
add(NH, 'kashika', 'commentary', 'nah', 'example_form', '8.2.34', 'naddham, upānat, parīṇat')
add(NH, 'balamanorama', 'commentary', 'nah', 'example_form', '8.2.34', 'upānat; the text sits under the key 82031 in the data, see README')
add(NH, 'whitney', 'grammar', 'nah', 'special', '§223 g', 'from dh')
add(NH, 'zalizniak_1978', 'grammar', 'nah', 'special', 'notes to §§34, 36', 'as nadh')
add(NH, 'vidyut_derived', 'derived', 'nah', 'derived_output', 'luṭ', 'ddh-type')
add('h_tha_ah', 'panini', 'rule', 'āh', 'named_in_rule', '8.2.35', 'āhaḥ thaḥ: the h of āh becomes th before jhal (sūtra read on the sanskritdocuments.org mirror, 05-12-2026)')
many('h_tha_ah', 'kashika', 'commentary', ['hṛ', 'grah'], 'vartika_addition', '8.2.35', 'Vedic vārttika: h → bh (gardabhena sambharati, grabhītā, jabhrire)')

HD = 'h_ddha_default'
add(HD, 'panini', 'rule', 'all h-roots', 'default', '8.2.31', 'ho ḍhaḥ: the default; exceptions 8.2.32–35')
many(HD, 'kashika', 'commentary', ['sah', 'vah'], 'example_form', '8.2.31', 'soḍhā, jalāṣāṭ; voḍhā, prāṣṭhavāṭ, dityavāṭ')
add(HD, 'kaumudi', 'commentary', 'lih', 'example_form', '8.2.31', 'liṭ, liḍbhyām, liṭsu')
many(HD, 'sutrartha', 'modern_commentary', ['lih', 'guh', 'sah'], 'example_form', '8.2.31', 'madhuliḍbhyām; gūḍha; soḍhum')
many(HD, 'whitney', 'grammar', ['vah', 'sah', 'mih', 'rih / lih', 'guh', 'ruh', 'dṛṅh', 'tṛṅh', 'bṛh', 'baṅh', 'spṛh (?)'], 'class_member', '§223 b', 'ruh-class (11); spṛh with a question mark by Whitney')
many(HD, 'zalizniak_1978', 'grammar', ['vah', 'sah', 'lih (rih)', 'mih', 'guh (gūh)', 'ruh', 'tarh', 'darh (dṛṁh)', 'varh (barh)', 'baṁh'], 'class_member', '§34', 'h2 list (10); uh₂ in §36 is the weak stem of vah')
many(HD, 'vidyut_derived', 'derived', ['gluh', 'lih', 'mih', 'ruh', 'stṛh', 'vah'], 'derived_output', 'luṭ', 'ḍh-type; gluh and stṛh are in neither Whitney nor Zalizniak lists; sah, guh not visible (seṭ or no form)')

AT = 'aspirate_transfer'
add(AT, 'panini', 'rule', 'monosyllabic root parts ending in an aspirate, initial b/g/ḍ/d', 'open_class', '8.2.37', 'structural condition, not a list; contexts: s, dhv, pada-final')
many(AT, 'kashika', 'commentary', ['budh', 'guh', 'duh', 'gṛdh'], 'example_form', '8.2.37', 'bhotsyate, abhuddhvam; nighokṣyate, nyaghūḍhvam; dhokṣyate, adhugdhvam; ajarghāḥ (yaṅluk of gṛdh)')
many(AT, 'nyaas', 'commentary', ['budh', 'duh'], 'example_form', '8.2.37', 'budh = Dhātupāṭha 858')
add(AT, 'sutrartha', 'modern_commentary', 'gṛdh', 'example_form', '8.2.37', 'explains ekāc and jhaṣanta with gṛdh')
many(AT, 'whitney', 'grammar', ['dagh', 'dah', 'dih', 'duh', 'druh', 'dṛṅh', 'guh', 'grah', 'bandh', 'bādh', 'budh', 'dabh'], 'class_member', '§155 b', 'closed list of 12')
add(AT, 'zalizniak_1978', 'grammar', 'roots b/d/g … bh/dh/gh/h1/h2', 'open_class', '§34 Б', 'structural condition; the dhv environment is only in a note in §127')
many(AT, 'vidyut_derived', 'derived', ['dah', 'dih', 'duh', 'druh', 'guh', 'bandh', 'bṛh', 'gluh'], 'derived_output', 'luṭ/lṛṭ', 'transfer visible in the shuddha forms; bṛh and gluh are not in Whitney list; 34 candidate roots in total, most are seṭ')

VO = 'vowel_o_sah_vah'
many(VO, 'panini', 'rule', ['sah', 'vah'], 'named_in_rule', '6.3.112', 'sahivahor od avarṇasya, against 6.3.111 (lengthening only of aṇ: a, i, u)')
many(VO, 'kashika', 'commentary', ['sah', 'vah'], 'example_form', '6.3.112', 'soḍhā; voḍhā, udavoḍhām (after vṛddhi)')
add(VO, 'kashika', 'commentary', 'vah', 'counterexample', '6.3.112', 'ūḍhaḥ: avarṇasya kim — the weak stem ūḍha')
many(VO, 'bhashya', 'commentary', ['sah', 'vah'], 'restriction', '6.3.112', 'discusses varṇagrahaṇa (so that o follows vṛddhi too) and avarṇa (ūḍha)')
many(VO, 'sutrartha', 'modern_commentary', ['sah', 'vah'], 'example_form', '6.3.112', 'sah: soḍhum etc.')
many(VO, 'whitney', 'grammar', ['vah', 'sah'], 'class_member', '§224 b', 'called irregular')
add(VO, 'zalizniak_1978', 'grammar', 'class h2', 'default', '§36 п.2', 'i, u, a → ī, ū, o as a property of the class')
for _r in rows: _r[0] = ids.list_id({'class': _r[1], 'source': _r[2], 'root': _r[4], 'role': _r[5], 'locator': _r[6]})  # semantic ID
_idx, _outside = ids.load_root_index(sys.argv[1])  # roots.tsv and roots_outside_whitney.tsv must sit in the same directory
for _r in rows: _r.insert(5, ids.key_roots(_r[4], _idx, _outside))  # root_id: identity key of the cited root
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['list_id', 'class', 'source', 'source_kind', 'root', 'root_id', 'role', 'locator', 'note']); w.writerows(rows)
print(len(rows), 'root-list rows')
