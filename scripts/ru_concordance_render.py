"""Report rendering for the Russian-first concordance (H8816)."""
import os
import re

from build_lesson_concordance import TARGET_LABELS
from buhler_crosslinks import INDEX, anchor, lesson_link, source_link

from ru_concordance_data import ABSENT_RU, REPO_STATE_MARKS, UNWIRED_RU

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ROMAN = {c: i for i, c in enumerate("IVXLCDM")}


def roman_value(s):
    total, prev = 0, 0
    for ch in reversed(s):
        v = ROMAN.get(ch, 0)
        total += -v if v < prev else v
        prev = max(prev, v)
    return total


def sort_lessons(lessons):
    return sorted(lessons, key=roman_value)


def fmt_lessons(lessons, locus, limit=6):
    ordered = sort_lessons(lessons)
    shown = ", ".join(lesson_link(n, locus) for n in ordered[:limit])
    if len(ordered) > limit:
        shown += f" … [(+{len(ordered) - limit})]({INDEX}#{anchor(locus)})"
    return shown


def linked_witness(row, seen):
    """The reverse index returns to the first occurrence in this lesson."""
    locus = row["locus"]
    link = source_link(locus, status=row["status"])
    if locus in seen:
        return link
    seen.add(locus)
    return f'<a name="{anchor(locus)}"></a>{link}'


def navigation(lesson):
    book = source_link("buhler:" + lesson, label=f"Бюлер, урок {lesson}")
    return (f"{book} · [Доказательная часть](RU_CONCORDANCE_{lesson}_EVIDENCE.md) · "
            f"[От книги к урокам]({INDEX})")


def clip(text, n, pointer="topics.yml"):
    """Отчёты держат потолок токен-гейта: длинная проза цитируется до n символов,
    полный текст остаётся в topics.yml (ссылка в шапке)."""
    text = (text or "").strip()
    if len(text) <= n:
        return text
    return text[:n].rstrip() + f" … *(полностью — {pointer})*"


def fmt_status(status):
    return {"WIRED": "✅ wired", "EXTERNAL": "🔗 external", "BROKEN": "🛑 broken", "UNKNOWN": "⚠️ unknown"}.get(
        status, status
    )


def render_lesson(d, ru_reverse):
    L = d["lesson"]
    seen = set()
    out = []
    out2 = []
    a = out.append
    a(f"# Русско-первый конкорданс Бюлера — урок {L}")
    a("")
    a("_Created: 06-12-2026 · Last updated: 06-12-2026_")
    a("")
    a(
        "Сгенерировано [`scripts/build_russian_concordance.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/build_russian_concordance.py) "
        "из [`topics.yml`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/topics.yml) + "
        "[`typed_link_buhler_lessons.tsv`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/typed_link_buhler_lessons.tsv) + "
        "`matches.json` / `sentences.json` / `buhler_provenance.csv` / `corpus_layer.tsv`. **Не править руками.**"
    )
    a("")
    a(navigation(L))
    a("")
    a("Ссылки открывают строки источника. Статус отражает исходную проверку, "
      "а не наличие ссылки. У Фриша `pc` означает страницу словаря. "
      "Если переход не сработал, найдите в тексте метку страницы, например `<pc>034`.")
    a("")
    a(f"**Локус урока:** {d['mdx_locus']}  ")
    a(f"**Тем:** {d['topic_count']} · **лемм в лемма-слое:** {d['lemma_count']} · "
      f"**утверждений:** {', '.join(d['claims']) if d['claims'] else '—'}")
    a("")
    a(f"**О уроке:** {d['title']}.")
    a("")

    # 1. Правила — русский слой первым
    a("## 1. Правила: русские свидетели первыми")
    a("")
    a(
        "Порядок здесь — **читательский**, не доказательный: русский свидетель идёт первым потому, "
        "что студент может его открыть, а не потому, что он сильнее. Сила свидетеля отчитывается "
        "по [`COMPARISON_METHOD.md`](https://github.com/gasyoun/SanskritGrammar/blob/main/LessonConcordance/COMPARISON_METHOD.md) "
        "§ 2 (уровни 1–4) отдельно."
    )
    a("")
    if not any(t["ru"] or t["ext"] for t in d["rule_inventory"]):
        a("_В реестре пока нет связей для этого урока._")
        a("")
    for i, t in enumerate(d["rule_inventory"], 1):
        a(f"### 1.{i}. {t['key']} — {clip(t['title'], 130)}")
        a("")
        a(f"**Локус Бюлера:** {clip(t['buhler_locus'], 240)}  ")
        a(f"**Вердикт по гипотезе об исключениях:** {t['verdict'] or '—'}")
        a("")
        if t["ru"]:
            a("| Русский свидетель | Локус | Статус | Уверенность | Обратные уроки | Фраза-утверждение |")
            a("|---|---|---|---|---|---|")
            for r in t["ru"]:
                a(
                    f"| {r['label']} | {linked_witness(r, seen)} | {fmt_status(r['status'])} | {r['confidence']} | "
                    f"{fmt_lessons(r['lessons'], r['locus']) or '—'} | {r['spot'] or '—'} |"
                )
        else:
            a("_Русских свидетелей по теме в конкордансе нет._")
        a("")
        if t["deltas"]:
            a("**Что добавляет русский свидетель (цитаты из topics.yml):**")
            a("")
            for label, txt in t["deltas"]:
                a(f"- **{label}.** {clip(txt, 200)}")
            a("")
        if t["ext"]:
            a("| Нерусский / внешний свидетель | Локус | Статус | Уверенность |")
            a("|---|---|---|---|")
            for r in t["ext"]:
                a(f"| {r['label']} | {linked_witness(r, seen)} | {fmt_status(r['status'])} | {r['confidence']} |")
            a("")
        if t["notes"]:
            a(f"_Заметка:_ {clip(t['notes'], 200)}")
            a("")

    # 2. Неподключённые русские свидетели
    a("## 2. Русские свидетели без конвенции локуса (честные пробелы)")
    a("")
    a("| Свидетель | Что даст уроку | Цена подключения |")
    a("|---|---|---|")
    for slug, label, path, gain, cost in UNWIRED_RU:
        mark = REPO_STATE_MARKS.get(slug)
        if not mark:
            mark = "текст в репо ✅" if os.path.exists(os.path.join(ROOT, path)) else "текста в репо нет"
        a(f"| {label} (`{slug}`, {mark}) | {gain} | {cost} |")
    a("")
    for slug, label, why, cost in ABSENT_RU:
        a(f"- **{label}** (`{slug}`) — {why}; {cost}.")
    a("")
    a("Эти строки **не** попадают в TSV: Type-D требует разрешимого `target_locus`, а придуманный "
      "локус дороже его отсутствия (правило нулевого уровня, `COMPARISON_METHOD.md` § 1).")
    a("")

    evidence = out2
    a = evidence.append
    a(f"# Русско-первый конкорданс Бюлера — урок {L}: доказательная часть")
    a("")
    a("_Created: 06-12-2026 · Last updated: 06-12-2026_")
    a("")
    a(
        "Вторая половина отчёта: нерусский аппарат, оба направления упражнений, покрытие и цена. "
        f"Читательская часть — [урок {L}](RU_CONCORDANCE_{L}.md). [От книги к урокам]({INDEX})."
    )
    a("")
    # 3. Внешний слой
    a("## 3. Нерусский слой: Уитни, синтаксисы, Пāṇini, DCS, учебные параллели")
    a("")
    a("| Свидетель | Локусы урока |")
    a("|---|---|")
    for prefix, loci in sorted(d["ext_loci"].items()):
        label = TARGET_LABELS.get(prefix, prefix)
        a(f"| {label} | {', '.join(source_link(x) for x in sorted(set(loci)))} |")
    a("")
    a(
        "**Пāṇini.** В конкордансе урок не несёт `panini-sutra:`-строк: сутры цитируются внутри "
        "заметок к темам, а не как локусы. Прецедент — `HB-245` (Pāṇini 7.3.52 `cajoḥ ku ghiṇṇyatoḥ`); "
        "конвенция `panini-sutra:a.p.n` предложена в методике, но строк ещё нет."
    )
    a("")
    a(
        "**DCS.** Корпусная сторона урока — "
        + (f"{len(d['corpus_layer'])} строк `corpus_layer.tsv`" if d["corpus_layer"] else "строк `corpus_layer.tsv` нет (записано честно)")
        + "; см. § 5."
    )
    a("")

    # 4. Упражнения — оба направления
    a("## 4. Упражнения — оба направления")
    a("")
    a(f"**Деванагарских строк урока в корпусе:** {d['sentences']} "
      f"({', '.join(d['sentence_ids'][:3])}{' …' if d['sentences'] > 3 else ''}).")
    a("")
    if d["matches_per_book"]:
        a("### 4.1. Прямое: строка Бюлера → свидетель")
        a("")
        a("| Свидетель | Дословно (уровень 1) | С расхождением (уровень 2–3) |")
        a("|---|---|---|")
        for book, c in sorted(d["matches_per_book"].items()):
            a(f"| {book} | {c['exact']} | {c['fuzzy']} |")
        a("")
        a("| Строка Бюлера | Свидетель | Score |")
        a("|---|---|---|")
        for m in d["match_rows"]:
            a(f"| `{m['buhler']}` | `{m['witness']}` | {m['score']} |")
        a("")
    else:
        a("_Совпадений в `matches.json` нет._")
        a("")
    a("### 4.2. Обратное: свидетель → уроки (русский поурочный указатель)")
    a("")
    universal = {loc for loc, lessons in ru_reverse.items() if len(lessons) >= 24}
    relevant = {loc: ls for loc, ls in ru_reverse.items() if L in ls and loc not in universal}
    shared = sorted(
        ((loc, ls) for loc, ls in ru_reverse.items() if loc not in universal and loc not in relevant),
        key=lambda kv: -len(kv[1]),
    )[:8]
    a("| Русский локус | Уроки Бюлера, которые на него ссылаются | Этот урок? |")
    a("|---|---|---|")
    for locus, lessons in sorted(relevant.items()):
        a(f"| {source_link(locus)} | {fmt_lessons(lessons, locus)} | ✅ |")
    for locus, lessons in shared:
        a(f"| {source_link(locus)} | {fmt_lessons(lessons, locus)} | — |")
    a("")
    if universal:
        a(
            "Универсальные русские индексы (стоят почти на всех уроках, как обратный указатель "
            "бесполезны): " + ", ".join(source_link(loc) for loc in sorted(universal)) + ". "
            f"[Полный обратный индекс]({INDEX})."
        )
        a("")
    a("### 4.3. Кластеры переиспользования (из topics.yml)")
    a("")
    for c in d["reuse_clusters"] or ["—"]:
        a(f"- {clip(c, 360)}")
    a("")

    # 5. Покрытие и цена
    a("## 5. Покрытие и цена")
    a("")
    wired = sum(1 for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "WIRED")
    external = sum(1 for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "EXTERNAL")
    broken = sum(1 for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "BROKEN")
    total = sum(len(t["ru"]) + len(t["ext"]) for t in d["rule_inventory"])
    a("### 5.1. Измерено (пересчитывается этим скриптом)")
    a("")
    a("| Величина | Значение |")
    a("|---|---|")
    a(f"| Строк-локусов урока | {total} |")
    a(f"| Из них `WIRED` (якорь резолвится в файле репо) | {wired} |")
    a(f"| Из них `EXTERNAL` (страница вне репо) | {external} |")
    a(f"| Из них `BROKEN` (якорь не резолвится) | {broken} |")
    a(f"| Русских локусов | {sum(len(t['ru']) for t in d['rule_inventory'])} |")
    a(f"| Тем | {d['topic_count']} |")
    a(f"| Лемм в лемма-слое | {d['lemma_count']} |")
    a(f"| Деванагарских строк урока | {d['sentences']} |")
    a(
        "| Вердикты провенанса строк | "
        + (", ".join(f"{k} {v}" for k, v in sorted(d["provenance"].items())) or "—")
        + " |"
    )
    a(f"| Лучший containment по строке | {d['best_containment']} |")
    a(f"| Строк `corpus_layer.tsv` | {len(d['corpus_layer'])} |")
    a("")
    a("### 5.2. Не измерено (и не должно подаваться как результат)")
    a("")
    a("| Величина | Почему |")
    a("|---|---|")
    a("| Точность русских переводов | Слепого второго прохода не было |")
    a("| Маршрут заимствования (Бюлер ↔ Кнауэр ↔ Кочергина) | Уровни 1–2 дают тождество текста, не историю передачи |")
    a("| Полнота русских свидетелей | Ссылки Фриша ведут на страницы словаря и не означают независимой проверки полноты. Остальные неподключённые свидетели перечислены в § 2. |")
    a("| Сверка с печатной страницей 1923 г. | Дефекты отнесены к оцифровке по второму свидетелю |")
    a("")

    # 6. Остатки
    a("## 6. Остатки урока")
    a("")
    rem = [f"`{r['locus']}` — {r['detail']}" for t in d["rule_inventory"] for r in t["ru"] + t["ext"] if r["status"] == "BROKEN"]
    for item in rem or ["— разрывов якорей не найдено."]:
        a(f"- {item}")
    a("")
    a("---")
    a("")
    a("_Гасунс_")
    a("")
    return "\n".join(out), "\n".join(out2)


