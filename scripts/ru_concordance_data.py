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
        "хрестоматийный источник упражнения (матрица D4); текст в репо есть, нумерованных текстов нет",
        "конвенция `frish:text-N` по нумерации издания — разовый проход ~30 мин, затем посев по лемме урока",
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



