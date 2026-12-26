#!/usr/bin/env python3
"""Генератор и валидатор карты связей грамматик.

Читает GrammarRelations/relations.yml, проверяет данные и перегенерирует две
таблицы между маркерами в GrammarRelations/grammar-relations-map.mdx:

    {/* relations:nodes:start */} … {/* relations:nodes:end */}
    {/* relations:edges:start */} … {/* relations:edges:end */}

Использование:
    python scripts/build_relations.py           # записать .mdx
    python scripts/build_relations.py --check   # CI: данные валидны и .mdx не отстал

Правила валидации (любое нарушение → код выхода 1):
    * id узлов и рёбер уникальны; концы рёбер существуют;
    * type / kind / status — из допустимых наборов;
    * у каждого ребра есть непустой locus;
    * status=verified требует даты в `verified`;
    * kind=inferred не может быть verified и обязан иметь note;
    * нет дублей (from, to, type);
    * вес рёбер с tsv_prefix считается из LessonConcordance, пустой префикс — ошибка;
    * узел без рёбер допустим только с явным orphan_ok (причина).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "GrammarRelations" / "relations.yml"
MDX = ROOT / "GrammarRelations" / "grammar-relations-map.mdx"
TSV = ROOT / "LessonConcordance" / "typed_link_buhler_lessons.tsv"

TYPES = {
    "cites": "называет в библиографии",
    "recommends": "рекомендует читателю",
    "shares-examples": "общие упражнения",
    "same-author": "тот же автор, другая работа",
    "develops": "развивает",
    "builds-on": "опирается на",
    "genre-ladder": "жанровая лестница",
    "thematic-links": "тематические связи (темы Бюлера)",
}
KINDS = {
    "attested": "заявлено автором",
    "textual": "по тексту / расчёт",
    "inferred": "⚠ вывод карты",
}
STATUSES = {"verified", "unverified"}
DATE_RE = re.compile(r"^\d{2}-\d{2}-\d{4}$")


def tsv_counts() -> tuple[dict[str, int], int]:
    """Число строк LessonConcordance по префиксу target_locus и общее число строк."""
    import csv
    from collections import Counter

    with TSV.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    c = Counter(r["target_locus"].split(":")[0] for r in rows)
    return dict(c), len(rows)


def resolve(data: dict) -> dict:
    """Подставить веса и {total} из TSV; ошибки данных ловит validate()."""
    counts, total = tsv_counts()
    for e in data.get("edges") or []:
        if e.get("tsv_prefix"):
            e["weight"] = counts.get(e["tsv_prefix"], 0)
        if "locus" in e:
            e["locus"] = str(e["locus"]).replace("{total}", str(total))
    return data


def load() -> dict:
    with DATA.open(encoding="utf-8") as f:
        return resolve(yaml.safe_load(f))


def validate(data: dict) -> list[str]:
    errs: list[str] = []
    nodes = data.get("nodes") or []
    edges = data.get("edges") or []

    node_ids: set[str] = set()
    for n in nodes:
        if n["id"] in node_ids:
            errs.append(f"узел {n['id']}: дубль id")
        node_ids.add(n["id"])
        for field in ("label", "original_year", "edition_used"):
            if not n.get(field):
                errs.append(f"узел {n['id']}: нет поля {field}")

    edge_ids: set[str] = set()
    triples: set[tuple] = set()
    touched: set[str] = set()
    for e in edges:
        eid = e.get("id", "?")
        if eid in edge_ids:
            errs.append(f"ребро {eid}: дубль id")
        edge_ids.add(eid)
        for end in ("from", "to"):
            if e.get(end) not in node_ids:
                errs.append(f"ребро {eid}: неизвестный узел в поле {end}: {e.get(end)!r}")
        touched.update([e.get("from"), e.get("to")])
        if e.get("type") not in TYPES:
            errs.append(f"ребро {eid}: недопустимый type {e.get('type')!r}")
        if e.get("kind") not in KINDS:
            errs.append(f"ребро {eid}: недопустимый kind {e.get('kind')!r}")
        if e.get("status") not in STATUSES:
            errs.append(f"ребро {eid}: недопустимый status {e.get('status')!r}")
        if not str(e.get("locus", "")).strip():
            errs.append(f"ребро {eid}: пустой locus (у каждого ребра должно быть место в источнике)")
        if e.get("status") == "verified":
            if not DATE_RE.match(str(e.get("verified", ""))):
                errs.append(f"ребро {eid}: verified требует дату DD-MM-YYYY")
        if e.get("kind") == "inferred":
            if e.get("status") == "verified":
                errs.append(f"ребро {eid}: inferred не может быть verified")
            if not str(e.get("note", "")).strip():
                errs.append(f"ребро {eid}: inferred требует note с обоснованием")
        if e.get("tsv_prefix") and not e.get("weight"):
            errs.append(f"ребро {eid}: в TSV нет строк с префиксом {e['tsv_prefix']!r}")
        key = (e.get("from"), e.get("to"), e.get("type"))
        if key in triples:
            errs.append(f"ребро {eid}: дубль связи {key}")
        triples.add(key)

    for n in nodes:
        if n["id"] not in touched and not n.get("orphan_ok"):
            errs.append(f"узел {n['id']}: нет ни одного ребра (укажите orphan_ok с причиной)")
    return errs


def esc(s: object) -> str:
    """Безопасно для MDX v3 внутри ячейки таблицы."""
    t = str(s).replace("|", "\\|")
    return t.replace("<", "&lt;").replace("{", "&#123;").replace("}", "&#125;")


def render_nodes(data: dict) -> str:
    lines = [
        "| Книга | Оригинал | Издание в репозитории | В репо |",
        "|---|---|---|---|",
    ]
    for n in data["nodes"]:
        lines.append(
            f"| {esc(n['label'])} | {esc(n['original_year'])} | {esc(n['edition_used'])} "
            f"| {'да' if n.get('in_repo') else 'нет'} |"
        )
    return "\n".join(lines)


def render_edges(data: dict) -> str:
    label = {n["id"]: n["label"] for n in data["nodes"]}
    lines = [
        "| № | Связь | Тип | Основание | Локус | Статус | Примечание |",
        "|---|---|---|---|---|---|---|",
    ]
    for e in data["edges"]:
        arrow = "→" if e.get("directed", True) else "↔"
        typ = TYPES[e["type"]]
        if e.get("weight") is not None:
            typ += f" ({e['weight']} кл.)"
        status = (
            f"✓ {e['verified']}" if e["status"] == "verified" else "не проверено"
        )
        lines.append(
            f"| {e['id']} | {esc(label[e['from']])} {arrow} {esc(label[e['to']])} "
            f"| {esc(typ)} | {KINDS[e['kind']]} | {esc(e['locus'])} | {status} "
            f"| {esc(e.get('note', ''))} |"
        )
    return "\n".join(lines)


def inject(text: str, name: str, block: str) -> str:
    start = f"{{/* relations:{name}:start */}}"
    end = f"{{/* relations:{name}:end */}}"
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pat.search(text):
        raise SystemExit(f"в {MDX.name} нет маркеров {start} … {end}")
    return pat.sub(lambda _: f"{start}\n\n{block}\n\n{end}", text)


def build(data: dict, text: str) -> str:
    text = inject(text, "nodes", render_nodes(data))
    return inject(text, "edges", render_edges(data))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="не писать файл, только проверить")
    args = ap.parse_args()

    data = load()
    errs = validate(data)
    if errs:
        print("relations.yml: найдены ошибки:", file=sys.stderr)
        for e in errs:
            print("  -", e, file=sys.stderr)
        return 1

    current = MDX.read_text(encoding="utf-8")
    new = build(data, current)
    if args.check:
        if new != current:
            print(
                "grammar-relations-map.mdx отстал от relations.yml — "
                "запустите: python scripts/build_relations.py",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {len(data['nodes'])} узлов, {len(data['edges'])} рёбер, .mdx актуален")
        return 0
    if new != current:
        MDX.write_text(new, encoding="utf-8")
        print(f"обновлён {MDX.name}: {len(data['nodes'])} узлов, {len(data['edges'])} рёбер")
    else:
        print("без изменений")
    return 0


if __name__ == "__main__":
    sys.exit(main())
