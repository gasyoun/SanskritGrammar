"""Static witness tables for the Russian-first concordance (H8816)."""

# Свидетель → (страница/файл, где проверяется якорь, шаблон якоря).
ANCHOR_FILES = {
    "kochergina-lesson": ("KocherginaUchebnik_1998/Kochergina_unicode.mdx", r"^## Занятие {tail}\."),
    "knauer-fraza": ("KnauerFrazy_1908/Frazy-Knauer-03.05.2023.mdx", r"^#{{1,3}} Nr\. {tail}\b"),
    "zalizniak-1978-sec": (
        "ZalizniakOcherk_1978/Zalizniak-Ocherk_29-11-20-aligned.mdx",
        r"^§\s*{tail}\b|§\s*{tail}\b",
    ),
    "apte": ("ApteSyntax_1885/Apte-unicode.mdx", r"^\s*(?:\*\*)?§\s*{tail}(?:\*\*|\.|\s|$)"),
    "speyer": ("SpeyerSyntax_1886/Speyer-unicode.mdx", r"§\s*{tail}\b"),
}

# Русские свидетели, у которых ЕСТЬ текст в репозитории, но НЕТ конвенции локуса.
UNWIRED_RU = [
    (
        "frish",
        "Фриш, Хрестоматия т. II (переизд. 2022)",
        "BibliothecaSanscritica/FrishChrestomathyII_2022/FrishChrestomathyII_2022.mdx",
        "хрестоматийный источник упражнения (матрица D4); в репо только сопроводительная часть т. II (26 863 зн., 82 деванагари — алфавит-гид и библиография), корпуса текстов нет: плашки без текстового слоя (E_PUBLISH_MANIFEST.md), т. I (тексты) в репо отсутствует — проба 15-12-2026",
        "конвенция `frish:text-N` по нумерации издания заблокирована до оцифровки т. I (IDML/OCR — дни, вне партии); посев по леммам уроков — после оцифровки",
    ),
    (
        "lihushina",
        "Лихушина, Хрестоматия 2015",
        "BibliothecaSanscritica/LihushinaChrestomathy_2015/LihushinaChrestomathy_2015.mdx",
        "тексты для чтения после грамматики; упражнений Бюлера не повторяет",
        "конвенция `lihushina:text-N`; ожидаемая отдача — только уроки чтения (XXXIV+)",
    ),
    (
        "miller",
        "Миллер, Руководство (переизд. 2021)",
        "BibliothecaSanscritica/MillerRukovodstvo_2021/MillerRukovodstvo_2021.mdx",
        "иная грамматическая школа (не Бюлер); сравнимы только определения",
        "конвенция `miller:§N`; отдача низкая — вне первых партий",
    ),
    (
        "knauer-uchebnik-2021",
        "Кнауэр, Учебник (переизд. 2021)",
        "BibliothecaSanscritica/KnauerUchebnik_2021/KnauerUchebnik_2021.mdx",
        "грамматическая часть книги, из которой Frazy 1908 — упражнения; §-нумерация не сверена",
        "`knauer-uch:§N` после сверки §-нумерации с Frazy — ~1 ч разово",
    ),
]

# Файл в репо ≠ текст свидетеля в репо. Проба 15-12-2026 (строка GTD ZLN): единственный
# файл Фриша в репо несёт только сопроводительную часть т. II; корпус хрестоматии —
# плашки без текстового слоя, т. I (тексты) в репо нет. Переопределяет метку
# «текст в репо ✅», которую рендер раньше выводил по одному факту существования файла.
REPO_STATE_MARKS = {
    "frish": "текста свидетеля в репо нет — в репо только сопроводительная часть т. II; т. I (тексты) вне репо",
}

# Русские свидетели БЕЗ текста в эстейте (только вне репо / словарь).
ABSENT_RU = [
    (
        "kossovich",
        "Коссович, Учебник (1846; переизд. 2021, Bibliotheca X)",
        "текста в репозитории нет: источник — yadisk:Bibliotheca/X том; локально только словарь KOW",
        "оцифровка тома — дни, вне партии; до неё локусы не цитируемы",
    ),
    (
        "akshara",
        "Akshara — русские переводы санскритских текстов",
        "внешний корпус, в эстейте отсутствует",
        "онбординг корпуса + лицензия; вне партии",
    ),
]

RU_PREFIXES = {
    "kochergina-lesson",
    "knauer-fraza",
    "knauer-uch",
    "zalizniak-1978-sec",
    "zalizniak-1975",
    "zalizniak-2004",
    "talmud",
    "dhatu",
    "frish",
    "lihushina",
    "miller",
    "kossovich",
    "akshara",
}



