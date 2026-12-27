#!/usr/bin/env python3
"""Generate source-bound instructional feedback for the Emeneau learner layer.

Uses only the existing gold rows, curated distractor notes, concordance and
crosswalk. Does not change answer keys or try to infer a learner's thoughts.
"""
from pathlib import Path
import argparse
import csv
import json

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "emeneo_sandhi"
ED = DATA / "editorial"
OUTPUT = ED / "feedback.json"

RULE_STEPS = {
 "E41": ["Распознайте pragṛhya: гласная окончания двойственного числа не соединяется с последующей гласной."],
 "E42": ["На стыке a/ā + дифтонг выбирается vṛddhi, а не guṇa; сопоставьте второй гласный."],
 "E43": ["На стыке a/ā + неоднородный простой гласный берётся guṇa второго: i→e, u→o, ṛ→ar."],
 "E44": ["Два однородных простых гласных сливаются в один соответствующий долгий гласный."],
 "E45": ["Конечный простой гласный переходит в соответствующий полугласный: i/y, u/v, ṛ/r. Начальный гласный второго слова сохраняется."],
 "E46": ["После конечного e/o начальное краткое a исчезает; в данной записи его отсутствие показывает avagraha (апостроф)."],
 "E47": ["e перед иной гласной (не a) переходит в a. Начальную гласную второго слова сохраняйте; не выполняйте новое слияние a+гласная."],
 "E48": ["Конечный элемент дифтонга au/āu перед гласной даёт v; в данном примере получается āv. Начальный гласный второго слова сохраняется."],
 "E50": ["Конечное -as перед начальным a даёт o.", "Начальное a второго слова выпадает; в записи это отмечается avagraha."],
 "E51": ["Конечное -as перед иной гласной, чем краткое a, теряет s. Оставшееся a и следующая гласная не сливаются заново."],
 "E52": ["Указательное местоимение sas/eṣas перед согласной теряет конечное s. Особое условие важнее общей обработки s перед r."],
 "E53": ["Конечное -as перед звонкой согласной даёт -o; начальная согласная второго слова сохраняется."],
 "E55": ["Конечное -ās перед звонкой согласной или гласной теряет s, но сохраняет долгое ā; не применяйте E56 повторно."],
 "E56": ["Перед начальным r конечное s/r исчезает.", "Предшествующий краткий простой гласный удлиняется, начальное r сохраняется."],
 "E57": ["Перед заданным глухим согласным конечное s/r даёт visarga ḥ; для этого стыка дальнейшей замены в сибилянт нет."],
 "E60": ["Конечное m перед согласной заменяется знаком anusvāra ṃ. Начальный согласный следующего слова сохраняется."],
 "E61": ["Конечный n после краткого гласного перед гласной удваивается; второй гласный сохраняется."],
 "E62": ["Конечный n перед глухим палатальным/дентальным/ретрофлексным смычным даёт anusvāra и соответствующий сибилянт (ś/s/ṣ)."],
 "E63": ["Конечный n принимает место следующего звонкого смычного — здесь палатальный ñ перед j. Начальное слово не изменяется."],
 "E64": ["Перед ś конечный n переходит в палатальный ñ.", "В этом учебном чтении ś переходит в ch."],
 "E65": ["Конечный n перед l даёт назализованный l; в ключе пособия используется запись ṃl. Следующее l сохраняется."],
 "E67": ["Конечный t перед палатальным/ретрофлексным смычным принимает его место артикуляции. В данном глухом контексте остаётся глухой."],
 "E68": ["Конечный t перед l полностью уподобляется l; в сложном слове сохраняются оба l."],
 "E69": ["Перед носовым смычный может стать носовым своего места. Для k это ṅ; учебный ключ выбирает носовую ассимиляцию, не утверждая исключительность всех вариантов записи."],
 "E71": ["Конечный глухой смычный перед звонким или гласным озвончается в своём месте артикуляции, без произвольного изменения соседних звуков."],
}

NO_CHANGE = {
 "ESD-0005": (["На стыке a+p второй звук согласный; правило слияния двух гласных E44 не применяется."],[44]),
 "ESD-0007": (["На стыке a+n нет соседства двух гласных; конечное a сохраняется."],[44]),
 "ESD-0008": (["После конечного m идёт гласный a, поэтому E60 (m→ṃ перед согласной) не применяется."],[60]),
 "ESD-0019": (["На стыке a+p гласная перед согласным не сливается и не удлиняется."],[44]),
 "ESD-0020": (["Конечный r перед звонким bh остаётся r. При описательной промежуточной записи через visarga нужно восстановить r (E57→E58); результат внешне неизменен."],[57,58]),
 "ESD-0022": (["Начальный kh не является ch; E49 об удвоении ch после гласной не применяется."],[49]),
 "ESD-0036": (["Конечный n перед k сохраняется в этом ключе; E60 относится к m, а E62 имеет другую группу следующих смычных."],[60,62]),
 "ESD-0037": (["Конечный n перед p сохраняется; не переносите m→ṃ на n."],[60,62]),
 "ESD-0041": (["Перед t конечное a не удлиняется, потому что нет второго гласного."],[44]),
 "ESD-0053": (["Начальное p глухое, поэтому конечный t не озвончается по E71."],[71]),
 "ESD-0060": (["Перед bh конечное a сохраняется. Конец второго слова bhos находится вне данного стыка."],[44,54]),
 "ESD-0062": (["m перед гласным i не заменяется ṃ; E60 требует согласного."],[60]),
 "ESD-0064": (["Начальное k глухое; t сохраняется, E71 не применяется."],[71]),
 "ESD-0065": (["Конечный m перед e остаётся m; E60 требует согласного."],[60]),
 "ESD-0075": (["Дано kadā + cit: перед простым c не применяется удвоение ch по E49; долгота ā сохраняется."],[49]),
 "ESD-0080": (["На стыке a+k нет слияния гласных или удвоения ch; оба слова сохраняются."],[44,49]),
}

RESTORED_ERRORS = {
 "ESD-0096": {
   "jñāna īśa": "Пропущено слияние a + ī по E43.",
   "jñānīśa": "Выбран долгий ī вместо guṇa e; гласные неоднородны.",
   "jñānaiśa": "Выбрана vṛddhi ai вместо guṇa e; ī — простой гласный, не дифтонг."
 },
 "ESD-0097": {
   "tat ḍiṇḍima": "Пропущена ассимиляция t к ретрофлексному ḍ.",
   "tadḍiṇḍima": "Смычный озвончён, но место артикуляции осталось dental d, нужно сначала ретрофлексное.",
   "taṭḍiṇḍima": "Место артикуляции исправлено на ṭ, но не выполнено озвончение перед ḍ."
 },
 "ESD-0098": {
   "vidyut lekhā": "Пропущена полная ассимиляция t+l по E68.",
   "vidyudlekhā": "Ограничились озвончением t→d вместо полной ассимиляции t→l.",
   "vidyulekhā": "Ассимиляция дала l, но одно из двух l потеряно."
 }
}

def table(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def parts(question):
    if question.startswith("Retain the sentence boundary"):
        return ["iti.", "sas"]
    text = question.split(": ", 1)[1].split(" — ", 1)[0]
    return text.split(" + ")

def first_diff(expected, actual):
    i = 0
    while i < min(len(expected), len(actual)) and expected[i] == actual[i]:
        i += 1
    return (i + 1, expected[i:i+1] or "∅", actual[i:i+1] or "∅")

def rule_steps(row, words):
    did, label, answer = row["id"], row["rule"], row["answer"]
    refs = [int(n) for n in label[1:].split("+E")] if label != "E-none" else []
    status = "SANDHI"
    steps = ["Дано: " + " + ".join(words) + ". Рассматриваем только указанный стык."]
    if did == "ESD-0067":
        status = "PUNCTUATION"
        steps += ["Между iti. и sas есть граница предложений; это контроль пунктуации, не обычный стык внешней сандхи."]
    elif did == "ESD-0093":
        status = "REVIEW_REQUIRED"
        steps += ["Сопоставьте vāk + hasta + vant с E70→E71. Золотой набор сохраняет специальный вариант vāghastavant, а опубликованный редакционный ключ группы 248 даёт vāgghastavant. До выбора редакции оба источника показываются отдельно."]
        refs = [70,71]
    elif label == "E-none":
        detail, refs = NO_CHANGE[did]
        steps += detail
    elif label in ("E57+E58", "E57+E59"):
        left = words[0]
        assert left[-1] in "sr"
        steps += ["Описательный первый этап E57: " + left + " → " + left[:-1] + "ḥ."]
        if label == "E57+E58":
            steps += ["Перед звонким звуком E58 возвращает r; второй член сохраняется."]
        else:
            first = words[1][0]
            target = {"c":"ś", "ṭ":"ṣ", "t":"s"}[first]
            steps += [f"По E59 перед {first} visarga заменяется на {target} соответствующего места."]
            if did == "ESD-0078":
                steps += ["Итоговое s совпадает с исходным s, но описательная цепочка E57→E59 действительно применена."]
    elif label == "E66+E67":
        steps += ["По E66 начальное ś после t превращается в ch: промежуточно tat + chabda.",
                  "По E67 t принимает палатальное место c: c+ch, затем запись сложного слова без пробела."]
    elif label == "E67+E71":
        target = {"j":"c", "ḍ":"ṭ"}[words[1][0]]
        voice = {"j":"j", "ḍ":"ḍ"}[words[1][0]]
        steps += [f"E67: конечный t принимает место начального смычного, промежуточно {target}.",
                  f"E71: перед звонким смычным {words[1][0]} происходит озвончение {target}→{voice}."]
    else:
        steps += RULE_STEPS[label]
    if did == "ESD-0092":
        steps += ["Этот ключ использует ṅ; редакционная группа 247 сохраняет две традиции передачи носового. Не относите отличие записи само по себе к ошибке фонологии."]
    if status == "REVIEW_REQUIRED":
        steps += ["Ключ gold (не оценивать автоматически): " + answer + "."]
    else:
        steps += ["Результат по текущему ключу: " + answer + "."]
    return status, steps, refs

def diagnostic(row, words, wrong, curated, status, steps):
    did, answer = row["id"], row["answer"]
    if status == "REVIEW_REQUIRED":
        return {"kind":"ungraded-source-variant", "first_error":"Автоматический диагноз недопустим: источники дают разные чтения. Сопоставьте редакционный ключ и gold."}
    if status == "PUNCTUATION":
        if wrong == "iti sas":
            message = "Убрана граница предложения — это ошибка пунктуации, не правило сандхи."
        elif wrong == "iti.-sas":
            message = "Дефис заменил требуемое разделение после точки; это ошибка оформления."
        else:
            message = "Изменена форма второго слова; пунктуация сама по себе такой замены не требует."
        return {"kind":"punctuation", "first_error":message}
    entry = curated.get(did)
    if entry and wrong == entry["distractor"]:
        return {"kind":"rule-error-hypothesis", "first_error":entry["reason_ru"], "error_code":entry["error_code"]}
    if did in RESTORED_ERRORS and wrong in RESTORED_ERRORS[did]:
        return {"kind":"rule-error-hypothesis", "first_error":RESTORED_ERRORS[did][wrong]}
    if wrong == " ".join(words) and wrong != answer:
        return {"kind":"omitted-operation", "first_error":"В выбранном варианте стык оставлен без требуемого действия. Первый проверяемый шаг: " + steps[1]}
    if wrong == answer.replace(" ", "-") and wrong != answer:
        return {"kind":"notation-only", "first_error":"Звуковая последовательность соответствует ключу, но пробел заменён дефисом. Это различие записи, а не доказанная ошибка сандхи."}
    if wrong == answer + "ḥ":
        return {"kind":"extraneous-ending", "first_error":"Добавлен конечный ḥ вне указанного стыка. В задании нет условия для изменения этого окончания."}
    index, wanted, got = first_diff(answer, wrong)
    return {"kind":"observed-form-difference", "first_error":
            f"Первое различие в видимой строке, позиция {index}: ожидается «{wanted}», дано «{got}». По одному ответу нельзя установить порядок действий ученика. Сверьтесь с шагом: {steps[1]}"}

def build_feedback():
    rows = table(DATA / "emeneo_sandhi_drills.tsv")
    curated = {x["drill_id"]:x for x in table(ED / "distractors.tsv")}
    rule_index = {int(x["rule"]):x for x in table(ED / "rule-concordance.tsv")}
    groups = {did:x["group_id"] for x in table(ED / "crosswalk.tsv")
              for did in x["drill_ids"].split(",") if did}
    out = []
    for row in rows:
        did = row["id"]
        choices = row["choices"].split(" | ")
        assert len(choices) == len(set(choices)) == 4 and choices[0] == row["answer"]
        words = parts(row["question"])
        status, steps, refs = rule_steps(row, words)
        failures = {choice:diagnostic(row,words,choice,curated,status,steps) for choice in choices[1:]}
        out.append({"id":did,"group_id":groups[did],"rule":row["rule"],"category":row["category"],
                    "lesson":int(row["lesson"]),"question":row["question"],"answer":row["answer"],
                    "choices":choices,"context":row["context"],"words":words,
                    "grade_status":status,"steps":steps,"errors":failures,
                    "references":[{"rule":n,"whitney":rule_index[n]["whitney_urls"].split(";"),
                                   "panini":rule_index[n]["panini_urls"].split(";"),
                                   "status":rule_index[n]["status"]} for n in refs]})
    return out

def render_feedback(items):
    return json.dumps(items,ensure_ascii=False,indent=2)+"\n"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args = p.parse_args()
    data = render_feedback(build_feedback())
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf8") != data:
            raise SystemExit("CHECK FAIL: missing or stale Emeneau feedback")
    else:
        OUTPUT.write_text(data,encoding="utf8")
    print("Feedback data matches canonical rules and choices")

if __name__ == "__main__":
    main()
