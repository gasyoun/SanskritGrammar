"""Rebuild the two read-only Bühler rule maps. No network; no source edits."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, urlsplit

import yaml
from build_claims import _SUTRA_RE, validate_sutra_citations


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "LessonConcordance" / "rule_links"
BASE = "2b9c30bd1e20e052ab1b32114b13cce58451c1ac"
MAP = "437edf6fc6463acc702fca8b5fd4fdd4b332049f"
F13 = "c78be883e6e6974435c86c5764c3b846a6f055b5"
BOOK = "BuhlerLeitfaden_1923/Buhler_Unicode.mdx"
CLAIMS = "BuhlerLeitfaden_1923/claims.yml"
STUDY = "data/panini_sutra_graph/study_order.tsv"
GRAPH = "data/panini_sutra_graph/graph.json"
SOURCES = "LessonConcordance/buhler_source_lines.json"
TSV = "LessonConcordance/typed_link_buhler_lessons.tsv"
LINK = "https://github.com/gasyoun/SanskritGrammar/blob/"
ROLES = {"support": "Опора", "parallel": "Параллель", "exception": "Оговорка", "audit": "Перепроверить"}
OVERLAY = {"HB-46", "HB-250"}


def check(ok, why):
    if not ok:
        raise ValueError(why)


@lru_cache(None)
def git_read(pin, path):
    # Git uses the explicitly pinned object, never a dirty working-tree witness.
    return subprocess.check_output(["git", "show", pin + ":" + path], cwd=ROOT).decode("utf-8")


def url(pin, path, first=None, last=None):
    u = LINK + pin + "/" + quote(path)
    if first:
        u += f"?plain=1#L{first}"
        if last and last != first:
            u += f"-L{last}"
    return u


def reg(text):
    rows = yaml.safe_load(text)["entries"]
    ids = {e["id"]: e for e in rows}
    # Pair structural line anchors with the parsed register, never infer one HB per line.
    marks = [(n, s.split()[-1]) for n, s in enumerate(text.split("\n"), 1)
             if re.fullmatch(r"  - id: HB-\d+", s)]
    check(len(rows) == len(ids) and [k for _, k in marks] == list(ids), "ambiguous HB anchors")
    positions = {}
    lines = text.split("\n")
    for start, hid in marks:
        end = next(n for n in range(start, len(lines)) if lines[n].startswith("    ref:"))
        check(not any("  - id: HB-" in t for t in lines[start:end]), hid)
        positions[hid] = (start, end + 1)
    return ids, positions


def panini(ref):
    """Canonical literal numbers only. A range start or ff. stays marked."""
    refs = {}
    for m in _SUTRA_RE.finditer(ref):
        num = ".".join(m.groups())
        tail = re.match(r"\s*(?:[-–]\d+|ff\.)", ref[m.end():])
        suffix = tail.group().strip() if tail else ""
        if not suffix or num not in refs:
            refs[num] = suffix
    return refs


def whitney(ref):
    """Literal § locators, retaining letter suffixes, lists, ranges and ff."""
    if "Whitney" not in ref:
        return []
    part = ref.split("Whitney", 1)[1]
    item = r"\d+(?:[a-e](?:\.\d+|-[a-e])?)?(?:-\d+)?(?:\s*ff\.?)?"
    return list(dict.fromkeys(x.strip() for match in re.finditer(
        r"§+\s*(" + item + r"(?:,\s*" + item + r")*)", part)
        for x in match[1].split(",")))


def order(s):
    return tuple(map(int, re.findall(r"\d+", s)))


def build(read, fixture):
    base, pos = reg(read(BASE, CLAIMS))
    claims, fpos = reg(read(F13, CLAIMS))
    check(base.keys() == claims.keys() and {k for k in base if base[k] != claims[k]} == OVERLAY,
          "review changes outside F13")
    for k in OVERLAY:
        changes = {f for f in base[k].keys() | claims[k].keys() if base[k].get(f) != claims[k].get(f)}
        check(changes <= {"ref", "sources", "falsifiable_as"}, f"unreviewed {k}: {changes}")
        pos[k] = fpos[k]

    def hb(k):
        pin = F13 if k in OVERLAY else BASE
        return f"[{k}]({url(pin, CLAIMS, *pos[k])})"

    @lru_cache(None)
    def lines(path):
        return read(BASE, path).split("\n")

    def at(path, a, b, marker):
        check(1 <= a <= b <= len(lines(path)), f"bad range {path}:{a}–{b}")
        check(marker and marker in "\n".join(lines(path)[a-1:b]), f"drift {path}:{a}, {marker}")
        return url(BASE, path, a, b)

    node = {n["ref"]: n["s"] for n in json.loads(read(BASE, GRAPH))["nodes"]}
    sutra = {}
    for n, row in enumerate(lines(STUDY)[1:], 2):
        if not row:
            continue
        _, _, num, text, _ = row.split("\t")
        check(num not in sutra and node.get(num) == text, f"graph/TSV mismatch at {num}")
        sutra[num] = url(BASE, STUDY, n)
    check(node.keys() == sutra.keys() and len(node) == 3983, "sūtra registry incomplete")
    validations = validate_sutra_citations(claims.values(), "BuhlerLeitfaden_1923", node)
    catalog = json.loads(read(MAP, SOURCES))
    check(catalog["revision"] == BASE, "wrong chapter map")
    books = defaultdict(list)
    for src in catalog["sources"]:
        books[src["book"]].append(src)
    lessons = books["buhler"][0]["lines"]
    by_lesson = {k: [] for k in lessons}
    for k, e in claims.items():
        lesson = e["loc"].split()[1]
        by_lesson[lesson].append(k)
    for ids in by_lesson.values():
        ids.sort(key=lambda k: (int(claims[k]["loc"].split()[-1]), order(k)))
    pilot = yaml.safe_load(fixture)
    rules = pilot["rules"]
    check(rules.keys() <= claims.keys(), "unknown HB in pilot")
    active = {claims[k]["loc"].split()[1] for k in rules}
    check(set(pilot["lessons"]) == active, "missing lesson in pilot")
    check(set(rules) == {k for name in active for k in by_lesson[name]}, "missing HB in pilot")
    check(len(claims) == 406 and len(lessons) == 48, "new census requires review")
    w = {}
    for book in books["whitney-sec"]:
        for sec, n in book["lines"].items():
            check(sec not in w, sec)
            w[sec] = (book["path"], at(book["path"], n, n, f"§{sec}**"))

    def wurl(n):
        if n in w:
            return w[n][1]
        ch = {"235": "III", "1053": "XIV"}[n]  # no exact section heading in local MDX
        return "https://en.wikisource.org/wiki/Sanskrit_Grammar_%28Whitney%29/Chapter_" + ch + "#" + n

    def wlink(label):
        start = re.match(r"\d+", label)[0]
        tail = re.search(r"-(\d+)$", label)
        if tail:
            return f"[§{start}]({wurl(start)})–[{tail[1]}]({wurl(tail[1])})"
        return f"[§{label}]({wurl(start)})"

    p = {k: panini(e["ref"]) for k, e in claims.items()}
    wh = {k: whitney(e["ref"]) for k, e in claims.items()}
    check(all(bool(wh[k]) == ("§" in e["ref"]) for k, e in claims.items()), "unparsed §")
    two_layer_lessons = set(pilot["two_layer_lessons"])
    check(two_layer_lessons <= active, "companion requirement for lesson outside pilot")
    targets = {}
    for code, (book, a, b, marker, caption) in pilot["witnesses"].items():
        if book == "whitney-sec":
            path = w[re.match(r"W(\d+)", code)[1]][0]
        else:
            (single,) = books[book]
            path = single["path"]
        targets[code] = (caption, at(path, a, b, marker))
    for code, (dest, caption) in pilot.get("external_witnesses", {}).items():
        u = urlsplit(dest)
        check((u.scheme, u.netloc) == ("https", "sa.wikisource.org")
              and u.path.startswith("/wiki/") and u.fragment.startswith(":~:text=")
              and code not in targets, f"unreviewed external witness: {code}")
        targets[code] = (caption, dest)
    extras = {}
    for hid, numbers in pilot["extra_sutras"].items():
        check(hid in rules and numbers and len(set(numbers)) == len(numbers)
              and set(numbers) <= node.keys() and not (set(numbers) & p[hid].keys()),
              f"bad editorial sūtra manifest: {hid}")
        extras[hid] = set(numbers)

    def witness(code, hid=None):
        if code in sutra:
            separate = "¹" if hid and code in extras.get(hid, ()) else ""
            return f"[{code}](https://sanskritdocuments.org/learning_tools/ashtadhyayi/vyakhya/{code[0]}/{code}.htm){separate}"
        title, dest = targets[code]
        return f"[{title}]({dest})"

    roles, reverse, sections, shifts = Counter(), defaultdict(list), [], Counter()
    used = set()
    for i, (name, begin) in enumerate(lessons.items()):
        if name not in active:
            continue
        limit = list(lessons.values())[i+1] if i+1 < len(lessons) else len(lines(BOOK)) + 1
        sections.extend([f"## {name}", ""])
        for k in sorted(by_lesson[name], key=lambda x: rules[x]["anchor"][0]):
            ent = rules[k]
            a, b, marker, label = ent["anchor"]
            check(begin <= a <= b < limit, f"wrong lesson {k}")
            source = at(BOOK, a, b, marker)
            shifts[a-int(claims[k]["loc"].split()[-1])] += 1
            suffix = " · F13" if k in OVERLAY else ""
            sections.extend([f"### {k}", "", f"**[{label}]({source})** · {hb(k)}{suffix}", ""])
            found = set()
            for role, ids, note in ent["links"]:
                check(note and ids and role in ROLES, k)
                for code in ids:
                    check(code not in found, f"duplicate {k} → {code}")
                    found.add(code)
                    used.add(code)
                    roles[role] += 1
                    separate = "¹" if code in extras.get(k, ()) else ""
                    reverse[code].append(f"[{name} · {k}](#{k.lower()}){separate} ({ROLES[role].lower()})")
                sections.append(f"- **{ROLES[role]}:** " + ", ".join(witness(code, k) for code in ids) + ". " + note)
            check((found & node.keys()) == (set(p[k]) | extras.get(k, set())), k + " sutra scope")
            if name in two_layer_lessons:
                check(found & targets.keys() and found & node.keys(), k + " lacks one of the two kinds of witnesses")
            for label in wh[k]:
                number = re.match(r"\d+", label)[0]
                check(any(re.fullmatch("W" + number + "[a-z]?", t) for t in found), k + " " + label)
            sections.extend(["", f"[К уроку](#{name.lower()}) · [Обратно от источника](#назад)", ""])
    check(used - node.keys() == targets.keys(), "orphan target")
    check(dict(shifts) == pilot["location_offsets"], f"location drift: {shifts}")

    def href(key):
        return f"[{key}](#{key.lower()})"

    overview = " · ".join(href(lesson) for lesson in lessons if lesson in active)
    nums = sorted(used & node.keys(), key=order)
    shift_text = ", ".join(f"{d:+d}: {n}" for d, n in sorted(shifts.items()))
    head = [
        "# Бюлер. От правила к источнику и обратно", "",
        overview + " · [Сутра или параграф → правило](#назад) · [Реестр 48 уроков](INVENTORY.md)", "",
        "Как читать: нажмите на вопрос, чтобы открыть точное место учебника, или на HB для записи проверки. "
        "У каждого источника указано, какую часть утверждения с ним можно сопоставлять. "
        "Обратный указатель возвращает к разбору, не просто к началу урока.", "",
        "Для XVIII и XXXIV: [ступень в каузативе](#hb-142), [два падежа исполнителя](#hb-144), "
        "[pathin после отрицания](#hb-269), [pañcagavam и pañcaguḥ](#hb-270), "
        "[конечные основы bahuvrīhi](#hb-275).", "",
        "Для XXX–XXXII: [почему caturthī](#hb-46), [откуда prathame](#hb-250), "
        "[два способа счёта](#hb-251), [падежи при сравнении](#hb-257). "
        "Редакторские пометы: [§227](#hb-237), [-tavya](#hb-241), [два корня](#hb-404), "
        "[√dṛ или √dṛś](#hb-405), [n или ṇ](#hb-406).", "",
        f"Записей HB: {len(rules)}. Переходов: {sum(roles.values())}. Разметка: "
        + ", ".join(f"{ROLES[r].lower()} {roles[r]}" for r in ROLES) + ". "
        "Опора касается указанного условия. Параллель сопоставляет материал. Оговорка ограничивает вывод. "
        "«Перепроверить» отмечает расхождение с обоснованием в реестре, не подменяя его вердикт.", "",
        "Сутры: сопоставлены номера и текст локального корпуса и просмотрены страницы комментариев. "
        "В ссылках на Sanskrit Documents ориентиром служат номер страницы и текст комментария: "
        "цифры при выписанной сутре местами расходятся. "
        f"Сдвиг первой строки относительно loc (строк: число HB): {shift_text}. У HB-404–406 смещения нет. "
        "Позиции сверены по тексту, общий сдвиг не применялся.", "",
        "Надстрочная метка ¹ обозначает сутру, проверенную отдельно и отсутствующую как буквальный номер в ref. "
        "Это включает 7.2.38 (конец записанного диапазона) и 8.4.2 (проверка условия для n). "
        "Диапазоны не раскрываются целиком. В XXXII в ref нет номера сутры, поэтому такой переход не добавлялся. "
        "Это навигация по цифровым изданиям, не сверка с типографским экземпляром и не приёмка H8816.", "",
        "| Урок | Записи HB | Связи | Пары HB × сутра | Из них ¹ |",
        "|---|---:|---:|---:|---:|",
        *[f"| [{lesson}](#{lesson.lower()}) | {len(by_lesson[lesson])} | "
          f"{sum(len(ids) for k in by_lesson[lesson] for _, ids, _ in rules[k]['links'])} | "
          f"{sum(len(p[k]) + len(extras.get(k, ())) for k in by_lesson[lesson])} | "
          f"{sum(len(extras.get(k, ())) for k in by_lesson[lesson])} |"
          for lesson in lessons if lesson in active],
        "",
    ]
    tail = ["## Назад", "", "### Сутры Панини", "", "Сутра и комментарий · местный корпус | Назад к разбору", "---|---"]
    for code in nums:
        tail.append(f"{witness(code)} · [корпус]({sutra[code]}) | " + "; ".join(reverse[code]))
    tail.extend(["", "### Грамматики и примеры", "", "Свидетель | Назад к разбору", "---|---"])
    for code in targets:
        tail.append(f"{witness(code)} | " + "; ".join(reverse[code]))
    tail += ["", "### Воспроизведение", "",
             "Из корня репозитория: python scripts/build_buhler_rule_links.py --check. "
             "Нужны PyYAML и локальные Git-объекты из [реестра](INVENTORY.md#снимки). "
             "Ключ --write пересобирает только эти два указателя. Редакторские связи: [pilot.yml](pilot.yml).", ""]

    # Headword inventory only. A title, even a well-formed citation, is not a verdict.
    pairs = [(k, n, suffix) for k, loc in p.items() for n, suffix in loc.items()]
    explicit = {k for k, ns in p.items() if ns}
    closed = sum(bool(s) and "ff" not in s for _, _, s in pairs)
    opened = sum("ff" in s for _, _, s in pairs)
    n_lessons = sum(any(k in explicit for k in ids) for ids in by_lesson.values())
    wnamed = {k for k, e in claims.items() if "Whitney" in e["ref"]}
    wlocated = {k for k in wnamed if wh[k]}
    context = {k for k, e in claims.items() if k not in explicit and "Pāṇin" in e["ref"]}
    others = {k for k,e in claims.items() if k not in explicit and
              any(_SUTRA_RE.search(e.get(field) or "") for field in ("number", "note"))}
    tags = Counter(x for e in claims.values() for x in e["sources"])
    thematic = Counter()
    for row in read(MAP, TSV).split("\n")[1:]:
        if row:
            cells = row.split("\t")
            check(cells[4] == "thematic", "review non-thematic source")
            thematic[cells[3].split(":")[0]] += 1
    summary = [
        "# Бюлер. Инвентаризация адресов ref по 48 урокам", "",
        "[Проверенные разборы](README.md) · [Сутры → HB](#панини) · [Уитни → HB](#уитни) · [Снимки](#снимки)", "",
        f"{len(claims)} записей HB, из них {sum(e['kind'] == 'rule' for e in claims.values())} с типом rule. "
        "Показаны все типы утверждений. HB ведёт к исходному ref. Ссылки ниже находят адреса, "
        "а не устанавливают истинность и не означают авторского одобрения каждой ссылки. "
        "Сутры, добавленные редактором в проверенные разборы, в этот подсчёт не входят.", "",
        f"- Панини. В базовом реестре уникальных пар HB × явно напечатанный номер: {sum(len(panini(e['ref'])) for e in base.values())}. "
        f"С учётом F13: {len(pairs)} пар ({len(explicit)} HB, различных сутр: {len({n for _,n,_ in pairs})}, уроков: {n_lessons}). "
        f"Из них точечных пар {len(pairs)-closed-opened}, начал диапазонов {closed}, открытых «и далее» {opened}. "
        "Краткий хвост диапазона не разворачивается. Повтор того же номера внутри HB учитывается один раз.",
        f"- Без номера сутры в ref: {len(claims)-len(explicit)}. В том числе {len(context)} упоминания традиции без номера "
        f"и {len(others)} HB с номером только в number или note (категории пересекаются). "
        f"Поле sources называет Панини у {tags['panini']} HB. Результат штатного валидатора: {validations} "
        "(сумма вхождений в трёх полях, с повторами). Это не число отдельных ссылок.",
        f"- Уитни: {len(wlocated)} HB с §, включая диапазоны, ff. и приблизительные указания; "
        f"{len(wnamed-wlocated)} с названием без §, {len(claims)-len(wnamed)} без имени в ref. "
        f"Уникальных пар HB × § или диапазон: {sum(map(len,wh.values()))}. В sources стоит whitney у {tags['whitney']} HB. "
        "При диапазоне доступны обе крайние метки, для подпункта открывается его §. "
        "§235 и §1053 отсутствуют как метки в местном MDX, даны переходы к самим § на Wikisource.",
        "- В ref нет адресов параграфов Зализняка, Кочергиной, Апте или Кнауэра. "
        "Обозначения OCH/HK, названия скриптов, упоминания Спейера и таблица классов корней не заменяют §. "
        "Нужна проверка по тексту, как в пилоте.", "",
        f"Строк в независимой таблице тем: {sum(thematic.values())}. Все помечены thematic. "
        "Эти адреса относятся к теме, не ко всем HB в ней:", "",
        "Код источника | Строк на уровне темы", "---|---:",
        *[f"{tag} | {n}" for tag, n in thematic.items()], "",
        "## Уроки", "",
        "Урок | HB | С номером сутры | С § Уитни | Без обоих адресов", "---|---:|---:|---:|---:",
    ]
    for name, ids in by_lesson.items():
        summary.append(f"{href(name)} | {len(ids)} | {len(explicit.intersection(ids))} | "
                       f"{len(wlocated.intersection(ids))} | {len(set(ids) - explicit - wlocated)}")
    rx, rw = defaultdict(list), defaultdict(list)
    for name, ids in by_lesson.items():
        summary.extend(["", f"## {name}", "",
                        f"[Начало урока]({url(BASE, BOOK, lessons[name])}) · [К сводке](#уроки)", "",
                        "Утверждение | Номера Панини | Адреса Уитни | Разбор", "---|---|---|---"])
        for k in ids:
            pcell = []
            for num, suffix in p[k].items():
                pcell.append(f"[{num}]({sutra[num]})" + suffix)
                rx[num].append((name, k))
            wcell = []
            for loc in wh[k]:
                wcell.append(wlink(loc))
                rw[loc].append((name, k))
            if "territory" in claims[k]["ref"] and wh[k]:
                wcell.append("(тематически)")
            pval = ", ".join(pcell) or ("традиция" if k in context else "·")
            wval = ", ".join(wcell) or ("без §" if k in wnamed else "·")
            pilot_link = f"[К правилу](README.md#{k.lower()})" if k in rules else "·"
            summary.append(f'<a name="ref-{k.lower()}"></a>{hb(k)} | {pval} | {wval} | {pilot_link}')

    def back(entries):
        return ", ".join(f"[{name} · {hid}](#ref-{hid.lower()})" for name, hid in entries)

    summary.extend(["", "## Панини", "", "Явный номер, в том числе начало диапазона | Запись с ref", "---|---"])
    for n in sorted(rx, key=order):
        summary.append(f"[{n}]({sutra[n]}) | {back(rx[n])}")
    summary.extend(["", "## Уитни", "", "Параграф или диапазон как в ref | Запись с ref", "---|---"])
    for n in sorted(rw, key=order):
        summary.append(f"{wlink(n)} | {back(rw[n])}")
    summary.extend(["", "## Снимки", "",
                    f"- [Базовый реестр]({url(BASE, CLAIMS)}) и [уроки]({url(BASE, BOOK)}).",
                    f"- [Независимый F13]({url(F13, CLAIMS)}): только HB-46 и HB-250.",
                    f"- [Карта адресов]({url(MAP, SOURCES)}) и [темы]({url(MAP, TSV)}).",
                    f"- [Граф]({url(BASE, GRAPH)}), [текст сутр]({url(BASE, STUDY)}), "
                    f"[валидатор ссылок]({url(BASE, 'scripts/build_claims.py', 87, 121)}).", ""])
    result = {"README.md": "\n".join(head + sections + tail), "INVENTORY.md": "\n".join(summary)}
    for path, doc in result.items():
        local = re.findall(r'\]\(([^):]*?)#([^)]*)\)', doc)
        for filename, fragment in local:
            target = result[filename or path]
            check(f'name="{fragment}"' in target or
                  re.search(r"^#+ " + re.escape(fragment) + "$", target, re.I | re.M),
                  f"{path}: missing {filename}#{fragment}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--write", action="store_true")
    modes.add_argument("--check", action="store_true")
    args = parser.parse_args()
    docs = build(git_read, (OUT / "pilot.yml").read_text(encoding="utf-8"))
    for name, text in docs.items():
        if args.write:
            (OUT / name).write_bytes(text.encode("utf-8"))
        else:
            check((OUT / name).read_bytes() == text.encode("utf-8"), name + " needs regeneration")
        print("OK", name)


if __name__ == "__main__":
    main()
