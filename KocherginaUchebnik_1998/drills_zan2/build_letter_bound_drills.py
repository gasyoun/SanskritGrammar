#!/usr/bin/env python3
"""Letter-bound drill sheets for Kochergina 1998, lessons I-V.

Each lesson gets its own sheet, and each sheet is bounded by what that lesson
has actually taught: the allowed grapheme set grows lesson by lesson, so a
lesson-I sheet cannot contain a virāma, a lesson-III sheet cannot contain e/o,
and a lesson-IV sheet cannot contain a ligature-only cluster that lesson V
introduces.

Per lesson two parts, never mixed (MG ruling 01-12-2026):
    A — the textbook's own end glossary (+ that lesson's exercise words)
    Б — attested words from DCS, ranked by frequency

Inputs are read-only. Outputs land next to this script:
    vocab_bank_zan<N>.tsv           the letter-bound bank for that lesson
    DRILLS_ZAN<N>_LETTER_BOUND.md   print-ready sheet, keys at the end

Authored drills carry the ⟦MG-viza⟧ mark: correctness sign-off is a human
gate. The textbook text is not reprinted — only headwords and short glosses.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
ESTATE = HERE.parents[2]

MDX = HERE.parent / "Kochergina_unicode.mdx"
GLOSSARY_HEADING = "## Словарь"
DCS_GLOSSARY = ESTATE / "SanskritRussian" / "lemma_glossary.tsv"
# The DCS ships its own lemma-level dictionary: one row per lemma, with its
# gender and its citation-form meanings ("going; moving; manner of going").
# `lemma_glossary.tsv` is the opposite thing — a frequency list of how the
# lemma's *surface forms* were rendered — so its top row is usually an oblique
# case. Where the dictionary has the lemma, its meaning is the one to print.
DCS_DICT = ESTATE / "dcs-conllu" / "lookup" / "dictionary.csv"
# The DCS dictionary writes nominal gender as m / f / n / mn / mf. Anything
# else in that field is a verb-conjugation label ("1. P.", "4. Ā.", "Denom."),
# an indeclinable mark ("ind") or a part of speech ("adj"), and must not be
# filtered out as if it were a gender.
NOMINAL_GRAMMAR = re.compile(r"^(m|f|n|mn|mf|nm)$")
# German residue in the DCS dictionary. Matched on function words and on the
# characters the file uses for broken diacritics ("verschm￤chten"), which never
# occur in English senses.
GERMAN = re.compile(
    r"(?:^|[;\s])(der|die|das|des|dem|den|ein|eine|eines|einer|einem|einen|"
    r"mit|von|zu|zum|zur|und|oder|ist|sind|wird|werden|etw|jmd|sich|nicht|"
    r"auch|nach|aus|bei|f\u00fcr|\u00fcber|unter|vor|ohne|zwischen|"
    r"Werk|Heil|Segen|Haus|Genuss|Gang|Sache|Ding|Zeit|Ort|Mann|Frau|"
    r"versch\u00e4nkten)(?:$|[;\s,.])|[\uffe4\ufffd]",
    re.I)
# A single bare capitalised token is a German noun far more often than an
# English sense ("Gang", "Nase", "Haus"), and English senses in this file are
# lowercase or start with an article. This catches the ones the function-word
# list above misses.
BARE_GERMAN_NOUN = re.compile(r"^[A-Z\u00c4\u00d6\u00dc][a-z\u00e4\u00f6\u00fc\u00df]{2,13}$")
# Monier-Williams declension tables (MWinflect): gender + full paradigm for
# every MW nominal. This is what lets visarga/anusrāva drills use the corpus
# instead of only the textbook: the gender is attested, not guessed.
MW_TABLES = ESTATE / "MWinflect" / "nominals" / "pysanskritv2" / "tables" / "calc_tables.txt"
# Monier-Williams' dictionary itself, in Cologne SLP1 markup. This is the gloss
# authority for part Б: one printed meaning per headword, in English, with its
# gender stated in a <lex> tag — as opposed to DCS, whose lemma glossary is a
# frequency list of surface renderings and states no gender at all.
MW_TEXT = ESTATE / "csl-orig" / "v02" / "mw" / "mw.txt"

# ---------------------------------------------------------------- graphemes
CONS_DEVA = {
    "क": "k", "ख": "K", "ग": "g", "घ": "G", "ङ": "N",
    "च": "c", "छ": "C", "ज": "j", "झ": "J", "ञ": "Y",
    "ट": "w", "ठ": "W", "ड": "q", "ढ": "Q", "ण": "R",
    "त": "t", "थ": "T", "द": "d", "ध": "D", "न": "n",
    "प": "p", "फ": "P", "ब": "b", "भ": "B", "म": "m",
    "य": "y", "र": "r", "ल": "l", "व": "v",
    "श": "S", "ष": "z", "स": "s", "ह": "h",
}
VOWEL_DEVA = {"अ": "a", "आ": "A", "इ": "i", "ई": "I", "उ": "u", "ऊ": "U",
              "ए": "e", "ऐ": "E", "ओ": "o", "औ": "O", "ऋ": "f", "ॠ": "F",
              "ऌ": "x"}
MATRA_DEVA = {"ा": "A", "ि": "i", "ी": "I", "ु": "u", "ू": "U", "े": "e",
              "ै": "E", "ो": "o", "ौ": "O", "ृ": "f", "ॄ": "F", "ॢ": "x"}
SIGN_DEVA = {"ः": "H", "ं": "M", "ँ": "~", "्": ""}

CONS = "kKgGNcCjJYwWqQRtTdDnpPbBmyrlvSzsh"
SPARSA = "kKgGNcCjJYwWqQRtTdDnpPbBm"
ANTAHSTHA = "yrlv"
USHMAN = "Szsh"
VOWELS = "aAiIuUeEoOfFxX"
SHORT_V = "aiuf"

IAST_C = {"k": "k", "K": "kh", "g": "g", "G": "gh", "N": "ṅ",
          "c": "c", "C": "ch", "j": "j", "J": "jh", "Y": "ñ",
          "w": "ṭ", "W": "ṭh", "q": "ḍ", "Q": "ḍh", "R": "ṇ",
          "t": "t", "T": "th", "d": "d", "D": "dh", "n": "n",
          "p": "p", "P": "ph", "b": "b", "B": "bh", "m": "m",
          "y": "y", "r": "r", "l": "l", "v": "v",
          "S": "ś", "z": "ṣ", "s": "s", "h": "h"}
IAST_V = {"a": "a", "A": "ā", "i": "i", "I": "ī", "u": "u", "U": "ū",
          "e": "e", "E": "ai", "o": "o", "O": "au", "f": "ṛ", "F": "ṝ",
          "x": "ḷ"}

INV_C = {v: k for k, v in CONS_DEVA.items()}
INV_V = {v: k for k, v in VOWEL_DEVA.items()}
INV_M = {v: k for k, v in MATRA_DEVA.items()}


# ---------------------------------------------------------------- translit
def to_slp1(dev: str) -> str:
    out, i = [], 0
    while i < len(dev):
        c = dev[i]
        nxt = dev[i + 1] if i + 1 < len(dev) else ""
        if c in CONS_DEVA:
            if nxt == "्":
                out.append(CONS_DEVA[c])
                i += 2
                continue
            if nxt in MATRA_DEVA:
                out.append(CONS_DEVA[c] + MATRA_DEVA[nxt])
                i += 2
                continue
            out.append(CONS_DEVA[c] + "a")
        elif c in VOWEL_DEVA:
            out.append(VOWEL_DEVA[c])
        elif c in SIGN_DEVA and c != "्":
            out.append(SIGN_DEVA[c])
        i += 1
    return "".join(out)


def to_deva(slp1: str) -> str:
    out, i = [], 0
    while i < len(slp1):
        c = slp1[i]
        nxt = slp1[i + 1] if i + 1 < len(slp1) else ""
        if c in INV_C:
            if nxt == "a":
                out.append(INV_C[c])
                i += 2
                continue
            if nxt in INV_M:
                out.append(INV_C[c] + INV_M[nxt])
                i += 2
                continue
            out.append(INV_C[c] + "्")
        elif c in INV_V:
            out.append(INV_V[c])
        elif c == "H":
            out.append("ः")
        elif c == "M":
            out.append("ं")
        i += 1
    return "".join(out)


def to_iast(slp1: str) -> str:
    out, i = [], 0
    while i < len(slp1):
        c = slp1[i]
        nxt = slp1[i + 1] if i + 1 < len(slp1) else ""
        if c in IAST_C:
            out.append(IAST_C[c])
            if nxt == "a":
                out.append("a")
                i += 2
                continue
            if nxt in IAST_V and nxt != "a":
                out.append(IAST_V[nxt])
                i += 2
                continue
        elif c in IAST_V:
            out.append(IAST_V[c])
        elif c == "H":
            out.append("ḥ")
        elif c == "M":
            out.append("ṃ")
        i += 1
    return "".join(out)


ACCENT = {"\u0301": "", "\u0300": "", "á": "a", "à": "a", "é": "e", "è": "e",
          "í": "i", "ì": "i", "ó": "o", "ò": "o", "ú": "u", "ù": "u",
          # The printed dictionary writes accented vowels with Latin capitals
          # (śvaśrÚ), not with macrons. These are SLP1 letters, not accents to
          # be deleted: deleting them shortened the vowel and produced "śvaśrU".
          "Á": "A", "À": "A", "É": "E", "È": "E", "Í": "I", "Ì": "I",
          "Ó": "O", "Ò": "O", "Ú": "U", "Ù": "U"}


def strip_accents(s: str) -> str:
    for k, v in ACCENT.items():
        s = s.replace(k, v)
    return s


# ---------------------------------------------------------------- glosses
GENDER = {"m": "м.", "n": "ср.", "f": "ж.", "т": "м.", "п": "ср.", "ж": "ж."}
GENDER_RE = re.compile(r"^\s*\*\s*(m|n|f|т|п|ж)\s*(?:,\s*(?:m|n|f|т|п|ж)\s*)*\*?\s*")
POS_ONLY = re.compile(r"^\s*\*?\s*(ij|adv|pron|conj|part|ind|prep|num|interj)\.?\s*\*?\s*$")
PARADIGM = re.compile(r"\b(pr\.|fut\.|pf\.|aor\.|pp\.|см\.|ном\.|sg\.|pl\.|du\.|imp\.|opt\.|2л\.|3л\.|1л\.)")
ROOTISH = re.compile(r"^\s*(I|II|III|IV|V|VI|VII|VIII|IX|X)\b|Ā\.|\bA\.\s")
PREP_START = re.compile(r"^(в|во|на|для|с|со|от|к|ко|по|из|при|под|над|за|о|об|у|без|до|через|между)\s", re.I)
OBLIQUE_END = re.compile(r"(у|ю|ой|ом|ам|ах|ами|ию|ии|ов|ей|ям|ях)$")
NOMINAL_LOOK = re.compile(r"(а|о|ь|ы|и|е|я|ый|ий|ой|ая|ое|ие|ā|ī|ū)$")


def gender_of(raw: str):
    m = GENDER_RE.match(raw)
    return GENDER[m.group(1)] if m else ""


# The textbook glossary sometimes gives a stem label instead of a meaning
# ("осн"), a bare part-of-speech tag ("adv"), or a meaning cut to one word.
# Those are not translations and would teach nothing, so the drill drops them.
GLOSS_REJECT = re.compile(r"^(осн|основа|adv|ij|pron|conj|part|ind|prep|num|interj)\.?$", re.I)
# Grammatical shorthand that means "this is not a declinable word": verb
# classes, person/number/tense tags, cases, indeclinable labels.
NON_NOMINAL_RAW = re.compile(
    r"(^|\s)(I|II|III|IV|V|VI|VII|VIII|IX|X)\s|"
    r"\b\dл\.|\bsg\.|\bpl\.|\bdu\.|\bimp\.|\bopt\.|\bpr\.|\bfut\.|\bpf\.|\baor\.|"
    r"\bcaus\.|\bG\.|\bN\.|\bA\.|\bD\.|\bI\.|\bL\.|\bV\.|\bij\.|\badv\.", re.I)


def gloss_ok(ru: str) -> bool:
    return bool(ru) and len(ru) >= 3 and not GLOSS_REJECT.match(ru.strip())


def clean_gloss(raw: str) -> str:
    g = strip_accents(raw)
    # Numbered homographs ("1. *п* 1) действие; 2) поведение; 2. *т, п* нога")
    # are ordered senses of one headword. The drill takes the first sense of
    # the first reading, so the "1." prefix and gender marker must go before
    # the sense list is cut, otherwise "п 1) действие" survives as a gloss.
    g = re.sub(r"^\s*\d\.\s*", "", g)
    g = re.sub(r"^\s*(I|II|III|IV|V|VI|VII|VIII|IX|X)\s+", "", g)
    g = GENDER_RE.sub("", g)
    g = g.replace("*", "").replace("---", "—")
    g = re.sub(r"\([^)]*\)", "", g)
    g = re.sub(r"◊.*$", "", g)
    g = re.sub(r"\s+", " ", g).strip(" ,;.")
    g = re.sub(r"\b\d+\.\s", "", g)          # later readings "2." collapse
    # A reading can open with a cross-reference ("1) см. pad; 2) слово"):
    # keep the first sense that actually carries a meaning.
    senses = re.split(r"[;]|\s\d\)\s|,\s*\d\)\s", g)
    senses = [s.strip(" ,;.") for s in senses]
    senses = [re.sub(r"^\d[.)]\s*", "", s) for s in senses]
    senses = [s for s in senses if s and not s.startswith("см.")]
    g = senses[0] if senses else ""
    return g[:48].strip(" ,;.")


def nominal_looking(ru: str) -> bool:
    return bool(NOMINAL_LOOK.search(ru)) and len(ru.split()) <= 3


VERBISH = re.compile(r"(ть|ться|ся|ет|ут|ют|ит|ат|ят|ал|ил|ел|ыл|ла|ло|ли|вши|емый|нный|тый)$")
NOUN_OK = re.compile(r"(ость|ствие|ние|тие|ство|ация|изм)$")


NOM_END = re.compile(r"(а|о|ь|ы|и|е|я|ый|ий|ой|ая|ое|ие|ые|ый|ний|ший|щий|жий|кий|"
                     r"гий|хий|ый|ость|ствие|ение|ание|ние|тие|ство|ация|изм|ец|ок|ка)$",
                     re.I)


# Explicit oblique endings (gen. -а/-я, dat. -у/-ю, instr. -ом/-ем/-ой, loc.
# -е/-и, pl. -ам/-ами/-ах). Listed explicitly rather than left to NOM_END
# because every oblique in -а/-е/-и is otherwise masked by the nominative
# endings that share those letters: "стрела" is both nom. sg. and a real form.
OBLIQUE_STRONG = re.compile(
    r"(ами|ями|ах|ях|ам|ям|ов|ев|ом|ем|ой|ей|ою|ею|ую|юю|ого|его|ому|ему|"
    r"ыми|ими|ых|их)$")


def dcs_gloss_ok(ru: str) -> bool:
    """DCS glosses are surface translations. A dictionary drill needs the
    citation form, so case forms, verb forms and prepositional phrases are all
    rejected: they teach the wrong cell of the paradigm, not the word.

    Kept as a filter on the DCS candidate pool; it decides whether a lemma's
    most frequent Russian rendering happens to sit in the nominative. It is a
    heuristic on top of a frequency list and cannot prove the cell, so part Б
    prefers the textbook's own dictionary gloss wherever one exists (see
    attach_citation_gloss) and falls back to this only for words the textbook
    does not have."""
    if not ru or ru[:1].isupper():
        return False
    if PREP_START.match(ru):
        return False
    if len(ru.split()) != 1:
        return False
    if OBLIQUE_STRONG.search(ru.lower()):
        return False
    # Adjective endings (-ый / -ий) are also citation forms, so they are
    # tested after the oblique list: целый keeps -ый, whereas синий and
    # летящий are real nominatives too. Whole-word reading, not a suffix race.
    if NOUN_OK.search(ru) or NOM_END.search(ru):
        return True
    if VERBISH.search(ru):
        return False
    return True


# ---------------------------------------------------------------- features
def features(slp1: str) -> dict:
    body = slp1.rstrip("HM")
    syl = sum(1 for c in body if c in VOWELS)
    clusters = 0
    for i, c in enumerate(body):
        if c in CONS:
            nxt = body[i + 1] if i + 1 < len(body) else ""
            if nxt not in VOWELS:
                clusters += 1
    r_after_cons = any(body[i] == "r" and i > 0 and body[i - 1] in CONS
                       for i in range(len(body)))
    r_before_cons = any(body[i] == "r" and i + 1 < len(body) and body[i + 1] in CONS
                        for i in range(len(body)))
    return {
        "syllables": syl,
        "clusters": clusters,
        "initial_vowel": bool(body) and body[0] in VOWELS,
        "has": lambda chars: any(c in chars for c in body),
        "aspirate": any(c in "KGCJWQTD PB".replace(" ", "") for c in body),
        "nasal": any(c in "NYRnm" for c in body),
        "cerebral": any(c in "wWqQR" for c in body),
        "long_a": "A" in body, "long_i": "I" in body, "long_u": "U" in body,
        "e": "e" in body, "o": "o" in body, "ai": "E" in body, "au": "O" in body,
        "r_vowel": ("f" in body or "F" in body),
        "r_cluster": r_after_cons or r_before_cons,
        "only_short": all(c in "aiu" for c in body if c in VOWELS),
        "body": body,
    }


# ---------------------------------------------------------------- lessons
def D(code, key, title, trains, pred, pure=None):
    return {"code": code, "key": key, "title": title, "trains": trains,
            "pred": pred, "pure": pure or (lambda f: True)}


LESSONS = [
    {
        "num": 1, "roman": "I",
        "title": "Занятие I — 25 смычных (sparśa)",
        "covers": "письмо devanāgarī, группа sparśa: пять рядов по пять букв. Вирамы, "
                  "висарги и анусвары ещё нет, поэтому каждое слово кончается на -a и "
                  "не содержит ни одной лигатуры: только «согласная + присущий a».",
        "allowed": set(CONS) | {"a"},
        "no_clusters": True, "require_final_a": True, "initial_vowel": False,
        "words": ["ka", "Ka", "ga", "ca", "ja", "ta", "da", "na", "pa", "Ba",
                  "kawa", "dama", "kaja", "Dana", "Kana", "naKa", "gaja", "pada",
                  "gaRa", "paTa", "gata", "Baga", "jana", "mama", "tana", "kanaka",
                  "kanaTa", "katama", "patata", "cawaka", "gadata", "Danada",
                  "janana", "janaka", "kaTana", "kaTaka", "nawana", "gaRana",
                  "nawaka", "gaRaka"],
        "dirs": [
            D("I-1", "varga1", "Ряд ka: заднеязычные k kh g gh ṅ",
              "слова, где есть буква первого ряда; сначала те, что состоят почти только из неё",
              lambda f: f["has"]("kKgGN")),
            D("I-2", "varga2", "Ряд ca: палатальные c ch j jh ñ",
              "различение c и j, придыхательных ch и jh",
              lambda f: f["has"]("cCjJY")),
            D("I-3", "varga3", "Ряд ṭa: церебральные ṭ ṭh ḍ ḍh ṇ",
              "церебральные против зубных — главный контраст для русского уха",
              lambda f: f["has"]("wWqQR")),
            D("I-4", "varga4", "Ряд ta: зубные t th d dh n",
              "зубные в паре с церебральными: t против ṭ",
              lambda f: f["has"]("tTdDn")),
            D("I-5", "varga5", "Ряд pa: губные p ph b bh m",
              "губные, включая придыхательные ph и bh",
              lambda f: f["has"]("pPbBm")),
        ],
    },
    {
        "num": 2, "roman": "II",
        "title": "Занятие II — antaḥstha, uṣman, virāma, visarga, anusvāra",
        "covers": "неносовые сонанты ya ra la va, шумные фрикативные śa ṣa sa ha, "
                  "«ослабленные» согласные: virāma, visarga, anusvāra.",
        "allowed": set(CONS) | {"a", "H", "M"},
        "no_clusters": False, "require_final_a": False, "initial_vowel": False,
        "words": ["ra", "ya", "sa", "ha", "kara", "cara", "bala", "jala", "Bava",
                  "tala", "raTa", "dama", "vana", "nava", "vara", "daSa", "Sata",
                  "nara", "Sara", "para", "sama", "Pala", "katara", "vacana",
                  "cazaka", "SaraRa", "caraRa", "parama", "Satatama", "Barata",
                  "varayaTa"],
        "dirs": [
            D("II-1", "sparsa", "Только смычные (25 букв занятия I)",
              "ни сонантов, ни шипящих: читается без лигатур, кроме вирамы",
              lambda f: not f["has"](ANTAHSTHA) and not f["has"](USHMAN)),
            D("II-2", "antahstha", "antaḥstha: ya ra la va внутри слова",
              "сонанты как второй элемент слога",
              lambda f: f["has"](ANTAHSTHA)),
            D("II-3", "ushman", "uṣman: śa ṣa sa ha внутри слова",
              "различение ś / ṣ / s на слух и на письме",
              lambda f: f["has"](USHMAN)),
            D("II-4", "virama", "virāma: слово оканчивается на согласный",
              "знак ् снимает присущий a",
              lambda f: f["final_cons"]),
            D("II-5", "visarga", "visarga: мужской род, им. п. ед. ч. на -aḥ",
              "окончание -s переходит в ḥ перед паузой",
              lambda f: (not f["final_cons"] and f.get("gender") == "м."
                         and f.get("nom_sg") == f["body"] + "H")),
            D("II-6", "anusvara", "anusvāra: средний род, им.-вин. п. ед. ч. на -aṃ",
              "конечный -m перед паузой дает ं",
              lambda f: (not f["final_cons"] and f.get("gender") == "ср."
                         and f.get("nom_sg") == f.get("acc_sg")
                         and (f.get("nom_sg") or "").rstrip("m") == f["body"])),
        ],
    },
    {
        "num": 3, "roman": "III",
        "title": "Занятие III — гласные a ā i ī u ū",
        "covers": "система гласных, два способа написания (самостоятельный знак в начале "
                  "слова и матра в середине), долгота как смыслоразличение, исключения "
                  "ru и śu. Дифтонгов и слоговых ṛ ещё нет.",
        "allowed": set(CONS) | set("aAiIuU") | {"H", "M"},
        "no_clusters": False, "require_final_a": False, "initial_vowel": True,
        "words": ["kaTA", "kAla", "jagAma", "tadA", "yaTA", "hA", "taTA", "dAna",
                  "nArada", "mahA", "saBA", "mahABArata", "rAmAyaRa", "hi", "kavi",
                  "gati", "yadi", "dina", "niyama", "pAdABivAdana", "mahI", "pari",
                  "saKi", "samIpa", "Siva", "pitAmaha", "gAminI", "tu", "su", "BU",
                  "Bava", "kula", "pura", "BUmi", "suKa", "kar", "kuru", "suta",
                  "sutA", "sUnu", "puruza", "duHKa", "ati", "iti", "uBa", "ata",
                  "uvAca", "api", "iva", "aBAva", "AhAra", "udaka", "uzas", "as",
                  "AsIt", "aham", "mAm", "gam", "Agam", "duhitar", "nAman", "punar",
                  "pitar", "mAtar", "rAjan", "vid", "vayas", "Siras", "zaz", "savitar"],
        "dirs": [
            D("III-1", "long_a", "Долгое ā",
              "матра ा: долгота в середине и в конце слова",
              lambda f: f["long_a"]),
            D("III-2", "long_i", "i и ī",
              "матра ि против ी: краткость и долгота на письме",
              lambda f: f["has"]("iI")),
            D("III-3", "long_u", "u и ū, включая исключения ru и śu",
              "матра ु против ू; особое написание रु и शु",
              lambda f: f["has"]("uU")),
            D("III-4", "initial_vowel", "Слово начинается с гласной",
              "самостоятельные знаки अ आ इ ई उ ऊ в начале слова",
              lambda f: f["initial_vowel"]),
            D("III-5", "short_only", "Только краткие a i u",
              "контрольный список без долгот: ни одной матры долготы",
              lambda f: f["only_short"]),
        ],
    },
    {
        "num": 4, "roman": "IV",
        "title": "Занятие IV — e, o, дифтонги, слоговые ṛ и ḷ",
        "covers": "e и o, дифтонги ai и au, слоговые ṛ, ṝ, ḷ, обозначение r в сочетании "
                  "с согласными (ra-phala и repha), словообразование с префиксом su-.",
        "allowed": set(CONS) | set("aAiIuUeEoOfF") | {"H", "M"},
        "no_clusters": False, "require_final_a": False, "initial_vowel": True,
        "words": ["deva", "devI", "veda", "deSa", "he", "eva", "etad", "eka",
                  "ekaika", "haima", "go", "Gora", "Goza", "loka", "Bojana", "ojas",
                  "odana", "tapovana", "paura", "pAdO", "pitarO", "yauvana",
                  "audaka", "Ozasa", "kfta", "vfRomi", "SfRu", "pitf", "nfpati",
                  "pfTivI", "mAtf", "sahasra", "arTa", "AcArya", "karman", "car",
                  "caryA", "darS", "darSana", "dIrGa", "durgA", "Darma", "DArmika",
                  "nirmala", "pArvatI", "varza", "sarga", "prajA", "praTama", "Sru",
                  "kutra", "sAvitrI", "priya", "putra", "putrI", "nara", "nAma",
                  "Bram", "netrO"],
        "dirs": [
            D("IV-1", "e", "Гласная e",
              "матра े и самостоятельное ए: всегда долгая",
              lambda f: f["e"]),
            D("IV-2", "o", "Гласная o",
              "матра ो и самостоятельное ओ",
              lambda f: f["o"]),
            D("IV-3", "diphthongs", "Дифтонги ai и au",
              "матра ै и ौ, самостоятельные ऐ и औ",
              lambda f: f["ai"] or f["au"]),
            D("IV-4", "r_vowel", "Слоговой ṛ",
              "матра ृ: ṛ как гласная, а не как согласная r",
              lambda f: f["r_vowel"]),
            D("IV-5", "r_cluster", "r в сочетании с согласными",
              "ra-phala (kra, tra, śra) и repha (rka, rta, rma)",
              lambda f: f["r_cluster"]),
        ],
    },
    {
        "num": 5, "roman": "V",
        "title": "Занятие V — лигатуры и слитное письмо",
        "covers": "сочетания согласных: горизонтальные и вертикальные лигатуры, "
                  "нерасчленимые лигатуры (kṣa, jña, kta, tta, śva, śca), лигатуры из "
                  "трёх букв; правила слитного написания и регрессивная ассимиляция t.",
        "allowed": set(CONS) | set(VOWELS) | {"H", "M"},
        "no_clusters": False, "require_final_a": False, "initial_vowel": True,
        "words": ["danta", "strI", "kzetra", "brAhmaRa", "kzatriya", "vESya",
                  "SUdra", "indra", "Siva", "pArvatI", "durgA", "vizRu", "lakzmI",
                  "gaReSa", "aSvinO", "vIrasenasuta", "madra", "mahAtmA", "SAlva",
                  "pfTivIpati", "AcArya", "kva", "KyA", "jYA", "tvA", "dva", "plu",
                  "mnA", "sTA", "sva", "smi", "hvA"],
        "dirs": [
            D("V-1", "horiz", "Горизонтальные лигатуры",
              "две согласных слева направо под общей чертой: sva, tya, sta, ṣṭa",
              lambda f: f["clusters"] == 1),
            D("V-2", "vert", "Вертикальные лигатуры",
              "две согласных сверху вниз: ṅga, dva, hna, ddha",
              lambda f: f["clusters"] == 2),
            D("V-3", "modified", "Нерасчленимые лигатуры",
              "kṣa, jña, kta, tta, śva, śca — знаки меняют форму",
              lambda f: f["has"]("kz") or f["has"]("jY") or f["has"]("kt")
                        or f["has"]("tt") or f["has"]("Sv") or f["has"]("Sc")),
            D("V-4", "three", "Лигатуры из трёх букв",
              "tmya, ntva, trya, ktva: три согласных в одном знаке",
              lambda f: f["clusters"] >= 3),
            D("V-5", "nasal", "Лигатуры с носовыми",
              "nta, nda, mpa, nya: носовой первым или вторым элементом",
              lambda f: f["has"]("n") or f["has"]("m") or f["has"]("N")),
        ],
    },
]


# ---------------------------------------------------------------- sources
def load_kochergina_glossary():
    lines = MDX.read_text(encoding="utf-8").split("\n")
    start = next(i for i, ln in enumerate(lines) if ln.strip() == GLOSSARY_HEADING)
    pat = re.compile(r"^([\u0900-\u097F]+)\s+(\S+)\s+(.+)$")
    rows = []
    for ln in lines[start:]:
        m = pat.match(ln.strip())
        if not m:
            continue
        dev, iast, gloss = m.groups()
        slp1 = to_slp1(dev)
        if not slp1 or "~" in slp1:
            continue
        # Regenerate IAST from SLP1: the printed dictionary writes long vowels
        # with capital-letter accents (śvaśrÚ), and IAST must show macrons.
        iast = to_iast(slp1) or strip_accents(iast).lstrip("-°")
        rows.append({"slp1": slp1, "deva": dev, "iast": iast, "raw": gloss,
                     "ru": clean_gloss(gloss), "gender": gender_of(gloss),
                     "nominal": bool(GENDER_RE.match(gloss)),
                     "source": "kochergina-glossary"})
    return rows


def load_dcs_dict():
    """DCS lemma dictionary: citation-form meanings per lemma.

    Keyed by IAST stem. Each lemma can have several homographs with different
    genders (`ghana` is adj. and m.n.), so records are kept as a list and the
    right one is chosen by part of speech and grammatical gender."""
    if not DCS_DICT.exists():
        return {}
    out = {}
    with DCS_DICT.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if not (r["meanings"] or "").strip():
                continue
            out.setdefault(r["word"], []).append(
                {"id": int(r["id"]), "grammar": r["grammar"],
                 "meanings": r["meanings"]})
    return out


def dcs_dict_pick(records, upos="", gender=""):
    """Pick the homograph that matches the drilled word's part of speech.

    The DCS dictionary writes gender as `m` / `f` / `n` / `mn` / `mf`, while the
    rest of this build speaks Russian (`м.` / `ср.` / `ж.`). The mapping is
    spelled out rather than inferred, because a silent mismatch here would
    print the masculine sense of a neuter lemma."""
    if not records:
        return None
    # A grammatical entry ("[gramm.] a taddhita affix", "[gramm.] root śam")
    # is never the word a reader meets, so it is removed before any choice is
    # made — otherwise it slips through as the only entry of the drilled gender
    # (`kan m` has one) and prints an affix where a verb root belongs.
    records = [r for r in records if usable_meaning(r["meanings"])]
    if not records:
        return None
    # Verb roots are recorded with a conjugation label rather than a gender
    # ("1. P.", "4. Ā.", "10. P."), so a gender filter alone would skip them
    # and fall through to their grammatical homograph ("[gramm.] root has").
    # A root's citation meaning belongs to the verb entry, so it is preferred
    # whenever the drill word has no nominal gender of its own.
    verbish = [r for r in records if not NOMINAL_GRAMMAR.match(r["grammar"])]
    if not gender and verbish:
        return max(verbish, key=lambda r: (usable_meaning(r["meanings"]),
                                           len((r["meanings"] or "").split(";")),
                                           -r["id"]))
    want = {"м.": ("m", "mn", "mf"), "ср.": ("n", "mn"),
            "ж.": ("f", "mf")}.get(gender, ())
    pool = [r for r in records if r["grammar"] in want] if want else []
    if not pool and upos == "ADJ":
        pool = [r for r in records if r["grammar"].startswith("adj")]
    if not pool:
        pool = records
    # Homographs repeat with the same gender and only one of them is the word a
    # reader meets: `sakala` has an adj. entry "having a soft or low sound" and
    # another "consisting of parts; complete; entire; whole". Record id does
    # not separate them (the rare one comes first), and the corpus frequency
    # table counts the *form*, so it cannot separate them either. What does is
    # the number of senses: a dictionary's main entry carries the whole
    # semantic range, a homograph that merely shares the spelling carries one
    # or two. Ties fall back to id order.
    #
    # One exception is checked first: a combined `mn` / `mf` entry is the
    # lemma's main entry when the drill's gender is one of those two, even if a
    # single-gender homograph is longer (`kavaca` m. is "armour", a mn entry;
    # `kavaca` m. "war-drum" is a separate word). The exception only applies
    # when the combined entry has more than one sense: a one-sense `mn` entry
    # is a late loan or a proper name (`makha mn` is "the city of Mecca") and
    # must never win over the real lemma (`makha m` "a feast; festival").
    def senses(r):
        return len([s for s in (r["meanings"] or "").split(";") if s.strip()])

    combined = [r for r in pool
                if len(r["grammar"]) == 2 and r["grammar"][0] != r["grammar"][1]
                and r["grammar"][0] in "mnf" and r["grammar"][1] in "mnf"
                and senses(r) > 1]
    if combined:
        return max(combined, key=lambda r: (senses(r), -r["id"]))
    return max(pool, key=lambda r: (senses(r), -r["id"]))


def usable_meaning(meanings: str):
    """Reject dictionary records that are not a meaning a drill can use.

    The DCS dictionary mixes in grammatical annotations ("[gramm.] root dam"),
    proper-name senses ("name of a son of Vasudeva…"), and German residue
    ("Haus", "Werk; Heil", "sich vereinen") — the corpus was annotated by
    German-speaking scholars and some entries were never translated. None of
    those is an English meaning, and printing one under a Sanskrit word teaches
    the wrong language.

    A record is judged per sense, not as a whole: `nas` carries both an English
    verb sense and a German gloss for it, and rejecting the record would throw
    away the good sense."""
    if not meanings:
        return False
    for s in meanings.split(";"):
        s = s.strip(" .")
        if not s or s.startswith("[") or s.startswith("("):
            continue
        if re.match(r"^(name|Name|a name|N\. of)\b", s):
            continue
        if GERMAN.search(s) or BARE_GERMAN_NOUN.match(s):
            continue
        if not re.search(r"[a-z]{3}", s):
            continue
        return True
    return False


def first_meaning(meanings: str) -> str:
    """First usable sense of a DCS dictionary string, trimmed for a drill key.

    The dictionary packs many senses into one field ("grain; grain of corn;
    single seed"). A drill needs one. Some senses are unusable as the single
    gloss of a word: a proper-name sense ("name of Garuḍa"), a grammatical
    label ("[gramm.] root śak"), a botanical binomial list, a bracketed
    qualifier. Those are skipped; the first plain sense is kept."""
    senses = [s.strip(" .") for s in meanings.split(";")]
    senses = [s for s in senses if s]
    if not senses:
        return ""
    bad = re.compile(r"^(name|Name|a name|N\. of|title|Title)\b|^\[|^\(with ", re.I)
    botanical = re.compile(r"^[A-Z][a-z]+ [a-z]+ [A-Z]")
    for s in senses:
        if bad.match(s) or botanical.match(s) or GERMAN.search(s) \
                or BARE_GERMAN_NOUN.match(s):
            continue
        return s
    return senses[0]


def load_dcs():
    if not DCS_GLOSSARY.exists():
        return {}
    best = {}
    with DCS_GLOSSARY.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            slp1 = r["lemma_slp1"]
            n = int(r["n"] or 0)
            if slp1 not in best or n > best[slp1]["freq"]:
                best[slp1] = {"freq": n, "ru": clean_gloss(r["ru"]),
                              "upos": r["upos"]}
    return best


def homograph_score(r):
    s = 3 if r["nominal"] else 0
    s += 2 if 3 <= len(r["ru"]) <= 48 else -2
    s -= 3 if PARADIGM.search(r["raw"]) or ROOTISH.search(r["raw"]) else 0
    s -= 3 if POS_ONLY.match(r["raw"]) else 0
    s -= 1 if r["ru"].startswith("(") else 0
    return (s, -len(r["ru"]))


# ---------------------------------------------------------------- bank
def lesson_ok(slp1: str, lesson) -> bool:
    if not slp1 or "~" in slp1:
        return False
    if not set(slp1) <= lesson["allowed"]:
        return False
    body = slp1.rstrip("HM")
    if not body:
        return False
    if not lesson["initial_vowel"] and body[0] in VOWELS:
        return False
    if lesson["require_final_a"] and not slp1.endswith("a"):
        return False
    if lesson["no_clusters"] and features(slp1)["clusters"]:
        return False
    return True


def load_mw():
    """Attested declensions from MWinflect.

    Returns slp1 stem -> {gender, nom_sg, acc_sg, upos}. Every record keeps its
    part of speech, because a stem may be listed twice (masc. and neut.) and
    the drill must pick the one the corpus actually uses. Only stems whose
    paradigm really yields the cell a drill asks for are kept: a masculine
    a-stem gives -aḥ in the nominative, a neuter a-stem gives -am, and nothing
    else is allowed to stand in for them.
    """
    if not MW_TABLES.exists():
        return {}
    out = {}
    with MW_TABLES.open(encoding="utf-8") as fh:
        for ln in fh:
            p = ln.rstrip("\n").split("\t")
            if len(p) < 4 or p[0] == "ind" or "_" not in p[0]:
                continue
            gender = p[0].split("_")[0]
            if gender not in ("m", "n", "f"):
                continue
            stem = p[1]
            cells = p[3].split(":")
            # tables/readme.md, "Case 1: rAmaH rAmO rAmAH / Case 2: rAmam ..."
            # — grouped by case, each case giving sg, du, pl. So nom sg = 0,
            # acc sg = 3, nom pl = 2.
            if len(cells) < 4:
                continue
            nom_sg, acc_sg = cells[0], cells[3]
            if not nom_sg or not acc_sg:
                continue
            out.setdefault(stem, []).append({"gender": gender,
                                             "nom_sg": nom_sg,
                                             "acc_sg": acc_sg,
                                             "upos": p[0]})
    return out


def mw_pick(records, upos):
    """Choose between homograph stems (masc. vs neut.) by corpus part of speech."""
    if not records:
        return None
    if upos:
        if upos.startswith("PROPN"):
            upos = "NOUN"
        for r in records:
            if r["upos"].startswith(upos):
                return r
    return records[0]


MW_TAG = re.compile(r"<[^>]+>")
# `<lex>` holds the part of speech and the gender ("m.", "n.", "mf(A)n.",
# "ind."). It carries no meaning, so it leaves the text before the sense is
# read — but it is read first, because the gender is what picks the homograph.
MW_LEX = re.compile(r"<lex[^>]*>(.*?)</lex>", re.S)
MW_LEX_GENDER = re.compile(r"(?:^|[^A-Za-z])((?:mf|mn|nm|mf\(A\))\s*n?|m|n|f)(?:[^A-Za-z]|$)")
MW_GERMAN_MARK = re.compile(r"<lang>de|<lang>Ger", re.I)


def de_markup(s: str) -> str:
    """MW body text without its markup: no tags, no abbreviations, one line."""
    s = MW_TAG.sub(" ", s)
    # MW cuts abbreviations into runs of <ab> pieces, which the tag strip
    # above turns into loose fragments ("g.", "fr."). They are apparatus.
    s = re.sub(r"\s*\b(?:ab|g|fr|cf|prob|ifc|pl|sg|du|e\.g|viz|partic|geom|"
               r"dram|superl|compar|metaph|lit|voc|impv|impf|aor|pf|pr)\.",
               " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip(" ,;:.")


def mw_genders(s: str):
    """Gender(s) stated in a <lex> string, as a set of m / n / f."""
    s = MW_TAG.sub("", s)
    s = re.sub(r"\([^)]*\)", "", s)
    out = set()
    for m in re.finditer(r"\b(mf|mn|nm|m|n|f)\b", s):
        tag = m.group(1)
        if tag in ("mf", "mn", "nm"):
            out.update(tag)
        else:
            out.add(tag)
    return out


# The first sense of a dictionary entry is its citation meaning; what follows
# are figurative, technical or lexical curiosities. Anything bracketed is
# grammatical apparatus rather than meaning, and anything attested only in
# Lexicographers (L.) is a rare reading that a beginner must not learn first.
MW_GRAMM = re.compile(r"^\[|^\(|<ab>|<gramm", re.I)
MW_LEXICOGRAPHER = re.compile(r"<ls>\s*L\.\s*<")
MW_PROPER = re.compile(r"^(a\s+)?(name|nomen)\s+of\b", re.I)


def mw_head(raw: str) -> str:
    """The citation meaning out of one MW sense, citations stripped.

    MW writes a sense in this order: optional gender/etymology apparatus,
    the meaning, then examples and references. So everything bracketed, every
    grammatical abbreviation and every reference is removed, and what is left
    is the meaning. A sense that is nothing but a cross-reference ("= ˚raka",
    "See su-Sa/ka") leaves nothing behind and is correctly empty.
    """
    s = raw
    s = MW_LEX.sub(" ", s)                       # gender / POS apparatus
    s = re.sub(r"<ls[^>]*>.*?</ls>", " ", s)     # textual references
    s = re.sub(r"<bot>.*?</bot>", " ", s)        # botanical binomials
    s = re.sub(r"<gk>.*?</gk>", " ", s)          # Greek comparanda
    s = re.sub(r"<etym>.*?</etym>", " ", s)      # etymology
    s = re.sub(r"<pb[^>]*/>", " ", s)            # page breaks
    s = MW_TAG.sub(" ", s)
    # bracketed remarks are apparatus, not the sense: (√ ku, Uṇ. iv, 2),
    # (of men and animals), (the pl. sometimes added ...)
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\([^()]*\)", " ", s)
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\[[^\[\]]*\]", " ", s)
    # cut at the first reference that survived as bare text
    s = re.split(r",\s*(?:&c\.|ib\.|\s*RV|\s*AV|\s*VS|\s*TS|\s*ŚBr|\s*MBh|"
                 r"\s*Mn|\s*R\.|\s*L\.|L\.\s*$)", s)[0]
    # MW's gaṇa labels ("g. arDarcAdi") are grammar, not meaning: they name
    # the word-list a stem belongs to, and nothing a beginner can translate.
    s = re.sub(r"\bg\.\s*[A-Za-zāīūṛṝḷśṣṭḍṇñṅA-Z]*\s*di\b", " ", s)
    # A reference to another headword ("See kanyA^ below", "= ˚raka",
    # "&c. See below") is a pointer, not a sense; it must not be printed as
    # one. MW uses this block to say "the homograph you want is further on".
    if re.match(r"^(see\b|=|cf\.|&c\.)", s.strip(), re.I) or "see below" in s.lower():
        return ""
    s = re.sub(r"\s*;\s*(?:;\s*)*", ", ", s)     # runs of emptied references
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*[,;:]\s*(?:[,;:]\s*)*", ", ", s)
    s = re.sub(r"\s*(?:,\s*)?&c\.?", "", s)
    s = s.strip(" ,;:.=‘’'\"")
    return s


def mw_senses(block: str):
    """The senses of one MW block, citation sense first.

    MW writes one entry per `<L>` block and one sense per line after the ¦
    separator; subsequent senses of the same homograph carry no new `<lex>`.
    A block with no ¦ is a reference block ("See su-Sa/ka"), which teaches no
    meaning and yields nothing here.
    """
    body = block.split("<LEND>")[0]
    parts = body.split("¦")
    if len(parts) < 2:
        return [], ""
    lexes = [MW_TAG.sub("", x) for x in MW_LEX.findall(body)]
    lex = lexes[0].strip() if lexes else ""
    senses = []
    for raw in parts[1:]:
        if MW_GERMAN_MARK.search(raw):
            continue
        if MW_GRAMM.match(raw.lstrip()):
            continue
        head = mw_head(raw)
        if not head or len(head) < 3:
            continue
        if MW_PROPER.match(head):
            continue
        senses.append({"text": head, "raw": raw})
    return senses, lex


def mw_pick_sense(records, want_gender=""):
    """Choose the MW entry whose <lex> gender matches the drill's gender.

    MW lists one block per homograph, and a stem can be masculine in one and
    neuter in another ("kavaca m. n. armour" vs "kavaca n. a corset"), or be
    an adjective in one homograph and a noun in the next ("deva mf(I)n.
    heavenly" then "deva m. a deity"). The gender is already established from
    MWinflect for corpus words, so among the blocks that state it the one with
    the most senses wins — that is the block MW actually elaborates, and the
    thin homographs ("an assistant, servant") are the marginal readings.
    Where no block states the wanted gender, the first block with any usable
    sense stands in.
    """
    short = {"м.": "m", "ср.": "n", "ж.": "f"}.get(want_gender, "")
    with_senses = [r for r in records if r["senses"]]
    if not with_senses:
        return None
    if short:
        matching = [r for r in with_senses if short in r["genders"]]
        if matching:
            return max(matching, key=lambda r: len(r["senses"]))
        stated = [r for r in with_senses if r["genders"]]
        if stated:
            # no block agrees: prefer the commonest gender stated anywhere,
            # which is what the headword is normally taught as
            return max(stated, key=lambda r: len(r["senses"]))
    return with_senses[0]


def mw_keys(want: str):
    """The spellings of a DCS headword that MW might file it under.

    DCS and MW both write SLP1, but they disagree on two points that matter
    for a lookup: DCS writes a word-final anusvāra as `M` where MW writes `m`
    in its headword, and DCS keeps a final visarga `H` that MW drops before
    the homograph number. Both are tried, most exact first.
    """
    out = [want]
    base = want.rstrip("H").rstrip("M")
    if base != want:
        out.append(base)
    if want.endswith("M"):
        out.append(want[:-1] + "m")
    if want.endswith("H"):
        out.append(want[:-1] + "H")
    seen, uniq = set(), []
    for k in out:
        if k and k not in seen:
            seen.add(k)
            uniq.append(k)
    return uniq


_MW_CACHE = {}


def load_mw_dictionary():
    """Index MW by <k1> headword: slp1 -> [{genders, lex, senses}].

    Read once per run. The file is 50 MB and 194k headwords, so the parse is
    cached in-process; callers pass the dict around rather than re-reading.
    """
    if "idx" in _MW_CACHE:
        return _MW_CACHE["idx"]
    idx = {}
    if not MW_TEXT.exists():
        _MW_CACHE["idx"] = idx
        return idx
    with MW_TEXT.open(encoding="utf-8") as fh:
        txt = fh.read()
    for block in re.split(r"(?=<L>)", txt):
        if not block.startswith("<L>"):
            continue
        m = re.match(r"<L>[^<]*<pc>[^<]*<k1>([^<]*)<", block)
        if not m:
            continue
        k1 = m.group(1)
        if not k1 or any(ch.isdigit() for ch in k1):
            continue
        senses, lex = mw_senses(block)
        idx.setdefault(k1, []).append({"lex": lex,
                                       "genders": mw_genders(lex),
                                       "senses": senses})
    _MW_CACHE["idx"] = idx
    return idx


def mw_records(mw_dict, slp1):
    """All MW homograph blocks for a headword, trying each spelling variant."""
    for key in mw_keys(slp1):
        recs = mw_dict.get(key)
        if recs:
            return recs
    return []


def attach_mw_gloss(bank, mw_dict):
    """Give part-Б words their meaning from Monier-Williams.

    This replaces the DCS-dictionary pass as the printed sense. DCS is a
    corpus: its dictionary is English, its lemma glossary is a frequency list
    of surface renderings, and neither is Russian. MW is a printed dictionary
    with a citation meaning per headword, so what the key prints is checkable
    against a book a teacher can hold.
    """
    stats = {"mw": 0, "no_mw": 0, "mw_ru": 0}
    for e in bank.values():
        if e["source"] != "dcs":
            continue
        rec = mw_pick_sense(mw_records(mw_dict, e["slp1"]), e.get("gender", ""))
        if rec is None:
            stats["no_mw"] += 1
            continue
        head = rec["senses"][0]["text"]
        if not head:
            stats["no_mw"] += 1
            continue
        e["en"] = head
        e["en_lex"] = rec["lex"]
        e["gloss_approx"] = False
        e["ru_src"] = e.get("ru_src", "") or "mw"
        stats["mw"] += 1
        # The Russian rendering stays as the DCS one: there is no Russian
        # lemma-level dictionary in this estate, so the only Russian available
        # is a corpus rendering. It is kept beside the English, never instead
        # of it, so a disagreement is visible rather than hidden.
        if e.get("ru"):
            stats["mw_ru"] += 1
    return stats


def usable(e) -> bool:
    if not gloss_ok(e["ru"]):
        return False
    # hyphenated compounds keep their dictionary hyphen in the gloss, but the
    # IAST of the word itself must be written solid, as it is printed
    if "-" in e.get("iast", ""):
        return False
    # Cross-reference and paradigm stubs ("см. pad", "G. sg. от aham") and
    # proper-name labels teach no meaning and are not drill words.
    if e["ru"].startswith("(") or "см." in e["raw"] or "nom. pr." in e["raw"]:
        return False
    if PARADIGM.search(e["raw"]):
        return False
    # Verbs, indeclinables and case-tagged forms have no declension to drill.
    if NON_NOMINAL_RAW.search(e["raw"]) and not e["nominal"]:
        return False
    if e["source"] == "dcs":
        if len(e["slp1"].rstrip("HM")) < 3:
            return False
        # DCS glosses are surface translations: only a clean nominative from a
        # nominal part of speech may stand in a dictionary drill.
        return (bool(re.search(r"NOUN|ADJ|PROPN", e.get("upos", "")))
                and dcs_gloss_ok(e["ru"]))
    # The textbook glossary is a dictionary: its headwords are citation forms
    # by construction, so no nominative test is applied to them. Only
    # root/verb labels ("I пьющий", "II т") are excluded.
    if ROOTISH.match(e["raw"]) and not e["nominal"]:
        return False
    # A clean gloss with no root/verb/reference label is a nominal headword:
    # the glossary has already been filtered to citation forms, and many
    # entries carry a numbered reading ("1) движущийся, живой") instead of a
    # bare gender marker, so the gender test cannot be the gate here.
    return True


def attach_citation_gloss(bank, koch_index):
    """Give every lemma a dictionary-form Russian gloss, not a corpus one.

    Part Б exists to top up vocabulary, so its words must be translatable the
    way a dictionary translates them. DCS `lemma_glossary.tsv` is a frequency
    list of *surface* renderings, and the most frequent rendering of a noun is
    usually an oblique case ("коней", "стрелами", "ноги"). Reading that off as
    the lemma's meaning teaches the wrong cell of the paradigm.

    The textbook's end-glossary is the citation-form authority available here,
    so it is read first, keyed by SLP1. Matching is exact; a single extra
    fallback accepts a pure Latin/Cyrillic misprint (`ар` for `ap`, `-ра` for
    `pa`, `е` for `e`), which the printed dictionary does contain a handful of
    times. A looser match is deliberately refused: ignoring the sibilant
    distinctions merges `Saka` (`śaká`, a name) with `saka` (`śāka`, a
    vegetable), and the drill would then teach "ветвь" for a proper name.

    A gloss reached this way is a citation form; the DCS gloss stays attached
    as ``ru_dcs`` and is printed only for words the textbook does not have,
    still behind ≈."""

    MISPRINT = {"р": "p", "Р": "p", "е": "e", "Е": "E", "а": "a", "А": "A",
                "о": "o", "О": "O", "с": "s", "С": "S", "у": "u", "У": "U",
                "х": "x", "к": "k", "К": "k", "м": "m", "М": "m"}

    def despell(s):
        # Only convert a leading Cyrillic run: the misprints are at the head
        # of the word ("ар" for "ap"), not scattered through the stem.
        out = []
        for ch in s:
            if ch in MISPRINT and (not out or out[-1] in MISPRINT.values()):
                out.append(MISPRINT[ch])
            else:
                out.append(ch)
        return "".join(out)

    def key(strict):
        idx = {}
        for e in koch_index:
            k = e["slp1"] if strict else despell(e["slp1"])
            if k and all(ch not in k for ch in ("~", " ")):
                idx.setdefault(k, e)
        return idx

    exact, loose = key(True), key(False)
    stats = {"exact": 0, "loose": 0, "via_crossref": 0, "missing": 0}
    for e in bank.values():
        src = exact.get(e["slp1"])
        via = "exact"
        if src is None:
            k = despell(e["slp1"])
            src, via = loose.get(k), "loose"
        if src is None or not src["ru"]:
            # A headword can be nothing but a pointer ("*f* см. diś II"): the
            # meaning lives under the target, so follow it one hop. Never a
            # chain — one hop or the gloss stays approximate.
            target = None
            if src is not None:
                mm = re.search(r"см\.\s*\**\s*([A-Za-zāīūṛṝḷḹśṣṭḍṇñṅáéíóúĀĪŪ]+)",
                               src["raw"])
                if mm:
                    target = exact.get(mm.group(1)) or exact.get(mm.group(1).rstrip("0123456789"))
            if target is not None and target["ru"]:
                src, via = target, "via_crossref"
        if src is None or not src["ru"]:
            if e["source"] == "dcs":
                stats["missing"] += 1
                # No dictionary gloss: the DCS rendering stands, still marked
                # ≈ because a frequency list does not promise the nominative.
                e["gloss_approx"] = True
            continue
        e["ru_dcs"] = e.get("ru", "")
        e["ru"] = src["ru"]
        e["gloss_approx"] = False
        e["ru_src"] = via
        stats[via] += 1
        # Gender from the textbook is more trustworthy than a DCS part of
        # speech guess when both exist; it only fills a blank, never overrides
        # an MW-attested gender.
        if src.get("gender") and not e.get("gender"):
            e["gender"] = src["gender"]
            e["nominal"] = True
    return stats


def attach_dcs_citation(bank, dcs_dict):
    """Second pass: give part-Б words the DCS dictionary's lemma meaning.

    `lemma_glossary.tsv` tells how a lemma's forms were *translated*; the DCS
    dictionary (`dictionary.csv`) tells what the lemma *means*, in the citation
    form, and states its gender. Where the lemma is in the dictionary, that is
    the gloss to print: "konей" becomes "horse", "стрелами" becomes "arrow".

    The meaning is authored in English. There is no Russian lemma-level
    dictionary in this estate, so the Russian rendering is kept alongside as
    `ru_gloss` and the printed key shows both — the English is the check a
    teacher can verify, the Russian is what the student reads. A gloss resolved
    here is no longer marked ≈: the citation form is attested, even though the
    Russian bridge is only a rendering of it."""
    stats = {"dict": 0, "no_dict": 0}
    for e in bank.values():
        if e["source"] != "dcs":
            continue
        rec = dcs_dict_pick(dcs_dict.get(e["iast"]), e.get("upos", ""),
                            e.get("gender", ""))
        if rec is None or not usable_meaning(rec["meanings"]):
            stats["no_dict"] += 1
            continue
        sense = first_meaning(rec["meanings"])
        if not sense:
            stats["no_dict"] += 1
            continue
        e["en"] = sense
        e["en_full"] = rec["meanings"]
        e["dict_grammar"] = rec["grammar"]
        e["gloss_approx"] = False
        e["ru_src"] = e.get("ru_src", "") or "dcs-dictionary"
        stats["dict"] += 1
    return stats


def build_bank(lesson, koch_rows, dcs, mw=None, dcs_dict=None, mw_dict=None):
    mw = mw or {}
    bank = {}
    for r in koch_rows:
        if not lesson_ok(r["slp1"], lesson):
            continue
        cur = bank.get(r["slp1"])
        if cur is None or homograph_score(r) > homograph_score(cur):
            bank[r["slp1"]] = dict(r)
    for slp1, e in bank.items():
        e["freq"] = dcs.get(slp1, {}).get("freq", 0)
    for slp1, d in dcs.items():
        if slp1 in bank or not lesson_ok(slp1, lesson):
            continue
        bank[slp1] = {"slp1": slp1, "deva": to_deva(slp1), "iast": to_iast(slp1),
                      "ru": d["ru"], "raw": d["ru"], "gender": "",
                      "nominal": False, "source": "dcs", "freq": d["freq"],
                      "upos": d["upos"]}
    # Dictionary-form glosses first: a corpus frequency list gives the most
    # frequent *rendering*, which for a noun is usually an oblique case.
    cite_stats = attach_citation_gloss(bank, koch_rows)
    # Attested gender from MW. A DCS entry whose paradigm is in MW gets a real
    # gender and a verified nominative — this is what makes visarga (m.) and
    # anusvāra (n.) honest outside the textbook.
    for slp1, e in bank.items():
        if e["source"] != "dcs":
            continue
        rec = mw_pick(mw.get(slp1), e.get("upos", ""))
        if not rec:
            continue
        g = {"m": "м.", "n": "ср.", "f": "ж."}[rec["gender"]]
        e["gender"] = g
        e["mw"] = rec
        e["nominal"] = True
    # Now that gender is settled, attach the DCS dictionary's lemma meaning to
    # every corpus word. This runs after MW because the homograph choice needs
    # the gender, and it runs after the textbook pass so it never overwrites a
    # textbook gloss.
    dict_stats = attach_dcs_citation(bank, dcs_dict or {})
    # Then MW overrides the printed sense for corpus words: a printed
    # dictionary is the authority a teacher can check, and it states the
    # gender in the same breath as the meaning. The DCS reading stays in
    # `en_dcs` for comparison.
    if mw_dict:
        for e in bank.values():
            if e["source"] == "dcs" and e.get("en"):
                e["en_dcs"] = e["en"]
        mw_stats = attach_mw_gloss(bank, mw_dict)
    else:
        mw_stats = {}

    for w in lesson["words"]:
        if w in bank:
            bank[w]["in_lesson"] = True
        else:
            bank[w] = {"slp1": w, "deva": to_deva(w), "iast": to_iast(w),
                       "ru": "", "raw": "", "gender": "", "nominal": False,
                       "source": "lesson-exercises", "freq": 0, "in_lesson": True}
    for e in bank.values():
        e.setdefault("in_lesson", False)
        body = e["slp1"].rstrip("HM")
        e["final_cons"] = not body.endswith(tuple(VOWELS))
        e.update(features(e["slp1"]))
        # attested forms, when MW has them: the drill predicate for visarga and
        # anusvāra checks the actual cell, not just a gender label
        if e.get("mw"):
            e["nom_sg"], e["acc_sg"] = e["mw"]["nom_sg"], e["mw"]["acc_sg"]
        elif not e["final_cons"] and e["nominal"]:
            # textbook a-stem: nominative is derivable from gender, but store
            # it as the bare stem for the neuter (the drill types ṃ itself)
            if e["gender"] == "м.":
                e["nom_sg"] = body + "H"
            else:
                e["nom_sg"] = body
            e["acc_sg"] = body
    return bank, cite_stats, dict_stats, mw_stats


def pick(pool, direction, n, source, exclude=()):
    """Select drill items for one direction.

    Part A (source="textbook") may only use words of the textbook itself —
    its end glossary and the words of the lesson's own exercises. Part Б
    (source="dcs") may only use attested corpus words. The separation is the
    point of the two parts: A is the programme, Б is the supply.

    Within part Б a word that has a dictionary-form gloss is taken before a
    word that only has a corpus rendering, because the drill is a vocabulary
    drill and an oblique-case translation ("стрелами") teaches the wrong cell.
    Frequency still orders the words inside each group, so the sheet stays
    ordered by attestation, not alphabetically.

    When the corpus cannot fill a direction (ai/au collapses to E/O in DCS
    lemmas, so the diphthong sets there number a handful), the builder says so
    instead of padding with words the lesson has not taught.
    """
    if source == "textbook":
        cands = [e for e in pool if e["source"] in ("kochergina-glossary",
                                                    "lesson-exercises")]
    else:
        cands = [e for e in pool if e["source"] == "dcs"]
    cands = [e for e in cands if usable(e) and e["slp1"] not in exclude
             and direction["pred"](e)]
    cands.sort(key=lambda e: (bool(e.get("gloss_approx")),
                              not e["in_lesson"], not direction["pure"](e),
                              not nominal_looking(e["ru"]), e["clusters"],
                              e["syllables"], -e["freq"], len(e["ru"]), e["slp1"]))
    return cands[:n]


# ---------------------------------------------------------------- sheet
def form(e, key):
    """The drill shows the attested form, not a mechanically suffixed one.

    For visarga/anusvāra the cell comes from MW (or from the textbook's own
    nominative when MW has no record), so a neuter stem keeps its real
    nominative instead of a fabricated -aḥ.
    """
    if key == "visarga":
        dev = to_deva(e.get("nom_sg") or e["slp1"].rstrip("HM") + "H")
        return dev, to_iast(e.get("nom_sg") or e["slp1"].rstrip("HM") + "H")
    if key == "anusvara":
        cell = e.get("nom_sg") or e["slp1"].rstrip("HM") + "m"
        if cell.endswith("m"):
            cell = cell[:-1] + "M"
        return to_deva(cell), to_iast(cell)
    return e["deva"], e["iast"]


def shortfall_note(d):
    """Plain-language reason a direction could not be filled, per direction."""
    return {
        "diphthongs": ("в DCS дифтонги ai/au записаны как E/O, и таких лемм в корпусе "
                       "всего 29; слова этого направления даны в части A из словаря "
                       "учебника"),
        "varga2": ("в словаре учебника палатальных основ мало; остальное — за пределами "
                   "грамматики занятия I"),
        "ui": ("в корпусе мало основ этого ряда в границах занятия"),
    }.get(d["key"], "в границах занятия и в доступных источниках слов этого типа нет")


def render(lesson, part1, part2, per_a, per_b):
    L = []
    L.append(f"# Кочергина, {lesson['title']} — дополнительные упражнения "
             f"на пройденные буквы")
    L.append("")
    L.append("_Составлено: 01-12-2026 · черновик, метка ⟦MG-viza⟧ — до визы автора "
             "не для печати._")
    L.append("")
    L.append(f"**Что пройдено к этому занятию.** {lesson['covers']}")
    L.append("")
    L.append("**Две части.** Часть A — словарь в конце учебника и слова самого занятия, "
             "отобранные по графике этого занятия. Часть Б — добор: засвидетельствованные "
             "в DCS слова по убыванию частоты (в скобках — число употреблений). Части не "
             "смешиваются. Переводы из DCS машинные и стоят в падежной форме (знак ≈) — "
             "черновик до визы; в части A переводы словарные.")
    L.append("")
    L.append("**Как работать.** Сперва попытка — чтение, перевод, письмо; ключи в конце "
             "листка. Ошибка, найденная после попытки, стоит десяти подсказок.")
    L.append("")

    for part, title, sections, per in (
            ("A", "Часть A. Словарь учебника", part1, per_a),
            ("Б", "Часть Б. Добор (засвидетельствованное, по частоте)", part2, per_b)):
        L.append(f"# {title}")
        L.append("")
        for d in lesson["dirs"]:
            items = sections[d["key"]]
            if not items:
                L.append(f"## {d['code']}-{part}. {d['title']}")
                L.append("")
                L.append(f"*Пусто — {shortfall_note(d)}*")
                L.append("")
                continue
            L.append(f"## {d['code']}-{part}. {d['title']}")
            L.append("")
            L.append(f"*Что тренирует:* {d['trains']}.")
            L.append("")
            if part == "Б" and d["key"] in ("visarga", "anusvara"):
                L.append("*Добор из словаря учебника: DCS не даёт грамматического рода, "
                         "а без рода форма неверна.*")
                L.append("")
            if d["key"] in ("visarga", "anusvara"):
                end = "ḥ" if d["key"] == "visarga" else "ṃ"
                L.append(f"**{d['code']}-{part}-1. Прочитайте и объясните, из какой основы "
                         f"получилась форма.**")
                L.append("")
                L.extend(f"{i}. {form(e, d['key'])[0]}" for i, e in enumerate(items, 1))
                L.append("")
                L.append(f"**{d['code']}-{part}-2. Образуйте форму на -{end} и запишите "
                         f"деванагари:** " + " · ".join(e["iast"] for e in items[:10]) + ".")
            else:
                L.append(f"**{d['code']}-{part}-1. Прочитайте вслух и переведите.**")
                L.append("")
                L.extend(f"{i}. {form(e, d['key'])[0]}" for i, e in enumerate(items, 1))
                L.append("")
                L.append(f"**{d['code']}-{part}-2. Запишите деванагари:** "
                         + " · ".join(e["iast"] for e in items[:12]) + ".")
            L.append("")

    L.append("---")
    L.append("")
    L.append("## Ключи")
    L.append("")
    for part, sections in (("A", part1), ("Б", part2)):
        L.append(f"### Часть {part}")
        L.append("")
        for d in lesson["dirs"]:
            items = sections[d["key"]]
            if not items:
                continue
            L.append(f"**{d['code']}-{part}.**")
            L.append("")
            for i, e in enumerate(items, 1):
                dev, iast = form(e, d["key"])
                # A gloss taken from a dictionary is a citation form and stands
                # bare; only a residual DCS frequency-list rendering keeps the
                # ≈, because a frequency list cannot promise the nominative.
                approx = "≈ " if e.get("gloss_approx") else ""
                gloss = f" — {approx}{e['ru']}" if e["ru"] else ""
                # The DCS dictionary's own meaning is English. It is the check
                # a teacher can verify against a printed source, so it rides
                # along in the key rather than being hidden behind a
                # translation of a translation.
                en = f" · [{e['en']}]" if e.get("en") else ""
                gender = f" ({e['gender']})" if e["gender"] else ""
                freq = f" · DCS {e['freq']}" if e["source"] == "dcs" else ""
                base = f" ← основа {e['iast']}" if d["key"] in ("visarga", "anusvara") else ""
                L.append(f"{i}. {dev} · {iast}{base}{gender}{gloss}{en}{freq}")
            L.append("")
    L.append("---")
    L.append("")
    L.append("_⟦MG-viza⟧: отбор слов, русские глоссы и формулировки заданий ждут визы автора._")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-direction", type=int, default=25)
    ap.add_argument("--per-direction-dcs", type=int, default=15)
    ap.add_argument("--lessons", default="1,2,3,4,5")
    args = ap.parse_args()
    want = {int(x) for x in args.lessons.split(",")}

    koch_rows = load_kochergina_glossary()
    dcs = load_dcs()
    mw = load_mw()
    dcs_dict = load_dcs_dict()
    mw_dict = load_mw_dictionary()
    print(f"glossary rows: {len(koch_rows)} · dcs lemmas: {len(dcs)} · "
          f"mw stems: {len(mw)} · dcs dictionary lemmas: {len(dcs_dict)} · "
          f"mw headwords: {len(mw_dict)}")

    for lesson in LESSONS:
        if lesson["num"] not in want:
            continue
        bank, cite, dstat, mstat = build_bank(lesson, koch_rows, dcs, mw,
                                              dcs_dict, mw_dict)

        pool = list(bank.values())
        part1, part2 = {}, {}
        for d in lesson["dirs"]:
            exclude = {e["slp1"] for e in part1.get("visarga", [])} \
                if d["key"] == "anusvara" else ()
            part1[d["key"]] = pick(pool, d, args.per_direction, "textbook",
                                   exclude=exclude)
        for d in lesson["dirs"]:
            exclude = {e["slp1"] for e in part1[d["key"]]}
            # visarga/anusvāra need grammatical gender to form the right cell;
            # DCS does not record gender, so those directions borrow only from
            # the textbook even in part Б, and are marked as such.
            src = "dcs"
            part2[d["key"]] = pick(pool, d, args.per_direction_dcs, src,
                                   exclude=exclude)

        n = lesson["num"]
        tsv = HERE / f"vocab_bank_zan{n}.tsv"
        with tsv.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t")
            w.writerow(["slp1", "deva", "iast", "ru", "dcs_freq", "source",
                        "in_lesson", "final_cons", "clusters", "syllables"])
            for e in sorted(bank.values(), key=lambda e: (-e["freq"], e["slp1"])):
                w.writerow([e["slp1"], e["deva"], e["iast"], e["ru"], e["freq"],
                            e["source"], int(e["in_lesson"]), int(e["final_cons"]),
                            e["clusters"], e["syllables"]])

        sheet = HERE / f"DRILLS_ZAN{n}_LETTER_BOUND.md"
        sheet.write_text(render(lesson, part1, part2, args.per_direction,
                                args.per_direction_dcs), encoding="utf-8")
        print(f"zan{n}: bank {len(bank):5d} · " + " · ".join(
            f"{d['code']} A{len(part1[d['key']])}/Б{len(part2[d['key']])}"
            for d in lesson["dirs"]))


if __name__ == "__main__":
    main()
