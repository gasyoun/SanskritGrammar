#!/usr/bin/env python3
"""Build the LessonConcordance/ page — the per-lesson cross-source concordance of
Bühler's «Руководство к элементарному курсу санскритского языка» (1923, 48 уроков).

This is the LESSON counterpart to SubjectConcordance/ (subject spine) and
Concordance/ (shared exercise sentences): for each Bühler lesson and each curated
topic inside it, it lists the matching locus in every other digitized source on
the site (Whitney §§, Kochergina занятие, Knauer Nr., Zaliznyak §§, Sangram,
Apte/Speyer/dhatu/talmud/frish where applicable), plus the lemma-coverage layer
(D2 vote) and the per-topic exception-coverage verdicts testing MG's hypothesis.

Inputs (hand-curated or register-seeded):
  - LessonConcordance/topics.yml — topic vocabulary, exception verdicts, lemma table
  - LessonConcordance/typed_link_buhler_lessons.tsv — Type-D link rows (10 columns,
    TYPED_LINK_ID_GRAMMAR.md §1 shape), linted by kosha/scripts/typed_link_lint.py

Generated — do NOT hand-edit LessonConcordance/catalog.mdx; re-run this script.
"""
import json
import os
import re
import sys
import urllib.parse
from collections import defaultdict

import yaml

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "LessonConcordance")
TSV = os.path.join(OUT_DIR, "typed_link_buhler_lessons.tsv")
TOPICS = os.path.join(OUT_DIR, "topics.yml")
CLAIMS = os.path.join(ROOT, "BuhlerLeitfaden_1923", "claims.yml")
BACKLINKS_JSON = os.path.join(ROOT, "src", "lesson-backlinks.json")

GH = "https://github.com/gasyoun/SanskritGrammar/blob/main"
CLAIMS_BLOB = GH + "/BuhlerLeitfaden_1923/claims.yml"
WITNESS_DOC = GH + "/WHITNEY_CONCORDANCE_SANGRAM_KOCHERGINA_2026.md"
CROSSWALK_CSV = GH + "/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv"

# Реестры якорей для книг БЕЗ §-нумерации (F5, 02-12-2026). Нумерация наша, не
# автора: в обеих книгах нет ни §-знаков, ни Word-нумерации, поэтому локус —
# «id · строка · фраза-зацепка», а подсветка идёт текстовым фрагментом (:~:text=).
# id в подписи помечается «нумерация наша», чтобы ссылку нельзя было принять за
# авторский §.
ANCHOR_REGISTRIES = {
    "zalizniak-1975": {
        "tsv": "ZalizniakMorphology_1975/ANCHORS.tsv",
        "mdx": "ZalizniakMorphology_1975/A. Zalizniak Morphophonological Classification (English).mdx",
        "page": "ZalizniakMorphology_1975/zalizniak-morphophonological-classification-en",
    },
    "zalizniak-2004": {
        "tsv": "ZalizniakKonspekt_2004/ANCHORS.tsv",
        "mdx": "ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t.mdx",
        "page": "ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t",
    },
}

# Страницы-источники, в конец которых попадает <LessonBacklinks page="…"/> (E3–E4).
SOURCE_PAGES = {
    "kochergina": "KocherginaUchebnik_1998/Kochergina_unicode",
    "knauer": "KnauerFrazy_1908/Frazy-Knauer-03.05.2023",
    "ocherk": "ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned",
    "dhatu-glava7": "GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka",
    "sangram-thematic-present": "sangram/articles/thematic-present",
    "sangram-conjugation-overview": "sangram/articles/conjugation-overview",
    "sangram-absolutive": "sangram/articles/absolutive",
    "sangram-consonant-stems": "sangram/articles/consonant-stems",
    "sangram-imperfect": "sangram/articles/imperfect",
    "sangram-imperative-optative": "sangram/articles/imperative-optative",
    "buhler": "BuhlerLeitfaden_1923/Buhler_Unicode",
    # F3 (02-12-2026): книги без §-нумерации и синтаксис Apte тоже получают
    # обратную ссылку — иначе конкорданс читается только с урока Бюлера.
    "zalizniak-1975": "ZalizniakMorphology_1975/A. Zalizniak Morphophonological Classification (English)",
    "zalizniak-2004": "ZalizniakKonspekt_2004/zalizniak-konspekt-2015-11-X_bd_t",
    "apte": "ApteSyntax_1885/Apte-unicode",
    # Уитни — по главам: ключи whitney-<романская>, файлы WhitneyGrammar_1889/NN_Title.mdx
    # (пишет build_whitney.py, компонент там же).
}

TARGET_LABELS = {
    "whitney-sec": "Уитни 1889",
    "zalizniak-1978-sec": "Зализняк, Очерк 1978",
    "zalizniak-1975": "Зализняк 1975",
    "zalizniak-2004": "Зализняк, Конспект 2004",
    "kochergina-lesson": "Кочергина 1998",
    "knauer-fraza": "Кнауэр, Frazy 1908",
    "sangram-article": "Sangram",
    "apte": "Apte 1885 (синтаксис)",
    "speyer": "Speyer 1886 (синтаксис)",
    "dhatu": "Гасунс, Dhātu 2014",
    "talmud": "Толчельников 2026 (morphoclass)",
    "frish": "Фриш, Словарь к читанке (1956)",
}


SITE = "https://gasyoun.github.io/SanskritGrammar/grammars"
GH = "https://github.com/gasyoun/SanskritGrammar/blob/main"

# Whitney § → глава (диапазоны глав — спайн whitney_sections.json). Страницы глав
# Уитни на сайте ЕСТЬ (/grammars/WhitneyGrammar_1889/<Title>, проверено по sitemap
# 02-12-2026), но §-ссылки ведут на Wikisource: там §-якоря авторские и текст
# сверен с печатным изданием, а сайт — OCR-производный. Обратные ссылки со страниц
# глав Уитни при этом работают (ключ whitney-<романская>).
WHITNEY_CHAPTERS = [
    (1, 18, "I"), (19, 97, "II"), (98, 260, "III"), (261, 320, "IV"),
    (321, 474, "V"), (475, 489, "VI"), (490, 526, "VII"), (527, 598, "VIII"),
    (599, 779, "IX"), (780, 823, "X"), (824, 930, "XI"), (931, 950, "XII"),
    (951, 995, "XIII"), (996, 1068, "XIV"), (1069, 1095, "XV"),
    (1096, 1135, "XVI"), (1136, 1245, "XVII"), (1246, 1316, "XVIII"),
]
WIKISOURCE = "https://en.wikisource.org/wiki/Sanskrit_Grammar_(Whitney)"

# Точная фраза на странице источника для подсветки (:~:text=) — первое вхождение.
KOCHERGINA_SPOTS = {
    "VI": "В конце предложения или стихотворной строки",
    "VIII": "Для образования форм настоящего времени",
    "XV": "Есть несколько глаголов I класса",
}
KNAUER_SPOTS = {
    "Nr.1": "личныя окончанія",
    "Nr.2": "ṛṣir duḥkhāt",
}


def sec_label(tail):
    """§ 164 для одного параграфа, §§ 968–972 для диапазона — иначе «§§ 164»."""
    return ("§ " if "-" not in tail else "§§ ") + tail.replace("-", "–")


def frag(s):
    """Scroll-To-Text fragment — браузер сам подсвечивает фоном найденную фразу."""
    return "#:~:text=" + urllib.parse.quote(s, safe="")


# Разметка mdx, которая мешает сверке фразы-зацепки со строкой источника.
MD_STRIP = re.compile(r"</?u>|\*+|`|\\(?=[*_.\[\]])|~(\d)~|\[\^?\d+\]")

_ANCHORS = None


def load_anchors():
    """ANCHORS.tsv → {prefix: {id: {line, first_words, title_ru, kind}}}. Дубль id — стоп."""
    reg = {}
    for prefix, cfg in ANCHOR_REGISTRIES.items():
        path = os.path.join(ROOT, cfg["tsv"])
        items = {}
        with open(path, encoding="utf-8") as fh:
            header = fh.readline().rstrip("\n").split("\t")
            for ln, line in enumerate(fh, 2):
                line = line.rstrip("\n")
                if not line:
                    continue
                rec = dict(zip(header, line.split("\t")))
                if rec["id"] in items:
                    sys.exit(f"ANCHOR-FAIL: дубль id {rec['id']} в {cfg['tsv']} (строка {ln})")
                items[rec["id"]] = rec
        reg[prefix] = items
    return reg


def anchors():
    global _ANCHORS
    if _ANCHORS is None:
        _ANCHORS = load_anchors()
    return _ANCHORS


def validate_anchors():
    """E12-аналог: фраза-зацепка обязана стоять на объявленной строке. Дрейф
    текста (пере-OCR, правка перевода) валит сборку, а не оставляет тихо
    мёртвый якорь, ведущий в начало книги."""
    reg = anchors()
    total = 0
    for prefix, items in reg.items():
        cfg = ANCHOR_REGISTRIES[prefix]
        lines = open(os.path.join(ROOT, cfg["mdx"]), encoding="utf-8").read().split("\n")
        bad = []
        for aid, rec in items.items():
            n = int(rec["line"])
            raw = lines[n - 1] if 0 < n <= len(lines) else ""
            if rec["first_words"] not in MD_STRIP.sub("", raw):
                bad.append(f"{cfg['tsv']}:{n} {aid} — «{rec['first_words']}»")
        if bad:
            sys.exit("ANCHOR-FAIL (фраза не на своей строке):\n  " + "\n  ".join(bad))
        total += len(items)
        print(f"anchors validated: {len(items)} in {cfg['tsv']}")
    return total


# Локальные файлы источников для build-валидации spot-фраз (E12): фраза должна
# существовать в тексте источника — дрейф текста валит сборку, а не остаётся
# тихо пропавшей подсветкой. Внешние (Wikisource, GitHub CSV) не валидируются.
LOCAL_SOURCE_FILES = {
    "kochergina": "KocherginaUchebnik_1998/Kochergina_unicode.mdx",
    "apte": "ApteSyntax_1885/Apte-unicode.mdx",
    "knauer": "KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx",
    "ocherk": "ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx",
    "dhatu-glava7": "GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx",
    "sangram-conjugation-overview": "sangram/articles/conjugation-overview/index.mdx",
    "sangram-absolutive": "sangram/articles/absolutive/index.mdx",
    "sangram-consonant-stems": "sangram/articles/consonant-stems/index.mdx",
    "sangram-imperfect": "sangram/articles/imperfect/index.mdx",
    "sangram-imperative-optative": "sangram/articles/imperative-optative/index.mdx",
    "sangram-causative": "sangram/articles/causative/index.mdx",
    "sangram-passive": "sangram/articles/passive/index.mdx",
    "sangram-pronouns": "sangram/articles/pronouns/index.mdx",
    "sangram-present-perfect-participles": "sangram/articles/present-perfect-participles/index.mdx",
    "sangram-ta-na-participles": "sangram/articles/ta-na-participles/index.mdx",
    "sangram-infinitive": "sangram/articles/infinitive/index.mdx",
    "sangram-gerundive": "sangram/articles/gerundive/index.mdx",
    "sangram-compounds-overview": "sangram/articles/compounds-overview/index.mdx",
    "sangram-tatpurusha": "sangram/articles/tatpurusha/index.mdx",
    "sangram-bahuvrihi": "sangram/articles/bahuvrihi/index.mdx",
}


def target_url(locus, spot=None):
    """Глубокая ссылка: страница источника на сайте + текст-фрагмент, подсвечивающий
    куда именно смотреть (E10: spot = курируемая фраза-утверждение из topics.yml,
    не номер параграфа — МГ 02-10; fallback — §/занятие, если фразы для локуса
    нет). Для данных без страницы на сайте — файл в репо (GitHub)."""
    prefix, _, tail = locus.partition(":")
    if prefix == "whitney-sec":
        lo = tail.split("-")[0]
        chapter = next((rn for a, b, rn in WHITNEY_CHAPTERS if a <= int(lo) <= b), None)
        if chapter:
            # <>-обёртка обязательна: в URL Wikisource есть скобки (Whitney)
            return (f"<{WIKISOURCE}/Chapter_{chapter}#{lo}>", sec_label(tail))
        return f"{GH}/WhitneyGrammar_1889/", sec_label(tail)
    if prefix == "zalizniak-1978-sec":
        first = tail.split("-")[0]
        phrase = spot or "§ " + first
        return (f"{SITE}/ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned{frag(phrase)}",
                sec_label(tail))
    if prefix == "zalizniak-1975" or prefix == "zalizniak-2004":
        cfg = ANCHOR_REGISTRIES[prefix]
        rec = (anchors().get(prefix) or {}).get(tail)
        if rec:
            return (f"{SITE}/{cfg['page']}{frag(rec['first_words'])}",
                    f"{rec['title_ru']} · нумерация наша")
        # вне реестра — честный откат на книгу, без фальшивого §
        return f"{GH}/{cfg['page'].split('/')[0]}/", tail
    if prefix == "kochergina-lesson":
        phrase = spot or KOCHERGINA_SPOTS.get(tail, "Занятие " + tail)
        return (f"{SITE}/KocherginaUchebnik_1998/Kochergina_unicode{frag(phrase)}",
                "Занятие " + tail)
    if prefix == "knauer-fraza":
        phrase = spot or KNAUER_SPOTS.get(tail, tail)
        return (f"{SITE}/KnauerFrazy_1908/Frazy-Knauer-03.05.2023{frag(phrase)}",
                tail)
    if prefix == "sangram-article":
        return (f"{SITE}/sangram/articles/{tail}{frag(spot) if spot else ''}", tail)
    if prefix == "apte":
        # Apte на сайте — одна длинная страница с §-якорями в тексте (не заголовки),
        # поэтому диплинк = страница + текстовый фрагмент, как у остальных книг.
        phrase = spot or "§ " + tail
        return (f"{SITE}/ApteSyntax_1885/Apte-unicode{frag(phrase)}", "§ " + tail)
    if prefix == "speyer":
        # Текста в репо нет (harvest-only, H4483): ссылка ведёт на папку с claims,
        # а не на несуществующий §.
        return f"{GH}/SpeyerSyntax_1886/", "§ " + tail + " (текст не оцифрован)"
    if prefix == "dhatu":
        if tail.startswith("glava"):
            return (f"{SITE}/GasunsDhatu_2014/{tail.replace('-', '_', 1)}{frag(spot) if spot else ''}", tail)
        return f"{GH}/GasunsDhatu_2014/", tail
    if prefix == "talmud":
        if tail == "morphoclass-crosswalk-1975-2014-2026":
            return (f"{GH}/TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv", tail)
        return f"{GH}/TolchelnikovTalmud_2026/", tail
    if prefix == "subject":
        return f"{SITE}/SubjectConcordance/catalog{frag('Present, a-class')}", tail
    if prefix == "frish":
        # Локус frish:pc-N — печатная страница СЛОВАРЯ Фриша к «Читанке» (1956;
        # fri.txt в репо, CC BY-SA 4.0). Коррекция 16-12-2026 (H9069): посылка
        # 15-12 («страница читанки т. I») опровергнута пробой print-final —
        # <pc> = собственная страница словаря (том II 2022 сохраняет пагинацию
        # 1956). Диплинк ведёт на словарь в репо.
        page = tail[len("pc-"):] if tail.startswith("pc-") else tail
        return f"{GH}/BibliothecaSanscritica/FriVocabulary_1956/", "с. " + page
    return None, locus


def load_rows():
    rows = []
    with open(TSV, encoding="utf-8") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        for line in fh:
            line = line.rstrip("\n")
            if not line:
                continue
            rows.append(dict(zip(header, line.split("\t"))))
    return rows


def claims_line_index():
    """{HB-id: строка claims.yml} — для GitHub #L-якорей указателей (E5)."""
    index = {}
    hid = None
    with open(CLAIMS, encoding="utf-8") as fh:
        for ln, line in enumerate(fh, 1):
            m = re.match(r"  - id:\s*(HB-\d+)", line)
            if m:
                hid = m.group(1)
                index[hid] = ln
    return index


def locus_page(prefix, tail):
    """target_locus → ключ страницы-источника для бэклинка (страниц нет у
    Wikisource-Уитни и talmud-CSV)."""
    if prefix == "kochergina-lesson":
        return "kochergina"
    if prefix == "knauer-fraza":
        return "knauer"
    if prefix == "zalizniak-1978-sec":
        return "ocherk"
    if prefix == "whitney-sec":
        # Глава Уитни: ключ = whitney-<романская>, тот же, что стоит в
        # <LessonBacklinks page="…"/> на странице главы (build_whitney.py).
        lo = tail.split("-")[0]
        chapter = next((rn for a, b, rn in WHITNEY_CHAPTERS if a <= int(lo) <= b), None)
        return f"whitney-{chapter}" if chapter else None
    if prefix in ("zalizniak-1975", "zalizniak-2004"):
        return prefix
    if prefix == "apte":
        return "apte"
    if prefix == "dhatu" and tail.startswith("glava"):
        return "dhatu-glava7"
    if prefix == "sangram-article":
        return "sangram-" + tail
    return None


# F12: these columns are independent of the historical Whitney/H1242 table.
BASE_WITNESSES = ("buhler", "whitney", "zalizniak-1978", "kochergina")
F12_WITNESSES = ("apte", "zalizniak-2004")
F12_COMPARISONS = {"СОВПАДАЕТ", "ЧАСТИЧНО", "РАСХОДИТСЯ"}


def f12_source_lines(who):
    """Line -> (actual section id, text). A phrase elsewhere is not evidence."""
    if who == "apte":
        path = LOCAL_SOURCE_FILES[who]
        starts = {}
    else:
        path = ANCHOR_REGISTRIES[who]["mdx"]
        starts = {int(rec["line"]): key for key, rec in anchors()[who].items()}
    section = None
    lines = {}
    with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if who == "apte":
                match = re.match(r"^\s*(?:\*\*)?§\s*(\d+)(?=\*\*|\.|\s|$)", line)
                if match:
                    section = match.group(1)
            elif n in starts:
                section = starts[n]
            lines[n] = (section, line)
    return lines


def validate_f12(lessons, by_anchor):
    """Validate the two optional columns as a pair for a whole opted-in lesson.

    One compared cell = one (topic, witness), even when it cites several rows.
    The original four voices and verdict are never recomputed from this set.
    """
    sources = {}
    compared = set()
    for rn, lesson in lessons.items():
        topics = lesson["topics"]
        if not any(w in (t.get("exceptions") or {}) for t in topics for w in F12_WITNESSES):
            continue
        for topic in topics:
            aid = f"buhler-topic:{rn}.{topic['key']}"
            for who in F12_WITNESSES:
                error = f"F12-FAIL: {aid} / {who}"
                value = (topic.get("exceptions") or {}).get(who)
                if not isinstance(value, str):
                    raise ValueError(f"{error}: missing cell")
                head, _, note = value.partition(" — ")
                if not note.strip():
                    raise ValueError(f"{error}: missing scope")
                if head in ("НЕ ПРОВЕРЕНО", "НЕПРИМЕНИМО"):
                    continue
                status, _, refs = head.partition(" [")
                if status not in F12_COMPARISONS | {"КОНТЕКСТ"} or not refs.endswith("]"):
                    raise ValueError(f"{error}: invalid status or references")
                if who not in sources:
                    sources[who] = f12_source_lines(who)
                cited = set()
                for ref in refs[:-1].split(", "):
                    locus, _, n = ref.rpartition("@")
                    prefix, _, section = locus.partition(":")
                    rows = [r for r in by_anchor.get(aid, ())
                            if r["anchor_type"] == "buhler-topic" and r["link_type"] == "thematic"
                            and r["anchor_id"] == aid and r["target_locus"] == locus]
                    if prefix != who or len(rows) != 1 or locus in cited:
                        raise ValueError(f"{error}: expected one typed link for {locus}")
                    cited.add(locus)
                    spot = (topic.get("spots") or {}).get(locus)
                    actual, line = sources[who].get(int(n) if n.isdecimal() else 0, (None, ""))
                    if actual != section or not spot or spot not in line:
                        raise ValueError(f"{error}: source drift at {ref}")
                if status in F12_COMPARISONS:
                    compared.add((aid, who))
    return compared


def exception_lines(exc):
    """Keep legacy pages byte-identical. New columns are explicitly curated."""
    for who in BASE_WITNESSES + F12_WITNESSES:
        if exc.get(who):
            label = TARGET_LABELS[who] if who in F12_WITNESSES else who
            yield f"- **{label}**: {exc[who]}"


def main():
    with open(TOPICS, encoding="utf-8") as fh:
        topics_doc = yaml.safe_load(fh)

    validate_anchors()

    by_anchor = defaultdict(list)
    for row in load_rows():
        by_anchor[row["anchor_id"]].append(row)

    compared = validate_f12(topics_doc["lessons"], by_anchor)
    print(f"F12: {len(compared)} compared topic/witness pairs (context and gaps excluded)")
    claim_lines = claims_line_index()

    def claim_link(hid):
        line = claim_lines.get(hid)
        return f"[{hid}]({CLAIMS_BLOB}#L{line})" if line else hid

    # Карта обратных ссылок (E3–E4): страница источника → темы уроков.
    # Дедуп по (подпись, фрагмент): у темы бывает несколько §-строк в одной главе,
    # и без дедупа список на странице источника повторяет тему по числу строк.
    backlinks = {"pages": defaultdict(list)}
    seen_backlinks = set()

    def add_backlink(page, label, spot):
        key = (page, label, spot)
        if key in seen_backlinks:
            return
        seen_backlinks.add(key)
        backlinks["pages"][page].append({"label": label, "spot": spot})

    out = []
    out.append("---")
    out.append('title: "Поурочный конкорданс Бюлера: урок × все источники"')
    out.append('sidebar_label: "Поурочный конкорданс Бюлера"')
    out.append("---")
    out.append("")
    out.append("# Поурочный конкорданс Бюлера: урок × все источники")
    out.append("")
    out.append("Для каждого урока [Бюлера-1923](https://gasyoun.github.io/SanskritGrammar/grammars/BuhlerLeitfaden_1923/Buhler_Unicode/)"
               " и каждой темы внутри него — соответствующий локус в остальных оцифрованных"
               " источниках сайта; план и решения D1–D16 + адденда перелинковки E1–E9: "
               "[docs/BUHLER_LESSON_CONCORDANCE_PLAN_2026/](https://github.com/gasyoun/SanskritGrammar/tree/main/docs/BUHLER_LESSON_CONCORDANCE_PLAN_2026)."
               " Гипотеза МГ об исключениях проверяется по каждой теме (блок «Исключения»);"
               " карта связей книг — [GrammarRelations](https://gasyoun.github.io/SanskritGrammar/grammars/GrammarRelations/grammar-relations-map).")
    out.append("")
    # H8849 D9 / Z9V (08-12-2026, phase 2 gated on the live Systema club
    # service, deployed 15-12-2026): the public site shows exactly the first
    # five lessons; lessons 6–48 are served by the club (resources/data/
    # grammar_concordance.json + lesson_first_guides.json). The curated
    # deep-dives for 6–48 (XVIII/XXX/XXXI) live in topics.yml and the private
    # export — they must not render here.
    public_lessons = ["I", "II", "III", "IV", "V"]
    n_all = 48
    landed = ", ".join(f"**{rn}**" for rn in public_lessons)
    out.append(f"*Публичные уроки ({len(public_lessons)} из {n_all}): {landed}."
               " Уроки 6–48 отдаёт клубный сервис в личном кабинете; полные материалы"
               " этих уроков не входят в публичную сборку (H8849 D9).*")
    out.append("")

    def render_tsv_lesson(rn):
        """Thematic section from the typed-link TSV for a not-yet-curated
        public lesson (the seed layer MG voted D2: урок+тема + лемма-слой)."""
        out.append(f"## Урок {rn}")
        out.append("")
        out.append(f"*Тематический слой поурочных связей"
                   f" ([typed_link_buhler_lessons.tsv](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/typed_link_buhler_lessons.tsv));"
                   f" углублённый разбор урока — по мере batch-минта (план D1–D16).*")
        out.append("")
        anchors_rn = {}
        for aid, rows in by_anchor.items():
            lesson_part = aid.split(":", 1)[1].split(".", 1)[0]
            if lesson_part == rn:
                anchors_rn[aid] = rows
        for aid, rows in sorted(anchors_rn.items()):
            topic_key = aid.split(".", 1)[1]
            for row in rows:
                prefix, _, tail = row["target_locus"].partition(":")
                page = locus_page(prefix, tail)
                if page:
                    add_backlink(page, f"урок {rn} — {topic_key}", topic_key)
            out.append(f"### {topic_key}")
            out.append("")
            out.append("| Источник | Локус | Тип связи | Уверенность | Строк-доказательств |")
            out.append("|---|---|---|---|---|")
            for row in rows:
                prefix, _, tail = row["target_locus"].partition(":")
                label = TARGET_LABELS.get(prefix, prefix)
                url, display = target_url(row["target_locus"])
                loc = f"[{display}]({url})" if url else display
                ev = row.get("evidence_count") or "—"
                out.append(f"| {label} | {loc} | {row['link_type']} | {row['confidence']} | {ev} |")
            out.append("")

    for rn in public_lessons:
        lesson = topics_doc["lessons"].get(rn)
        if lesson is None:
            render_tsv_lesson(rn)
            continue
        out.append(f"## Урок {rn} — {lesson['title']}")
        out.append("")
        out.append(f"*Локус текста:* {lesson['mdx']}")
        out.append("")
        # Маршрут чтения (F4, 02-12-2026): порядок для ученика, а не сетка вердиктов.
        # Локусы берутся из того же словаря, что и таблицы, поэтому маршрут не может
        # разойтись с ними; неразрешимый локус валит сборку, а не даёт мёртвую ссылку.
        route = lesson.get("route") or []
        if route:
            lesson_spots = {}
            for t in lesson["topics"]:
                lesson_spots.update(t.get("spots") or {})
            out.append("### Маршрут чтения")
            out.append("")
            out.append("*Порядок — для ученика: от школьного изложения к механизму и синтаксису. "
                       "Локусы те же, что в таблицах ниже.*")
            out.append("")
            for i, step in enumerate(route, 1):
                locus = step["locus"]
                prefix = locus.partition(":")[0]
                url, display = target_url(locus, step.get("spot") or lesson_spots.get(locus))
                if not url:
                    sys.exit(f"ROUTE-FAIL: урок {rn}, шаг {i}: локус {locus} не разрешается в ссылку")
                label = TARGET_LABELS.get(prefix, prefix)
                out.append(f"{i}. **[{label} · {display}]({url})** — {step['take']}")
            out.append("")
        gaps = lesson.get("gaps") or []
        if gaps:
            out.append("*Чего здесь нет (честные лакуны):* " + "; ".join(gaps))
            out.append("")
        # бэклинк со страницы самого Бюлера (E3); без точки — заголовок XLVII в mdx
        # без точки («# УРОК XLVII», mdx 7131), substring-спот бьёт оба варианта
        add_backlink("buhler", f"урок {rn} — конкорданс", f"УРОК {rn}")
        topic_list = [t["key"] for t in lesson["topics"]]
        for ti, topic in enumerate(lesson["topics"]):
            anchor_id = f"buhler-topic:{rn}.{topic['key']}"
            rows = by_anchor.get(anchor_id, [])
            for row in rows:
                prefix, _, tail = row["target_locus"].partition(":")
                page = locus_page(prefix, tail)
                if page:
                    add_backlink(page, f"урок {rn} — {topic['key']}", topic["title"][:60])
            out.append(f"### {topic['title']}")
            out.append("")
            out.append(f"*Бюлер:* {topic['buhler_locus']}")
            out.append("")
            out.append("*Темы урока (" + f"{ti + 1}/{len(topic_list)}):* "
                       + " · ".join(
                           (f"**{k}**" if k == topic["key"] else
                            f"[{k}]({frag(t['title'][:40])})")
                           for k, t in zip(topic_list, lesson["topics"])))
            out.append("")
            if rows:
                spots = topic.get("spots") or {}
                out.append("| Источник | Локус | Уверенность | Строк-доказательств |")
                out.append("|---|---|---|---|")
                for row in rows:
                    prefix, _, tail = row["target_locus"].partition(":")
                    label = TARGET_LABELS.get(prefix, prefix)
                    spot = spots.get(row["target_locus"])
                    url, display = target_url(row["target_locus"], spot)
                    loc = f"[{display}]({url})" if url else display
                    ev = row.get("evidence_count") or "—"
                    out.append(f"| {label} | {loc} | {row['confidence']} | {ev} |")
                out.append("")
            exc = topic.get("exceptions", {})
            if exc:
                out.append("**Исключения** (гипотеза: «у Бюлера много, у Зализняка-1978 нет, у Уитни всегда?»):"
                           f" **{exc.get('verdict', '—')}**")
                out.append("")
                out.extend(exception_lines(exc))
                out.append("")
                title = ("Отдельный реестр Уитни (4 свидетеля, H1242)"
                         if any(w in exc for w in F12_WITNESSES) else "Свидетели по теме (4-witness сетка)")
                out.append(f"*{title}:* [{os.path.basename(WITNESS_DOC)}]({WITNESS_DOC})")
                out.append("")
            if topic.get("lemmas"):
                out.append(f"*Лемма-слой (ряды — только у Зализняка; у Кочергиной класс при глаголе, МГ 02-10):* "
                           f"[crosswalk 1975↔2014↔2026]({CROSSWALK_CSV})")
                out.append("")
                out.append("| Корень | Глосса | З-1975 | З-1978 | crosswalk |")
                out.append("|---|---|---|---|---|")
                for lem in topic["lemmas"]:
                    out.append(f"| {lem['root']} | {lem['gloss']} | {lem['z1975']} | {lem['z1978']} | {lem['crosswalk']} |")
                out.append("")
            tc = topic.get("topic_claims") or []
            if tc:
                out.append("*HB-утверждения темы:* " + ", ".join(claim_link(c) for c in tc)
                           + f" (реестр — [{os.path.basename(CLAIMS)}]({CLAIMS_BLOB}))")
                out.append("")
            if topic.get("notes"):
                out.append(f"*Примечание:* {topic['notes']}")
                out.append("")
        reg = lesson.get("claims") or []
        if reg:
            cl = ", ".join(claim_link(c) for c in reg)
            out.append(f"*Регистр утверждений урока:* {cl}")
            out.append("")

    # Техническая плашка — в самый низ, серым и мельче (МГ, 02-10-2026: «в самый
    # вниз, всегда, серым и мельче кегль… они не настолько важны»).
    out.append("")
    out.append('<small style={{color: "var(--ifm-color-emphasis-600)"}}>Сгенерировано '
               '<a href="https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_lesson_concordance.py">'
               'scripts/build_lesson_concordance.py</a> из '
               '<a href="https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/topics.yml">topics.yml</a>'
               ' + <a href="https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/'
               'typed_link_buhler_lessons.tsv">typed_link_buhler_lessons.tsv</a> — не редактировать руками; '
               'перегенерация: <code>python3 scripts/build_lesson_concordance.py</code>. '
               'Ссылки локусов ведут на точное место источника с подсветкой (:~:text-фрагмент, '
               'Chrome/Firefox/Safari 18.2+).</small>')
    out.append("")

    page = "\n".join(out) + "\n"
    with open(os.path.join(OUT_DIR, "catalog.mdx"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)

    os.makedirs(os.path.dirname(BACKLINKS_JSON), exist_ok=True)
    with open(BACKLINKS_JSON, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"pages": dict(backlinks["pages"])}, fh, ensure_ascii=False, indent=2)

    # E12: build-валидация spot-фраз против локальных текстов источников.
    ok, external = 0, 0
    cache = {}
    for rn, lesson in topics_doc["lessons"].items():
        for topic in lesson["topics"]:
            for locus, phrase in (topic.get("spots") or {}).items():
                page = locus_page(*locus.partition(":")[::2])
                if page not in LOCAL_SOURCE_FILES:
                    external += 1
                    continue
                if page not in cache:
                    cache[page] = open(os.path.join(ROOT, LOCAL_SOURCE_FILES[page]),
                                       encoding="utf-8").read()
                if phrase not in cache[page]:
                    print(f"SPOT-FAIL: фраза не найдена в {LOCAL_SOURCE_FILES[page]}: «{phrase}» "
                          f"(локус {locus}, урок {rn})", file=sys.stderr)
                    sys.exit(1)
                ok += 1
    print(f"spots validated: {ok} local OK, {external} external (Wikisource/CSV — якоря заголовков/файл)")

    n_rows = sum(len(v) for v in by_anchor.values())
    print(f"LessonConcordance/catalog.mdx written: {len(topics_doc['lessons'])} lesson(s), {n_rows} link rows")
    print(f"src/lesson-backlinks.json written: {', '.join(sorted(backlinks['pages']))}")


if __name__ == "__main__":
    main()
