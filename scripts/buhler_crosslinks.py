"""Permanent source links for the GitHub reader, independent of the site access tier.

The snapshot contains locations only, never passages or judgments. Refresh with
python scripts/buhler_crosslinks.py FULL_COMMIT > LessonConcordance/buhler_source_lines.json
then rebuild the Russian concordance. No network or working-tree line guesses.
"""
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "LessonConcordance" / "buhler_source_lines.json"
BOOK = "BuhlerLeitfaden_1923/Buhler_Unicode.mdx"
INDEX = "BOOK_TO_BUHLER.md"
BLOB = "https://github.com/gasyoun/SanskritGrammar/blob/"
# Section spans actually present on English Wikisource, not inferred from interpolation.
WHITNEY_GAPS = {"136": "III", "218": "III", "235": "III", "339": "V",
                "465": "V", "946": "XII", "1053": "XIV"}
PATTERNS = {
    "buhler": r"^## УРОК ([IVXL]+)\.",
    "kochergina-lesson": r"^## Занятие ([IVXL]+)\.",
    "knauer-fraza": r"^#{1,3} Nr\. (\d+)\b",
    "zalizniak-1978-sec": r'^(?:<span id="s(\d+)"|#{1,6} § \d+.*\{#s(\d+)\})',
    "apte": r"^\*\*§\s*(\d+)\b",
    "whitney-sec": r"^\[\*\*§(\d+)\*\*\]",
    "frish": r"^<L>[^<]+<pc>0*(\d+)\b",
}


def scan(prefix, lines):
    """Index headings, never a stray reference to another paragraph in prose."""
    pattern = re.compile(PATTERNS[prefix])
    found = {}
    for number, line in enumerate(lines, 1):
        match = pattern.match(line)
        if not match:
            continue
        key = next(x for x in match.groups() if x)
        if prefix == "knauer-fraza":
            key = "Nr." + key
        elif prefix == "frish":
            key = "pc-" + key  # first entry on this dictionary page
        if key in found and prefix != "frish":
            raise ValueError(f"ambiguous heading: {prefix}:{key}")
        found.setdefault(key, number)
    return found


def build_snapshot(revision, read, chapters):
    from build_lesson_concordance import ANCHOR_REGISTRIES
    from ru_concordance_data import ANCHOR_FILES

    sources = []

    def add(prefix, path, markers):
        if not markers:
            raise ValueError(f"no headings found in {path}")
        sources.append({"book": prefix, "path": path, "lines": markers})

    add("buhler", BOOK, scan("buhler", read(BOOK)))
    for prefix in ("kochergina-lesson", "knauer-fraza", "zalizniak-1978-sec", "apte", "frish"):
        path = ANCHOR_FILES[prefix][0]
        add(prefix, path, scan(prefix, read(path)))
    for path in sorted(chapters):
        add("whitney-sec", path, scan("whitney-sec", read(path)))
    for prefix, cfg in sorted(ANCHOR_REGISTRIES.items()):
        lines = read(cfg["mdx"])
        found = {}
        for row in read(cfg["tsv"]):
            fields = row.split("\t")
            if len(fields) < 3 or not fields[1].isdigit():
                continue
            name, number, phrase = fields[:3]
            if phrase and phrase in lines[int(number) - 1]:
                found[name] = int(number)
        add(prefix, cfg["mdx"], found)
    rows = read("LessonConcordance/typed_link_buhler_lessons.tsv")
    slugs = {s.split("\t")[3].split(":")[1] for s in rows if "\tsangram-article:" in s}
    for slug in sorted(slugs):
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError(slug)
        path = f"sangram/articles/{slug}/index.mdx"
        start = next(i for i, line in enumerate(read(path), 1) if line.startswith("# "))
        add("sangram-article", path, {slug: start})
    # The two broad targets denote a chapter and a whole data table, not a §.
    for prefix, key, path, title in (
        ("dhatu", "glava7-ukazatel-zaliznyaka", "GasunsDhatu_2014/07_glava7_ukazatel-zaliznyaka.mdx", "# Глава 7."),
        ("talmud", "morphoclass-crosswalk-1975-2014-2026",
         "TolchelnikovTalmud_2026/data/morphoclass_crosswalk_1975_2014_2026.csv", "whitney_no,root,"),
    ):
        start = next(i for i, line in enumerate(read(path), 1) if line.startswith(title))
        add(prefix, path, {key: start})
    return {"revision": revision, "sources": sources}


def git_snapshot(revision):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("expected full commit SHA")

    def git(*args):
        raw = subprocess.check_output(["git", *args], cwd=ROOT)
        return raw.decode("utf-8").split("\n")

    chapters = git("ls-tree", "-r", "--name-only", revision, "--", "WhitneyGrammar_1889/")
    chapters = [p for p in chapters if re.fullmatch(r"WhitneyGrammar_1889/(?:0[1-9]|1[0-8])_[^/]+\.mdx", p)]
    if len(chapters) != 18:
        raise ValueError("expected 18 Whitney chapters")
    return build_snapshot(revision, lambda p: git("show", f"{revision}:{p}"), chapters)


@lru_cache(maxsize=1)
def source_lines():
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    lookup = {}
    for source in snapshot["sources"]:
        for name, line in source["lines"].items():
            key = f"{source['book']}:{name}"
            if key in lookup:
                raise ValueError(f"duplicate source: {key}")
            lookup[key] = (source["path"], line)
    return snapshot["revision"], lookup


def resolve(locus):
    """Return a stable URL and any missing numbered headings within the range."""
    revision, lookup = source_lines()
    match = re.fullmatch(r"(whitney-sec|zalizniak-1978-sec):(\d+)-(\d+)", locus)
    if match:
        prefix, first, last = match.groups()
        if not 0 < int(first) <= int(last) <= 9999:
            return None, []
        keys = [f"{prefix}:{i}" for i in range(int(first), int(last) + 1)]
    else:
        keys = [locus]
    hits = [lookup[k] for k in keys if k in lookup]
    missing = [k.partition(":")[2] for k in keys if k not in lookup]
    if not hits or len({path for path, _ in hits}) != 1:
        return None, missing
    path, start = hits[0]
    if locus.startswith("frish:pc-"):
        # GitHub suppresses the preview of the 2.3 MB file. Open the dictionary
        # itself at its first entry for this printed page, not the reader.
        page = locus.split("-")[-1].zfill(3)
        marker = quote(f"<pc>{page}<k1>")
        return (f"https://raw.githubusercontent.com/gasyoun/SanskritGrammar/"
                f"{revision}/{quote(path)}#:~:text={marker}"), []
    end = hits[-1][1]
    if start < 1 or end < start:
        return None, missing
    suffix = f"-L{end}" if end > start else ""
    return f"{BLOB}{revision}/{quote(path)}?plain=1#L{start}{suffix}", missing


def source_link(locus, *, status=None, label=None):
    title = label or f"`{locus}`"
    url, missing = resolve(locus)
    if status == "BROKEN" or url is None:
        return f"{title} (нет проверенной ссылки)"
    note = ""
    if missing:
        gaps = []
        for number in missing:
            chapter = WHITNEY_GAPS.get(number) if locus.startswith("whitney-sec:") else None
            if chapter:
                section = ("https://en.wikisource.org/wiki/Sanskrit_Grammar_%28Whitney%29/"
                           f"Chapter_{chapter}#{number}")
                gaps.append(f"[§{number} на Wikisource]({section})")
            else:
                gaps.append("§" + number)
        note = " (в MDX нет метки: " + ", ".join(gaps) + ")"
    elif locus.startswith("dhatu:"):
        note = " (глава целиком)"
    elif locus.startswith("talmud:"):
        note = " (таблица целиком)"
    return f"[{title}]({url}){note}"


def anchor(locus):
    return "xref-" + re.sub(r"[^a-z0-9-]", "-", locus.lower())


def lesson_link(lesson, locus=None):
    suffix = "#" + anchor(locus) if locus else ""
    return f"[{lesson}](RU_CONCORDANCE_{lesson}.md{suffix})"


def reverse_index_md(reverse, lessons):
    """Complete (unclipped) return routes, one entry per book locator."""
    from build_lesson_concordance import TARGET_LABELS

    _, lookup = source_lines()
    order = sorted(lessons, key=lambda n: lookup.get("buhler:" + n, ("", 999999))[1])
    out = [
        "# От книги к урокам Бюлера", "",
        "Уроки: " + " · ".join(lesson_link(n) for n in order), "",
        "Нажмите на локус, чтобы открыть источник. Номер урока ведёт к первому упоминанию "
        "этого локуса в таблицах урока. Если в диапазоне нет отдельной метки параграфа, "
        "отмечены только доступные строки. У Фриша `pc` означает страницу словаря, не читанки. "
        "Если браузер не выделил текст, найдите метку страницы, например `<pc>034`.", "",
        "У Зализняка (1975 и 2004) имена локусов редакционные, не авторские номера §. "
        "Наличие ссылки не меняет статуса проверки или уверенности.", "",
        "Собрано `scripts/build_russian_concordance.py` из "
        "[реестра связей](../typed_link_buhler_lessons.tsv).", "",
    ]
    for prefix in sorted({key.split(":")[0] for key in reverse}):
        out.extend([f"## {TARGET_LABELS.get(prefix, prefix)}", "", "| Источник | Уроки |", "|---|---|"])
        group = (k for k in reverse if k.startswith(prefix + ":"))
        for locus in sorted(group, key=lambda k: re.sub(r"\d+", lambda m: m[0].zfill(5), k)):
            links = ", ".join(lesson_link(n, locus) for n in order if n in reverse[locus])
            out.append(f'| <a name="{anchor(locus)}"></a>{source_link(locus)} | {links} |')
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    data = git_snapshot(sys.argv[1])
    print(json.dumps(data, ensure_ascii=False, indent=2))
