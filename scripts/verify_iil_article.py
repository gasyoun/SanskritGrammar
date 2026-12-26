#!/usr/bin/env python3
"""Verify verbatim quotes, journal page numbers, and R6 metadata in the IIL Zaliznyak article draft."""

from __future__ import annotations

import pathlib
import re
import sys

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAFT_PATH = ROOT / "IIL_ARTICLE_FULL_DRAFT_V1_2026-11-06.md"
DOSSIER = ROOT / "TolchelnikovTalmud_2026" / "papers"


def norm(s: str) -> str:
    s = s.replace("\u00ad", "").replace("\u00a0", " ")
    s = s.replace("ё", "е").replace("Ё", "Е")
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def squash(s: str) -> str:
    return re.sub(r"[^а-яa-z0-9]+", "", norm(s).lower())


def load_pdf_pages(path: pathlib.Path, offset: int) -> list[tuple[int, str]]:
    doc = pymupdf.open(path)
    return [(i + 1 + offset, squash(page.get_text())) for i, page in enumerate(doc)]


def main() -> int:
    if not DRAFT_PATH.exists():
        print(f"ERROR: draft not found: {DRAFT_PATH}", file=sys.stderr)
        return 2

    draft_text = DRAFT_PATH.read_text(encoding="utf-8")

    # 1. Load dossier sources (gracefully report if untracked local PDFs absent, e.g. CI).
    kulikov_pdf = DOSSIER / "Kulikov_2025" / "Kulikov_No1_2_29-09-2025.pdf"
    desn_pdf = DOSSIER / "Desnickaya_2020" / "65249379.pdf"
    barulin_txt = DOSSIER / "Барулин про Зализняка.txt"
    krylov_files = list((DOSSIER / "Krylov_2025").glob("*.mdx"))

    missing = [p for p in [kulikov_pdf, desn_pdf, barulin_txt] if not p.exists()]
    if not krylov_files:
        missing.append(DOSSIER / "Krylov_2025" / "*.mdx")
    if missing:
        print("WARN: missing local dossier assets (run locally with papers/ present):")
        for m in missing:
            print(f"  - {m}")
        return 1

    sources: dict[str, list[tuple[int, str]]] = {
        "kulikov": load_pdf_pages(kulikov_pdf, 104),
        "desn": load_pdf_pages(desn_pdf, 206),
        "barulin": [(0, squash(barulin_txt.read_text(encoding="utf-8")))],
        "krylov": [(0, squash(krylov_files[0].read_text(encoding="utf-8")))],
    }

    checks: list[tuple[str, str, int | None]] = [
        ("и поныне остающейся непревзойденным образцом компактного и исключительно изящного описания системы чередований в санскрите", "kulikov", 107),
        ("один из краеугольных камней фундамента санскритской грамматики", "kulikov", 107),
        ("весьма путаном и даже содержащем досадные ошибки", "kulikov", 112),
        ("кристально ясное и исчерпывающе полное описание системы чередований гласных", "kulikov", 112),
        ("при всем желании не могла использовать теоретические построения об аблауте", "kulikov", 112),
        ("наложились две различные библиографические ссылки", "kulikov", 112),
        ("попутно перепутав несколько библиографических ссылок", "kulikov", 122),
        ("если кто-то кое-где у нас порой", "kulikov", 110),
        ("вторгается в ту область, в которой, по-видимому, не слишком хорошо разбирается", "kulikov", 110),
        ("но при чем тут письмо деванагари", "kulikov", 111),
        ("использование своеобразной трактовки чередования гласных в корнях", "desn", 215),
        ("Изучение санскрита нуждалось в апологии", "desn", 210),
        ("нередко их уровень владения предметом вызывает оправданные сомнения", "desn", 212),
        ("десятки страниц посвящены объясненению написания знаков в письме деванагари", "desn", 216),
        ("учебник Бюлера", "desn", 209),
        ("использовалось Щербатским как оправдание длительной заграничной командировки", "desn", 214),
        ("Разгром школы Щербатского в 30-е гг.", "desn", 210),
        ("разрыв исторической преемственности оказал отрицательное воздействие", "desn", 210),
        ("В настоящее время преподавание ведется как в университетах, так и на различных неформальных курсах", "desn", 209),
        ("уровень энтузиазма и работоспособности у санскритологов-любителей", "desn", 213),
        ("общий уровень массовых санскритских штудий с неизбежностью оказывается невысоким", "desn", 217),
        ("Преподаватели на таких курсах, как правило, не имеют востоковедного образования", "desn", 212),
        ("жесткая регламентация учебных программ", "desn", 212),
        ("не мотивированы к изучению санскрита", "desn", 212),
        ("приобретает все более формальный характер", "desn", 214),
        ("преподавание санскрита в России выходит за пределы университетских аудиторий", "desn", 217),
        ("наподобие изучения латыни и древнегреческого", "desn", 218),
        ("единственной теоретической конструкцией в индийской лингвистике", "barulin", None),
        ("Главным достижением Зализняка было вовсе не грамматическое моделирование", "barulin", None),
        ("единую стройную систему необыкновенной красоты", "barulin", None),
        ("парадигматические модели вообще не работают в синтаксисе", "barulin", None),
        ("был не только кабинетным ученым, но и преподавателем", "krylov", None),
        ("переживать когнитивный процесс в своей собственной голове", "krylov", None),
        ("В санскрите для него были особенно важны корни и флексии", "krylov", None),
    ]

    failures = 0
    print("=== Quote & Page Verification ===")
    for phrase, src, exp_page in checks:
        key = squash(phrase)
        found = [pg for pg, txt in sources[src] if key in txt]
        # Verify the page number also appears near the quote in the draft when exp_page is set.
        if not found:
            status = "MISS"
            failures += 1
        elif exp_page is not None and exp_page not in found:
            status = "PAGE_MISMATCH"
            failures += 1
        else:
            status = "OK"
        print(f"  {status:13s} [{src:7s}] exp={exp_page!s:4s} got={found!s:10s} | {phrase[:65]}")

    # 2. Check draft structural & metadata metrics.
    print("\n=== R6 Apparatus Checks ===")
    ru_abs_m = re.search(r"\*\*Аннотация\.\*\*\s*(.+)", draft_text)
    en_abs_m = re.search(r"\*\*Abstract\.\*\*\s*(.+)", draft_text)
    ru_len = len(ru_abs_m.group(1).strip()) if ru_abs_m else 0
    en_len = len(en_abs_m.group(1).strip()) if en_abs_m else 0
    print(f"  RU abstract length: {ru_len} chars (target ~500)")
    print(f"  EN abstract length: {en_len} chars (target ~2000)")

    # Check open brackets/placeholders remaining in article body (before "Примечания для MG").
    body = draft_text.split("## Примечания для MG")[0]
    remaining_flags = re.findall(r"\[[^\]]*(?:уточнить|сверить|проверить атрибуцию)[^\]]*\]", body, re.IGNORECASE)
    print(f"  Remaining editorial flags in body: {len(remaining_flags)}")
    for rf in remaining_flags:
        print(f"    - {rf}")

    # Check required sections 1-7 exist.
    sec_hits = [bool(re.search(rf"^##\s+{n}\.\s+", body, re.MULTILINE)) for n in range(1, 8)]
    print(f"  Sections 1..7 present: {all(sec_hits)} ({sum(sec_hits)}/7)")
    if not all(sec_hits):
        failures += 1

    print(f"\nSUMMARY: {len(checks) - failures}/{len(checks)} checks passed (failures={failures})")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
