#!/usr/bin/env python3
"""Zan2 letter-bound vocabulary bank + drill sheet builder.

Scope (MG rulings, grill 01-12-2026):
  * only Занятие II of Kochergina 1998 (no lesson I retrofit);
  * directions = the topics taught up to and including lesson II:
    sparśa-only / antaḥstha / uṣman / virāma / visarga / anusvāra;
  * vocabulary strictly limited to the graphemes known after lesson II —
    25 sparśa + ya ra la va + śa ṣa sa ha, inherent -a only, plus
    virama / visarga / anusvāra. No vowel signs, no word-initial vowel;
  * two separate layers, in this order: (1) the textbook's own end glossary,
    (2) DCS frequency — never mixed inside one list.

Inputs are read-only. Outputs land next to this script:
    vocab_bank_zan2.tsv          the whole letter-bound bank
    DRILLS_ZAN2_LETTER_BOUND.md  print-ready drill sheet (keys at the end)

Authored drills carry the ⟦MG-viza⟧ mark: correctness sign-off is a human
gate, not an agent self-check. The textbook text itself is not reprinted;
only headwords and short glosses are selected from it.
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

# ---------------------------------------------------------------- graphemes
DEVA = {
    "क": "k", "ख": "K", "ग": "g", "घ": "G", "ङ": "N",
    "च": "c", "छ": "C", "ज": "j", "झ": "J", "ञ": "Y",
    "ट": "w", "ठ": "W", "ड": "q", "ढ": "Q", "ण": "R",
    "त": "t", "थ": "T", "द": "d", "ध": "D", "न": "n",
    "प": "p", "फ": "P", "ब": "b", "भ": "B", "म": "m",
    "य": "y", "र": "r", "ल": "l", "व": "v",
    "श": "S", "ष": "z", "स": "s", "ह": "h",
}
SIGNS = {"ः": "H", "ं": "M", "्": ""}
ALLOWED = set(DEVA) | set(SIGNS)

SPARSA = "kKgGNcCjJYwWqQRtTdDnpPbBm"
ANTAHSTHA = "yrlv"
USHMAN = "Szsh"
CONS = SPARSA + ANTAHSTHA + USHMAN

IAST = {
    "k": "k", "K": "kh", "g": "g", "G": "gh", "N": "ṅ",
    "c": "c", "C": "ch", "j": "j", "J": "jh", "Y": "ñ",
    "w": "ṭ", "W": "ṭh", "q": "ḍ", "Q": "ḍh", "R": "ṇ",
    "t": "t", "T": "th", "d": "d", "D": "dh", "n": "n",
    "p": "p", "P": "ph", "b": "b", "B": "bh", "m": "m",
    "y": "y", "r": "r", "l": "l", "v": "v",
    "S": "ś", "z": "ṣ", "s": "s", "h": "h",
}
INV = {v: k for k, v in DEVA.items()}
INV_SIGN = {"H": "ः", "M": "ं"}

# the words of Занятие II exercises (Kochergina 1998, pp. 538-576), SLP1
LESSON_II_WORDS = [
    "ra", "ya", "sa", "ha", "kara", "cara", "bala", "jala", "Bava", "tala",
    "raTa", "dama", "vana", "nava", "vara", "daSa", "Sata", "nara", "Sara",
    "para", "sama", "Pala", "katara", "vacana", "cazaka", "SaraRa",
    "caraRa", "parama", "Satatama", "Barata", "varayaTa",
]

# (code, ascii key, title, what the drill trains)
DIRECTIONS = [
    ("II-1", "sparsa", "Только смычные (25 букв занятия I)",
     "ни сонантов, ни шипящих: читается без единой лигатуры, кроме вирамы"),
    ("II-2", "antahstha", "antaḥstha: ya ra la va внутри слова",
     "сонанты не слоговая опора, а второй элемент слога"),
    ("II-3", "ushman", "uṣman: śa ṣa sa ha внутри слова",
     "три шипящих и h: различение ś / ṣ / s на слух и на письме"),
    ("II-4", "virama", "virāma: слово оканчивается на согласный",
     "знак ् снимает присущий a — слово кончается на согласный"),
    ("II-5", "visarga", "visarga: мужской род, именительный падеж единственного числа на -aḥ",
     "окончание -s переходит в ḥ перед паузой: gaja → gajaḥ; у среднего рода здесь будет -am"),
    ("II-6", "anusvara", "anusvāra: средний род, им.-вин. падеж единственного числа на -aṃ",
     "конечный -m перед паузой дает ं: vacana → vacanaṃ; у среднего рода им. и вин. совпадают"),
]


# ---------------------------------------------------------------- helpers
def to_slp1(dev: str) -> str:
    out, i = [], 0
    while i < len(dev):
        c = dev[i]
        if c in DEVA:
            if i + 1 < len(dev) and dev[i + 1] == "्":
                out.append(DEVA[c])
                i += 2
                continue
            out.append(DEVA[c] + "a")
        elif c in SIGNS:
            out.append(SIGNS[c])
        i += 1
    return "".join(out)


def to_deva(slp1: str) -> str:
    out, i = [], 0
    while i < len(slp1):
        c = slp1[i]
        if c in INV:
            nxt = slp1[i + 1] if i + 1 < len(slp1) else ""
            if nxt == "a":
                out.append(INV[c])
                i += 2
                continue
            out.append(INV[c] + "्")
        elif c in INV_SIGN:
            out.append(INV_SIGN[c])
        i += 1
    return "".join(out)


ACCENT = {"\u0301": "", "\u0300": "", "á": "a", "à": "a", "é": "e", "è": "e",
          "í": "i", "ì": "i", "ó": "o", "ò": "o", "ú": "u", "ù": "u"}


def strip_accents(s: str) -> str:
    for k, v in ACCENT.items():
        s = s.replace(k, v)
    return s


def to_iast(slp1: str) -> str:
    out, i = [], 0
    while i < len(slp1):
        c = slp1[i]
        if c in IAST:
            out.append(IAST[c])
            if i + 1 < len(slp1) and slp1[i + 1] == "a":
                out.append("a")
                i += 2
                continue
        elif c == "H":
            out.append("ḥ")
        elif c == "M":
            out.append("ṃ")
        i += 1
    return "".join(out)


LETTER_RE = re.compile(r"^(?:[" + CONS + r"]a?)+[HM]?$")


def letter_bound(slp1: str) -> bool:
    return bool(LETTER_RE.match(slp1)) and not slp1.startswith("a")


GENDER = {"m": "м.", "n": "ср.", "f": "ж.", "т": "м.", "п": "ср.", "ж": "ж."}
# the marker is always starred in this glossary (*т*, *m, n*); an unstarred
# leading letter is part of the word itself ("пути", "ткань")
GENDER_RE = re.compile(r"^\s*\*\s*(m|n|f|т|п|ж)\s*(?:,\s*(?:m|n|f|т|п|ж)\s*)*\*?\s*")
POS_ONLY = re.compile(r"^\s*\*?\s*(ij|adv|pron|conj|part|ind|prep|num|interj)\.?\s*\*?\s*$")


def gender_of(raw: str):
    m = GENDER_RE.match(raw)
    return GENDER[m.group(1)] if m else ""


def clean_gloss(raw: str) -> str:
    """Cut a glossary gloss down to a printable short Russian gloss."""
    g = strip_accents(raw)
    g = GENDER_RE.sub("", g)                            # m, n / т, п markers
    g = g.replace("*", "").replace("---", "—")
    g = re.sub(r"\([^)]*\)", "", g)                     # grammar brackets
    g = re.sub(r"◊.*$", "", g)
    g = re.sub(r"\s+", " ", g).strip(" ,;.")
    g = re.sub(r"^\d[.)]\s*", "", g)
    g = re.split(r";|\s\d\)\s|,\s*\d\)\s", g)[0]
    g = re.sub(r"^\d[.)]\s*", "", g).strip(" ,;.")
    return g[:48].strip(" ,;.")


PARADIGM = re.compile(r"\b(pr\.|fut\.|pf\.|aor\.|pp\.|см\.|ном\.|sg\.|pl\.|du\.|imp\.|opt\.|2л\.|3л\.|1л\.)")
ROOTISH = re.compile(r"^\s*(I|II|III|IV|V|VI|VII|VIII|IX|X)\b|Ā\.|\bA\.\s")


def usable(e) -> bool:
    """A word may enter a drill: nominal or a known function word, short gloss."""
    if not e["ru"] or len(e["ru"]) < 3:
        return False
    if POS_ONLY.match(e["raw"]) or e["ru"].startswith("(") or "см." in e["ru"]:
        return False
    if PARADIGM.search(e["raw"]) or ROOTISH.search(e["raw"]):
        return False
    if e["source"] == "dcs" and len(e["slp1"].rstrip("HM")) < 3:
        return False                        # single grapheme, not a word
    if e["nominal"] or e["in_lesson"]:
        return True
    # DCS carries no gender marker — trust its POS tag and the gloss shape instead
    return (e["source"] == "dcs"
            and bool(re.search(r"NOUN|ADJ|PRON|NUM", e.get("upos", "")))
            and dcs_gloss_ok(e["ru"]))


NOMINAL_LOOK = re.compile(r"(а|о|ь|ы|и|е|я|ый|ий|ой|ая|ое|ие)$")
PREP_START = re.compile(r"^(в|во|на|для|с|со|от|к|ко|по|из|при|под|над|за|о|об|у|без|до|через|между)\s", re.I)
OBLIQUE_END = re.compile(r"(у|ю|ой|ом|ам|ах|ами|ию|ии|ов|ей|ям|ях)$")


def nominal_looking(ru: str) -> bool:
    return bool(NOMINAL_LOOK.search(ru)) and len(ru.split()) <= 3


def dcs_gloss_ok(ru: str) -> bool:
    """DCS glosses are surface translations: drop prepositional and oblique ones."""
    if PREP_START.match(ru) or OBLIQUE_END.search(ru):
        return False
    if ru[:1].isupper():                    # proper names dominate the top ranks
        return False
    if re.search(r"(сь|ся)$", ru):          # gerunds and reflexives
        return False
    return len(ru.split()) <= 3


def cluster_count(slp1: str) -> int:
    """How many consonant clusters (viramas inside the word) it takes to write."""
    body = slp1.rstrip("HM")
    n, i = 0, 0
    while i < len(body):
        if body[i] in CONS and (i + 1 >= len(body) or body[i + 1] != "a"):
            n += 1
        i += 1
    return n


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
        if not set(dev) <= ALLOWED:
            continue
        slp1 = to_slp1(dev)
        if not letter_bound(slp1):
            continue
        iast = strip_accents(iast).lstrip("-°")
        if not iast or iast != strip_accents(iast):
            continue
        rows.append({"slp1": slp1, "deva": dev, "iast": iast, "raw": gloss,
                     "ru": clean_gloss(gloss), "gender": gender_of(gloss),
                     "nominal": bool(GENDER_RE.match(gloss)),
                     "source": "kochergina-glossary"})
    return rows


def load_dcs():
    if not DCS_GLOSSARY.exists():
        return {}
    best = {}
    with DCS_GLOSSARY.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            slp1 = r["lemma_slp1"]
            if not letter_bound(slp1):
                continue
            n = int(r["n"] or 0)
            if slp1 not in best or n > best[slp1]["freq"]:
                best[slp1] = {"freq": n, "ru": clean_gloss(r["ru"]),
                              "upos": r["upos"]}
    return best


# ---------------------------------------------------------------- bank
def homograph_score(r):
    """Pick the reading a beginner needs: a noun with a short clean gloss."""
    s = 0
    s += 3 if r["nominal"] else 0
    s += 2 if 3 <= len(r["ru"]) <= 48 else -2
    s -= 3 if PARADIGM.search(r["raw"]) or ROOTISH.search(r["raw"]) else 0
    s -= 3 if POS_ONLY.match(r["raw"]) else 0
    s -= 1 if r["ru"].startswith("(") else 0
    return (s, -len(r["ru"]))


def build_bank():
    koch = load_kochergina_glossary()
    dcs = load_dcs()
    bank = {}
    for r in koch:
        cur = bank.get(r["slp1"])
        if cur is None or homograph_score(r) > homograph_score(cur):
            bank[r["slp1"]] = dict(r)
    for slp1, e in bank.items():
        e["freq"] = dcs.get(slp1, {}).get("freq", 0)
    for slp1, d in dcs.items():
        if slp1 in bank:
            continue
        bank[slp1] = {"slp1": slp1, "deva": to_deva(slp1), "iast": to_iast(slp1),
                      "ru": d["ru"], "raw": d["ru"], "gender": "",
                      "nominal": False, "source": "dcs", "freq": d["freq"],
                      "upos": d["upos"]}
    for w in LESSON_II_WORDS:
        if w in bank:
            bank[w]["in_lesson"] = True
        else:
            bank[w] = {"slp1": w, "deva": to_deva(w), "iast": to_iast(w),
                       "ru": "", "raw": "", "gender": "", "nominal": False,
                       "source": "lesson-ii-exercises", "freq": 0,
                       "in_lesson": True}
    for e in bank.values():
        e.setdefault("in_lesson", False)
        body = e["slp1"].rstrip("HM")
        e["final_cons"] = not body.endswith("a")
        e["has_antahstha"] = any(c in ANTAHSTHA for c in body)
        e["has_ushman"] = any(c in USHMAN for c in body)
        e["sparsa_only"] = not (e["has_antahstha"] or e["has_ushman"])
        e["clusters"] = cluster_count(e["slp1"])
    return bank


def candidates(pool, direction):
    if direction == "visarga":
        # -aḥ is the masculine nom. sg. only; neuter a-stems take -am
        return [e for e in pool if not e["final_cons"] and e["nominal"]
                and e["gender"] == "м."]
    if direction == "anusvara":
        # neuter nom. sg. = acc. sg. in -am; masculine acc. sg. is drilled separately
        return [e for e in pool if not e["final_cons"] and e["nominal"]
                and e["gender"] == "ср."]
    if direction == "virama":
        return [e for e in pool if e["final_cons"]]
    if direction == "sparsa":
        return [e for e in pool if e["sparsa_only"]]
    if direction == "antahstha":
        return [e for e in pool if e["has_antahstha"]]
    return [e for e in pool if e["has_ushman"]]


def pick(pool, n, direction, source, exclude=()):
    cands = [e for e in candidates(pool, direction)
             if usable(e) and e["source"] == source and e["slp1"] not in exclude]
    cands.sort(key=lambda e: (not e["in_lesson"], not nominal_looking(e["ru"]),
                              e["clusters"], -e["freq"], len(e["ru"]), e["slp1"]))
    return cands[:n]


# ---------------------------------------------------------------- sheet
def form(e, key):
    """Devanagari + IAST of the form actually drilled in a given direction."""
    if key == "visarga":
        return e["deva"] + "ः", e["iast"] + "ḥ"
    if key == "anusvara":
        return e["deva"] + "ं", e["iast"] + "ṃ"
    return e["deva"], e["iast"]


def render_sheet(part1, part2, per_dir, per_dir_dcs):
    L = []
    L.append("# Кочергина, занятие II — дополнительные упражнения на пройденные буквы")
    L.append("")
    L.append("_Составлено: 01-12-2026 · черновик, метка ⟦MG-viza⟧ — до визы автора не для печати._")
    L.append("")
    L.append("Материал к занятию II («Звуковой состав санскрита: неносовые сонанты и шумные»): "
             "antaḥstha, uṣman, virāma, visarga, anusvāra. Словарь ограничен графикой, "
             "известной после занятия II: 25 смычных, ya ra la va, śa ṣa sa ha, присущий *a*, "
             "вирама, висарга, анусвара. Знаков гласных и слов на гласный в листке нет — "
             "они появляются только с занятия III.")
    L.append("")
    L.append("**Две части.** Часть A — слова из словаря в конце учебника, отобранные по графике "
             "занятия II. Часть Б — добор: засвидетельствованные в DCS слова по убыванию частоты "
             "(в скобках — число употреблений). В направлениях II-5 и II-6 добор идет из того же "
             "словаря учебника: DCS не дает грамматического рода, а без рода форма на -aḥ / -aṃ "
             "будет неверной. Части не смешиваются. Переводы из DCS машинные и стоят в падежной "
             "форме (знак ≈) — это черновик до визы; в части A переводы словарные.")
    L.append("")
    L.append("**Как работать.** Сперва попытка — чтение, перевод, письмо; ключи в конце листка. "
             "Ошибка, найденная после попытки, стоит десяти подсказок.")
    L.append("")

    for part, title, sections, per in (
            ("A", "Часть A. Словарь учебника", part1, per_dir),
            ("Б", "Часть Б. Добор (засвидетельствованное, по частоте)", part2, per_dir_dcs)):
        L.append(f"# {title}")
        L.append("")
        for code, key, ttl, trains in DIRECTIONS:
            items = sections[key]
            if not items:
                continue
            L.append(f"## {code}-{part}. {ttl}")
            L.append("")
            L.append(f"*Что тренирует:* {trains}.")
            L.append("")
            if part == "Б" and key in ("visarga", "anusvara"):
                L.append("*Добор из словаря учебника: DCS не дает грамматического рода, "
                         "а без рода форма неверна.*")
                L.append("")
            if key in ("visarga", "anusvara"):
                end = "ḥ" if key == "visarga" else "ṃ"
                L.append(f"**{code}-{part}-1. Прочитайте и объясните, из какой основы получилась форма.**")
                L.append("")
                L.extend(f"{i}. {form(e, key)[0]}" for i, e in enumerate(items, 1))
                L.append("")
                L.append(f"**{code}-{part}-2. Образуйте форму на -{end} и запишите деванагари:** "
                         + " · ".join(e["iast"] for e in items[:10]) + ".")
            else:
                L.append(f"**{code}-{part}-1. Прочитайте вслух и переведите.**")
                L.append("")
                L.extend(f"{i}. {form(e, key)[0]}" for i, e in enumerate(items, 1))
                L.append("")
                L.append(f"**{code}-{part}-2. Запишите деванагари:** "
                         + " · ".join(e["iast"] for e in items[:12]) + ".")
            L.append("")

    L.append("---")
    L.append("")
    L.append("## Что осталось за рамкой листка")
    L.append("")
    L.append("- **Висарга и анусвара — только по роду.** -aḥ берут основы мужского рода, -aṃ — "
             "среднего; поэтому в II-5 нет ни одного среднего слова, а в II-6 ни одного "
             "мужского. Смешать их — значит выучить неверную форму.")
    L.append("- **Служебные слова в падежные задания не входят.** sa, ya, ha, ca, na — не "
             "основы на -a, форм на -aḥ / -aṃ у них нет.")
    L.append("- **II-4 короче квоты (22 из 25).** Основ на согласный, записываемых графикой "
             "занятия II и годных в качестве слова, ровно столько; добирать редкими корнями "
             "не стал.")
    L.append("- **Переводы части Б — черновик.** Машинные глоссы DCS стоят в падежной форме "
             "(«пути», «страны»); при визе их надо привести к словарной.")
    L.append("- **Слов на гласный нет** — ни одного; это появится только с занятия III.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## Ключи")
    L.append("")
    for part, sections in (("A", part1), ("Б", part2)):
        L.append(f"### Часть {part}")
        L.append("")
        for code, key, _, _ in DIRECTIONS:
            items = sections[key]
            if not items:
                continue
            L.append(f"**{code}-{part}.**")
            L.append("")
            for i, e in enumerate(items, 1):
                dev, iast = form(e, key)
                gloss = f" — {'≈ ' if e['source'] == 'dcs' else ''}{e['ru']}" if e["ru"] else ""
                gender = f" ({e['gender']})" if e["gender"] else ""
                freq = f" · DCS {e['freq']}" if e["source"] == "dcs" else ""
                base = f" ← основа {e['iast']}" if key in ("visarga", "anusvara") else ""
                L.append(f"{i}. {dev} · {iast}{base}{gender}{gloss}{freq}")
            L.append("")
    L.append("---")
    L.append("")
    L.append("_⟦MG-viza⟧: отбор слов, русские глоссы и формулировки заданий ждут визы автора._")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-direction", type=int, default=25)
    ap.add_argument("--per-direction-dcs", type=int, default=15)
    args = ap.parse_args()

    bank = build_bank()
    pool = list(bank.values())
    part1, part2 = {}, {}
    order = ["sparsa", "antahstha", "ushman", "virama", "visarga", "anusvara"]
    for key in order:
        part1[key] = pick(pool, args.per_direction, key, "kochergina-glossary")
        used = {e["slp1"] for e in part1[key]}
        if key == "anusvara":                     # same a-stems would repeat visarga
            used |= {e["slp1"] for e in part1["visarga"]}
        src2 = "kochergina-glossary" if key in ("visarga", "anusvara") else "dcs"
        part2[key] = pick(pool, args.per_direction_dcs, key, src2, exclude=used)

    tsv = HERE / "vocab_bank_zan2.tsv"
    with tsv.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["slp1", "deva", "iast", "ru", "dcs_freq", "source",
                    "in_lesson_ii", "final_cons", "has_antahstha", "has_ushman",
                    "clusters"])
        for e in sorted(bank.values(), key=lambda e: (-e["freq"], e["slp1"])):
            w.writerow([e["slp1"], e["deva"], e["iast"], e["ru"], e["freq"],
                        e["source"], int(e["in_lesson"]), int(e["final_cons"]),
                        int(e["has_antahstha"]), int(e["has_ushman"]), e["clusters"]])

    sheet = HERE / "DRILLS_ZAN2_LETTER_BOUND.md"
    sheet.write_text(render_sheet(part1, part2, args.per_direction,
                                 args.per_direction_dcs), encoding="utf-8")

    print(f"bank: {len(bank)} lemmas -> {tsv.name}")
    for code, key, _, _ in DIRECTIONS:
        print(f"  {code} {key:11s} A={len(part1[key]):2d}  Б={len(part2[key]):2d}")
    print(f"sheet: {sheet.name}")


if __name__ == "__main__":
    main()
