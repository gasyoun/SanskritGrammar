"""mw_register.gov_window — the GOV readings of the window probe (H8710) in the reports: a few lines
in the main report (the trees of H6058 and the window side by side, the validation that rules
between them) and the companion REPORT_MW_GOV_WINDOW_2026.md with every reading and every hit
read. Generated from data/mw_claim_stats.json and data/mw_gov_window_validation.json; no number
is typed by hand."""
from __future__ import annotations

from .entries import pc

COMPANION = "REPORT_MW_GOV_WINDOW_2026.md"


def ci(pair) -> str:
    """[53.4, 83.9] → '53–84'; a narrow interval keeps its decimal comma."""
    return "—" if not pair else (f"{pair[0]:.0f}–{pair[1]:.0f}" if pair[1] - pair[0] >= 2 else
                                 f"{pair[0]:.1f}–{pair[1]:.1f}").replace(".", ",")


def finding(stats: dict) -> str:
    """the GOV sentence of § 5 of the main report — which reading rules and why."""
    per, g = stats["summary"]["per_family"]["GOV"], stats["summary"]["gov_window"]
    n, v = g["window"]["counts"], g["validation"]
    dec = n["TRUE"] + n["OVERSTATED"] + n["FALSE"]
    tail = (f"и стал вердиктом: его валидация дала {v['false']} ложных из {v['n']} при пороге 10 %"
            if g["status"] == "official" else f"но {v['false']} из {v['n']} попаданий ложны — черновик")
    return (f"деревья проверили {g['tree']['judged']} из {per['sampled']}; "
            f"{per['counts']['FALSE']} FALSE говорят о других значениях слова. Оконный зонд (H8710) "
            f"прочёл {dec} из {per['sampled']}, {tail} (§ 6)")


def block(stats: dict) -> list[str]:
    """§ 6 of the main report: the two readings side by side and the validation."""
    g, v = stats["summary"]["gov_window"], stats["summary"]["gov_window"]["validation"]
    return ["", "**GOV — деревья и окно (H8710)** (окно ±5 от заголовочного слова во всех 270 текстах против базы класса "
            "текстов; `gov_window` — до прогона):", "",
            "| прочтение | проверимо | TRUE | OVERSTATED | FALSE | UNTESTABLE |", "|---|---:|---:|---:|---:|---:|",
            *_rows(g), "",
            f"- **Валидация по П4:** {v['sample_size']} попадание прочитано в корпусе, ложных {v['false']} "
            f"({pc(v['false_share'], 0)}, ДИ {ci(v['wilson95'])} %) при пороге 10 % — "
            + ("окно стало вердиктом GOV." if g["status"] == "official" else "окно не прошло, вердикты — черновик")
            + f"; подробности: [`{COMPANION}`]({COMPANION}).",
            "- PERIOD `probe_gap` той же функцией: " + "; ".join(f"{x['id']} {x['verdict_fact']}" for x in g["period_probe_gap"])
            + "; adjudication остаётся."]


def report(stats: dict, val: dict) -> str:
    """the companion report: method, both readings, every hit read, every GOV claim read twice."""
    g, v = stats["summary"]["gov_window"], stats["summary"]["gov_window"]["validation"]
    gov = [r for r in stats["claims"] if "window" in r]
    L = ["# GOV по окну: деревья и оконный зонд (H8710)", "",
         "_Created: 29-11-2026 · Last updated: 29-11-2026 · H6058 · H8710 · исполнитель GLM-5.4 (`glm-5.4`) · "
         "машиночитная таблица: "
         "[`data/mw_claim_stats.json`](data/mw_claim_stats.json) · файл валидации: "
         "[`data/mw_gov_window_validation.json`](data/mw_gov_window_validation.json)_", "",
         "## 1. Метод", "",
         "Семейство GOV — утверждения управления («with instr.», «gen. or loc.»). Деревья зависимостей покрывают 3,9 % "
         "токенов корпуса, поэтому утверждение читается вторым зондом: именные токены с падежом (NOUN, PROPN, PRON, ADJ) в "
         f"окне ±{g['window_size']} токенов от каждого токена заголовочного слова, во всех 270 текстах; доля заявленного падежа "
         "сравнивается с базой класса текстов (veda · sutra · epic · purāṇa · classical), избыток = (доля − база) / "
         f"(1 − база). Экспозиция — {g['exposure_min']} падёжных токенов окна; TRUE при избытке ≥ 0,10 и значимом "
         "обогащении, OVERSTATED при ≥ 0,05, иначе FALSE. Всё записано до первого прогона (коммит `0cf5b31`): параметры — "
         "в блоке `gov_window` [`data/mw_preregistration.json`](data/mw_preregistration.json), зарегистрированный текст — "
         "дословно в [`data/mw_preregistration_gov_window.json`](data/mw_preregistration_gov_window.json); пороги после "
         "результата не двигались.", "",
         "## 2. Два прочтения", "",
         "| прочтение | проверимо | TRUE | OVERSTATED | FALSE | UNTESTABLE |", "|---|---:|---:|---:|---:|---:|",
         *_rows(g), "",
         f"Окно добавляет {g['gained']} проверимых к {g['tree']['judged']} древесным; в {g['conflict']} случаях оба "
         f"прочтения проверимы и расходятся; ниже экспозиции — {g['window']['untestable_reasons'].get('below-exposure', 0)}, "
         "леммы нет в DCS — " + str(g["window"]["untestable_reasons"].get("lemma-not-in-dcs", 0)) + ", «(comp.)» — "
         + str(g["window"]["untestable_reasons"].get("no-relation", 0)) + ".", "",
         "## 3. Валидация по П4", "",
         f"Зерном 8710 засеяно попаданий: {v['sample_size']} — по одному на каждое утверждение, проверимое окном "
         "(ключ засева = (id предложения × 2654435761 + индекс токена × 40503 + 8710) mod 2³²). Исполнитель прочитал "
         f"каждое против предложения корпуса: верных {v['n'] - v['false']}, ложных {v['false']} из {v['n']} "
         f"({pc(v['false_share'], 0)}, ДИ {ci(v['wilson95'])} %) при пороге 10 %. "
         + ("Валидация пройдена — оконное прочтение стало вердиктом GOV." if g["status"] == "official" else
            "**Валидация не пройдена**: оконные вердикты подаются как дополнение с пометкой «черновик», утверждения "
            "остаются непроверяемыми, как решили деревья. Ложное попадание — падеж принадлежит другому глаголу или "
            "другому существительному (родительный при другом слове), разрыв композита (`-tvāt`, `-tayā`, член "
            "композита), причастие или прилагательное согласуется, а не управляет."), "",
         "| № | утверждение | заголовочное слово | токен | падеж | вердикт | причина | id предложения | текст |",
         "|---:|---|---|---|---|---|---|---:|---|"]
    for i, h in enumerate(val.get("hits") or []):
        L.append(f"| {i} | {h['claim']} | {h['head']} ({h['head_idx']}) | {h['token']} ({h['hit_idx']}) | {h['case']} | "
                 f"{'ложно' if h.get('verdict') is False else 'верно' if h.get('verdict') else '—'} | {h.get('reason') or ''} | "
                 f"{h['sentence_id']} | {h['text']} |")
    L += ["", "## 4. Все прочтения GOV", "",
          "| id | лемма | MW | деревья | окно | токенов леммы | падёжных в окне | доля / база | избыток |",
          "|---|---|---|---|---|---:|---:|---|---:|"]
    for r in gov:
        w, u = r["window"], r["window"].get("union")
        share = f"{pc(u['share'])} / {pc(u['baseline'])}" if u else "—"
        L.append(f"| {r['id']} | {r['lemma']} | {r['m']} | {r['tree']['verdict_fact']} | {w['verdict_fact']} | "
                 f"{w.get('tokens', 0)} | {w.get('n', 0)} | {share} | {pc(u['excess']) if u else '—'} |")
    if g["period_probe_gap"]:
        L += ["", "## 5. Записи PERIOD `probe_gap`, прочитанные той же функцией", "",
              "| id | лемма | класс | падежи | прочтение | доля / база |", "|---|---|---|---|---|---|"]
        for x in g["period_probe_gap"]:
            for c in x["classes"]:
                L.append(f"| {x['id']} | {x['lemma']} | {c['class']} | {' or '.join(c['cases'])} | {c['verdict_fact']} | "
                         f"{c['number'].split(': ', 1)[-1].split('; excess')[0] if c['verdict_fact'] != 'UNTESTABLE' else '—'} |")
    L += ["", "## 6. Воспроизводимость", "", "```",
          "python MonierWilliams_1899/verify_mw_claims_dcs.py --window-sample   # засев валидации (файл выше)",
          "python -m mw_verify.window show <id предложения> <индекс попадания> <индекс заголовочного слова>",
          "python MonierWilliams_1899/verify_mw_claims_dcs.py && python MonierWilliams_1899/build_mw_claims.py",
          "```", "",
          "_Auto-generated by `build_mw_claims.py` (H8710) from `data/mw_claim_stats.json` and "
          "`data/mw_gov_window_validation.json`; no number in this report is typed by hand._"]
    return "\n".join(L) + "\n"


def _rows(g: dict) -> list[str]:
    def row(name, r):
        c = r["counts"]
        return f"| {name} | {r['judged']} | {c['TRUE']} | {c['OVERSTATED']} | {c['FALSE']} | {c['UNTESTABLE']} |"
    return [row("деревья — вердикт", g["tree"]), row("окно — " + ("вердикт" if g["status"] == "official" else "черновик"),
                                                   g["window"])]


__all__ = ["COMPANION", "ci", "finding", "block", "report"]
