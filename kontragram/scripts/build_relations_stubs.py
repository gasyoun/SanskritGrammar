#!/usr/bin/env python3
"""RETIRED (relations.tsv schema v1 generator). Write relation stubs (status=stub, relation=tbd, q=(?)) for every leaf category in categories.yml. Hypotheses are placeholders until АГ-80 is available.
Usage: python scripts/build_relations_stubs.py data/contrastive"""
import csv, re, sys
sys.exit("build_relations_stubs.py is retired: relations.tsv is schema v2 (leaf category x source pair) and is edited directly. "
         "The v1 judgments below are preserved in data/contrastive/relations_legacy.tsv; see scripts/migrate_relations_v2.py.")
d = sys.argv[1]
V, N, S, W = 'SANDHI.visarga.', 'SANDHI.nasal.', 'SANDHI.stop.', 'SANDHI.vowel.'
hyp = {
 W + 'hiatus_general': 'зияние в русском допустимо (поэт, наука); сравнить с описанием сочетаний гласных в АГ-80',
 W + 'savarna_dirgha': 'слияния гласных на стыке слов в русском нет; безударная редукция (аканье, иканье) не аналог: проверить в АГ-80',
 S + 'permitted_finals': 'оглушение звонких на конце слова',
 S + 'voicing_before_sonant': 'регрессивное озвончение перед звонким (сбор → [зб])',
 S + 'devoicing_before_surd': 'регрессивное оглушение перед глухим (ложка → [лошка])',
 V + 'origin_pause': 'оглушение звонких на конце слова и перед паузой',
 V + 'before_voiceless': 'регрессивная ассимиляция по глухости на стыке слов и внутри слова',
 V + 'before_voiced_r': 'регрессивное озвончение перед звонким; в санскрите s→r, а не просто озвончение',
 N + 'n_to_palatal_nasal': 'ассимиляция носового по месту образования (перед палатальными); степень описания в АГ-80 неизвестна',
 N + 'm_class_nasal': 'позиционный вариант носового перед заднеязычными и губными (напр. н перед к, г); проверить, что описано в АГ-80',
}

V1, N1, S1, W1 = 'SANDHI.visarga.', 'SANDHI.nasal.', 'SANDHI.stop.', 'SANDHI.vowel.'
REL = {  # category -> (relation, ag80_ref, note); relation judgements are hypotheses, marked (?)
 V1 + 'origin_pause': ('partial', 'ag80-1980-v1:28', 'АГ-80 § 28: оглушение звонких шумных в конце слова'),
 V1 + 'before_voiceless': ('partial', 'ag80-1980-v1:29', 'АГ-80 § 29: оглушение перед глухим шумным'),
 V1 + 'before_voiced_r': ('divergent', 'ag80-1980-v1:29', 'АГ-80 § 29: озвончение перед звонким; в санскрите s → r, о'),
 S1 + 'permitted_finals': ('partial', 'ag80-1980-v1:28', 'сведение к k, ṭ, t, p против оглушения: у санскрита сведение по классу, у русского по звонкости'),
 S1 + 'voicing_before_sonant': ('partial', 'ag80-1980-v1:29', 'не перед [в], [в’]; ц, ч, х озвончаются только на стыке'),
 S1 + 'devoicing_before_surd': ('partial', 'ag80-1980-v1:29', 'оглушение перед глухим шумным'),
 S1 + 't_assimilation.t_before_palatal': ('partial', 'ag80-1980-v1:32', 'т + ч → [т’ч], с + ч → [ш̄’]; санскрит t + c → cc'),
 W1 + 'hiatus_general': ('divergent', 'ag80-1980-v1:34;ag80-1980-v1:35', 'русский допускает «гласный + гласный» с ограничениями; санскрит устраняет зияние сандхи'),
}

REL.update({
 S1 + 'sonorant_devoicing_ru': ('absent_in_skt', 'ag80-1980-v1:28', 'АГ-80 § 28: сонорные оглушаются в конце слова после глухих и перед глухими; в санскрите нет'),
 S1 + 'palatalization_assimilation_ru': ('absent_in_skt', 'ag80-1980-v1:30;ag80-1980-v1:31', 'АГ-80 §§ 30–31: уподобление по мягкости; в санскрите нет противопоставления твёрдых и мягких'),
 S1 + 'voicing_before_sonant': ('partial', 'ag80-1980-v1:29;ag80-1980-v1:33;ag80-1980-v1:59;ag80-1980-v1:122;ag80-1980-v1:137', 'направление совпадает (регрессивное); различаются: инициаторы (русск. только звонкие шумные, кроме [в]; санскр. любой неглухой звук, включая гласные и сонорные) и область (фонетическое слово и стык слов; санскр. граница слов внутри предложения)'),
 S1 + 'permitted_finals': ('partial', 'ag80-1980-v1:28;ag80-1980-v1:121;ag80-1980-v1:127', 'нейтрализация по глухости в конце слова; в санскрите ещё и по придыханию, и без перехода к ḥ'),
 S1 + 't_assimilation': ('partial', 'ag80-1980-v1:32', 'у русского уподобление по месту только для с, з перед ш, ж; у санскрита t уподобляется нёбным и церебральным'),
 N1 + 'n_to_palatal_nasal': ('partial', 'ag80-1980-v1:32', 'аналог по месту образования описан для с, з, а не для носового'),
})

hyp.update({N + 'n_to_palatal_nasal': 'смягчение твёрдого [н] перед мягкими переднеязычными и [ч], [ш̄’] (АГ-80 § 59 п. 6)',
            N + 'm_class_nasal': 'уподобления носового по месту образования перед губными и заднеязычными в описании АГ-80 нет',
            'SANDHI.nasal': 'два носовых сонорных [м], [н] с твёрдыми и мягкими вариантами против пяти носовых рядов и анусвары'})
REL.update({
 N1 + 'n_to_palatal_nasal': ('partial', 'ag80-1980-v1:59;ag80-1980-v1:32', 'АГ-80 § 59 п. 6: смягчение [н] перед мягкими переднеязычными и ч, ш̄’ — ближайший аналог n → ñ; смягчение, а не смена места; § 32 о с, з'),
 N1 + 'm_class_nasal': ('divergent', 'ag80-1980-v1:69;ag80-1980-v1:70;ag80-1980-v1:72', 'в описании АГ-80 [н] перед [ф], [в], [х] не меняет места ([нф], [нв], [нх]); в санскрите носовой уподобляется ряду или даёт анусвару'),
 'SANDHI.nasal': ('partial', 'ag80-1980-v1:15;ag80-1980-v1:16', 'инвентарь: [м], [м’], [н], [н’] (§ 16) против пяти носовых и анусвары (Уитни §§ 34, 36, 70)'),
 W1 + 'positional_reduction_ru': ('absent_in_skt', 'ag80-1980-v1:24;ag80-1980-v1:25;ag80-1980-v1:26;ag80-1980-v1:27;ag80-1980-v1:38', 'АГ-80 §§ 24–27: изменения гласных по ударению и по твёрдости или мягкости соседних согласных; в санскрите нет редукции гласных, изменения идут на стыке (сандхи)'),
 W1 + 'hiatus_general': ('divergent', 'ag80-1980-v1:34;ag80-1980-v1:35;ag80-1980-v1:37;ag80-1980-v1:38', 'русский допускает «гласный + гласный» с ограничениями, чаще на стыке морфем; санскрит устраняет зияние сандхи'),
})
for _c in ('savarna_dirgha', 'a_plus_i_u_guna', 'a_plus_r', 'a_plus_diphthong_vrddhi', 'semivowel_substitution', 'diphthong_ay_av', 'avagraha_elision'):
    REL[W1 + _c] = ('absent_in_ru', '', 'в русском нет слияния гласных на стыке слов (§ 35: «гласный + гласный» допускается с ограничениями, а не сливается); близкое явление — редукция (§§ 25–27), но она не сандхи')
cats = []; parents = set()
for l in open(f'{d}/categories.yml', encoding='utf-8'):
    m = re.match(r'-\s*cat_id:\s*(\S+)', l)
    if m: cats.append(m.group(1))
    m = re.match(r'\s+parent:\s*(\S+)', l)
    if m: parents.add(m.group(1))
rows = []
for c in cats:
    if c in ('SANDHI.visarga', 'SANDHI.stop', 'SANDHI.vowel'): continue
    h = hyp.get(c, 'прямого аналога не предполагается; проверить в АГ-80, т. 1 (фонетика)')
    if c in REL:
        rel_, ref_, note_ = REL[c]
        rows.append([c, rel_, 'skt↔ru', h, ref_, 'draft', '(?)', note_ + '; оценка отношения моя, ссылка проверена по тексту АГ-80'])
    else:
        rows.append([c, 'tbd', 'skt↔ru', h, '', 'stub', '(?)', 'гипотеза составлена без АГ-80; заполнить после выкладки тома 1'])
with open(f'{d}/relations.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['cat_id', 'relation', 'direction', 'ru_analog_hypothesis', 'ag80_ref', 'status', 'q', 'note']); w.writerows(rows)
print(len(rows), 'relation stubs')
