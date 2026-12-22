#!/usr/bin/env python3
"""Build the ZQI review sheet: 34 XXXI acceptance proposals (17 rules x 2 sources).

GTD row ZQI / buhler-2027-first-batch. Source data:
reports/buhler-2027-first-batch/acceptance-proposals-XXXI-unreviewed.json.
Emitter: csl_pyutil.review_sheet.render_review_sheet (V16-capable, 0.25.0).

Usage:
    python scripts/gen_zqi_xxxi_proposals_sheet.py --out review/zqi_xxxi_sheet.html
Output is a self-contained HTML; hub copy 22-12-2026 lives on gasyoun.github.io/vote.
"""
import argparse
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "reports/buhler-2027-first-batch/acceptance-proposals-XXXI-unreviewed.json"

SOURCE_RU = {
    "russian_grammar": "Русская грамматика (Кочергина / Зализняк / Кнауэр)",
    "whitney": "Уитни 1889 (англ.)",
}


def build(out: pathlib.Path) -> int:
    sys.path.insert(0, r"C:\Users\COMPUTER\AppData\Local\Programs\Python\Python312\Lib\site-packages")
    from csl_pyutil.review_sheet import render_review_sheet

    d = json.loads(SRC.read_text(encoding="utf-8"))
    rows = d["rows"]

    items = []
    for key in sorted(rows):
        r = rows[key]
        rid, stream = key.split("|", 1)
        evidence_html = "".join(
            f'<div><b>{html.escape(e.get("path", ""))}:{e.get("line", "")}</b><br>'
            f"<code>{html.escape(e.get('excerpt', ''))}</code></div>"
            for e in r.get("evidence", [])
        ) or '<span class="muted">выписок нет</span>'
        status = r.get("status", "")
        unresolved_note = (
            "<p><b>Статус unresolved — кандидат не подтверждён генератором "
            '(«not found»): источник, на который ссылалась строка, не найден.</b></p>'
            if status == "unresolved"
            else ""
        )
        question = (
            f"<p><b>{html.escape(rid)}</b> · источник: <b>{SOURCE_RU.get(stream, stream)}</b> · "
            f"статус: {html.escape(status)}</p>"
            f"<p>{html.escape(r.get('reason', ''))}</p>"
            f"{unresolved_note}"
            "<p><i>«Принять» — строка остаётся кандидатом леджера и ждёт кросс-семейный receipt на выписки; "
            "«Отклонить» — строка уходит в excluded с вашим вердиктом (receipt EXCLUDE привяжется механически); "
            "«Отложить» — остаётся без вердикта.</i></p>"
        )
        items.append({
            "id": key,
            "filt": stream if status != "unresolved" else "unresolved",
            "title": rid,
            "badges": [stream, status],
            "question": question,
            "panels": [("Выписки источников", evidence_html)],
            "note_placeholder": "Причина отклонения / комментарий (обязателен при «Отклонить»)",
        })

    config = {
        "sheet_id": "sanskritgrammar-buhler2027-xxxi-proposals-22-12-2026",
        "title": "Бюлер-2027, урок XXXI: 34 предложения в леджер приёмки — вердикты",
        "subtitle": (
            "Каждая строка = «правило урока XXXI × источник». 33 proposed + 1 unresolved (R3k, «not found»). "
            "Источники выписок: Кочергина/Зализняк-1978/Кнауэр (russian_grammar) и Уитни-1889 (whitney). "
            "Файл-источник: reports/buhler-2027-first-batch/acceptance-proposals-XXXI-unreviewed.json (все reviewed:false)."
        ),
        "footer": (
            "Вердикты применяются в h8816_acceptance.py: «Отклонить» → status excluded + receipt EXCLUDE "
            "(reviewer MG, sha причины); «Принять» → остаётся proposed до кросс-семейного верификаторного "
            "receipt на evidence_sha256; «Отложить» → без изменений. После голоса: decisions.json → "
            "маппинг в acceptance-reviews.json → lint --ledger."
        ),
        "approve_label": "Принять",
        "reject_label": "Отклонить",
        "filters": [
            ("russian_grammar", "Русская грамматика"),
            ("whitney", "Уитни"),
            ("unresolved", "Неразрешённые"),
            ("all", "Все"),
        ],
        "generated": "2026-12-22",
        "non_decision_share": 0.0,
    }
    screening = {
        "deterministic": 0,
        "lookup": 0,
        "agent": 0,
        "human": 34,
        "evidence_path": str(SRC.relative_to(ROOT)),
        "rules": [(
            "Все 34 строки — judgment: принятие перекрёстной ссылки «правило × источник» в леджер приёмки — "
            "вкус/семантика снабжения, ни одна не решается детерминированным свидетелем; "
            "машинная предфильтрация не применялась (генератор пометил все reviewed:false)."
        )],
    }
    html_out = render_review_sheet(items, config, screening=screening)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_out, encoding="utf-8", newline="\n")
    print(f"written {out} {len(html_out)} bytes, {len(items)} cards")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=pathlib.Path,
                    default=ROOT / "review/sanskritgrammar-buhler2027-xxxi-proposals_34_review.html")
    return build(ap.parse_args().out)


if __name__ == "__main__":
    raise SystemExit(main())
