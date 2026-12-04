#!/usr/bin/env python3
"""Retrieval benchmark for the eleven registered Devanagari sentences of
Bühler's Lesson XXX (H8799).

The benchmark asks a narrow, reproducible question: given one Lesson XXX
sentence as a query, how highly does the *actual* upstream matcher rank the
Knauer 1908 sentence that the catalogue already links to it?  The corpus is
every Knauer Devanagari row; the matcher is the same one that produced
``scripts/data/matches.json`` (``extract_sentences.pair_match_score``), so the
thresholds are imported, not re-typed.

Design decisions
----------------
* Queries are the eleven registered Devanagari rows of Lesson XXX
  (``buhler-1923.XXX.647`` … ``…657``) from ``scripts/data/sentences.json``.
* "Known pairs" are not hand-picked here: they are derived from the upstream
  match registry (``matches.json``), restricted to Devanagari and to the
  eleven queries.  That currently yields five Knauer pairs and one Kochergina
  pair; the script asserts those counts and fails loudly if the registry moves.
* Ranking is competition ranking on the raw matcher ratio: candidates with an
  equal score share the best rank, and the tie group size is reported.  Pairs
  rejected by the upstream length prefilter score ``None`` and are unranked.
* The strict exact baseline is normalized string equality — the same rule the
  registry stores as ``exact``.
* The six queries without a catalogue link still get their strongest Knauer
  candidate, the surviving common fragment (wording evidence), and an
  evidence-limited label.  No "borrowing" claim is made from a weak candidate.

Usage
-----
    python scripts/lesson_xxx_retrieval_benchmark.py --out reports/FILE.md
    python scripts/lesson_xxx_retrieval_benchmark.py --check --out reports/FILE.md

Without ``--out`` the Markdown goes to stdout.  ``--check`` regenerates the
report and compares it byte-for-byte with ``--out`` (exit 1 on drift), which is
the reproducibility gate used by the test suite.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DATA_DIR = os.path.join(ROOT, "scripts", "data")
BENCHMARK_DATE = "04-12-2026"

# Imported (not copied) from the upstream matcher, so a threshold change in one
# place is a threshold change everywhere.
from extract_sentences import (  # noqa: E402
    MATCH_THRESHOLD,
    MAX_LENGTH_DIFF_RATIO,
    MIN_NORMALIZED_LEN,
    normalize_for_match,
    pair_match_score,
)

LESSON = "XXX"
BOOK_LABEL = {"buhler": "Bühler", "knauer": "Knauer", "kochergina": "Kochergina"}


def _load(data_dir: str, name: str):
    with open(os.path.join(data_dir, name), encoding="utf-8") as f:
        return json.load(f)


def _lesson_sort_key(sentence: dict) -> tuple:
    tail = sentence["id"].rsplit(".", 1)[-1]
    return (int(tail) if tail.isdigit() else 10**9, sentence["id"])


def select(rows: list[dict], book: str, lesson: str | None = None, script: str = "deva") -> list[dict]:
    out = [r for r in rows if r["book"] == book and r["script"] == script]
    if lesson is not None:
        out = [r for r in out if str(r["lesson"]) == lesson]
    return sorted(out, key=_lesson_sort_key)


def derive_known_links(matches: list[dict], query_ids: set[str], corpus_book: str) -> list[dict]:
    """Return Devanagari registry links between a query and ``corpus_book``.

    Ordering is normalized to query -> corpus target.  Only pairs already in
    matches.json count as ground truth; nothing is inferred from text here.
    """
    links = []
    for m in matches:
        if m.get("script") != "deva":
            continue
        a, b = m["a"], m["b"]
        if a["id"] in query_ids and b["book"] == corpus_book:
            query, target = a, b
        elif b["id"] in query_ids and a["book"] == corpus_book:
            query, target = b, a
        else:
            continue
        links.append({
            "query_id": query["id"],
            "target_id": target["id"],
            "score": m["score"],
            "exact": bool(m.get("exact")),
        })
    links.sort(key=lambda r: (r["query_id"], r["target_id"]))
    return links


def rank_corpus(query_text: str, corpus: list[dict]) -> list[dict]:
    """Score and competition-rank one query against a corpus.

    Each candidate keeps its raw ratio (or ``None`` when the upstream length
    prefilter rejects it).  Equal ratios share the best rank; ``tie_count`` is
    the size of that equal-score group.
    """
    nq = normalize_for_match(query_text, "deva")
    candidates = []
    for row in corpus:
        ratio = pair_match_score(nq, normalize_for_match(row["text"], "deva"))
        candidates.append({"id": row["id"], "text": row["text"], "score": ratio})

    candidates.sort(key=lambda r: (-(r["score"] if r["score"] is not None else -1.0), r["id"]))

    counts = Counter(c["score"] for c in candidates if c["score"] is not None)
    previous_score = object()
    current_rank = 0
    for position, cand in enumerate(candidates, 1):
        if cand["score"] is None:
            cand["rank"] = None
            cand["tie_count"] = 0
            continue
        if cand["score"] != previous_score:
            current_rank = position
            previous_score = cand["score"]
        cand["rank"] = current_rank
        cand["tie_count"] = counts[cand["score"]]
    return candidates


def exact_baseline(query_text: str, corpus: list[dict], target_id: str) -> dict:
    """Strict normalized-equality baseline for one target.

    Exact matches all score 1.0 and tie at rank 1; a non-exact target is not
    retrieved at all (``rank=None``).
    """
    nq = normalize_for_match(query_text, "deva")
    exact_ids = [row["id"] for row in corpus
                 if normalize_for_match(row["text"], "deva") == nq]
    if target_id in exact_ids:
        return {"rank": 1, "tie_count": len(exact_ids), "retrieved": True}
    return {"rank": None, "tie_count": len(exact_ids), "retrieved": False}


def _space_normalize(text: str) -> str:
    return " ".join(text.split())


def longest_common_fragment(a: str, b: str) -> tuple[str, int]:
    """Longest common substring of two whitespace-stripped strings."""
    na = normalize_for_match(a, "deva")
    nb = normalize_for_match(b, "deva")
    match = SequenceMatcher(None, na, nb, autojunk=False).find_longest_match(
        0, len(na), 0, len(nb))
    return na[match.a:match.a + match.size], match.size


def wording_difference(query_text: str, candidate_text: str, score: float | None) -> str:
    """Short human-readable statement of how the candidate differs.

    Above the match threshold the character-level edit segments are the useful
    evidence (e.g. ``छ`` → ``च्छ``).  Below it a full opcode dump would be
    noise, so only the one surviving common fragment is reported.
    """
    a = _space_normalize(query_text)
    b = _space_normalize(candidate_text)
    if a == b:
        return "текст совпадает после нормализации"
    if score is not None and score >= MATCH_THRESHOLD:
        parts = []
        opcodes = [op for op in SequenceMatcher(None, a, b).get_opcodes() if op[0] != "equal"]
        for tag, i1, i2, j1, j2 in opcodes[:4]:
            left, right = a[i1:i2], b[j1:j2]
            if tag == "replace":
                parts.append(f"«{left}»→«{right}»")
            elif tag == "delete":
                parts.append(f"−«{left}»")
            else:
                parts.append(f"+«{right}»")
        if len(opcodes) > 4:
            parts.append("…")
        return "; ".join(parts) if parts else "различие только в пробелах"
    fragment, size = longest_common_fragment(query_text, candidate_text)
    if size >= 4:
        return f"общий фрагмент «{fragment}» ({size} зн.); остальное расходится"
    return f"общего фрагмента ≥4 зн. нет (максимум {size})"


def classify_unlinked(score: float | None, fragment_size: int) -> str:
    """Evidence-limited label for a query without a catalogue witness.

    Vocabulary is deliberately conservative: ``кандидат`` describes retrieval,
    never a demonstrated borrowing.  All labels end with the same limitation.
    """
    suffix = "свидетель не установлен"
    if score is None:
        return f"нет оценки: пара отсечена префильтром; {suffix}"
    if score >= MATCH_THRESHOLD:
        if score >= 0.999:
            return f"точное совпадение без каталожного свидетеля; {suffix}"
        return f"текстовый кандидат (расхождение формулировки); {suffix}"
    if fragment_size >= 8:
        return f"слабый текстовый кандидат, ниже порога; {suffix}"
    return f"нет содержательного совпадения, ниже порога; {suffix}"


def catalog_id_for(query_text: str, catalog: list[dict]) -> str | None:
    for row in catalog:
        if row["text"] == query_text:
            return row["catalog_id"]
    return None


def _fmt_score(score: float | None) -> str:
    return "—" if score is None else f"{score:.3f}"


def _pct(got: int, total: int) -> str:
    return f"{got}/{total}" + (f" ({got / total:.0%})" if total else "")


def build_report(data_dir: str = DEFAULT_DATA_DIR, date: str = BENCHMARK_DATE) -> str:
    sentences = _load(data_dir, "sentences.json")
    matches = _load(data_dir, "matches.json")
    catalog = _load(data_dir, "catalog.json")

    queries = select(sentences, "buhler", LESSON, "deva")
    knauer = select(sentences, "knauer", None, "deva")
    kochergina = select(sentences, "kochergina", None, "deva")
    query_by_id = {q["id"]: q for q in queries}
    query_ids = set(query_by_id)

    if len(queries) != 11:
        raise SystemExit(f"expected 11 Lesson {LESSON} Devanagari queries, got {len(queries)}")

    knauer_links = derive_known_links(matches, query_ids, "knauer")
    kochergina_links = derive_known_links(matches, query_ids, "kochergina")
    if len(knauer_links) != 5:
        raise SystemExit(f"expected 5 known Knauer pairs, got {len(knauer_links)}")
    if len(kochergina_links) != 1:
        raise SystemExit(f"expected 1 known Kochergina pair, got {len(kochergina_links)}")

    # ---- Knauer: all eleven queries vs all Knauer Devanagari rows ----
    knauer_ranked = {q["id"]: rank_corpus(q["text"], knauer) for q in queries}
    knauer_by_query = {link["query_id"]: link for link in knauer_links}

    knauer_rows = []
    for link in knauer_links:
        query = query_by_id[link["query_id"]]
        ranked = knauer_ranked[link["query_id"]]
        target = next(c for c in ranked if c["id"] == link["target_id"])
        exact = exact_baseline(query["text"], knauer, link["target_id"])
        fragment, size = longest_common_fragment(
            query["text"], target["text"])
        knauer_rows.append({
            "query_id": query["id"],
            "query_text": query["text"],
            "target_id": target["id"],
            "target_text": target["text"],
            "catalog_id": catalog_id_for(query["text"], catalog),
            "score": target["score"],
            "rank": target["rank"],
            "tie_count": target["tie_count"],
            "top1": target["rank"] == 1,
            "top3": target["rank"] is not None and target["rank"] <= 3,
            "exact_rank": exact["rank"],
            "exact_tie": exact["tie_count"],
            "exact_top1": exact["retrieved"],
            "exact_top3": exact["retrieved"],
            "difference": wording_difference(query["text"], target["text"], target["score"]),
            "fragment_size": size,
        })

    knauer_top1 = sum(r["top1"] for r in knauer_rows)
    knauer_top3 = sum(r["top3"] for r in knauer_rows)
    knauer_exact_top1 = sum(r["exact_top1"] for r in knauer_rows)
    knauer_exact_top3 = sum(r["exact_top3"] for r in knauer_rows)
    knauer_mean_rank = sum(r["rank"] for r in knauer_rows) / len(knauer_rows)
    knauer_mean_score = sum(r["score"] for r in knauer_rows) / len(knauer_rows)

    # ---- Kochergina: the one registered pair, separately ----
    koch_rows = []
    for link in kochergina_links:
        query = query_by_id[link["query_id"]]
        ranked = rank_corpus(query["text"], kochergina)
        target = next(c for c in ranked if c["id"] == link["target_id"])
        exact = exact_baseline(query["text"], kochergina, link["target_id"])
        koch_rows.append({
            "query_id": query["id"],
            "target_id": target["id"],
            "target_text": target["text"],
            "catalog_id": catalog_id_for(query["text"], catalog),
            "score": target["score"],
            "rank": target["rank"],
            "tie_count": target["tie_count"],
            "top1": target["rank"] == 1,
            "top3": target["rank"] is not None and target["rank"] <= 3,
            "exact_rank": exact["rank"],
            "exact_top1": exact["retrieved"],
            "exact_top3": exact["retrieved"],
            "difference": wording_difference(query["text"], target["text"], target["score"]),
        })
    koch_top1 = sum(r["top1"] for r in koch_rows)
    koch_top3 = sum(r["top3"] for r in koch_rows)
    koch_exact_top1 = sum(r["exact_top1"] for r in koch_rows)
    koch_exact_top3 = sum(r["exact_top3"] for r in koch_rows)

    # ---- Six queries without a known Knauer link ----
    linked_query_ids = {link["query_id"] for link in knauer_links}
    unlinked = [q for q in queries if q["id"] not in linked_query_ids]
    if len(unlinked) != 6:
        raise SystemExit(f"expected 6 unlinked queries, got {len(unlinked)}")
    unlinked_rows = []
    for query in unlinked:
        best = knauer_ranked[query["id"]][0]
        _, fragment_size = longest_common_fragment(query["text"], best["text"])
        unlinked_rows.append({
            "query_id": query["id"],
            "query_text": query["text"],
            "best_id": best["id"],
            "best_text": best["text"],
            "score": best["score"],
            "fragment_size": fragment_size,
            "difference": wording_difference(query["text"], best["text"], best["score"]),
            "classification": classify_unlinked(best["score"], fragment_size),
        })

    # ---- Markdown ----
    lines = []
    add = lines.append
    add(f"# Bühler, урок XXX: retrieval-бенчмарк по Кнауэру (H8799)")
    add("")
    add(f"_Дата: {date} · данные: "
        "[`scripts/data/sentences.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/data/sentences.json), "
        "[`matches.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/data/matches.json), "
        "[`catalog.json`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/data/catalog.json) · "
        "скрипт: [`scripts/lesson_xxx_retrieval_benchmark.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/lesson_xxx_retrieval_benchmark.py)_")
    add("")
    add("## Что и как измерено")
    add("")
    add(f"- **Запросы:** 11 зарегистрированных деванагари-фраз урока XXX "
        f"(`buhler-1923.XXX.647` … `…657`); **корпус:** все {len(knauer)} деванагари-строки "
        f"Кнауэра 1908.")
    add(f"- **Скор:** фактический upstream-матчер — `SequenceMatcher.ratio()` по "
        f"`normalize_for_match` (пробелы удалены, IAST-нормализация не применяется к деванагари). "
        f"Порог совпадения — `{MATCH_THRESHOLD}`; префильтр — минимальная длина "
        f"`{MIN_NORMALIZED_LEN}` и расхождение длин не более `{MAX_LENGTH_DIFF_RATIO:.0%}` от большей. "
        f"Функция и константы импортируются из [`scripts/extract_sentences.py`](https://github.com/gasyoun/SanskritGrammar/blob/main/scripts/extract_sentences.py), "
        f"а не переписаны здесь.")
    add("- **Строгий exact-базлайн:** нормализованное равенство строк (то же правило, что "
        "`exact` в `matches.json`); совпадения делят ранг 1, несовпадение — не найдено.")
    add("- **Ранги и связи:** соревновательный ранг по сырому ratio; равные оценки делят лучший "
        "ранг, размер группы связей указан. `top1` — ранг 1 (в том числе в связке), `top3` — ранг ≤ 3.")
    add("- **Известные пары** выведены из реестра `matches.json` (деванагари, только 11 запросов), "
        "а не выбраны вручную: 5 пар Кнауэра + 1 пара Кочергиной; счётчики проверяются в скрипте.")
    add("")
    add("## Метрики")
    add("")
    add("| Корпус | Пар | Matcher top1 | Matcher top3 | Exact top1 | Exact top3 | Средний ранг цели | Средний score |")
    add("|---|--:|--:|--:|--:|--:|--:|--:|")
    add(f"| Кнауэр 1908, 5 известных пар | {len(knauer_rows)} | "
        f"{_pct(knauer_top1, len(knauer_rows))} | {_pct(knauer_top3, len(knauer_rows))} | "
        f"{_pct(knauer_exact_top1, len(knauer_rows))} | {_pct(knauer_exact_top3, len(knauer_rows))} | "
        f"{knauer_mean_rank:.2f} | {knauer_mean_score:.3f} |")
    add(f"| Кочергина 1998, 1 пара (отдельно) | {len(koch_rows)} | "
        f"{_pct(koch_top1, len(koch_rows))} | {_pct(koch_top3, len(koch_rows))} | "
        f"{_pct(koch_exact_top1, len(koch_rows))} | {_pct(koch_exact_top3, len(koch_rows))} | "
        f"{sum(r['rank'] for r in koch_rows) / len(koch_rows):.2f} | "
        f"{sum(r['score'] for r in koch_rows) / len(koch_rows):.3f} |")
    add("")
    add("## Пять известных пар Кнауэра")
    add("")
    add("| Запрос | Цель Кнауэра | C-id | Score | Ранг | Связка | top1 | top3 | Exact-ранг | Различие |")
    add("|---|---|---|--:|--:|--:|:--:|:--:|--:|---|")
    for r in knauer_rows:
        add(f"| `{r['query_id']}` | `{r['target_id']}` | {r['catalog_id'] or '—'} | "
            f"{_fmt_score(r['score'])} | {r['rank']} | {r['tie_count']} | "
            f"{'✅' if r['top1'] else '—'} | {'✅' if r['top3'] else '—'} | "
            f"{r['exact_rank'] if r['exact_rank'] is not None else '—'} | {r['difference']} |")
    add("")
    add("Целевые тексты: " + "; ".join(
        f"`{r['target_id']}` — {r['target_text']}" for r in knauer_rows) + ".")
    add("")
    add("## Кочергина: одна известная пара, отдельно")
    add("")
    add("| Запрос | Цель Кочергиной | C-id | Score | Ранг | Связка | top1 | top3 | Exact-ранг | Различие |")
    add("|---|---|---|--:|--:|--:|:--:|:--:|--:|---|")
    for r in koch_rows:
        add(f"| `{r['query_id']}` | `{r['target_id']}` | {r['catalog_id'] or '—'} | "
            f"{_fmt_score(r['score'])} | {r['rank']} | {r['tie_count']} | "
            f"{'✅' if r['top1'] else '—'} | {'✅' if r['top3'] else '—'} | "
            f"{r['exact_rank'] if r['exact_rank'] is not None else '—'} | {r['difference']} |")
    add("")
    add("Корпус — все деванагари-строки Кочергиной; пара не смешана с метриками Кнауэра. "
        "Параллель `buhler-1923.XXX.658` ↔ `kochergina-1998.XXIII.572` в реестре есть только "
        "в IAST и в эти 11 деванагари-запросов не входит — см. ограничения.")
    add("")
    add("## Шесть запросов без известной связи")
    add("")
    add("| Запрос | Сильнейший Кнауэр | Score | Текст сильнейшего | Различие | Классификация (evidence-limited) |")
    add("|---|---|--:|---|---|---|")
    for r in unlinked_rows:
        add(f"| `{r['query_id']}` | `{r['best_id']}` | {_fmt_score(r['score'])} | "
            f"{r['best_text']} | {r['difference']} | {r['classification']} |")
    add("")
    add("Ни один из шести не достигает порога `0.82`; «сильнейший» здесь — описательный "
        "кандидат, а не утверждение о заимствовании. Каталожного свидетеля у шести нет "
        "(`buhler_provenance.csv`: `invented` 11/11 для более раннего свидетеля), поэтому "
        "классификация ограничена retrieval-счётом и сохранившимся фрагментом.")
    add("")
    add("## Ограничения")
    add("")
    add("- Только деванагари. IAST-пара `XXX.658 ↔ XXIII.572` и любые кросс-скриптовые "
        "параллели в этот прогон не входят.")
    add("- Скор символьный и чувствителен к дефектам оцифровки: например, у XXX.654 в mdx "
        "`भवद्भिर्माेक्तव्य` (дефект `errata.yml`), поэтому score 0.931, а не 1.0. Это "
        "свойство входа, не метода.")
    add("- Реестровая строка `knauer-1908.18.393` обрывается на `राज्ञा`: в источнике "
        "`राज्ञादिश्यत` разделено мягким переносом (U+00AD), и экстрактор "
        "`extract_sentences.py` разрезал строку. Поэтому у пары XXX.654 → 18.393 score "
        "0.931, а `−«दिश्यत»` в различии — артефакт извлечения, не расхождение изданий; "
        "ранг (1) от него не зависит. Сам `sentences.json` в этом проходе не правился.")
    add("- Порог `0.82` — флаг совпадения upstream-матчера, не калиброванная вероятность; "
        "ранжирование использует сырой ratio, поэтому score ниже порога всё равно даёт ранг.")
    add("- Известные пары — единственная ground truth (реестр `matches.json`). Для шести "
        "запросов ground truth нет; отчёт не превращает слабого кандидата в связь.")
    add("- Сканы страниц не сверялись: вопрос `छ`/`च्छ` в C0105 остаётся текстовым "
        "(см. приложение).")
    add("")
    add("## Приложение: две открытые проблемы (перемаркированы)")
    add("")
    add("| # | Проблема | Метка | Почему именно эта метка |")
    add("|--:|---|---|---|")
    add("| 1 | C0105: В транскрипции Кнауэра `द्रष्टुमागछन्` (छ), Бюлер и Кочергина — "
        "`द्रष्टुमागच्छन्` (च्छ) | **textual-witness** | Расхождение только в записи "
        "конъюнкта; ни форма, ни перевод не меняются. Скан Кнауэра 1908 г. не сверен — "
        "нельзя решить, опечатка набора или дефект транскрипции. Это вопрос свидетеля "
        "текста, а не грамматики. |")
    add("| 2 | XXX-2: `dorbhyām` — двойственное число допускает «двумя руками» и "
        "идиоматическое «силою рук» | **grammatical** | Контекст не различает двух "
        "грамматически допустимых прочтений; это нерасхождение свидетелей, а "
        "грамматико-лексическая неоднозначность (дв. ч. при *dos*). |")
    add("")
    add("## Команда")
    add("")
    add("```bash")
    add("python scripts/lesson_xxx_retrieval_benchmark.py \\")
    add("  --out reports/BUHLER_LESSON_XXX_RETRIEVAL_BENCHMARK_2026-12-04.md")
    add("# воспроизводимость: exit 1 при любом расхождении с коммитнутым отчётом")
    add("python scripts/lesson_xxx_retrieval_benchmark.py \\")
    add("  --check --out reports/BUHLER_LESSON_XXX_RETRIEVAL_BENCHMARK_2026-12-04.md")
    add("```")
    add("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data-dir", default=DEFAULT_DATA_DIR,
                        help="directory with sentences.json/matches.json/catalog.json")
    parser.add_argument("--out", help="write Markdown here (default: stdout)")
    parser.add_argument("--date", default=BENCHMARK_DATE,
                        help="frozen report date (default: %(default)s)")
    parser.add_argument("--check", action="store_true",
                        help="compare regenerated Markdown with --out; exit 1 on drift")
    args = parser.parse_args(argv)

    report = build_report(args.data_dir, args.date)
    if args.check:
        if not args.out:
            parser.error("--check requires --out")
        with open(args.out, encoding="utf-8") as f:
            committed = f.read()
        if committed != report:
            print(f"DRIFT: {args.out} is stale; regenerate it", file=sys.stderr)
            return 1
        print(f"OK: {args.out} matches the generator", file=sys.stderr)
        return 0

    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(report)
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
