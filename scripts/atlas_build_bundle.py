#!/usr/bin/env python3
"""Build the sanitised public Sangram atlas bundle (slot B1, H623).

Reads the private Uprava registries (MEGABOOK.md sections 6/9/11.2 and
interlinks_edges.tsv) plus curated structural constants, applies the
sanitisation denylist, and emits sangram/atlas/data/atlas.bundle.json.

Temperature split (see sangram/atlas/SANGRAM_ATLAS_DATA_CONTRACT.mdx):
  structural — stable explanatory structure, curated constants below with
               section references (source ontology, asset families, views);
  assessed   — dated author/registry assessments parsed live at build time
               (thesis scores/verdicts/gates, repo-edge statuses);
  volatile   — queues, claims, PR states, counters: NEVER emitted.

Usage:
  python scripts/atlas_build_bundle.py \
      [--uprava ../Uprava] [--out sangram/atlas/data/atlas.bundle.json] \
      [--generated-by "Fable 5 (claude-fable-5)"] [--date YYYY-MM-DD]
  python scripts/atlas_build_bundle.py --check   # freshness gate, writes nothing

The private sources are named (label only) in bundle provenance; no private
URL, path, or registry content ever enters the bundle. Validate the output
with scripts/atlas_validate_bundle.py before committing.
"""

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

CONTRACT_VERSION = "1.1.1"
DENYLIST_VERSION = "2026-07-11"

# ---------------------------------------------------------------------------
# Sanitisation: repos that never enter the public bundle.
# private  = GitHub-private repos (visibility checked 11-07-2026;
#            pwg-ru-data re-verified PRIVATE 28-08-2026 via gh, Q3
#            edges-audit follow-up — Uprava-side repo_graph_check DENYLIST
#            fixed in the same pass, keep-in-sync contract);
# local    = local-only working dirs with no public remote;
# unresolved = names in source registries with no resolvable public repo.
PRIVATE_REPOS = {"Uprava", "github-spine", "RuWritingStyles-corpus", "telegram-sanskrit-corpus", "pwg-ru-data"}
LOCAL_ONLY_REPOS = {"Sundara-commentaries", "prefaces_ieg", "samskrutam-crossword"}
UNRESOLVED_REPOS = {"YAT"}
DROP_REPOS = PRIVATE_REPOS | LOCAL_ONLY_REPOS | UNRESOLVED_REPOS

# Substrings that must never appear anywhere in the serialized bundle.
LEAKAGE_PATTERNS = [
    "github.com/gasyoun/Uprava",
    "github.com/gasyoun/github-spine",
    "github.com/gasyoun/pwg-ru-data",
    "RuWritingStyles-corpus",
    "telegram-sanskrit-corpus",
    "pwg-ru-data",
    "C:/Users",
    "C:\\Users",
    "GTD_NEXT_ACTIONS",
    "BOTTLENECKS.md",
    "NEXT_TASK_QUEUE",
    "@DECIDE",
    "@WAITING",
    "\U0001f512",  # 🔒 private-tier marker: private-tier rows must be dropped, not marked
]

# GitHub org per repo name for every public repo the source registries name.
SANSKRIT_LEXICON = {
    "ACC", "AMAR", "AP", "AP90", "ApteES", "BHS", "BOP", "BOR", "BUR", "CAE",
    "CCS", "DCS", "FRI", "GRA", "INM", "KNA", "KOW", "KRM", "LRV", "MCI", "MD",
    "MW72", "MWS", "PUI", "PWG", "PWK", "SCH", "SHS", "SKD", "STC", "VCP",
    "VEI", "Wil", "COLOGNE", "CORRECTIONS", "MWinflect", "cologne-skills",
    "csl-apidev", "csl-app", "csl-atlas", "csl-corrections", "csl-devanagari",
    "csl-doc", "csl-guides", "csl-inflect", "csl-newsletter", "csl-observatory",
    "csl-orig", "csl-pywork", "csl-santam", "csl-standards", "csl-websanlexicon",
    "csl-pyutil", "csl-ldev", "csl-lnum", "csl-westergaard", "csl-whitroot",
    "mw-dev", "PD",
    "sanskrit-lexicon.github.io", "sanskrit-util",
}
ORG_OVERRIDES = {
    "SanskritSpellCheck": "drdhaval2785",
    "buhler-sanskrit-book": "alexander-myltsev",
}
GASYOUN = {
    "AfanasiyNikitin", "BookIndex", "CommentaryStrategies", "IndologyScholars",
    "ORS-FAQ", "Retrieval-based-Voice-Conversion-WebUI", "RussianRamayana",
    "RuWritingStyles", "SamudraManthanam", "SanskritGrammar", "SanskritKaraoke",
    "SanskritLexicography", "SanskritRussian", "SOCKS5-VPS",
    "Systema-Sanscriticum", "VisualDCS", "WhitneyRoots", "ZettelkastenWiki",
    "kosha",
    "claude-config", "codex-config", "dcs-conllu", "rvlinks", "pwg-ru-data",
    "ruwritingstyles-obsidian", "IndologyArchiveAtlas", "SamasaChakram",
    "gasyoun.github.io", "message-intent-classifier",
}


def repo_org(name):
    if name in ORG_OVERRIDES:
        return ORG_OVERRIDES[name]
    if name in SANSKRIT_LEXICON:
        return "sanskrit-lexicon"
    if name in GASYOUN:
        return "gasyoun"
    return None


def slug(name):
    s = name.lower().replace("_", "-")
    s = re.sub(r"[^a-z0-9.-]+", "-", s).strip("-")
    return s


def internal_evidence(label_ru):
    return {"label_ru": label_ru, "visibility": "internal"}


def sanitize_evidence(text):
    """Strip private-hub names/URL stems from TSV evidence before it reaches the
    public bundle (LEAKAGE_PATTERNS scans the serialized output).

    One ordered substitution table: URL forms first, then bare private repo
    names, then ops-only tokens that must never surface publicly.
    """
    for pat, sub in (
        ("https://github.com/gasyoun/Uprava", "Uprava (приватный hub)"),
        ("https://github.com/gasyoun/github-spine", "github-spine"),
        ("https://github.com/gasyoun/pwg-ru-data", "приватный PWG-RU корпус"),
        ("pwg-ru-data", "приватный PWG-RU корпус"),
        ("RuWritingStyles-corpus", "приватный корпус RuWritingStyles"),
        ("telegram-sanskrit-corpus", "telegram-корпус"),
        ("GTD_NEXT_ACTIONS", "GTD"),
        ("BOTTLENECKS.md", "bottlenecks doc"),
        ("NEXT_TASK_QUEUE", "очередь задач"),
        ("@DECIDE", "DECIDE"),
        ("@WAITING", "WAITING"),
        ("C:/Users", "<local path>"),
        ("C:\\Users", "<local path>"),
        ("\U0001f512", "[private]"),
    ):
        text = text.replace(pat, sub)
    return text


def public_evidence(label_ru, url):
    return {"label_ru": label_ru, "url": url, "visibility": "public"}


# ---------------------------------------------------------------------------
# Structural constants — the closed source ontology (MEGABOOK §1.4, decision of
# 11-07-2026, H617), the value chain (§1.2) and the provenance chain (§8).
# These are stable explanatory structure; re-deriving them by parsing Russian
# prose would add fragility, not fidelity. Section refs are the provenance.

SOURCE_CLASSES = [
    ("class:dictionaries", "Словари: CDSL (csl-orig + словарные репозитории)", "top", ["2.1"], None),
    ("class:corpora", "Корпуса: ядро DCS + дополнительные свидетели", "top", ["2.4"], None),
    ("class:grammars", "Грамматики", "top", ["2.7"], None),
    ("class:grammars-traditional", "Традиционные трактаты (Pāṇini, dhātupāṭha, комментаторская традиция)", "top", ["2.7"], "class:grammars"),
    ("class:grammars-modern", "Современные учебные грамматики — главный акцент (Sangram)", "top", ["2.7"], "class:grammars"),
    ("class:grammars-machine", "Машиночитаемые правила и парадигмы", "top", ["2.7"], "class:grammars"),
    ("class:commentaries", "Комментарии (питающий слой)", "feeding", ["2.8"], None),
    ("class:translations", "Переводы (питающий слой)", "feeding", ["2.5", "3.4"], None),
    ("class:scans", "Сканы, издания и архивы (питающий слой)", "feeding", ["3.3", "3.4"], None),
]

VALUE_STAGES = [
    ("stage:sources", "Источники: словари, корпуса, грамматики", "value"),
    ("stage:verified-data", "Проверенные данные и методы", "value"),
    ("stage:research-pubs", "Исследования и публикации", "value"),
    ("stage:edu-products", "Образовательные продукты", "value"),
    ("stage:authority", "Научный авторитет и партнерства", "value"),
    ("stage:revenue", "Выручка и аудитория", "value"),
    ("stage:agents", "Агенты, навыки и организационная память", "value"),
]

PROVENANCE_STAGES = [
    ("stage:derived-dict", "Производные словарные данные: XML, headwords, roots", "provenance"),
    ("stage:derived-corpus", "Производные корпусные данные: SQLite, frequency, concordance", "provenance"),
    ("stage:derived-grammar", "Производные грамматические данные: правила, парадигмы, root crosswalks", "provenance"),
    ("stage:crosswalks", "Crosswalks и typed links", "provenance"),
    ("stage:assembly", "kosha / API / учебные карточки", "provenance"),
    ("stage:research", "Исследования и статьи", "provenance"),
    ("stage:learning-surfaces", "LMS, FAQ, free funnel", "provenance"),
    ("stage:citable-releases", "Цитируемые releases и DH-интерфейсы", "provenance"),
]

ONTOLOGY_EDGES = [
    # (source, target, kind) — closed relation set of MEGABOOK §1.4 applied in §8.
    ("class:commentaries", "class:corpora", "replenishes"),
    ("class:translations", "class:corpora", "replenishes"),
    ("class:scans", "class:dictionaries", "replenishes"),
    ("class:scans", "class:corpora", "replenishes"),
    ("class:scans", "class:grammars", "replenishes"),
    ("class:dictionaries", "stage:derived-dict", "generates"),
    ("class:corpora", "stage:derived-corpus", "generates"),
    ("class:grammars", "stage:derived-grammar", "generates"),
    ("class:corpora", "class:dictionaries", "attests"),
    ("class:corpora", "class:grammars", "attests"),
    ("stage:derived-dict", "stage:crosswalks", "crosslinks"),
    ("stage:derived-corpus", "stage:crosswalks", "crosslinks"),
    ("stage:derived-grammar", "stage:crosswalks", "crosslinks"),
    ("stage:crosswalks", "stage:assembly", "fills"),
    ("stage:crosswalks", "stage:research", "fills"),
    ("stage:assembly", "stage:learning-surfaces", "fills"),
    ("stage:research", "stage:citable-releases", "fills"),
]

VALUE_EDGES = [
    ("stage:sources", "stage:verified-data", "generates"),
    ("stage:verified-data", "stage:research-pubs", "fills"),
    ("stage:verified-data", "stage:edu-products", "fills"),
    ("stage:research-pubs", "stage:authority", "creates"),
    ("stage:edu-products", "stage:revenue", "creates"),
    ("stage:authority", "stage:verified-data", "strengthens"),
    ("stage:revenue", "stage:verified-data", "funds"),
    ("stage:agents", "stage:verified-data", "scales"),
    ("stage:agents", "stage:research-pubs", "scales"),
    ("stage:agents", "stage:edu-products", "scales"),
]

SURFACES = [
    ("surface:edu-funnel", "Учебные и funnel-поверхности"),
    ("surface:org-wide", "Все репозитории организации"),
]

# Asset families — MEGABOOK §12.2 (slot A3, H619), public slice only.
# 🔒 private-tier assets (Uprava hubs, RuWritingStyles-corpus, raw Telegram,
# corpus_lexicon bytes, kosha guhya) are intentionally ABSENT, per §12.3.
# Fields: id, label_ru, asset_types, owner repo, url, rights, prohibition_ru,
# rule_refs, consumers (repo names / surface ids).
ASSET_FAMILIES = [
    ("asset:transliteration", "Транскодирование IAST⇄SLP1⇄Devanāgarī + ключи нормализации",
     ["code"], "sanskrit-util", "https://github.com/sanskrit-lexicon/sanskrit-util",
     "quarantine", "Не перепечатывать SLP1-таблицу и не пере-выводить ловушки нормализации; iast_to_devanagari — только композиция to_slp1 → slp1_to_devanagari.",
     ["7.10"], ["csl-apidev", "csl-guides", "csl-atlas", "WhitneyRoots", "SanskritSpellCheck"]),
    ("asset:correction-pipeline", "Коррекционный конвейер словарей (updateByLine, make_xml, generate_dict.sh)",
     ["code", "workflow"], "csl-pywork", "https://github.com/sanskrit-lexicon/csl-pywork",
     "rights-gated", "Не форкать-и-править; исправление = change-файл + месячный пакетный PR; прямые пуши агентов в csl-orig запрещены.",
     ["7.7", "7.8"], ["csl-corrections", "csl-orig"]),
    ("asset:php-endpoints", "PHP dict-web endpoints (getword/servepdf/serveimg)",
     ["code"], "csl-websanlexicon", "https://github.com/sanskrit-lexicon/csl-websanlexicon",
     "open", "Чинить шаблон и регенерировать, не править пословарные копии; XSS/SQLi-hardening принадлежит шаблону.",
     ["7.11"], ["csl-apidev"]),
    ("asset:entry-render", "Python-рендер статей Cologne",
     ["code"], "kosha", "https://github.com/gasyoun/kosha/blob/main/app/render.py",
     "open", "Не ре-портировать PHP display-движок.",
     ["7.12"], ["kosha"]),
    ("asset:site-generator", "Генератор note/FAQ/wiki-сайтов",
     ["code"], "ZettelkastenWiki", "https://github.com/gasyoun/ZettelkastenWiki",
     "open", "Не писать генератор №5; csl-guides остается Docusaurus (lane split).",
     [], ["ORS-FAQ", "surface:edu-funnel"]),
    ("asset:translation-kit", "RU-переводческий кит (PWG→RU/EN, MW→RU) — один параметризуемый кит",
     ["code", "workflow"], "SanskritLexicography", "https://github.com/gasyoun/SanskritLexicography/tree/master/RussianTranslation",
     "rights-gated", "Не клонировать третий кит; дорогие окна только после preflight; TM/TMX-экспорт не публикуется.",
     ["7.22", "7.23"], ["SanskritRussian", "SanskritKaraoke"]),
    ("asset:cdsl-source-texts", "Тексты словарей CDSL (source spine, v02/<dict>/<dict>.txt)",
     ["data"], "csl-orig", "https://github.com/sanskrit-lexicon/csl-orig",
     "open", "Не редактировать напрямую; не строить второй коррекционный конвейер.",
     ["7.6", "7.7", "7.8"], ["csl-pywork", "csl-atlas", "kosha", "SanskritSpellCheck", "csl-websanlexicon", "csl-apidev", "csl-app"]),
    ("asset:dcs-corpus", "DCS-корпус: SQLite + lemma frequency (канонический ingest)",
     ["data"], "VisualDCS", "https://github.com/gasyoun/VisualDCS",
     "quarantine", "Не ре-парсить CoNLL-U (пять ingest-путей сведены к одному); частотности потреблять, не пересчитывать; UD Tense=Past смешивает аорист/перфект — слой-кандидат.",
     ["7.13", "7.14"], ["kosha", "WhitneyRoots", "MWS", "csl-apidev", "csl-atlas", "SanskritGrammar", "CommentaryStrategies", "SanskritKaraoke", "SanskritLexicography"]),
    ("asset:mw-roots", "Инвентарь MW-корней (mw_roots.tsv, count-locked)",
     ["data"], "csl-orig", "https://github.com/sanskrit-lexicon/csl-orig/blob/main/v02/mw/mw_roots.tsv",
     "open", "Никогда не ре-сканировать mw.txt под инвентарь корней; не путать с mw_etymology.tsv (деривация, не инвентарь).",
     ["7.16"], ["WhitneyRoots", "MWS"]),
    ("asset:union-headwords", "Union headwords (per-dict provenance)",
     ["data"], "SanskritLexicography", "https://github.com/gasyoun/SanskritLexicography/blob/master/HeadwordLists/union/union_headwords.tsv",
     "open", "Не пересобирать headword master.",
     ["7.15"], ["SanskritSpellCheck", "kosha"]),
    ("asset:mw-heritage-crosswalk", "MW↔Heritage crosswalk",
     ["data"], "SanskritLexicography", "https://github.com/gasyoun/SanskritLexicography/blob/master/HeadwordLists/mw_heritage_crosswalk.tsv",
     "rights-gated", "Не ре-хитить сайты INRIA; источник — GitHub-mirror darkone23 (LGPLLR).",
     ["7.17"], ["csl-guides"]),
    ("asset:dcs-cdsl-crosswalk", "DCS↔CDSL crosswalk",
     ["data"], "csl-apidev", "https://github.com/sanskrit-lexicon/csl-apidev/blob/main/simple-search/dcs_xref/dcs_cdsl_xref.tsv",
     "open", "Не пере-выводить joins DCS↔CDSL.",
     ["7.18"], ["csl-apidev"]),
    ("asset:sa-ru-alignment", "Sa→Ru выравнивание + TM/TMX (builders публичны, данные — нет)",
     ["data"], "SanskritLexicography", "https://github.com/gasyoun/SanskritLexicography/blob/master/RussianTranslation/src/build_corpus_lexicon.py",
     "rights-gated", "Не пере-выравнивать и не пере-переводить; не писать второй TMX-эмиттер или грейдер; JSONL/TMX не публикуются.",
     [], ["SanskritRussian", "SanskritKaraoke"]),
    ("asset:data-hub", "Data-hub: манифест datasets.json + data-v* релизы",
     ["data", "schema"], "kosha", "https://github.com/gasyoun/kosha/blob/main/data/manifest/datasets.json",
     "rights-gated", "Не встраивать копию dataset без строки манифеста; публичный tier отделен от закрытого; перед релизом — publish-safety.",
     ["7.21", "7.26"], ["csl-guides", "surface:org-wide"]),
    ("asset:typed-link-grammar", "Type-D link-ID grammar (устойчивые типизированные ссылки)",
     ["schema"], "SanskritGrammar", "https://github.com/gasyoun/SanskritGrammar/blob/main/TYPED_LINK_ID_GRAMMAR.md",
     "open", "Не минтить per-pilot ID; схема расширяет concordance_core, а не форкает его.",
     ["7.20"], ["CommentaryStrategies"]),
    ("asset:concordance-core", "Конкорданс словарь↔корпус (ядро matcher + stable locus ID)",
     ["schema", "code"], "kosha", "https://github.com/gasyoun/kosha/blob/main/scripts/concordance_core.py",
     "quarantine", "Не писать второй matcher; stable locus ID не зависит от web-хоста; relaxed/fuzzy match — кандидат до проверки.",
     ["7.19", "7.20"], ["kosha", "CommentaryStrategies"]),
    ("asset:ci-fanout", "CI и репо-гигиена fan-out (config-driven batch deploy)",
     ["workflow"], "COLOGNE", "https://github.com/sanskrit-lexicon/COLOGNE",
     "open", "Не писать CI руками per repo; PHP-репо анализирует Semgrep (в CodeQL нет PHP).",
     [], ["surface:org-wide"]),
    ("asset:docx-mdx-pipeline", "Word/PDF → MDX книжный конвейер (docx-to-md + rstTable)",
     ["workflow", "code"], "buhler-sanskrit-book", "https://github.com/alexander-myltsev/buhler-sanskrit-book",
     "open", "Не писать еще один Pandoc→MDX конвертер или grid-table рендерер; копии rstTable синхронизируются байт-в-байт.",
     [], ["buhler-sanskrit-book", "csl-guides", "SanskritGrammar"]),
]

# External stacks — MEGABOOK §12.3, public slice.
EXTERNAL_STACKS = [
    ("ext:samsaadhanii", "Samsaadhanii / SCL", "https://sanskrit.uohyd.ac.in/scl/", "GPL",
     "Живые JSON-API; кросс-валидация собственных данных.", "Не клонировать исходники (GPL)."),
    ("ext:heritage", "Heritage (INRIA)", "https://github.com/darkone23/Heritage_Resources", "LGPLLR",
     "Потреблять через GitHub-mirror darkone23.", "Не скрейпить sanskrit.inria.fr / gitlab.inria.fr (бот-стена)."),
    ("ext:dharmamitra", "DharmaMitra", "https://dharmamitra.org/", None,
     "GPU-морфология как поставщик; их MT-таксономия ошибок уже вшита в judges.", "Не изобретать собственную MT-таксономию."),
    ("ext:vedaweb", "VedaWeb", "https://vedaweb.uni-koeln.de/rigveda/", "CC BY 4.0",
     "Один bulk-export на всех потребителей.", "Не хитить API из каждого потребителя отдельно."),
    ("ext:gretil", "GRETIL (corpustei)", "https://gretil.sub.uni-goettingen.de/", "CC BY-NC-SA",
     "Локальный ingest для meter-QA и typo-проверок.", "Не включать в публичные релизы и bundles (NC)."),
    ("ext:vidyut", "vidyut (Ambuda)", "https://github.com/ambuda-org/vidyut", None,
     "Вендорить как движок флексии/лемматизации.", "Не писать собственную флексию."),
    ("ext:nagari", "Nagari (JS-транскодер)", "https://github.com/virtualvinodh/aksharamukha", None,
     "Вендоренная копия там, где уже вшита.", "Не добавлять новые вендоренные копии без строки в реестре."),
    ("ext:samskrtam-ru", "samskrtam.ru", "https://samskrtam.ru/", None,
     "Статические deep links (например, корневой указатель /z/).", "Не дублировать контент сайта в репозиториях."),
    ("ext:sanskrit-lexicon-scans", "sanskrit-lexicon-scans (GitHub Pages scan hosting)",
     "https://sanskrit-lexicon-scans.github.io/", None,
     "pwg-scan-index-campaign — 37 PWG/PWK page-scan link-target репозиториев (~11.2 GB) отдают сканы через app1/app2 на <dir>.",
     "Не дублировать сканы в других репозиториях; ссылаться на GH Pages хост."),
    ("ext:yui", "Yahoo! UI Library 2.6.0 (vendored)", "https://github.com/yui/yui2", "BSD",
     "Статические disp-ассеты, вендоренные в csl-westergaard/csl-whitroot (S1 coownership, H3373).",
     "Архивный апстрим; не обновлять вручную."),
    ("ext:agricidaniel-claude-seo", "claude-seo plugin (AgriciDaniel)",
     "https://github.com/AgriciDaniel/claude-seo", None,
     "Апстрим Claude-плагина; skills/agents вендорены в claude-config (H3373).",
     "Не редактировать вендоренные копии."),
    ("ext:wisdomlib-sanskrit-layers", "Wisdomlib Sanskrit layers",
     "https://www.wisdomlib.org/", "CC BY 4.0 / BY-SA 4.0",
     "Потреблять как внешние слои определений; атрибуция и share-alike на производных обязательны.",
     "Не редистрибутировать закрытые части сайта; не дублировать слои в репозиториях."),
]

# tsv `ext:` name → node id above.
EXT_NAME_MAP = {
    "Heritage": "ext:heritage",
    "DharmaMitra": "ext:dharmamitra",
    "VedaWeb": "ext:vedaweb",
    "GRETIL": "ext:gretil",
    "vidyut": "ext:vidyut",
    "wisdomlib-sanskrit-layers": "ext:wisdomlib-sanskrit-layers",
    "Samsaadhanii": "ext:samsaadhanii",
    "Nagari": "ext:nagari",
    "yui": "ext:yui",
    "AgriciDaniel-claude-seo": "ext:agricidaniel-claude-seo",
    "samskrtam.ru": "ext:samskrtam-ru",
    "sanskrit-lexicon-scans": "ext:sanskrit-lexicon-scans",
}

# The edge store occasionally writes `ext:` for a node we already own.
# Resolve those to the owned node instead of minting a duplicate external stack.
ENDPOINT_ALIASES = {
    "csl-orig": "repo:csl-orig",
    "dcs-cdsl-xref": "asset:dcs-cdsl-crosswalk",
}

# ---------------------------------------------------------------------------
# FEATURES_INDEX (SanskritLexicography) sections I–IV → public asset families.
# Contract 1.1.1. Explicit exact-id join table; a row either joins here or is
# written to features_unmatched.json with a reason — never silently dropped,
# and no family is invented to force the join rate up (plan R4.2/R4.5).
#
# Wave 2 (H3683, 29-08-2026) drained the 68 "wave-2 drain" placeholder rows:
# 28 gained a real family join below, 40 carry an explicit per-row reason in
# FEATURE_ROW_NOTES. A live I–IV row may no longer ship with the placeholder
# — join_features hard-fails on an unclassified row (plan R4.2 join bar).

# Exact-id join table: FEATURES_INDEX row id -> public asset family node.
FEATURE_ID_JOINS = {
    "A1": "asset:sa-ru-alignment",
    "A3": "asset:sa-ru-alignment",
    "A2": "asset:sa-ru-alignment",
    "A4": "asset:sa-ru-alignment",
    "B5": "asset:mw-roots",
    "B9": "asset:mw-roots",
    "B10": "asset:mw-roots",
    "B11": "asset:mw-roots",
    "C13": "asset:union-headwords",
    "C16": "asset:union-headwords",
    "C17": "asset:union-headwords",
    "C18": "asset:union-headwords",
    "E40": "asset:union-headwords",
    "C14": "asset:mw-heritage-crosswalk",
    "D19": "asset:mw-heritage-crosswalk",
    "D20": "asset:mw-heritage-crosswalk",
    "D21": "asset:mw-heritage-crosswalk",
    "D22": "asset:mw-heritage-crosswalk",
    "D23": "asset:mw-heritage-crosswalk",
    "D24": "asset:mw-heritage-crosswalk",
    "C15": "asset:dcs-cdsl-crosswalk",
    "B12": "asset:dcs-corpus",
    "E25": "asset:dcs-corpus",
    "E26": "asset:dcs-corpus",
    "E27": "asset:dcs-corpus",
    "E28": "asset:dcs-corpus",
    "E29": "asset:dcs-corpus",
    "E30": "asset:dcs-corpus",
    "L6": "asset:dcs-corpus",
    "L1": "asset:transliteration",
    "L10": "asset:transliteration",
    "L2": "asset:correction-pipeline",
    "E32": "asset:correction-pipeline",
    "E41": "asset:correction-pipeline",
    "L3": "asset:php-endpoints",
    "G1": "asset:php-endpoints",
    "L4": "asset:entry-render",
    "L7": "asset:translation-kit",
    "L11": "asset:translation-kit",
    "E48": "asset:concordance-core",
    "L8": "asset:site-generator",
    "L9": "asset:ci-fanout",
}

FEATURE_ID_RE = re.compile(r"^[A-FGLMlg][0-9]+$")

# Stable substring of the join-bar hard-fail message (H6164): the atlas e2e
# suite keys its deterministic live-artifact-drift skip on THIS constant, not
# on a copy-pasted literal, so the seam cannot silently drift.
UNCATEGORISED_ROW_MARKER = "uncategorised FEATURES_INDEX I-IV row"


def load_features(path):
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    return [
        {
            "id": str(r.get("id", "")),
            "section": str(r.get("section", "")),
            "title": str(r.get("title", ""))[:160],
        }
        for r in rows
    ]


def join_features(features):
    """Split FEATURES_INDEX I-IV rows into (per-family ids, unmatched list).

    Every row lands in exactly one of the two places (plan R4.2); an
    ambiguous join stays unmatched and logged (W1-B default, plan R5.1).
    Since the wave-2 drain (H3683) a live row may not fall through to the
    old "wave-2 drain" placeholder: an unclassified id hard-fails the build
    so the unmatched list stays fully accounted for.
    """
    joined = {}
    unmatched = []
    for row in features:
        fid = row["id"]
        target = FEATURE_ID_JOINS.get(fid)
        if target:
            bucket = joined.setdefault(target, [])
            if fid not in bucket:
                bucket.append(fid)
            continue
        note = feature_row_note(fid, row["title"])
        if note:
            unmatched.append({**row, "reason": note})
            continue
        if not FEATURE_ID_RE.match(fid):
            shape = "ext-stack" if fid.startswith("M") else "dict-code"
            unmatched.append({**row, "reason": UNMATCHED_NOTE_BY_SHAPE[shape]})
            continue
        raise SystemExit(
            f"{UNCATEGORISED_ROW_MARKER}: {fid} — "
            f"{row['title']!r}: add FEATURE_ID_JOINS entry or a "
            "FEATURE_ROW_NOTES reason (plan R4.2 join bar)"
        )
    return joined, unmatched


def feature_row_note(fid, title):
    """Wave-2 per-row unmatched note: exact id, or 'ID|title-prefix'."""
    note = FEATURE_ROW_NOTES.get(fid)
    if note is not None:
        return note
    for key, val in FEATURE_ROW_NOTES.items():
        if "|" not in key:
            continue
        kid, prefix = key.split("|", 1)
        if kid == fid and title.startswith(prefix):
            return val
    return None


def escape_mermaid(text):
    return text.replace('"', "'").replace("[", "(").replace("]", ")")


def build_dependencies_mermaid(nodes, edges):
    """Clustered flowchart of the dependency graph grouped by programme_ru.

    Returns (mermaid_text, is_full_graph). Above MERMAID_MAX_NODES
    participating nodes: cluster-of-clusters fallback (logged default,
    verification risk 5).
    """
    dep_kinds = {"feeds", "consumes", "vendors", "produces", "cites", "advises"}
    part_ids = set()
    dep_edges = []
    for e in edges:
        if e["kind"] in dep_kinds and e["source"] != e["target"]:
            dep_edges.append(e)
            part_ids.add(e["source"])
            part_ids.add(e["target"])
    by_id = {n["id"]: n for n in nodes}
    label_of, programme_of = {}, {}
    for nid in part_ids:
        n = by_id[nid]
        label = n.get("name") or n.get("label_ru") or nid
        if n["kind"] == "external-stack":
            label = f"ext:{label}"
        elif n["kind"] == "surface":
            label = f"*{label}"
        label_of[nid] = escape_mermaid(label)
        programme_of[nid] = escape_mermaid(n.get("programme_ru") or "Вне групп census")

    lines = ["flowchart LR"]
    lines.append("  accTitle: Кластеризованный граф зависимостей репозиториев")
    if len(part_ids) > MERMAID_MAX_NODES:
        agg = {}
        cid_of = {}
        for c in sorted(set(programme_of.values())):
            cid_of[c] = f"c{len(cid_of)}"
        for e in dep_edges:
            pair = (programme_of[e["source"]], programme_of[e["target"]])
            if pair[0] == pair[1]:
                continue
            agg[pair] = agg.get(pair, 0) + 1
        for c, cid in sorted(cid_of.items()):
            lines.append(f'  subgraph "{c}"')
            lines.append(f'    {cid}["{c}"]')
            lines.append("  end")
        for (cs, ct), cnt in sorted(agg.items()):
            lines.append(f'  {cid_of[cs]} -- "{cnt}" --> {cid_of[ct]}')
        return "\n".join(lines), False

    by_prog = {}
    for nid in sorted(part_ids, key=lambda x: label_of[x]):
        by_prog.setdefault(programme_of[nid], []).append(nid)
    for prog, members in sorted(by_prog.items()):
        lines.append(f'  subgraph "{prog}"')
        for nid in members:
            short = nid.split(":", 1)[1]
            lines.append(f'    {short}["{label_of[nid]}"]')
        lines.append("  end")
    for e in sorted(dep_edges, key=lambda x: x["id"]):
        s = e["source"].split(":", 1)[1]
        t = e["target"].split(":", 1)[1]
        arrow = '-.->' if e["kind"] == "cites" else "-->"
        lines.append(f'  {s} -- "{e["kind"]}" {arrow} {t}')
    return "\n".join(lines), True


MERMAID_OPEN = (
    "{/* [generated-block: atlas-dependencies-mermaid — do not hand-edit; "
    "regenerated by scripts/atlas_build_bundle.py] */}"
)
MERMAID_CLOSE = "{/* [/generated-block] */}"

DEPENDENCIES_MDX = (
    Path(__file__).resolve().parent.parent / "sangram" / "atlas" / "dependencies.mdx"
)


def render_dependencies_mdx(text, mermaid_text, mode_note_ru):
    """Return dependencies.mdx text with the generated mermaid block upserted."""
    block = "\n".join([
        MERMAID_OPEN,
        "```mermaid",
        mermaid_text,
        "```",
        MERMAID_CLOSE,
    ])
    start = text.find(MERMAID_OPEN)
    if start >= 0:
        end = text.find(MERMAID_CLOSE, start)
        if end < 0:
            raise SystemExit("dependencies.mdx: open marker without close marker")
        end += len(MERMAID_CLOSE)
        return text[:start] + block + text[end:]
    section = f"\n## Граф зависимостей\n\n{mode_note_ru}\n\n{block}\n"
    anchor = "<AtlasDependencies"
    idx = text.find(anchor)
    if idx < 0:
        raise SystemExit("dependencies.mdx: <AtlasDependencies> anchor not found")
    return text[:idx] + section + "\n" + text[idx:]


def upsert_dependencies_mdx(mdx_path, mermaid_text, mode_note_ru):
    text = mdx_path.read_text(encoding="utf-8")
    mdx_path.write_text(
        render_dependencies_mdx(text, mermaid_text, mode_note_ru),
        encoding="utf-8", newline="\n",
    )



UNMATCHED_NOTE_BY_SHAPE = {
    "dict-code": (
        "Roster keyed by dictionary code (MW, AP90, …), outside the "
        "feature_ids id pattern; the source texts themselves are "
        "csl-orig (asset:cdsl-source-texts)."
    ),
    "ext-stack": "External stack — consumed via ext:* nodes, not owned as an asset.",
}

# Wave-2 drain (H3683, 29-08-2026): per-row "stays unmatched" reasons for the
# FEATURES_INDEX I–IV rows that have no honest home among the 18 public asset
# families (plan R4.2/R4.5 — no family invented to force the rate up). Keys
# are exact row ids, or "ID|title-prefix" where an id is double-defined
# upstream (E43: sandhi programme vs code-duplication census).
FEATURE_ROW_NOTES = {
    # I. Data assets
    "A5": (
        "RV translation-evidence spine column (Jamison–Brereton EN); the only "
        "bilingual family is Sa→Ru (asset:sa-ru-alignment), no "
        "translation-column family exists."
    ),
    "A6": (
        "Renou EVP witness file beside the RV translation spine; no "
        "witness/translation-column family exists."
    ),
    "A7": (
        "Cyrillic proper-noun → SLP1 backfill table (H4750) beside the "
        "Sa→Ru pipeline; a normalization-key fragment, not the public "
        "sanskrit-util transliteration family — no Cyrillic-key family "
        "exists."
    ),
    "B6": (
        "Pāṇinian headword→root derivation tables over 10 dicts; no etymology "
        "family — asset:mw-roots owns the Whitney root inventory only."
    ),
    "B7": "Cross-dict etymology aggregates; no etymology family among the 18.",
    "B8": "csl-atlas verbatim aggregator over etymology_stats; no etymology family.",
    "B13": (
        "KEWA→EWA→PWG etymology crosswalk extension (ewa_extend.py); no "
        "etymology family among the 18 (same class as B6–B8)."
    ),
    "C19": (
        "SIL semdom ↔ Amarakosha semantic-domain map; the named crosswalk "
        "families are DCS↔CDSL and MW↔Heritage only — no semdom family."
    ),
    "E31": (
        "Zaliznyak-style grammar-token index over PWG headwords; no "
        "grammar-index family."
    ),
    "E38": (
        "Citation-frequency census over <ls> markup; analysis product — no "
        "family owns derived markup studies."
    ),
    "E39": (
        "Read-only markup-tag census over csl-orig/v02; analysis product, "
        "feeds no pipeline family."
    ),
    "E42": (
        "DCS proper-name compound splits with frequency vectors; analysis "
        "product over the corpus, not the ingest grain."
    ),
    "E43|kosha corpus sandhi": (
        "Programme-level corpus-sandhi rule sets; no sandhi/morphology family "
        "among the 18."
    ),
    "E43|code-duplication census": (
        "Org-wide repo-hygiene census; analysis product, not the ci-fanout "
        "deploy machinery itself. The id is double-defined upstream (kept and "
        "logged in wave 1), so an id-level join would misfile the sandhi row."
    ),
    "E44": (
        "UD-upos distribution per DCS text; corpus statistics study — "
        "asset:dcs-corpus owns the ingest grain, not derived studies."
    ),
    "E45": (
        "Senses-per-entry distribution per dict; dictionary-microstructure "
        "statistics, no owning family."
    ),
    "E46": (
        "Attested finite paradigm cells per root over DCS; corpus statistics "
        "study, not the ingest grain."
    ),
    "E47": (
        "Witness-independence map over the 15-dict union; audit product, not "
        "the union itself."
    ),
    "E49": (
        "Definition typology over all 44 dicts; dictionary-microstructure "
        "statistics, no owning family."
    ),
    "E50": (
        "Rāmāyaṇa three-edition alignment programme; no edition-alignment "
        "family."
    ),
    "E51": (
        "Case×number grid per declension class over DCS tokens; corpus "
        "statistics study, not the ingest grain."
    ),
    "E52": (
        "Attested declension cells per lemma; corpus statistics study, not "
        "the ingest grain."
    ),
    "E53": (
        "PWG cited-work dating table (C2 phase 2) supporting the RU "
        "translation lane; asset:translation-kit owns the kit itself, not its "
        "per-work dating data (same class as L5)."
    ),
    "F33": (
        "Standalone public-domain subhāṣita JSONL; no standalone-corpus "
        "family."
    ),
    "F34": (
        "19th-c.→modern spelling-reform maps for SanskritSpellCheck; "
        "asset:correction-pipeline fixes dictionary text, not spell-check "
        "data."
    ),
    "F35": (
        "Deliberately non-standard headword suppressions; ambiguous against "
        "asset:correction-pipeline (which corrects text, not filing) — left "
        "unmatched per plan R5.1."
    ),
    "F36": (
        "Derived Tamil SQLite of csl-santam; families own source texts and "
        "named products, not per-dict derived databases."
    ),
    "F37": (
        "OCR'd title pages/prefaces/abbreviations as Markdown; no front-matter "
        "family."
    ),
    "F43": (
        "Character n-gram membership oracle for the spell-check method; no "
        "spell-check family."
    ),
    "F44": (
        "Standalone mailing-list archive repo; no family owns external-list "
        "corpora."
    ),
    "F45": (
        "Standalone maxim collection (Jacob, PD); no standalone-corpus family."
    ),
    "F46": (
        "Standalone VK wall archive repo; no family owns external-list "
        "corpora."
    ),
    "F47": (
        "Registry of the PWG scan-index campaign; the scans live under "
        "ext:sanskrit-lexicon-scans, the registry has no owning family."
    ),
    "F48": (
        "Frozen definition-generation benchmark + WSD pilot; no "
        "evaluation-benchmark family."
    ),
    "F49": (
        "Static mirror of an external linguistics encyclopedia; no family "
        "owns external references."
    ),
    "F50": (
        "SanskritScienceBench pilot task pack; no evaluation-benchmark "
        "family among the 18 (same class as F48)."
    ),
    "F51": (
        "Birthday-collision baseline + gate over MW headword distribution; "
        "statistical analysis product, not the MW root inventory."
    ),
    "F52": (
        "Public sandhi junction-recovery benchmark; no sandhi/morphology "
        "family among the 18 (same class as the E43 sandhi programme)."
    ),
    # III. Interfaces
    "G2": (
        "C-SALT/Kosh REST+GraphQL serving layer; families own data artifacts "
        "and the PHP face (asset:php-endpoints), not API services."
    ),
    "G3": (
        "kosha web product surface; its data artifacts are family-covered "
        "(data-hub releases, dcs-corpus frequency), the product itself is not."
    ),
    # IV. Tools
    "L5": (
        "Translation-lane <ls> citation→scan resolver (RussianTranslation/src); "
        "asset:entry-render renders csl-orig entries — no owning family for "
        "the translation lane."
    ),
    "L12": (
        "pwg_ru translation-memory integrity kit; translation-lane tooling, "
        "not the parameterisable translation kit itself (same class as L5)."
    ),
    "L13": (
        "Gate-evidence contract for the translation pilot; translation-lane "
        "tooling, not the kit (same class as L5)."
    ),
    "L14": (
        "PWG printed-locus resolver; asset:concordance-core owns "
        "dictionary↔corpus locus IDs, not print-page resolution."
    ),
    "L15": (
        "pwg_ru provenance census; analysis product over the translation "
        "lane, no owning family."
    ),
    "L16": (
        "PWG <ab> abbreviation bucketer; markup-analysis product, no owning "
        "family."
    ),
    "L17": (
        "PWG four-tier enumeration reader + store-impact meter; "
        "markup-analysis product, no owning family."
    ),
    "L18": (
        "DHĀTUP.→Palsule coordinate concordance; asset:concordance-core is "
        "dictionary↔corpus, not root-list↔root-list."
    ),
    "L19": (
        "Palsule-hubbed six-source dhātupāṭha crosswalk; root-list crosswalk, "
        "no owning family."
    ),
    "L20": (
        "dhātu-pāṭha XML corpus layer (Westergaard + Scharf Mādhavīya); no "
        "root-list corpus family among the 18."
    ),
    "L21": (
        "VLM OCR for scanned books; asset:docx-mdx-pipeline converts "
        "born-digital Word/PDF, not scans — no OCR family."
    ),
    "L22": (
        "Offline-first Sanskrit e-text scanner; no OCR family among the 18."
    ),
    # IV. External stacks, explicit (title-verified wave-2 pass)
    "M10": UNMATCHED_NOTE_BY_SHAPE["ext-stack"],
    "M11": UNMATCHED_NOTE_BY_SHAPE["ext-stack"],
    "M12": UNMATCHED_NOTE_BY_SHAPE["ext-stack"],
    "M13": UNMATCHED_NOTE_BY_SHAPE["ext-stack"],
    "M14": UNMATCHED_NOTE_BY_SHAPE["ext-stack"],
}
MERMAID_MAX_NODES = 45  # above this, emit the cluster-of-clusters fallback


def _strip_key(obj, key):
    """Recursively drop every mapping entry named `key` (lists preserved)."""
    if isinstance(obj, dict):
        return {k: _strip_key(v, key) for k, v in obj.items() if k != key}
    if isinstance(obj, list):
        return [_strip_key(v, key) for v in obj]
    return obj


def comparable_bundle(bundle):
    """Bundle content with the volatile provenance normalised out.

    --check reuses the committed bundle's own date/generator, so only
    independently-drifting provenance (private-hub commit shas, per-edge
    as_of stamps) needs stripping; everything else is a real drift signal.
    """
    b = _strip_key(bundle, "as_of")
    prov = b.get("provenance") or {}
    prov.pop("generated", None)
    prov.pop("generated_by", None)
    for src in prov.get("sources") or []:
        src.pop("commit", None)
    return b


def comparable_unmatched(doc):
    return _strip_key(doc, "generated")


def _diff_ids(old_items, new_items):
    old = {i["id"]: i for i in old_items}
    new = {i["id"]: i for i in new_items}
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(k for k in set(old) & set(new) if old[k] != new[k])
    return added, removed, changed


def diff_bundle(old, new):
    """Concise human-readable drift lines between committed and fresh bundle."""
    lines = []
    for label, o, n in (
        ("node", old.get("nodes", []), new.get("nodes", [])),
        ("edge", old.get("edges", []), new.get("edges", [])),
        ("view", old.get("views", []), new.get("views", [])),
    ):
        added, removed, changed = _diff_ids(o, n)
        if not (added or removed or changed):
            continue
        lines.append(f"{label}s: +{len(added)} -{len(removed)} ~{len(changed)}")
        for tag, ids in (("+", added), ("-", removed), ("~", changed)):
            for i in ids[:10]:
                lines.append(f"  {tag} {i}")
            if len(ids) > 10:
                lines.append(f"  {tag} … {len(ids) - 10} more")
    old_san = (old.get("provenance") or {}).get("sanitisation", {})
    new_san = (new.get("provenance") or {}).get("sanitisation", {})
    if old_san != new_san:
        lines.append(f"sanitisation: {old_san} -> {new_san}")
    if not lines:
        lines.append("payload differs outside nodes/edges/views (check provenance)")
    return lines


VERDICT_MAP = {"усилить": "amplify", "поддерживать": "sustain"}
IMPORTANCE_MAP = {"\U0001f534": "key", "\U0001f7e0": "mid", "\U0001f7e1": "aux"}
STATE_MAP = {"\U0001f534": "blocked", "\U0001f7e1": "partial", "\U0001f535": "stable"}

# The public edge contract is live|queued|proposed|unverified. The private
# store also uses 'available-unwired' (delivered data, no consumer wired yet);
# collapse it lossily onto 'unverified' rather than leak a private vocabulary
# value. Adding a fifth public status is a contract decision (MG), not a
# builder one.
STATUS_MAP = {"available-unwired": "unverified"}


def build_views(as_of):
    def seed(label, section, slot):
        d = {"source_label_ru": label, "series_slot": slot, "visibility": "internal"}
        if section:
            d["megabook_section"] = section
        return d

    return [
        {
            "id": "attention",
            "title_ru": "Распределение внимания и приоритетов",
            "question_ru": "Куда направлять следующую единицу внимания — человеческого и агентного — и какой тип ворот ее запирает?",
            "node_kinds": ["thesis", "repo"],
            "edge_kinds": ["anchors"],
            "seed": seed("Карта внимания MEGABOOK §11 (внутренний Uprava)", "§11", "A2"),
            "route": {"slug": "/sangram/atlas/attention", "owner_slot": "B2"},
        },
        {
            "id": "reuse",
            "title_ru": "Переиспользование готовых активов",
            "question_ru": "У кого уже есть нужный актив, кто его потребляет и что запрещено пересоздавать?",
            "node_kinds": ["repo", "asset", "external-stack", "surface"],
            "edge_kinds": ["owns", "feeds", "consumes", "vendors", "produces", "cites", "advises"],
            "seed": seed("Карта переиспользования MEGABOOK §12 (внутренний Uprava)", "§12", "A3"),
            "route": {"slug": "/sangram/atlas/reuse", "owner_slot": "B3"},
        },
        {
            "id": "value-chain",
            "title_ru": "Движение от исследования к продуктам",
            "question_ru": "Как источники превращаются в проверенные данные, публикации, продукты и выручку — и что возвращается обратно?",
            "node_kinds": ["stage"],
            "edge_kinds": ["generates", "fills", "creates", "strengthens", "funds", "scales"],
            "seed": seed("Цепочка ценности MEGABOOK §1.2; карта research→product (слот A4)", "§1.2", "A4"),
            "route": {"slug": "/sangram/atlas/value-chain", "owner_slot": "B4"},
        },
        {
            "id": "dependencies",
            "title_ru": "Зависимости репозиториев",
            "question_ru": "Какие репозитории питают, потребляют, вендорят и цитируют друг друга?",
            "node_kinds": ["repo", "external-stack", "surface"],
            "edge_kinds": ["feeds", "consumes", "vendors", "produces", "cites", "advises"],
            "seed": seed("Типизированный список ребер interlinks_edges.tsv (внутренний Uprava)", None, "A1"),
            "route": {"slug": "/sangram/atlas/dependencies", "owner_slot": "B5"},
        },
        {
            "id": "provenance",
            "title_ru": "Происхождение данных",
            "question_ru": "Из каких классов источников рождается каждый производный слой и по каким типизированным отношениям он движется к продуктам?",
            "node_kinds": ["source-class", "stage"],
            "edge_kinds": ["replenishes", "generates", "attests", "crosslinks", "fills"],
            "seed": seed("Онтология источников §1.4 и карта происхождения §8 (внутренний Uprava)", "§8", "A1"),
            "route": {"slug": "/sangram/atlas/provenance", "owner_slot": "B6"},
        },
        {
            "id": "features",
            "title_ru": "Каталог возможностей",
            "question_ru": "Какие переиспользуемые активы уже есть у организации и какие строки каталога возможностей их наполняют — а что пока не присоединено?",
            "node_kinds": ["asset"],
            "edge_kinds": ["owns", "feeds", "consumes", "vendors", "produces", "cites", "advises"],
            "seed": seed("FEATURES_INDEX I–IV (публичный SanskritLexicography), join контракта 1.1.1", None, "B7"),
            "route": {"slug": "/sangram/atlas/features", "owner_slot": "B6"},
        },
    ]


# ---------------------------------------------------------------------------
# Parsers for the assessed layer.

def md_table_rows(lines, start_idx):
    """Yield split cell lists for a markdown table starting at its header row."""
    rows = []
    i = start_idx
    while i < len(lines) and lines[i].lstrip().startswith("|"):
        cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        rows.append(cells)
        i += 1
    return rows[2:]  # skip header + separator


def find_section(lines, heading_prefix):
    for i, line in enumerate(lines):
        if line.startswith(heading_prefix):
            return i
    raise SystemExit(f"section not found: {heading_prefix}")


def next_table(lines, from_idx):
    i = from_idx
    while i < len(lines) and not lines[i].lstrip().startswith("|"):
        i += 1
    return i


def parse_theses(lines, as_of):
    """MEGABOOK §6 matrix + §11.2 gates -> thesis nodes."""
    idx = next_table(lines, find_section(lines, "## §6."))
    theses = {}
    for cells in md_table_rows(lines, idx):
        if len(cells) < 9:
            continue
        section, name, imp, state, e, z, p, k, verdict = cells[:9]
        verdict_slug = "pause" if verdict.startswith("пауза") else VERDICT_MAP.get(verdict)
        if verdict_slug is None:
            raise SystemExit(f"unknown verdict in §6: {verdict!r}")
        theses[section] = {
            "id": f"thesis:{section}",
            "kind": "thesis",
            "label_ru": name,
            "section": section,
            "importance": IMPORTANCE_MAP[imp],
            "state": STATE_MAP[state],
            "scores": {"e": int(e), "z": int(z), "p": int(p),
                       "k": float(k.replace(",", "."))},
            "verdict": verdict_slug,
            "gates": [],
            "temperature": "assessed",
            "as_of": as_of,
            "evidence": internal_evidence("MEGABOOK §6 — оценка автора (внутренний Uprava)"),
        }

    idx = next_table(lines, find_section(lines, "### §11.2."))
    for cells in md_table_rows(lines, idx):
        if len(cells) < 6 or cells[0] not in theses:
            continue
        gate_text = cells[4]
        gates = []
        if "\U0001f464" in gate_text:
            gates.append({"type": "human"})
        if "\U0001f310" in gate_text:
            gates.append({"type": "external"})
        theses[cells[0]]["gates"] = gates
        summary = gate_text.replace("\U0001f464", "").replace("\U0001f310", "").strip(" —·")
        if summary and gates:
            theses[cells[0]]["gates_summary_ru"] = summary.strip()
    return theses


def parse_anchors(lines):
    """MEGABOOK §9.1–§9.6 tables -> (thesis_section, repo_name, programme_ru).

    programme_ru is the §9.x subsection title the repo is listed under — the
    census programme grouping the dependencies view (B5) groups repos by.
    """
    triples = []
    start = find_section(lines, "## §9.")
    end = find_section(lines, "## §10.")
    i = start
    programme = None
    while i < end:
        m = re.match(r"^### §9\.\d+\.\s+(.+)$", lines[i])
        if m:
            programme = m.group(1).strip()
        if lines[i].lstrip().startswith("| Основной тезис"):
            for cells in md_table_rows(lines, i):
                if len(cells) < 2:
                    continue
                def _bare_section(raw):
                    raw = raw.strip()
                    m = re.match(r"^\[§([\d.]+)\]\(#", raw)
                    return m.group(1) if m else raw.lstrip("§")

                sections = [_bare_section(s) for s in cells[0].split("/")]
                repos = [r.strip() for r in cells[1].split(",")]
                for sec in sections:
                    for repo in repos:
                        # "Wil-YAT" is the WIL…YAT dictionary pair in one cell.
                        names = ["Wil", "YAT"] if repo == "Wil-YAT" else [repo]
                        for n in names:
                            triples.append((sec, n, programme))
        i += 1
    return triples


def parse_tsv(path):
    edges = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("source\t"):
            continue
        parts = line.split("\t")
        if len(parts) < 6:
            raise SystemExit(f"malformed tsv row: {line!r}")
        edges.append(dict(zip(["source", "target", "asset", "kind", "status", "evidence"], parts)))
    return edges


def git_short_sha(repo_dir, rel_path):
    try:
        out = subprocess.run(
            ["git", "-C", str(repo_dir), "log", "-1", "--format=%h", "--", rel_path],
            capture_output=True, encoding="utf-8", check=True)
        return out.stdout.strip() or None
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--uprava", default="../Uprava")
    ap.add_argument("--features", default=None,
                    help="features_index.json from the SanskritLexicography "
                    "sibling clone (W1-A sidecar); defaults to "
                    "../SanskritLexicography/features_index.json")
    ap.add_argument("--out", default="sangram/atlas/data/atlas.bundle.json")
    ap.add_argument("--generated-by", default="manual run")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--check", action="store_true",
                    help="verify the committed --out bundle, features_unmatched.json "
                         "and dependencies.mdx are in sync with the live registries; "
                         "writes nothing and exits 1 on drift")
    args = ap.parse_args()

    uprava = Path(args.uprava)
    megabook = uprava / "MEGABOOK.md"
    tsv = uprava / "interlinks_edges.tsv"
    features_path = (
        Path(args.features) if args.features
        else uprava.parent / "SanskritLexicography" / "features_index.json"
    )
    lines = megabook.read_text(encoding="utf-8").splitlines()
    out = Path(args.out)
    check = args.check
    if check:
        if not out.exists():
            raise SystemExit(f"--check: committed bundle not found: {out}")
        committed = json.loads(out.read_text(encoding="utf-8"))
        committed_prov = committed.get("provenance") or {}
        # Reuse the committed snapshot's own date/generator so the check
        # compares content, not the day it happens to run.
        as_of = committed_prov.get("generated") or args.date
        generated_by = committed_prov.get("generated_by", args.generated_by)
    else:
        as_of = args.date
        generated_by = args.generated_by

    nodes = {}
    edges = []
    dropped_nodes = set()
    dropped_edges = 0

    def add_node(node):
        nodes[node["id"]] = node

    def ensure_repo(name):
        """Return node id for a repo name, or None if sanitised away."""
        if name in DROP_REPOS:
            dropped_nodes.add(name)
            return None
        org = repo_org(name)
        if org is None:
            dropped_nodes.add(name)
            return None
        nid = f"repo:{slug(name)}"
        if nid not in nodes:
            add_node({
                "id": nid, "kind": "repo", "label_ru": name,
                "org": org, "name": name,
                "url": f"https://github.com/{org}/{name}",
                "temperature": "structural",
            })
        return nid

    # Structural: source classes, stages, surfaces, externals, ontology edges.
    for nid, label, tier, refs, parent in SOURCE_CLASSES:
        node = {"id": nid, "kind": "source-class", "label_ru": label,
                "tier": tier, "thesis_refs": refs, "temperature": "structural",
                "evidence": internal_evidence("Онтология источников MEGABOOK §1.4, решение автора 11-07-2026 (внутренний Uprava)")}
        if parent:
            node["parent"] = parent
        add_node(node)
    for nid, label, chain in VALUE_STAGES + PROVENANCE_STAGES:
        add_node({"id": nid, "kind": "stage", "label_ru": label, "chain": chain,
                  "temperature": "structural"})
    for nid, label in SURFACES:
        add_node({"id": nid, "kind": "surface", "label_ru": label,
                  "temperature": "structural"})
    for nid, label, url, license_, rule, prohibition in EXTERNAL_STACKS:
        node = {"id": nid, "kind": "external-stack", "label_ru": label, "url": url,
                "consume_rule_ru": rule, "prohibition_ru": prohibition,
                "temperature": "structural"}
        if license_:
            node["license"] = license_
        add_node(node)

    for i, (s, t, k) in enumerate(ONTOLOGY_EDGES):
        edges.append({"id": f"e:ont-{i:02d}", "source": s, "target": t, "kind": k,
                      "temperature": "structural",
                      "evidence": internal_evidence("MEGABOOK §1.4/§8 (внутренний Uprava)")})
    for i, (s, t, k) in enumerate(VALUE_EDGES):
        edges.append({"id": f"e:val-{i:02d}", "source": s, "target": t, "kind": k,
                      "temperature": "structural",
                      "evidence": internal_evidence("MEGABOOK §1.2 (внутренний Uprava)")})

    # Structural: asset families + owns / feeds edges.
    for (nid, label, types, owner, url, rights, prohibition, rules, consumers) in ASSET_FAMILIES:
        owner_id = ensure_repo(owner)
        if owner_id is None:
            raise SystemExit(f"asset owner sanitised away: {owner}")
        add_node({"id": nid, "kind": "asset", "label_ru": label,
                  "asset_types": types, "owner": owner_id, "url": url,
                  "rights": rights, "prohibition_ru": prohibition,
                  "rule_refs": rules, "temperature": "structural",
                  "evidence": internal_evidence("Карта переиспользования MEGABOOK §12.2 (внутренний Uprava)")})
        edges.append({"id": f"e:owns-{slug(nid.split(':', 1)[1])}",
                      "source": owner_id, "target": nid, "kind": "owns",
                      "temperature": "structural"})
        for cons in consumers:
            cid = cons if cons.startswith("surface:") else ensure_repo(cons)
            if cid is None:
                dropped_edges += 1
                continue
            edges.append({"id": f"e:reuse-{slug(nid.split(':', 1)[1])}-{slug(cid.split(':', 1)[1])}",
                          "source": nid, "target": cid, "kind": "feeds",
                          "temperature": "structural"})

    # Assessed: theses (§6 + §11.2) and anchors (§9).
    theses = parse_theses(lines, as_of)
    for node in theses.values():
        add_node(node)
    seen_anchor = set()
    programme_by_repo = {}
    for sec, repo, programme in parse_anchors(lines):
        if programme:
            programme_by_repo[repo] = programme
        rid = ensure_repo(repo)
        if rid is None:
            dropped_edges += 1
            continue
        eid = f"e:anchor-{sec.replace('.', '-')}-{slug(repo)}"
        if eid in seen_anchor:
            continue
        seen_anchor.add(eid)
        edges.append({"id": eid, "source": f"thesis:{sec}", "target": rid,
                      "kind": "anchors", "temperature": "structural",
                      "evidence": internal_evidence("MEGABOOK §9 — смысловой дом репозитория (внутренний Uprava)")})

    # Assessed: repo dependency edges from interlinks_edges.tsv.
    seen_dep = {}
    def cell_names(cell):
        """TSV endpoint cell -> individual names: comma lists expand;
        'Wil-YAT' is the Wilson/Yates pair (mirrors Uprava repo_graph_check)."""
        out = []
        for part in cell.split(","):
            part = part.strip()
            if not part:
                continue
            if part == "Wil-YAT":
                out.extend(["Wil", "YAT"])
            else:
                out.append(part)
        return out

    for row in parse_tsv(tsv):
        def resolve(name):
            if name == "*":
                return "surface:org-wide"
            if name.startswith("ext:"):
                raw = name[4:]
                alias = ENDPOINT_ALIASES.get(raw)
                if alias:
                    if alias.startswith("repo:"):
                        return ensure_repo(alias.split(":", 1)[1])
                    return alias
                ext_id = EXT_NAME_MAP.get(raw, f"ext:{slug(raw)}")
                if ext_id not in nodes:
                    # Register-on-demand: an ext endpoint named by the canonical
                    # edge store becomes a minimal node instead of crashing the
                    # mermaid build. Curated EXTERNAL_STACKS entries stay richer.
                    add_node({"id": ext_id, "kind": "external-stack",
                              "label_ru": raw, "temperature": "structural"})
                return ext_id
            return ensure_repo(name)

        seen_pairs = set()
        for src in cell_names(row["source"]):
            sid = resolve(src)
            if sid is None:
                dropped_edges += 1
                continue
            for tgt in cell_names(row["target"]):
                if (src, tgt) in seen_pairs:
                    continue
                seen_pairs.add((src, tgt))
                tid = resolve(tgt)
                if tid is None:
                    dropped_edges += 1
                    continue
                base = f"e:dep-{slug(sid.split(':', 1)[1])}-{row['kind']}-{slug(tid.split(':', 1)[1])}"
                n = seen_dep.get(base, 0)
                seen_dep[base] = n + 1
                eid = base if n == 0 else f"{base}-{n + 1}"
                edges.append({"id": eid, "source": sid, "target": tid, "kind": row["kind"],
                              "asset_ru": row["asset"],
                              "status": STATUS_MAP.get(row["status"], row["status"]),
                              "temperature": "assessed", "as_of": as_of,
                              "evidence": internal_evidence(sanitize_evidence(f"interlinks_edges.tsv: {row['evidence']} (внутренний Uprava)"))})

    # Structural: census programme group (§9.x subsection) per repo node.
    for name, prog in programme_by_repo.items():
        nid = f"repo:{slug(name)}"
        if nid in nodes:
            nodes[nid]["programme_ru"] = prog

    # Contract 1.1.1: FEATURES_INDEX I–IV join onto asset families.
    if not features_path.exists():
        raise SystemExit(
            f"features sidecar not found: {features_path} — pass --features "
            "(W1-A: python build_features_index_html.py --emit-json …)"
        )
    features = load_features(features_path)
    joined, unmatched = join_features(features)
    unknown_family = sorted(set(joined) - set(nodes))
    if unknown_family:
        raise SystemExit(f"FEATURE_ID_JOINS target missing from bundle: {unknown_family}")
    for family, fids in joined.items():
        nodes[family]["feature_ids"] = sorted(fids)

    unmatched_doc = {
        "contract_version": CONTRACT_VERSION,
        "generated": as_of,
        "note_ru": ("Строки FEATURES_INDEX (I–IV), не присоединённые к "
                    "публичным семействам активов; каждая несёт причину. "
                    "Присоединённые строки — поле feature_ids узлов asset."),
        "unmatched": unmatched,
    }
    unmatched_serialized = json.dumps(unmatched_doc, ensure_ascii=False, indent=2)
    for pattern in LEAKAGE_PATTERNS:
        if pattern in unmatched_serialized:
            raise SystemExit(f"LEAKAGE: banned pattern in features_unmatched: {pattern!r}")
    unmatched_out = Path(args.out).parent / "features_unmatched.json"
    if check:
        if not unmatched_out.exists():
            raise SystemExit(f"--check: committed {unmatched_out.name} not found")
        committed_unmatched = json.loads(unmatched_out.read_text(encoding="utf-8"))
    else:
        unmatched_out.write_text(unmatched_serialized + "\n", encoding="utf-8")

    # Contract 1.1.1: clustered mermaid on the Dependencies page.
    mermaid, is_full = build_dependencies_mermaid(nodes.values(), edges)
    mode_note_ru = (
        "Полный граф зависимостей, кластеризованный по программным группам "
        f"census; пунктирная стрелка — ребро вида cites. Сгенерирован из "
        f"bundle контракта {CONTRACT_VERSION}, срез на {as_of}."
        if is_full
        else (
            "Обзорный граф программных групп census: узлов слишком много для "
            "полного графа, внутри группы читайте карточки выше. Число у ребра — "
            f"количество типизированных связей. Контракт {CONTRACT_VERSION}, "
            f"срез на {as_of}."
        )
    )
    if check:
        committed_mdx = DEPENDENCIES_MDX.read_text(encoding="utf-8")
        fresh_mdx = render_dependencies_mdx(committed_mdx, mermaid, mode_note_ru)
    else:
        upsert_dependencies_mdx(DEPENDENCIES_MDX, mermaid, mode_note_ru)

    bundle = {
        "$schema": "./atlas.schema.json",
        "contract_version": CONTRACT_VERSION,
        "provenance": {
            "generated": as_of,
            "generator": "scripts/atlas_build_bundle.py",
            "generated_by": generated_by,
            "series_slot": "B1 (H623)",
            "sources": [
                {"name": "MEGABOOK.md (Uprava, приватный hub)",
                 "commit": git_short_sha(uprava, "MEGABOOK.md"),
                 "sections": ["§1.2", "§1.4", "§6", "§8", "§9", "§11.2", "§12.2", "§12.3"],
                 "visibility": "internal"},
                {"name": "interlinks_edges.tsv (Uprava, приватный hub)",
                 "commit": git_short_sha(uprava, "interlinks_edges.tsv"),
                 "visibility": "internal"},
                {"name": "features_index.json (SanskritLexicography, публичный каталог)",
                 "visibility": "public"},
            ],
            "sanitisation": {
                "denylist_version": DENYLIST_VERSION,
                "dropped_nodes": len(dropped_nodes),
                "dropped_edges": dropped_edges,
            },
        },
        "nodes": sorted(nodes.values(), key=lambda n: n["id"]),
        "edges": edges,
        "views": build_views(as_of),
    }
    for src in bundle["provenance"]["sources"]:
        if src.get("commit") is None:
            src.pop("commit", None)

    serialized = json.dumps(bundle, ensure_ascii=False, indent=2)
    for pattern in LEAKAGE_PATTERNS:
        if pattern in serialized:
            raise SystemExit(f"LEAKAGE: banned pattern in bundle: {pattern!r}")

    if check:
        drift = []
        if comparable_bundle(committed) != comparable_bundle(bundle):
            drift.extend(diff_bundle(comparable_bundle(committed),
                                     comparable_bundle(bundle)))
        if comparable_unmatched(committed_unmatched) != comparable_unmatched(unmatched_doc):
            drift.append("features_unmatched.json differs")
        if fresh_mdx != committed_mdx:
            drift.append("sangram/atlas/dependencies.mdx generated block is stale")
        if drift:
            raise SystemExit(
                "atlas --check: STALE\n  " + "\n  ".join(drift) +
                "\nregenerate: python scripts/atlas_build_bundle.py --uprava ../Uprava "
                "--generated-by \"<tier (exact model)>\""
            )
        print(f"atlas --check: fresh ({len(bundle['nodes'])} nodes, "
              f"{len(bundle['edges'])} edges, {len(bundle['views'])} views)")
        return

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(serialized + "\n", encoding="utf-8")
    n_families = sum(1 for n in nodes.values() if n.get("feature_ids"))
    print(f"wrote {out}: {len(bundle['nodes'])} nodes, {len(bundle['edges'])} edges, "
          f"{len(bundle['views'])} views; dropped {len(dropped_nodes)} nodes / {dropped_edges} edges")
    print(f"features 1.1.1: {sum(len(v) for v in joined.values())} ids joined onto "
          f"{n_families} families; {len(unmatched)} unmatched -> {unmatched_out}")


if __name__ == "__main__":
    main()
