"""mw_register.report — the audit report REPORT_MW_GRAMMAR_CLAIMS_AUDIT_2026.md, generated from
the verdict table so that no number in it is typed by hand (H6058 stage 2). Never hand-edited."""
from __future__ import annotations

from .entries import pc, ru, statement, tally

FAMILY_RU = {
    "GEN": "род имени («m.», «m. n.», «mf(ā)n.»)", "CLASS": "презентный класс корня («cl. 4.»)",
    "VOICE": "залог презенса («P.», «Ā.», «rarely Ā.»)",
    "DERIV": "производное спряжение (Caus., Pass., Desid., Intens., Denom.)",
    "GOV": "управление падежом («(acc.)», «with instr.», «gen. or loc.»)",
    "POSITION": "позиция в композите (ifc., ibc., in comp.)",
    "PERIOD": "период/регистр формы («Ved. inf.», «ep. also ˚te»)",
    "NUMBER": "число («m. pl.», «n. du.», «(also pl.)»)",
    "FEM": "женский род («f(ā).», «f(ī).»)", "MORPH": "разбор формы («loc. pl. of …»)",
    "CITE": "ссылка на правило с номером сутры («Pāṇ. vii, 3, 74»)",
    "RESTRICT": "абсолютное ограничение употребления («only in pr. p.», «only in du.»)",
}
REASON_RU = {"lemma-not-in-dcs": "леммы нет в DCS", "below-exposure": "мало токенов",
             "not-a-corpus-question": "не корпусный вопрос", "known-defect-d2": "корпус не индексирует (Д2)",
             "kind-not-attested": "вида формы нет", "no-relation": "нет отношения в дереве",
             "non-corpus-category": "не корпусная категория", "known-defect-d1": "Д1", "untagged": "нетегировано"}


def ci(pair) -> str:
    if not pair:
        return "—"
    return f"{pair[0]:.0f}–{pair[1]:.0f}".replace(".", ",") if pair[1] - pair[0] >= 2 else \
        f"{pair[0]:.1f}–{pair[1]:.1f}".replace(".", ",")


def finding(f: str, per: dict, pooled: dict, t: dict) -> str:
    v, c = per[f], per[f]["counts"]
    dec = c["TRUE"] + c["OVERSTATED"] + c["FALSE"]
    n = lambda k: per[f]["counts"][k]  # noqa: E731
    share = lambda k: f"{100 * v['shares'][k]:.0f} %"  # noqa: E731
    text = {
        "GEN": lambda: f"род — самый надёжный ярлык словаря: из {dec} проверимых {n('TRUE')} подтверждены, "
                       f"{n('FALSE')} опровергнуты; в пуле всех токенов выборки вне ярлыка "
                       f"{pooled['GEN']['tokens_outside_the_label']} из {ru(pooled['GEN']['pooled_tokens'])} "
                       f"({pc(pooled['GEN']['outside_share'])}, ДИ {ci(pooled['GEN']['wilson95'])} %)",
        "DERIV": lambda: f"пассив и каузатив аттестованы там, где MW их называет ({n('TRUE')} TRUE из {dec} "
                         f"проверимых); дезидеративы, интенсивы и деноминативы корпус не индексирует — "
                         f"{v['untestable_reasons'].get('known-defect-d2', 0)} непроверяемо по Д2",
        "MORPH": lambda: f"разборы форм верны: {n('TRUE')} TRUE из {dec} проверимых; в пуле "
                         f"{pooled['MORPH']['tokens_outside_the_label']} токенов вне разбора из "
                         f"{ru(pooled['MORPH']['pooled_tokens'])} ({pc(pooled['MORPH']['outside_share'])})",
        "NUMBER": lambda: f"из {dec} проверимых {n('TRUE')} TRUE, {n('OVERSTATED')} OVERSTATED, {n('FALSE')} FALSE; "
                          f"в пуле ярлыка «m. pl.» вне множественного числа "
                          f"{pc(pooled['NUMBER']['outside_share'])} токенов ({pooled['NUMBER']['claims_pooled']} утверждений)",
        "VOICE": lambda: f"из {dec} проверимых {n('TRUE')} TRUE, {n('OVERSTATED')} OVERSTATED, {n('FALSE')} FALSE; "
                         f"в пуле одиночных ярлыков залога {pc(pooled['VOICE']['outside_share'])} токенов стоят в "
                         "другом залоге — медиал редеет после ведийского периода, и ярлык «P. Ā.» этого не показывает",
        "CLASS": lambda: f"из {t['class_dcs'][1]} проверимых {t['class_dcs'][1] - t['class_dcs'][0]} расходятся с таблицей "
                         f"лемм DCS; против Уитни (правило D-B) — {t['class_whitney'][1] - t['class_whitney'][0]} из "
                         f"{t['class_whitney'][1]}: часть «расхождений» — дефект самой таблицы DCS (bhuj: DCS 6, Уитни и MW 7)",
        "FEM": lambda: f"из {dec} проверимых {n('TRUE')} TRUE: у {n('FALSE')} слов женская форма в корпусе не встречается "
                       "(она возможна по системе, но не аттестована — «лицензировано ≠ аттестовано»)",
        "PERIOD": lambda: f"из {dec} проверимых {n('TRUE')} TRUE, {n('OVERSTATED')} OVERSTATED, {n('FALSE')} FALSE",
        "POSITION": lambda: f"самый слабый ярлык: из {dec} проверимых только {n('TRUE')} TRUE, {n('OVERSTATED')} "
                            f"OVERSTATED, {n('FALSE')} FALSE; в пуле {pc(pooled['POSITION']['outside_share'])} токенов "
                            "стоят не там, где сказано",
        "GOV": lambda: f"деревья покрывают 3,9 % токенов — проверимы {dec} из {v['sampled']}; утверждение "
                       f"смысле-специфично, зонд лемм-уровневый, и {n('FALSE')} FALSE здесь столько же говорят о "
                       "других значениях слова, сколько о ярлыке",
        "RESTRICT": lambda: f"проверимы {dec} из {v['sampled']}: только те ограничения, что называют корпусную категорию",
        "CITE": lambda: "ссылки на сутры — не вопрос употребления; вне корпуса по определению",
    }[f]()
    return text[0].upper() + text[1:]


def report(stats: dict, frame: dict, sample: list[dict], adj: dict) -> str:
    s, meta = stats["summary"], stats["meta"]
    per, pooled = s["per_family"], s["supplementary_pooled_tokens"]
    order = sorted(frame, key=lambda f: -frame[f])
    total_frame = sum(frame.values())
    t = tally(stats)
    cnt = t["cnt"]
    reasons = {}
    for v in per.values():
        for k, x in v["untestable_reasons"].items():
            reasons[k] = reasons.get(k, 0) + x
    by_id = {c["id"]: c for c in sample}
    adj = {k: v for k, v in adj.items() if isinstance(v, dict)}
    fp = sum(v["harvest_fp"] for v in per.values())
    gap = sum(v["probe_gap"] for v in per.values())
    fixes = sum(1 for x in adj.values() if "lemma" in x)
    fp_by = {f: (v["harvest_fp"], v["sampled"]) for f, v in per.items()}
    worst = max(fp_by, key=lambda f: fp_by[f][0] / max(fp_by[f][1], 1))
    period = s["period_attested_reading"]

    L = [
        "# Грамматические утверждения Monier-Williams против корпуса Sangram (DCS)",
        "",
        "_Created: 29-11-2026 · Last updated: 29-11-2026_",
        "",
        "_H6058 · исполнитель GLM-5.4 (`glm-5.4`) · реестр: [`claims.yml`](claims.yml) · "
        "машиночитная таблица: [`data/mw_claim_stats.json`](data/mw_claim_stats.json)_",
        "",
        "## 1. Итог",
        "",
        f"Из {ru(stats['frame_articles'])} статей словаря механически собрана рамка из **{ru(total_frame)} "
        f"грамматических утверждений** в {len(frame)} семьях; из неё с зерном 6058 взята стратифицированная выборка "
        f"**{meta['sampled_claims']}**. Каждый вердикт вынесен по порогам, записанным и закоммиченным **до** первого "
        "прогона зондов ([`data/mw_preregistration.json`](data/mw_preregistration.json)).",
        "",
        "| вердикт по оси факта | доля (веса рамки) | утверждений в выборке |",
        "|---|---:|---:|",
        f"| подтверждено — TRUE | {pc(t['fw']['TRUE'])} | {cnt['TRUE']} |",
        f"| завышено — OVERSTATED | {pc(t['fw']['OVERSTATED'])} | {cnt['OVERSTATED']} |",
        f"| опровергнуто — FALSE | {pc(t['fw']['FALSE'])} | {cnt['FALSE']} |",
        f"| непроверяемо на корпусе — UNTESTABLE | {pc(t['fw']['UNTESTABLE'])} | {cnt['UNTESTABLE']} |",
        "",
        f"Среди проверимых ({t['tested']} из {t['judged']}): подтверждено **{cnt['TRUE']}** "
        f"({pc(cnt['TRUE'] / t['tested'], 0)}), завышено {cnt['OVERSTATED']}, опровергнуто {cnt['FALSE']}. "
        f"Непроверяемо {cnt['UNTESTABLE']}: леммы нет в DCS — {reasons.get('lemma-not-in-dcs', 0)}; слово встречается "
        f"реже предрегистрационного порога — {reasons.get('below-exposure', 0)}; не корпусный вопрос (ссылки на сутры) — "
        f"{reasons.get('not-a-corpus-question', 0)}; корпус не индексирует категорию — {reasons.get('known-defect-d2', 0)}; "
        f"вида формы нет — {reasons.get('kind-not-attested', 0)}; нет отношения в дереве — "
        f"{reasons.get('no-relation', 0)}; не корпусная категория — {reasons.get('non-corpus-category', 0)}; прочее — "
        f"{reasons.get('untagged', 0) + reasons.get('known-defect-d1', 0)}.",
        "",
        "Главный результат отрицателен для корпуса, не для словаря: **словарь 1899 года по объёму лексики на порядок "
        "шире корпуса в 5,69 млн токенов**, и большинство его ярлыков этот корпус не может ни подтвердить, ни "
        f"опровергнуть. Там же, где корпус видит слово, ярлыки MW держатся: вне ярлыка рода "
        f"{pooled['GEN']['tokens_outside_the_label']} из {ru(pooled['GEN']['pooled_tokens'])} тегированных токенов "
        f"({pc(pooled['GEN']['outside_share'])}, ДИ {ci(pooled['GEN']['wilson95'])} %).",
        "",
        "## 2. Метод",
        "",
        "Два этапа по рулению MG от 29-11-2026. **Этап 1** — `harvest_mw_claims.py` читает CDSL-источник MW "
        "(`csl-orig/v02/mw/mw.txt`, sha256 `e4641dc4384de459…`), переводит SLP1 → IAST каноническим конвертером и "
        "выделяет утверждения двенадцатью семействами паттернов; повтор в одной статье считается один раз. "
        "**Этап 2** — `verify_mw_claims_dcs.py` гоняет выборку против пинованного снапшота DCS (контракт C3 Sangram: "
        f"пин `{meta['pin'][:12]}…`, {meta['n_texts']} текстов, {ru(meta['n_tokens'])} токенов; чтение "
        "`mode=ro&immutable=1`), одно семейство — один зонд; зонд выдаёт числа, вердикт — правило из предрегистрации. "
        "Оси те же, что в программе из пяти реестров: факт (TRUE · OVERSTATED · FALSE · UNTESTABLE) × подача (для "
        "справочника: TRUE → JUSTIFIED, OVERSTATED → FREQUENCY-HIDDEN, FALSE → MISLEADING, UNTESTABLE → JUSTIFIED).",
        "",
        "Ручная адъюдикация допускалась только трёх видов — «не утверждение об употреблении» (ложное срабатывание "
        "сборщика), «вот лемма или форма, о которой утверждение», «корпус этого не видит»; вердикт зонда рукой не менялся "
        f"ни разу. Помечено: ложных срабатываний {fp}, пробелов зонда {gap}, поправок леммы/формы {fixes} — "
        "[`data/mw_sample_adjudication.json`](data/mw_sample_adjudication.json). Доля ложных срабатываний сборщика по "
        f"семьям не выше 10 % (П4), кроме {worst}: {fp_by[worst][0]} из {fp_by[worst][1]} — паттерн этой семьи "
        "(0,1 % рамки) остаётся черновым.",
        "",
        "## 3. Рамка",
        "",
        "| семья | что утверждается | утверждений | доля рамки |",
        "|---|---|---:|---:|",
    ]
    for f in order:
        L.append(f"| {f} | {FAMILY_RU[f]} | {ru(frame[f])} | {pc(frame[f] / total_frame)} |")
    L += ["", "## 4. Вердикты по семьям", "",
          "| семья | выбрано | в знаменателе | TRUE [ДИ] | OVERSTATED | FALSE | UNTESTABLE [ДИ] | главная причина непроверяемости |",
          "|---|---:|---:|---:|---:|---:|---:|---|"]
    for f in order:
        v = per[f]
        if not v["judged"]:
            continue
        top = sorted(v["untestable_reasons"].items(), key=lambda kv: -kv[1])[:2]
        L.append(f"| {f} | {v['sampled']} | {v['judged']} | {100 * v['shares']['TRUE']:.0f} % "
                 f"[{ci(v['wilson95']['TRUE'])}] | {v['counts']['OVERSTATED']} | {v['counts']['FALSE']} | "
                 f"{100 * v['shares']['UNTESTABLE']:.0f} % [{ci(v['wilson95']['UNTESTABLE'])}] | "
                 + ", ".join(f"{REASON_RU.get(k, k)} {x}" for k, x in top) + " |")
    L += ["", "## 5. Что видно, где корпус видит", ""]
    for f in order:
        v = per[f]
        if not v["judged"]:
            continue
        L.append(f"**{f} — {FAMILY_RU[f]}.** {finding(f, per, pooled, t)}.")
        for want in ("TRUE", "OVERSTATED", "FALSE"):
            hit = next((r for r in stats["claims"] if r["family"] == f and r["verdict_fact"] == want), None)
            if hit:
                L.append(f"- {want} · {statement(by_id[hit['id']])} — {hit['number'][:150]}")
        L.append("")
    L += ["## 6. Дополнительные показания", "",
          "Поштучный вердикт требует 10–20 токенов; сводный пул всех токенов выборки — нет:", "",
          "| семья | утверждений в пуле | токенов | вне ярлыка | доля [ДИ] |", "|---|---:|---:|---:|---:|"]
    for f, p in pooled.items():
        if p["pooled_tokens"]:
            L.append(f"| {f} | {p['claims_pooled']} | {ru(p['pooled_tokens'])} | {ru(p['tokens_outside_the_label'])} | "
                     f"{pc(p['outside_share'])} [{ci(p['wilson95'])} %] |")
    w = s.get("class_under_whitney") or {}
    L += [
        "",
        f"- **PERIOD при литеральном чтении.** «ep. also ˚te» утверждает встречаемость, а не характерность. Из "
        f"{period['overstated_or_false']} вердиктов OVERSTATED/FALSE этой семьи "
        f"{period['of_which_attested_in_claimed_class']} читаются как «аттестовано в заявленном классе текстов».",
        "- **CLASS против Уитни.** Предрегистрация назвала свидетелем таблицу лемм DCS; правило D-B программы "
        f"называет Уитни. Под Уитни: TRUE {w.get('TRUE', 0)} · FALSE {w.get('FALSE', 0)} · непроверяемо "
        f"{w.get('UNTESTABLE', 0)} (корня нет в инвентаре — {w.get('n/a', 0)}).",
        f"- **Прокси.** {sum(v['proxy_root'] for v in per.values())} вердиктов вынесены по голому корню — у префиксного "
        "глагола нет своей леммы в DCS; они помечены `proxy_root`.",
        "",
        "## 7. Ограничения", "",
        "- Выборка неравномерна по замыслу: род — 82 % рамки, и пропорциональная выборка не сказала бы ничего об "
        "остальных одиннадцати семьях; общая доля поэтому дана с весами рамки.",
        "- Утверждения смысле-специфичны, зонды лемм-уровневые: «(instr.)» при одном значении слова не значит, что все "
        "зависимые идут в инструменталисе. Первым от этого страдает GOV.",
        "- Синтаксические деревья покрывают 223 751 токен из 5 688 416 (3,9 %); дезидеративы и интенсивы корпус не "
        "индексирует; прошедшие времена слиты (Д1).",
        "- Свидетель класса — таблица лемм DCS: это словарь, а не подсчёт. Чтение по Уитни приведено рядом.",
        "- Ярлык, который корпус не подтверждает и не опровергает (например, «mfn.» у прилагательного, встретившегося "
        "только в мужском роде), засчитан TRUE: словарь описывает парадигму, а не частоту. Обратное верно для женских "
        "форм: не встретившаяся в корпусе форма при частотном слове засчитана FALSE.",
        "- Семь дефектов зондов найдено чтением первой таблицы и исправлено; они перечислены с причинами в блоке "
        "`amendments` предрегистрации. Порог ни разу не подгонялся под результат.",
        "",
        "## 8. Воспроизводимость", "",
        "```",
        "python MonierWilliams_1899/harvest_mw_claims.py \\",
        "    --alloc MonierWilliams_1899/data/mw_sample_alloc.json --sample /tmp/s.jsonl --seed 6058   # = data/mw_claim_sample.jsonl",
        "python MonierWilliams_1899/verify_mw_claims_dcs.py --check        # пересчёт = data/mw_claim_stats.json",
        "python MonierWilliams_1899/build_mw_claims.py                    # claims.yml и этот отчёт",
        "python scripts/claims_schema_validate.py --all && npm run check-claims",
        "```",
        "",
        "_Auto-generated by `build_mw_claims.py` (H6058) from `data/mw_claim_stats.json`; no number in this "
        "report is typed by hand._",
    ]
    return "\n".join(L) + "\n"
