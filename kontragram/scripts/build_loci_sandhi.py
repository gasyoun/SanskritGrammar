#!/usr/bin/env python3
"""Generate data/contrastive/loci.tsv for the sandhi pilot blocks (visarga, nasals, final stops, vowels) from the specs below.
Usage: python scripts/build_loci_sandhi.py ROOT SUTRANI_TSV SUTRAANI_DIR ASHTADHYAYI_DIR OUT
  ROOT = SanskritGrammar checkout; SUTRANI_TSV = sanskrit/ashtadhyayi/data/sutrANi.tsv;
  SUTRAANI_DIR = ashtadhyayi-com/data/sutraani; ASHTADHYAYI_DIR = sanskrit/ashtadhyayi checkout; OUT = loci.tsv
Everything is status=draft. Specs are hand-made hypotheses; '(?)' marks the doubtful ones.
"""
import csv, json, os, sys

root, sut_tsv, sutraani, ash, out = sys.argv[1:6]
Vp, Np = 'SANDHI.visarga.', 'SANDHI.nasal.'

def W(P, c, n, loc='', q='', note='', layer='both'): return (P + c, 'whitney', f'whitney-sec:{n}', loc, layer, 'primary', q, note)
def Z(P, c, sec, pt, q='', note=''): return (P + c, 'zalizniak_ocherk_1978', f'zalizniak-1978-sec:{sec}', (('п.' + str(pt)) if str(pt)[:1].isdigit() else str(pt)), 'classical', 'primary', q, note)
def P_(P, c, s, q='', note=''): return (P + c, 'panini', f'panini:{s}', '', 'classical', 'rule', q, note)
def K(P, c, loc, q='', note=''): return (P + c, 'zalizniak_konspekt_2004', 'zalizniak-2004:sandhi', loc, 'classical', 'primary', q, note)

V = lambda f: (lambda c, *a, **k: f(Vp, c, *a, **k))
N = lambda f: (lambda c, *a, **k: f(Np, c, *a, **k))
vW, vZ, vP, vK = V(W), V(Z), V(P_), V(K)
nW, nZ, nP, nK = N(W), N(Z), N(P_), N(K)

visarga = [
 vW('origin_pause', 67), vW('origin_pause', 68), vW('origin_pause', 145), vW('origin_pause', 148),
 vW('origin_pause', 170, 'a'), vW('origin_pause', 178, 'a', '(?)', '178a covers both pause and before-voiceless; listed also under before_voiceless'),
 vZ('origin_pause', 44, 1), vK('origin_pause', '7. Сандхи s и r (перед паузой → ḥ)'),
 vP('origin_pause', '8.2.66'), vP('origin_pause', '8.3.15', '(?)', '8.3.15 has two conditions: khar and avasāna; also listed under before_voiceless'),
 vW('before_voiceless', 178, 'a', '(?)', 'double-listed, see origin_pause'),
 vZ('before_voiceless', 44, 2), vK('before_voiceless', '7. Сандхи s и r (перед глухими)'),
 vP('before_voiceless', '8.3.15', '(?)', 'khar part of 8.3.15; also listed under origin_pause'),
 vW('before_voiceless.t_th', 170, 'b'), vP('before_voiceless.t_th', '8.3.34', '(?)', 'ḥ→s before khar; retention of s before t/th follows; check interplay with 8.3.35'),
 vW('before_voiceless.palatal_lingual', 170, 'c'), vP('before_voiceless.palatal_lingual', '8.4.40', '(?)', 's→ç via stoḥ ścunā ścuḥ, not a visarga sutra proper'), vP('before_voiceless.palatal_lingual', '8.4.41', '(?)', 's→ṣ via ṣṭunā ṣṭuḥ, not a visarga sutra proper'),
 vW('before_voiceless.guttural_labial', 69), vW('before_voiceless.guttural_labial', 170, 'd'), vP('before_voiceless.guttural_labial', '8.3.37'),
 vW('before_voiceless.sibilant', 172), vP('before_voiceless.sibilant', '8.3.36'),
 vW('before_voiceless.sibilant_plus_mute', 173, 'a–b'), vP('before_voiceless.sibilant_plus_mute', '8.3.35', '(?)', 'śarpare visarjanīyaḥ ↔ Whitney 173b (ts); 173a (drop of s) has no sutra found yet'),
 vW('before_voiceless.exceptions_retention', 171, 'a–c'), vW('before_voiceless.exceptions_retention', 178, 'c', '(?)', 'Vedic compounds, r kept before surd'),
 vP('before_voiceless.exceptions_retention', '8.3.40', '(?)', 'namaskāra-type retention; matched to Whitney 171b by example only'), vP('before_voiceless.exceptions_retention', '8.3.45', '(?)', 'compound retention; matched by topic only'), vP('before_voiceless.exceptions_retention', '8.3.46', '(?)', 'matched by topic only'),
 vW('before_voiced_r', 174, 'a'), vW('before_voiced_r', 178, 'b'), vZ('before_voiced_r', 44, 3), vK('before_voiced_r', '7. Сандхи s и r (перед гласными и звонкими → r)'), vP('before_voiced_r', '8.2.66', '(?)', 'ru stays r before voiced; no separate sutra for the stay'),
 vW('bho_s_loss', 174, 'b'), vP('bho_s_loss', '8.3.17'), vP('bho_s_loss', '8.3.19', '(?)', "8.3.19 is Śākalya's optional loss"),
 vW('r_loss_lengthening', 179), vW('r_loss_lengthening', 179, 'a', '(?)', 'Vedic exception: ar→o before r'), vZ('r_loss_lengthening', 44, 4), vP('r_loss_lengthening', '8.3.14'), vP('r_loss_lengthening', '6.3.111'),
 vW('as_to_o', 174, 'c', '(?)', 'intro to as/ās rules, content in 175 and 177'), vW('as_to_o', 175, 'a–b'), vZ('as_to_o', 44, 5, '(?)', 'п.5 combines as→o and as→a'), vK('as_to_o', '7. Сандхи s и r (исключение as, ās)'), vP('as_to_o', '6.1.113'), vP('as_to_o', '6.1.114'),
 vW('as_to_a_hiatus', 175, 'c–d'), vZ('as_to_a_hiatus', 44, 5, '(?)', 'п.5 combines as→o and as→a'), vP('as_to_a_hiatus', '8.3.17', '(?)', 'y-loss by 8.3.19 is optional; decide which of as→a and ās→ā it serves'), vP('as_to_a_hiatus', '8.3.19', '(?)', 'y-loss by 8.3.19 is optional; decide which of as→a and ās→ā it serves'),
 vW('aas_to_aa', 177), vZ('aas_to_aa', 44, 6), vP('aas_to_aa', '8.3.17', '(?)', 'y-loss by 8.3.19 is optional; decide which of as→a and ās→ā it serves'), vP('aas_to_aa', '8.3.19', '(?)', 'y-loss by 8.3.19 is optional; decide which of as→a and ās→ā it serves'),
 vW('sa_esa_loss', 176, 'a'), vP('sa_esa_loss', '6.1.132'), vP('sa_esa_loss', '6.1.134', '(?)', 'pāda-filler condition'),
 vW('as_exceptions', 176, 'b–d', '(?)', 'sporadic and Vedic irregularities'), vW('as_exceptions', 177, 'b', '(?)', 'effacement of hiatus'),
]

SH = 'shared with the visarga block (ru → ḥ → s chain)'
nasal = [
 # n → palatal nasal (j, ç)
 nW('n_to_palatal_nasal', 202, 'b–c'), nW('n_to_palatal_nasal', 203), nW('n_to_palatal_nasal', 205, 'a'),
 nZ('n_to_palatal_nasal', 43, 2), nK('n_to_palatal_nasal', '6. Сандхи носовых (n + ç → ñch)'),
 nP('n_to_palatal_nasal', '8.4.40', '(?)', 'stoḥ ścunā ścuḥ covers n→ñ before palatals'), nP('n_to_palatal_nasal', '8.3.31', '(?)', 'śi tuk: t-insertion giving ñ ch before ç'), nP('n_to_palatal_nasal', '8.4.63', '(?)', 'śaś cho ’ṭi: ç→ch'),
 # n + surd mute: sibilant insertion
 nW('n_sibilant_insertion', 208, 'a–b'), nZ('n_sibilant_insertion', 43, 2), nK('n_sibilant_insertion', '6. Сандхи носовых (n + t/ṭ/c → ṁst/ṁṣṭ/ṁçc)'),
 nP('n_sibilant_insertion', '8.3.7'), nP('n_sibilant_insertion', '8.3.4', '(?)', SH), nP('n_sibilant_insertion', '8.3.34', '(?)', SH),
 # n + ṣ/s: optional t
 nW('n_t_insertion_before_sibilant', 207, 'a'), nZ('n_t_insertion_before_sibilant', 43, 2, '(?)', 'п.2 gives the optional n+s → nts, n+ṣ → ṇṭṣ'), nP('n_t_insertion_before_sibilant', '8.3.30', '(?)', 'naś ca: dhuṭ augment after n before s; result vs Whitney t-insertion not checked'),
 # n + l
 nW('n_to_nasal_l', 206, 'a'), nZ('n_to_nasal_l', 43, 2), nK('n_to_nasal_l', '6. Сандхи носовых (n + l → ṁll)'), nP('n_to_nasal_l', '8.4.60', '(?)', 'tor li gives l; the nasal quality of the l has no separate sutra found'),
 # doubling
 nW('n_doubling', 210, 'a'), nZ('n_doubling', 43, 2), nK('n_doubling', '6. Сандхи носовых (n перед V → nn)'), nP('n_doubling', '8.3.32'),
 # ñ, ṇ + sibilant: k/ṭ insertion
 nW('nasal_kt_insertion', 211), nP('nasal_kt_insertion', '8.3.28'),
 # Vedic ān → āṅ, īn/ūn
 nW('n_vedic_an', 209, 'a–c', '(?)', 'Vedic; sutra pairing by topic only', layer='vedic'), nP('n_vedic_an', '8.3.2', '(?)', 'atrānunāsikaḥ pūrvasya tu vā'), nP('n_vedic_an', '8.3.3', '(?)', 'āto ’ṭi nityam'), nP('n_vedic_an', '8.3.1', '(?)', 'context rule: ru in the vocative of -mat/-vas'),
 # m
 nW('m_retained', 213, 'a'), nZ('m_retained', 43, 3, '(?)', 'п.3: before labials m may also be kept'), nK('m_retained', '6. Сандхи носовых (m перед C → ṁ; вариант: носовой ряда)'), nP('m_retained', '8.4.59', '(?)', 'vā padāntasya: optional parasavarṇa at word end'),
 nW('m_anusvara', 213, 'e'), nZ('m_anusvara', 43, 3), nK('m_anusvara', '6. Сандхи носовых (m перед C → ṁ)'), nP('m_anusvara', '8.3.23'),
 nW('m_class_nasal', 213, 'c'), nK('m_class_nasal', '6. Сандхи носовых (вариант орфографии: носовой соотв. ряда)'), nP('m_class_nasal', '8.4.58'), nP('m_class_nasal', '8.4.59', '(?)', 'optional at word end'),
 nW('m_semivowel_nasal', 213, 'd'), nW('m_semivowel_nasal', 213, 'f'), nP('m_semivowel_nasal', '8.4.58', '(?)', 'yayi includes y, v, l'),
 nW('m_exceptions', 213, 'b', '(?)', 'samrāj'), nW('m_exceptions', 213, 'g', '(?)', 'h + nasal or semivowel: m assimilates to it'), nW('m_exceptions', 213, 'h', '(?)', 'Vedic loss of m before a vowel', layer='vedic'),
 nP('m_exceptions', '8.3.25', '(?)', 'mo rāji samaḥ kvau ↔ samrāj'), nP('m_exceptions', '8.3.26', '(?)', 'he mapare vā ↔ 213g'),
]

St = 'SANDHI.stop.'
sW = lambda c, *a, **k: W(St, c, *a, **k)
sZ = lambda c, *a, **k: Z(St, c, *a, **k)
sP = lambda c, *a, **k: P_(St, c, *a, **k)
sK = lambda c, *a, **k: K(St, c, *a, **k)
K5 = '5. Сандхи глухих согласных (кроме s)'
stop = [
 # permitted finals (reduction to k ṭ t p)
 sW('permitted_finals', 139, 'a'), sW('permitted_finals', 141), sW('permitted_finals', 141, 'b', '(?)', 'grammarians disputed surd vs sonant; Pāṇini 8.2.39 gives the sonant (jaś), 8.4.56 optional surd at pause'),
 sZ('permitted_finals', 34, 'А', '(?)', '§34 А uses the units j1/j2, h1/h2 = Whitney classes of §219 and §222–223 (see root_final_classes); the table maps all obstruents to k, ṭ, t, p'),
 sP('permitted_finals', '8.2.39'), sP('permitted_finals', '8.4.56', '(?)', 'vā avasāne: optional surd at pause'), sP('permitted_finals', '8.4.55', '(?)', 'khari ca: surd before surd'),
 # palatals and h revert
 sW('palatal_reversion', 142), sZ('palatal_reversion', 34, 'А', '(?)', 'ç, ṣ, ch, j2, h2 → ṭ at word end; c, j1 → k'),
 sP('palatal_reversion', '8.2.30'), sP('palatal_reversion', '8.2.36', '(?)', 'ṣ-roots (vraśc, bhrasj, sṛj …)'), sP('palatal_reversion', '8.2.31', '(?)', 'ho ḍhaḥ: h → ḍh, roots in h'),
 # only one final consonant
 sW('cluster_reduction', 150, 'a–c'), sP('cluster_reduction', '8.2.23'), sP('cluster_reduction', '8.2.29', '(?)', 'skoḥ saṃyogādyor ante ca: s/k dropped at the start of a cluster'),
 sW('anomalous_finals', 151, 'a–c', '(?)', 'irregular class changes of final stops; no sutra paired'),
 # aspirates
 sW('aspirate_loss', 153, 'a–b'), sW('aspirate_loss', 154, 'a'), sP('aspirate_loss', '8.4.53', '(?)', 'jhalāṃ jaś jhaśi: jaś before voiced; deaspiration of root-final aspirates partly via 8.2.37'),
 sW('initial_aspirate_restoration', 141, 'a'), sW('initial_aspirate_restoration', 155, 'a–d'), sP('initial_aspirate_restoration', '8.2.37'), sP('initial_aspirate_restoration', '8.2.32'), sP('initial_aspirate_restoration', '8.2.33', '(?)', 'optional forms of druh, muh, snuh, snih'),
 sW('progressive_aspirate_transfer', 160, 'a–c'), sP('progressive_aspirate_transfer', '8.2.40'), sP('progressive_aspirate_transfer', '8.2.38', '(?)', 'dadh-roots ↔ Whitney 160c'),
 sW('internal_vs_external', 156, '', '(?)', 'introductory §, states no rule'), sW('internal_vs_external', 157, 'a–b'),
 # voicing and devoicing
 sW('voicing_before_sonant', 157, 'c–d'), sW('voicing_before_sonant', 159, '', '(?)', 'one § covers voicing and devoicing, internal and external'),
 sZ('voicing_before_sonant', 43, 1), sK('voicing_before_sonant', K5 + ': озвончение перед всяким звуком, кроме глухих'),
 sP('voicing_before_sonant', '8.2.39'), sP('voicing_before_sonant', '8.4.53'),
 sW('devoicing_before_surd', 159, '', '(?)', 'same § as voicing_before_sonant'), sP('devoicing_before_surd', '8.4.55'),
 # stop + nasal, l
 sW('nasal_before_nasal', 161, 'a–b'), sZ('nasal_before_nasal', 43, '1 а)'), sK('nasal_before_nasal', K5 + ': t перед носовой → n'), sP('nasal_before_nasal', '8.4.45'),
 sW('t_to_l', 162), sZ('t_to_l', 43, 1), sK('t_to_l', K5 + ': t + l → ll'), sP('t_to_l', '8.4.60'),
 # t assimilation to palatals and linguals
 sZ('t_assimilation', 43, 1), sK('t_assimilation', K5 + ': t уподобляется l, c, ch, j, jh, ṭ, ṭh, ḍ, ḍh'),
 sW('t_assimilation.t_before_palatal', 202, 'a'), sW('t_assimilation.t_before_palatal', 203, '', '(?)', '§ covers both t and n; the n part is in the nasal block'),
 sP('t_assimilation.t_before_palatal', '8.4.40'), sP('t_assimilation.t_before_palatal', '8.4.63'),
 sW('t_assimilation.t_before_lingual', 199, 'a–b'), sW('t_assimilation.t_before_lingual', 199, 'c–d', '(?)', 'compounds with ṣaṣ and dus'), sP('t_assimilation.t_before_lingual', '8.4.41'),
 # h after stop
 sW('h_after_stop', 163, 'a'), sZ('h_after_stop', 43, '1 б)'), sK('h_after_stop', K5 + ': k, ṭ, t, p + h → ggh, ḍḍh, ddh, bbh'), sP('h_after_stop', '8.4.62'),
]

R = 'root_final_classes'
stop += [
 sW(R + '.j1_yuj_class', 216, 'a', '(?)', 'reversion before suffix -a; Whitney lists examples, no rule'),
 sW(R + '.j1_yuj_class', 219, 'a'), sW(R + '.j1_yuj_class', 219, 'c', '(?)', 'unlisted roots assigned by comparison with related languages'),
 sZ(R + '.j1_yuj_class', 34, 'А', '(?)', 'j1 = everything not in the j2 list (default)'), sZ(R + '.j1_yuj_class', 36, 1), sZ(R + '.j1_yuj_class', 57, '', '(?)', 'g for c, j1, h1 “not entirely regular” before -a-'),
 sP(R + '.j1_yuj_class', '8.2.30'),
 sW(R + '.j2_mrj_class', 219, 'b'), sW(R + '.j2_mrj_class', 216, 'b', '(?)', 'altered sound kept before -a: yāja, vrajá'),
 sZ(R + '.j2_mrj_class', 34, 'А'), sZ(R + '.j2_mrj_class', 36, 1), sP(R + '.j2_mrj_class', '8.2.36'),
 sW(R + '.h1_duh_class', 222, 'a'), sW(R + '.h1_duh_class', 223, 'a'), sW(R + '.h1_duh_class', 216, 'a', '(?)', 'h → gh before -a (dógha, ogha)'),
 sZ(R + '.h1_duh_class', 34, 'А', '(?)', 'h1 = everything not in the h2 list (default)'), sZ(R + '.h1_duh_class', 36, 2), sZ(R + '.h1_duh_class', 127, '', '(?)', 'verb paradigms of duh, dih'),
 sP(R + '.h1_duh_class', '8.2.32'), sP(R + '.h1_duh_class', '8.2.33', '(?)', 'optional gh for druh, muh, snuh, snih'),
 sW(R + '.h2_ruh_class', 222, 'b'), sW(R + '.h2_ruh_class', 223, 'b'), sW(R + '.h2_ruh_class', 147),
 sZ(R + '.h2_ruh_class', 34, 'А'), sZ(R + '.h2_ruh_class', 36, 2), sZ(R + '.h2_ruh_class', 127, '', '(?)', 'verb paradigm of lih'),
 sP(R + '.h2_ruh_class', '8.2.31', '(?)', 'Pāṇini default is ḍh for all h-roots; Zalizniak default is h1, h2 is the marked list'),
 sW(R + '.h2_vowel_change', 222, 'b', '(?)', 'lengthening before the lost ḍh-element'), sW(R + '.h2_vowel_change', 224, 'a–b', '(?)', 'Whitney calls vah/sah → o an irregularity; ṛ not lengthened'),
 sZ(R + '.h2_vowel_change', 36, 2, '(?)', 'i, u, a → ī, ū, o stated as a property of the class'),
 sP(R + '.h2_vowel_change', '6.3.111', '', 'lengthens only aṇ (a, i, u): ṛ is excluded by the scope of the rule'), sP(R + '.h2_vowel_change', '6.3.112'),
 sW(R + '.special_roots', 223, 'c'), sW(R + '.special_roots', 223, 'g'), sW(R + '.special_roots', 217, 'a'), sW(R + '.special_roots', 221, 'a–b'),
 sZ(R + '.special_roots', 34, 'А', '(?)', 'special cases diç, dṛç, spṛç → k'), sZ(R + '.special_roots', 36, '', '(?)', 'notes to §§34 and 36: kṣ, jj, çc as simple ṣ, j, c; nah as nadh'),
 sP(R + '.special_roots', '8.2.34'), sP(R + '.special_roots', '8.2.35', '(?)', 'āh → th; Vedic vārttika hṛgrahor bhaś chandasi under this sutra in the Kāśikā'),
 sZ('initial_aspirate_restoration', 34, 'Б'), sZ('progressive_aspirate_transfer', 36, 2),
]

Vw = 'SANDHI.vowel.'
aW = lambda c, *a, **k: W(Vw, c, *a, **k)
aZ = lambda c, *a, **k: Z(Vw, c, *a, **k)
aP = lambda c, *a, **k: P_(Vw, c, *a, **k)
aK = lambda c, *a, **k: K(Vw, c, *a, **k)
K4 = '4. E, O, AI, AU перед гласной'
vowel = [
 aW('savarna_dirgha', 126), aZ('savarna_dirgha', 41, 1), aK('savarna_dirgha', '1. Слияние однородных гласных'), aP('savarna_dirgha', '6.1.101'),
 aW('a_plus_i_u_guna', 127), aZ('a_plus_i_u_guna', 41, 2), aK('a_plus_i_u_guna', '2. Слияние А с неоднородной гласной (→ e, o)'), aP('a_plus_i_u_guna', '6.1.87'),
 aW('a_plus_r', 127), aW('a_plus_r', 127, 'a', '(?)', 'Vedic: ṛ kept unchanged after a, a long a shortened (mahaṛṣiḥ)', layer='vedic'),
 aZ('a_plus_r', 41, 2), aK('a_plus_r', '2. Слияние А с неоднородной гласной (→ ar)'), aP('a_plus_r', '6.1.87'), aP('a_plus_r', '1.1.51', '(?)', 'uraṇ raparaḥ: the ṛ-substitute is followed by r'),
 aW('a_plus_diphthong_vrddhi', 127), aW('a_plus_diphthong_vrddhi', 127, 'b', '(?)', 'order of combination: indra ā ihi → indrā ihi → indre ’hi'),
 aZ('a_plus_diphthong_vrddhi', 41, 2), aK('a_plus_diphthong_vrddhi', '2. Слияние А с неоднородной гласной (→ ai, au)'), aP('a_plus_diphthong_vrddhi', '6.1.88'),
 aW('semivowel_substitution', 129), aW('semivowel_substitution', 129, 'a', '(?)', 'internal combination often iy/uv, esp. in monosyllables and after two consonants'),
 aW('semivowel_substitution', 129, 'b'), aW('semivowel_substitution', 129, 'c', '(?)', 'sporadic iy/uv even in composition'),
 aZ('semivowel_substitution', 41, 3), aK('semivowel_substitution', '3. I, U, ṛ перед неоднородной гласной'), aP('semivowel_substitution', '6.1.77'),
 aW('diphthong_ay_av', 131), aK('diphthong_ay_av', K4, '(?)', 'Konspekt gives only the external result (e → a, ai → ā, au → āv)'), aP('diphthong_ay_av', '6.1.78'),
 aW('y_v_loss_external', 132), aW('y_v_loss_external', 133, 'a'), aW('y_v_loss_external', 133, 'b'), aZ('y_v_loss_external', 42, 1), aZ('y_v_loss_external', 42, 2), aK('y_v_loss_external', K4),
 aP('y_v_loss_external', '8.3.19'), aP('y_v_loss_external', '8.3.18', '(?)', 'vyor laghuprayatnataraḥ: weak y/v'),
 aW('e_ai_to_a_aa', 133), aZ('e_ai_to_a_aa', 42, 1), aZ('e_ai_to_a_aa', 42, 2), aK('e_ai_to_a_aa', K4 + ' (e, o → a; ai → ā)'), aP('e_ai_to_a_aa', '6.1.78', '(?)', 'ay/āy first, then loss of y by 8.3.19'), aP('e_ai_to_a_aa', '8.3.19'),
 aW('o_au_treatment', 134), aW('o_au_treatment', 134, 'b'), aW('o_au_treatment', 134, 'c', '(?)', 'older texts: v dropped before u or treated like āi', layer='vedic'),
 aZ('o_au_treatment', 42, 1), aZ('o_au_treatment', 42, 2), aK('o_au_treatment', K4 + ' (au → āv)'), aP('o_au_treatment', '6.1.78'), aP('o_au_treatment', '8.3.19'),
 aW('avagraha_elision', 135), aW('avagraha_elision', 135, 'c', '(?)', 'in the Veda only occasional (RV: a really omitted only in part of the cases)', layer='vedic'),
 aZ('avagraha_elision', 42, 1), aK('avagraha_elision', K4 + ' (e + a → e’; o + a → o’)'), aP('avagraha_elision', '6.1.109'),
 aW('upasarga_a_plus_r', 137, 'a'), aP('upasarga_a_plus_r', '6.1.91'),
 aW('upasarga_a_plus_e_o', 137, 'b', '(?)', 'a lost before e/o: occasional in verbs, derivatives, compounds; always before om'), aP('upasarga_a_plus_e_o', '6.1.94'), aP('upasarga_a_plus_e_o', '6.1.95'),
 aW('vrddhi_before_ut_eti_edh', 137, 'c'), aP('vrddhi_before_ut_eti_edh', '6.1.89'),
 aW('pragrhya', 138, 'a'), aW('pragrhya', 138, 'b'), aW('pragrhya', 138, 'c'), aW('pragrhya', 138, 'd', '(?)', 'Vedic locative -ī of i-stems', layer='vedic'), aW('pragrhya', 138, 'e'), aW('pragrhya', 138, 'f'),
 aW('pragrhya', 138, 'g', '(?)', 'occasional exceptions in the older language', layer='vedic'), aW('pragrhya', 125, 'a', '(?)', 'cross-reference to §138'),
 aZ('pragrhya', 42, '', '(?)', 'the “exception to §§41 and 42” paragraph has no number; a) dual ī, ū, e and ami; b) interjections and o from a + u'),
 aP('pragrhya', '1.1.11'), aP('pragrhya', '1.1.12'), aP('pragrhya', '1.1.15'), aP('pragrhya', '1.1.14', '(?)', 'one-vowel particles except ā; Whitney 138 f speaks of interjections'), aP('pragrhya', '6.1.125', '(?)', 'protracted vowels (Whitney 138 e)'),
 aW('hiatus_general', 113, 'a'), aW('hiatus_general', 113, 'b', layer='vedic'), aW('hiatus_general', 125), aW('hiatus_general', 125, 'b'), aW('hiatus_general', 125, 'c', layer='vedic'),
 aW('hiatus_general', 129, 'e', '(?)', 'Vedic resolution of y, v into i, u', layer='vedic'),
]

RS_TABLE = [  # (category suffix, ref, locator) -> rule_status; unlisted rows are not assessed
 ('root_final_classes.h2_vowel_change', 'panini:6.3.112', '', 'special_rule'), ('root_final_classes.h2_vowel_change', 'panini:6.3.111', '', 'scope_definition'),
 ('root_final_classes.h2_vowel_change', 'whitney-sec:224', 'a–b', 'irregularity'), ('root_final_classes.h2_vowel_change', 'zalizniak-1978-sec:36', 'п.2', 'class_property'),
 ('root_final_classes.h2_vowel_change', 'whitney-sec:222', 'b', 'class_property'),
 ('root_final_classes.j1_yuj_class', 'panini:8.2.30', '', 'default'), ('root_final_classes.j1_yuj_class', 'whitney-sec:219', 'a', 'class_property'), ('root_final_classes.j1_yuj_class', 'zalizniak-1978-sec:34', 'А', 'default'),
 ('root_final_classes.j2_mrj_class', 'panini:8.2.36', '', 'special_rule'), ('root_final_classes.j2_mrj_class', 'whitney-sec:219', 'b', 'class_property'), ('root_final_classes.j2_mrj_class', 'zalizniak-1978-sec:34', 'А', 'class_property'),
 ('root_final_classes.h1_duh_class', 'panini:8.2.32', '', 'exception_rule'), ('root_final_classes.h1_duh_class', 'panini:8.2.33', '', 'optional'),
 ('root_final_classes.h1_duh_class', 'whitney-sec:222', 'a', 'class_property'), ('root_final_classes.h1_duh_class', 'whitney-sec:223', 'a', 'class_property'), ('root_final_classes.h1_duh_class', 'zalizniak-1978-sec:34', 'А', 'default'),
 ('root_final_classes.h2_ruh_class', 'panini:8.2.31', '', 'default'), ('root_final_classes.h2_ruh_class', 'whitney-sec:222', 'b', 'class_property'), ('root_final_classes.h2_ruh_class', 'whitney-sec:223', 'b', 'class_property'),
 ('root_final_classes.h2_ruh_class', 'zalizniak-1978-sec:34', 'А', 'class_property'), ('root_final_classes.h2_ruh_class', 'zalizniak-1978-sec:36', 'п.2', 'class_property'),
 ('root_final_classes.special_roots', 'whitney-sec:223', 'c', 'optional'), ('root_final_classes.special_roots', 'whitney-sec:223', 'g', 'special_rule'),
 ('root_final_classes.special_roots', 'panini:8.2.34', '', 'special_rule'), ('root_final_classes.special_roots', 'panini:8.2.35', '', 'special_rule'),
 ('initial_aspirate_restoration', 'panini:8.2.37', '', 'rule'), ('initial_aspirate_restoration', 'zalizniak-1978-sec:34', 'Б', 'rule'), ('initial_aspirate_restoration', 'whitney-sec:155', 'a–d', 'class_property'),
 ('savarna_dirgha', 'panini:6.1.101', '', 'rule'), ('savarna_dirgha', 'whitney-sec:126', '', 'rule'), ('savarna_dirgha', 'zalizniak-1978-sec:41', 'п.1', 'rule'),
 ('a_plus_i_u_guna', 'panini:6.1.87', '', 'rule'), ('a_plus_i_u_guna', 'whitney-sec:127', '', 'rule'), ('a_plus_i_u_guna', 'zalizniak-1978-sec:41', 'п.2', 'rule'),
 ('a_plus_r', 'whitney-sec:127', 'a', 'vedic_variant'), ('a_plus_r', 'panini:1.1.51', '', 'rule'),
 ('a_plus_diphthong_vrddhi', 'panini:6.1.88', '', 'rule'), ('a_plus_diphthong_vrddhi', 'whitney-sec:127', '', 'rule'),
 ('semivowel_substitution', 'panini:6.1.77', '', 'rule'), ('semivowel_substitution', 'whitney-sec:129', '', 'rule'), ('semivowel_substitution', 'whitney-sec:129', 'a', 'irregularity'), ('semivowel_substitution', 'whitney-sec:129', 'c', 'irregularity'),
 ('diphthong_ay_av', 'panini:6.1.78', '', 'rule'), ('diphthong_ay_av', 'whitney-sec:131', '', 'rule'),
 ('y_v_loss_external', 'panini:8.3.19', '', 'optional'), ('y_v_loss_external', 'panini:8.3.18', '', 'optional'), ('y_v_loss_external', 'whitney-sec:133', 'a', 'optional'), ('y_v_loss_external', 'whitney-sec:133', 'b', 'rule'),
 ('o_au_treatment', 'whitney-sec:134', 'c', 'vedic_variant'), ('avagraha_elision', 'whitney-sec:135', 'c', 'vedic_variant'), ('avagraha_elision', 'panini:6.1.109', '', 'rule'),
 ('upasarga_a_plus_r', 'panini:6.1.91', '', 'special_rule'), ('upasarga_a_plus_r', 'whitney-sec:137', 'a', 'special_rule'),
 ('upasarga_a_plus_e_o', 'panini:6.1.94', '', 'special_rule'), ('upasarga_a_plus_e_o', 'panini:6.1.95', '', 'special_rule'), ('upasarga_a_plus_e_o', 'whitney-sec:137', 'b', 'irregularity'),
 ('vrddhi_before_ut_eti_edh', 'panini:6.1.89', '', 'special_rule'), ('vrddhi_before_ut_eti_edh', 'whitney-sec:137', 'c', 'special_rule'),
 ('pragrhya', 'panini:1.1.11', '', 'special_rule'), ('pragrhya', 'panini:1.1.12', '', 'special_rule'), ('pragrhya', 'panini:1.1.15', '', 'special_rule'),
 ('pragrhya', 'whitney-sec:138', 'a', 'class_property'), ('pragrhya', 'whitney-sec:138', 'b', 'class_property'), ('pragrhya', 'whitney-sec:138', 'c', 'class_property'), ('pragrhya', 'whitney-sec:138', 'e', 'class_property'), ('pragrhya', 'whitney-sec:138', 'f', 'class_property'),
 ('pragrhya', 'whitney-sec:138', 'd', 'vedic_variant'), ('pragrhya', 'whitney-sec:138', 'g', 'vedic_variant'),
 ('hiatus_general', 'whitney-sec:113', 'a', 'rule'), ('hiatus_general', 'whitney-sec:113', 'b', 'vedic_variant'), ('hiatus_general', 'whitney-sec:125', 'c', 'vedic_variant'), ('hiatus_general', 'whitney-sec:129', 'e', 'vedic_variant'),
 ('sonorant_devoicing_ru', 'ag80-1980-v1:28', '«Сонорные оглушаются в конце слова»', 'rule'),
 ('voicing_before_sonant', 'ag80-1980-v1:29', '«согласными, кроме [в], [в’]»', 'exception_rule'), ('voicing_before_sonant', 'ag80-1980-v1:29', '«глухие [ц], [ч] и [х] озвончаются»', 'special_rule'),
 ('voicing_before_sonant', 'ag80-1980-v1:33', '«любой глухой согласный в позиции перед любым звонким»', 'rule'), ('voicing_before_sonant', 'ag80-1980-v1:59', '«Сочетания любого глухого с любым звонким согласным»', 'rule'),
 ('voicing_before_sonant', 'ag80-1980-v1:122', '«на стыке слов, второе из которых начинается со звонкой согласной»', 'rule'), ('voicing_before_sonant', 'ag80-1980-v1:137', '«ударной словоформы с соседней безударной словоформой»', 'rule'),
 ('permitted_finals', 'ag80-1980-v1:28', '«В конце слова звонкие шумные оглушаются»', 'rule'), ('permitted_finals', 'ag80-1980-v1:121', '«в позиции конца слова — только глухие»', 'rule'), ('permitted_finals', 'ag80-1980-v1:127', '«Глухость как дифференц. признак фонемы устраняется»', 'rule'),
 ('t_assimilation', 'ag80-1980-v1:32', '«уподобляются им по месту образования шума»', 'rule'),
 ('palatalization_assimilation_ru', 'ag80-1980-v1:30', '«согласные [с], [з] смягчаются»', 'rule'), ('palatalization_assimilation_ru', 'ag80-1980-v1:31', '«зубные [т], [д], [с], [з] произносятся мягко»', 'optional'),
 ('origin_pause', 'ag80-1980-v1:28', '«В конце слова звонкие шумные оглушаются»', 'rule'), ('before_voiceless', 'ag80-1980-v1:29', '«В положении перед глухими шумными согласными звонкие шумные»', 'rule'),
 ('devoicing_before_surd', 'ag80-1980-v1:29', '«В положении перед глухими шумными согласными звонкие шумные»', 'rule'),
]
RS_TABLE += [
 ('positional_reduction_ru', 'ag80-1980-v1:24', '«существует шесть позиций, в которых ударные гласные предстают в разных своих видах»', 'rule'),
 ('positional_reduction_ru', 'ag80-1980-v1:25', '«Позиционные изменения безударных гласных имеют место»', 'rule'),
 ('positional_reduction_ru', 'ag80-1980-v1:26', '«Видоизменение гласных во втором и третьем предударных слогах»', 'rule'),
 ('positional_reduction_ru', 'ag80-1980-v1:27', '«Позиционные изменения гласных в заударных слогах»', 'rule'),
 ('positional_reduction_ru', 'ag80-1980-v1:38', '«допускает употребление гласных [ъ] и [ь] во всех слогах, кроме первого предударного»', 'rule'),
 ('hiatus_general', 'ag80-1980-v1:37', '«представлено только на стыке ударного преф. вы с безударными корнями»', 'rule'),
 ('hiatus_general', 'ag80-1980-v1:38', '«В русском языке невозможны сочетания гласных»', 'rule'),
 ('n_to_palatal_nasal', 'ag80-1980-v1:59', '«Сочетания твердого сонорного [н] с мягким переднеязычным смычным»', 'rule'),
]
RSM = {}
for _c, _r, _l, _v in RS_TABLE:
    for _P in (Vp, Np, St, Vw):
        RSM[(_P + _c, _r, _l)] = _v

def rA(cat, sec, phrase, q='', note=''):
    return (cat, 'ag80_1980_v1', f'ag80-1980-v1:{sec}', '«' + phrase + '»', 'modern_ru', 'primary', q, note)
russian = [
 rA('SANDHI.visarga.origin_pause', 28, 'В конце слова звонкие шумные оглушаются', '(?)', 'Russian: devoicing of voiced obstruents; Sanskrit: -s/-r → ḥ, no voicing contrast involved'),
 rA('SANDHI.stop.permitted_finals', 28, 'В конце слова звонкие шумные оглушаются', '(?)', 'Russian devoices; Sanskrit reduces every obstruent to an unaspirated k, ṭ, t, p (Pāṇini 8.2.39 gives the voiced jaś)'),
 rA('SANDHI.visarga.before_voiceless', 29, 'В положении перед глухими шумными согласными звонкие шумные', '(?)', 'closest Russian process is regressive devoicing; Sanskrit: -s/-r → ḥ, ś, ṣ, s, jihvāmūlīya, upadhmānīya'),
 rA('SANDHI.stop.devoicing_before_surd', 29, 'В положении перед глухими шумными согласными звонкие шумные'),
 rA('SANDHI.visarga.before_voiced_r', 29, 'глухие шумные озвончаются', '(?)', 'Russian: voicing only; Sanskrit: s → r (or o) before voiced sounds and vowels'),
 rA('SANDHI.stop.voicing_before_sonant', 29, 'глухие шумные озвончаются', '', 'exception in the Russian rule: not before [в], [в’]; also ц, ч, х voice only at a word or compound boundary'),
 rA('SANDHI.stop.t_assimilation.t_before_palatal', 32, 'В положении перед [ч] согласный [т]', '(?)', 'Russian: т + ч → soft long closure [т’ч]; с + ч → [ш̄’]; Sanskrit: t + c → cc'),
 rA('SANDHI.vowel.hiatus_general', 34, 'выделяются три типа сочетаний', '(?)', 'AG-80 does not use the word зияние (no hit in vol. I); it describes «гласный + гласный» sequences'),
 rA('SANDHI.vowel.hiatus_general', 35, 'не допускает употребления следующих сочетаний', '(?)', 'restriction on the unstressed second vowel ([ъ] instead of [а], [о], [е]); in Sanskrit the hiatus is avoided by sandhi'),
]

russian += [
 rA('SANDHI.stop.sonorant_devoicing_ru', 28, 'Сонорные оглушаются в конце слова', '', 'sonorants are devoiced after voiceless obstruents or before them ([м̆], [л̆]); Sanskrit sonorants do not devoice'),
 rA('SANDHI.stop.voicing_before_sonant', 29, 'согласными, кроме [в], [в’]', '(?)', 'trigger set: only voiced obstruents, not sonorants and not [в], [в’]; Sanskrit voices before any non-voiceless sound, vowels and sonorants included (Zalizniak §43 п.1)'),
 rA('SANDHI.stop.voicing_before_sonant', 29, 'глухие [ц], [ч] и [х] озвончаются', '(?)', 'only at the junction of an independent and a function word or at a compound boundary'),
 rA('SANDHI.stop.voicing_before_sonant', 33, 'любой глухой согласный в позиции перед любым звонким', '', 'stated as valid for the whole lexicon'),
 rA('SANDHI.stop.voicing_before_sonant', 59, 'Сочетания любого глухого с любым звонким согласным', '(?)', 'static cluster restriction in the same domain'),
 rA('SANDHI.stop.voicing_before_sonant', 122, 'на стыке слов, второе из которых начинается со звонкой согласной', '(?)', 'word junction: voicing of the variant of |ч| (ночь была)'),
 rA('SANDHI.stop.voicing_before_sonant', 137, 'ударной словоформы с соседней безударной словоформой', '(?)', 'domain of the process: the phonetic word (word + clitic, отец бы → оте[д⌒з˘ б]ы); in Sanskrit the sentence-internal word boundary'),
 rA('SANDHI.stop.permitted_finals', 121, 'в позиции конца слова — только глухие', '', 'weak phonemes by voicing (|п2| etc.)'),
 rA('SANDHI.stop.permitted_finals', 127, 'Глухость как дифференц. признак фонемы устраняется', '', 'neutralization of the voicing contrast at the word end'),
 rA('SANDHI.stop.t_assimilation', 32, 'уподобляются им по месту образования шума', '(?)', 'с, з + ш, ж: assimilation by place with merger into a long [ш̄], [ж̄] (сшить, изжить)'),
 rA('SANDHI.nasal.n_to_palatal_nasal', 32, 'уподобляются им по месту образования шума', '(?)', '§32 concerns с, з, not the nasal; for the nasal see §59 п.6'),
 rA('SANDHI.stop.palatalization_assimilation_ru', 30, 'согласные [с], [з] смягчаются', '', 'assimilation by softness; Sanskrit has no hard/soft contrast'),
 rA('SANDHI.stop.palatalization_assimilation_ru', 31, 'зубные [т], [д], [с], [з] произносятся мягко', '', 'old Moscow norm; hard pronunciation admitted in the speech of the young'),
]

russian += [
 rA('SANDHI.nasal.n_to_palatal_nasal', 59, 'Сочетания твердого сонорного [н] с мягким переднеязычным смычным', '(?)', 'only soft [н’] occurs before soft dental stops, ч and ш̄’: [н’т’], [н’д’], [н’ч], [н’ш̄’]; assimilation by softness, not by place: the closest Russian counterpart of n → ñ before palatals'),
 rA('SANDHI.nasal.n_to_palatal_nasal', 59, '[н’ч]: ко[н’ч]ик', '(?)', 'example for the soft nasal before ч'),
 rA('SANDHI.nasal.m_class_nasal', 72, '[нх]: бро[нх]ов', '(?)', 'the nasal keeps its place before a velar in the AG-80 description'),
 rA('SANDHI.nasal.m_class_nasal', 70, '[нф]: ко[нф]уз', '(?)', 'and before a labial'),
 rA('SANDHI.nasal.m_class_nasal', 69, 'возможны только [нз], [нс], [нв], [нф]', '(?)', 'soft [н’] is excluded before these hard consonants within a word (possible only at a clitic junction)'),
 rA('SANDHI.nasal', 16, 'носовые ([м], [м’], [н], [н’])', '', 'inventory of nasal sonorants: two pairs, hard and soft'),
 rA('SANDHI.nasal', 15, 'К губным согласным относятся', '', 'place of articulation: [м] is labial, [н] front-lingual'),
 rA('SANDHI.vowel.positional_reduction_ru', 24, 'существует шесть позиций, в которых ударные гласные предстают в разных своих видах'),
 rA('SANDHI.vowel.positional_reduction_ru', 25, 'Позиционные изменения безударных гласных имеют место'),
 rA('SANDHI.vowel.positional_reduction_ru', 26, 'Видоизменение гласных во втором и третьем предударных слогах'),
 rA('SANDHI.vowel.positional_reduction_ru', 27, 'Позиционные изменения гласных в заударных слогах'),
 rA('SANDHI.vowel.positional_reduction_ru', 38, 'допускает употребление гласных [ъ] и [ь] во всех слогах, кроме первого предударного'),
 rA('SANDHI.vowel.hiatus_general', 37, 'представлено только на стыке ударного преф. вы с безударными корнями', '(?)', 'AG-80 §§ 36–40 show that most Russian vowel sequences stand at a morpheme junction (prefix + root)'),
 rA('SANDHI.vowel.hiatus_general', 38, 'В русском языке невозможны сочетания гласных', '(?)', 'sequences with [ъ] and [ь] are impossible; [ъ], [ь] are barred from the first pre-stressed syllable'),
]
nasal += [
 W('SANDHI.nasal', '', 34, '', '', 'a nasal in each series of stops'), W('SANDHI.nasal', '', 36, '', '', 'the nasal as a sonant expulsion through the nose'), W('SANDHI.nasal', '', 70, '', '', 'anusvāra as a nasal without closure'),
]

def key(s): a, p, n = s.split('.'); return f'{a}{p}{int(n):03d}'
sut = {}
for l in open(sut_tsv, encoding='utf-8'):
    a = l.rstrip('\n').split('\t')
    if len(a) > 1: sut[a[0]] = a[1]
D = {}
for f in sorted(os.listdir(sutraani)):
    if f.endswith('.txt') and f[:-4] not in {'data', 'sutra_prayogas', 'vartika'}:
        try: D[f[:-4]] = json.load(open(os.path.join(sutraani, f), encoding='utf-8'))
        except Exception: pass
def has_sb(s):
    p = '.'.join(s.split('.')[:2]); return os.path.exists(f'{ash}/satishabodha/pada-{p}/{s}.md')

rows = []; n = 0
def add(c, b, r, loc, layer, role, q, note, rs=''):
    global n; n += 1; rows.append([f'PL{n:04d}', c, b, r, loc, layer, role, rs, q, 'draft', note]); return f'PL{n:04d}'
for spec in (visarga, nasal, stop, vowel, russian):
    for c, b, r, loc, layer, role, q, note in spec:
        rid = add(c, b, r, loc, layer, role, q, note, RSM.get((c, r, loc), ''))
        if b == 'panini':
            s = r.split(':')[1]
            if s not in sut: raise SystemExit(f'sutra {s} missing in sutrANi.tsv')
            for k, v in D.items():
                if str(v.get(key(s), '')).strip():
                    add(c, k, r, '', 'classical', ('translation_of:' if k.startswith('vasu') or k == 'sutrartha_english' else 'commentary_on:') + rid, '', '')
            if has_sb(s): add(c, 'satishabodha', r, '', 'classical', 'commentary_on:' + rid, '', '')
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['locus_id', 'cat_id', 'book', 'ref', 'locator', 'layer', 'role', 'rule_status', 'q', 'status', 'note']); w.writerows(rows)
print(len(rows), 'rows;', sum(1 for r in rows if r[8] == '(?)'), 'marked (?)')
