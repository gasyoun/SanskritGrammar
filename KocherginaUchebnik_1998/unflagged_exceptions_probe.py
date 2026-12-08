#!/usr/bin/env python
"""unflagged_exceptions_probe.py — DCS probes behind dossier (ii)
UNFLAGGED_EXCEPTIONS_KOCHERGINA_2026.md (H7826).

Every candidate of the dossier carries a DCS number: a running-text token count
from the surface layer (0.csv), and where the code tables allow it a distinct-form
(type) count from the verbal tables 15.csv/12.csv.

Two DCS sources are supported:

* DCS-2021 CSV dump (default, or DCS_2021_DIR): the layout verify_claims_dcs.py
  expects (VisualDCS sibling). Ground truth: Digital Corpus of Sanskrit
  (Oliver Hellwig, CC BY).
* a DCS sqlite snapshot with ``--sqlite PATH``: tables sentence(text_sandhied),
  token(form, feat_tense, feat_mood) as built from gasyoun/dcs-conllu. The
  snapshot lumps aorist and perfect into feat_tense='Past' and carries no tense
  codes, so the aorist/perfect type probes are reported as skipped, never
  guessed; precative probes use feat_mood='Prec'.

Usage:  python unflagged_exceptions_probe.py                 # CSV dump, report + write stats JSON
        python unflagged_exceptions_probe.py --check         # CSV dump, report only
        python unflagged_exceptions_probe.py --sqlite DB     # sqlite snapshot, report + write stats JSON
"""
import sys, os, json, re, sqlite3
import unicodedata
from pathlib import Path
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
STATS_NAME = "unflagged_exceptions_stats.json"

# --- CSV source (DCS-2021 dump) ------------------------------------------------
CSV_CANDIDATES = [
    # env override first, then the sibling layouts used by verify_claims_dcs.py /
    # topic_order_frequency_kochergina.py (Mac hub has the real clone).
    Path(os.environ["DCS_2021_DIR"]) if os.environ.get("DCS_2021_DIR") else None,
    REPO.parent / "VisualDCS" / "src" / "DCS-data-2021",
    Path.home() / "Documents" / "GitHub" / "VisualDCS" / "src" / "DCS-data-2021",
]

AOR = {10, 11, 12, 13}          # aorist codes (verify_claims_dcs.py convention)
PERF = {15}

# --- token probes on the running-text surface (whole word, IAST) ---------------
# id → [(label, regex)] ; regex applied to every whitespace-token of the surface.
# Stem probes are open on the right (a word-form may carry an ending: sudhīḥ,
# senānīm), so each count is a LOWER bound for the stem.
TOKEN_PROBES = {
    "HK174_kurvantī": [
        ("kurvantī (fem of athematic P. part.)", r"\bkurvantī"),
        ("kurvatī (weak-grade fem, Whitney §449i)", r"\bkurvatī"),
        ("gacchantī (I cls, strong — control)", r"\bgacchantī"),
        ("adatī (II cls weak — control)", r"\badatī"),
        ("bruvatī (control)", r"\bbruvatī"),
    ],
    "Z9440_precative_stems": [
        ("pīyās- (pā 'пить')", r"\bpīyās"),
        ("pāyās- (pā 'защищать')", r"\bpāyās"),
        ("deyās- (dā)", r"\bdeyās"),
        ("stheyās- (sthā)", r"\bstheyās"),
    ],
    "Z10400_frequentative": [
        ("cañcurya- (car)", r"\bcañcur"),
        ("dandahya- (dah)", r"\bdandah"),
        ("panīpatya- (pat)", r"\bpanīpat"),
        ("panīpadya- (pad)", r"\bpanīpad"),
    ],
    "Z9345_adhijigāṃsa": [("adhijigāṃsa- (adhī)", r"jigāṃs")],
    "Z9351_Z9390_desiderative": [
        ("vivṛtsa-/vivartiṣa- (vart)", r"\bvivṛts|\bvivartiṣ"),
        ("pipṛchiṣa- (prach)", r"\bpipṛchiṣ"),
        ("sismayiṣa- (smi)", r"\bsismayiṣ"),
        ("jijñāsa- (jñā)", r"\bjijñās"),
        ("didṛkṣa- (darś)", r"\bdidṛkṣ"),
        ("śuśrūṣa- (śru)", r"\bśuśrūṣ"),
        ("susmūrṣa- (smar)", r"\bsusmūrṣ"),
        ("mumūrṣa- (mar)", r"\bmumūrṣ"),
    ],
    "Z9065_causative_paya": [
        ("pāyáya- (pā 'пить')", r"\bpāyay"),
        ("hvāyáya- (hvā)", r"hvāyay"),
        ("gāpáya- (gai — control)", r"\bgāpay"),
        ("arpáya- (ar — control)", r"\barpay"),
    ],
    "HK131_jāyate": [
        ("jāyat- (jan, '2nd passive stem')", r"\bjāyat"),
        ("jany- finite (jan passive)", r"\bjany"),
    ],
    "Z9659_aorist_II_tokens": [
        ("avocat (vac, aorist II — raw token)", r"\bavocat\b"),
        ("akhyat (khyā, aorist II — raw token)", r"\bakhyat\b"),
        ("asthat (as, aorist II — raw token)", r"\basthat\b"),
        ("apaptat (pat, aorist II — raw token)", r"\bapaptat\b"),
    ],
    "Z10009_adiṣ_asthiṣ_tokens": [
        ("adiṣ- (dā, aorist IV Ā.)", r"\badiṣ"),
        ("asthiṣ- (sthā, aorist IV Ā.)", r"\basthiṣ"),
        ("adāt (dā, aorist I P. — control)", r"\badāt\b"),
        ("asthāt (sthā, aorist I P. — control)", r"\basthāt\b"),
    ],
    "HK16_controls": [
        ("sakhā (m. nom.sg classical — control)", r"\bsakhā\b"),
        ("rathin- (m. 'возница' — control)", r"\brathin"),
    ],
    "HK35_controls": [
        ("makṣikā/makṣī (dvandva member)", r"\bmakṣ[iī]k"),
        ("yūkā (dvandva member)", r"\byūkā"),
    ],
    "Z5829_passive_div_sas": [
        ("dīvy- pass./denom. (div)", r"\bdīvy"),
        ("śiṣy- (śās)", r"\bśiṣy"),
    ],
    "Z2626_jeya": [("jeya- (gerundive of ji, e unchanged)", r"\bjeya")],
    "Z4952_jaghana": [
        ("jaghāna-/jaghn- perfect of han", r"\bjaghān|\bjaghm"),
    ],
    "HK35_triple_dvandva": [
        ("yūkāmakṣīkamatkuṇa- (Whitney §1253.2d n.sg.)", r"yūkāmakṣīkamatkuṇ"),
    ],
    "HK16_masc_ii_uu": [
        ("rathī (m. nom.sg)", r"\brathī"),
        ("senānī (m. nom.sg)", r"\bsenānī"),
        ("sakhī (m. nom.sg)", r"\bsakhī"),
        ("ahī (m. nom.sg)", r"\bahī"),
        ("sudhī (m. nom.sg)", r"\bsudhī"),
        ("prāçū/prāśū (m.)", r"\bprā[sçś]ū"),
    ],
    "HK14_masc_aa": [
        ("pathā/paṅthāḥ (nom.sg of panthās)", r"\bpa[nṅ]thā[ḥs]?\b|\bpathā\b"),
        ("mahā (m., Whitney §355a)", r"\bmahā\b"),
        ("gopā (m., Whitney §355a)", r"\bgopā\b"),
    ],
    "HK31_two_consonant_final": [
        ("ūrk (f., final -rk)", r"\būrk\b"),
        ("suhārd (§150b exception)", r"\bsuhārd"),
        ("bhavan (bhavant- reduced, control)", r"\bbhavan\b"),
    ],
    "HK234_maha_prior": [
        ("tokens starting mahā- (prior member)", r"\bmahā\S*"),
        ("standalone mahā (independent word)", r"\bmahā\b"),
    ],
    "HK108_future_no_guṇa": [
        ("jīviṣy- (jīv, no guṇa)", r"\bjīviṣy"),
        ("ukṣiṣy- (uṣ, no guṇa)", r"\bukṣiṣy|\baukṣiṣy"),
        ("likhiṣy- (likh, no guṇa)", r"\blikhiṣy"),
        ("lekhiṣy- (guṇa control)", r"\blekhiṣy"),
    ],
    "HK4a_bhaviṣya": [("bhaviṣy- (bhū, iṣya against unified -sya)", r"\bbhaviṣy")],
    "HK105_a_roots_present": [
        ("yāti (yā, 3sg)", r"\byāti\b"),
        ("yānti (yā, 3pl)", r"\byānti\b"),
        ("vāti (vā, 3sg)", r"\bvāti\b"),
        ("vānti (vā, 3pl)", r"\bvānti\b"),
    ],
    "HK112_kinship_vrddhi": [
        ("naptā (guṇa, 'most' kinship)", r"\bnaptā"),
        ("nāptā (vṛddhi variant)", r"\bnāptā"),
        ("svasṛ (guṇa)", r"\bsvasṛ"),
        ("svāsr-/svāsṛ (vṛddhi)", r"\bsvāsṛ"),
    ],
}

# --- verb-table probes (distinct forms with tense/category codes) --------------
# id → [(label, regex, {"file": "15"|"12", "codes": set|None})]
FORM_PROBES = {
    "HK174_kurvantī": [
        ("15.csv distinct kurvantī*", r"kurvantī", {"file": "15", "codes": None}),
        ("15.csv distinct kurvatī*", r"kurvatī", {"file": "15", "codes": None}),
    ],
    "Z10009_adiṣ_asthiṣ": [
        ("15.csv adiṣ* aorist codes", r"^adiṣ", {"file": "15", "codes": AOR}),
        ("15.csv asthiṣ* aorist codes", r"^asthiṣ", {"file": "15", "codes": AOR}),
    ],
    "Z9659_aorist_II_stems": [
        ("akhy- aorist (khyā)", r"^akhy", {"file": "15", "codes": AOR}),
        ("apapt- aorist (pat)", r"^apapt", {"file": "15", "codes": AOR}),
        ("avoc- aorist (vac)", r"^avoc", {"file": "15", "codes": AOR}),
        ("asth- aorist (as)", r"^asth", {"file": "15", "codes": AOR}),
    ],
    "Z4952_jaghana": [
        ("jaghān/jaghn- perfect", r"^jagh", {"file": "15", "codes": PERF}),
    ],
    "Z5829_passive_div_sas": [
        ("dīvy- finite (div)", r"^dīvy", {"file": "15", "codes": None}),
        ("śiṣy- finite (śās)", r"^śiṣy", {"file": "15", "codes": None}),
    ],
    "Z9440_precative_stems": [
        ("precative-coded pīyās/pāyās/deyās/stheyās", r"^(pīyās|pāyās|deyās|stheyās)", {"file": "15", "codes": {14}}),
    ],
    "Z9065_causative_paya": [
        ("15.csv pāyay* (caus. of pā)", r"pāyay", {"file": "15", "codes": None}),
        ("15.csv hvāyay* (caus. of hvā)", r"hvāyay", {"file": "15", "codes": None}),
    ],
}


def parse_args(argv):
    sqlite_path = None
    if "--sqlite" in argv:
        i = argv.index("--sqlite")
        if i + 1 >= len(argv):
            raise SystemExit("--sqlite needs a path")
        sqlite_path = Path(argv[i + 1])
    return sqlite_path, "--check" in argv


def resolve_csv_dir():
    dcs = next((c for c in CSV_CANDIDATES if c and (c / "15.csv").exists()), None)
    if dcs is None:
        raise SystemExit("DCS-2021 dir not found: set DCS_2021_DIR or clone VisualDCS sibling; "
                         "or point --sqlite at a DCS sqlite snapshot")
    return dcs


# --- source adapters -----------------------------------------------------------

class CsvDcs:
    """DCS-2021 CSV dump: 0.csv surface text, 15/12.csv coded verb tables."""

    kind = "csv-dcs2021"

    def __init__(self, dcs):
        self.dcs = dcs
        self.tables = {"15": self._load("15.csv", 3), "12": self._load("12.csv", 4)}

    def _load(self, fn, code_idx, form_idx=2):
        out = []
        for ln in (self.dcs / fn).read_text(encoding="utf-8").splitlines():
            p = ln.split(",")
            if len(p) <= code_idx:
                continue
            try:
                code = int(p[code_idx])
            except ValueError:
                continue
            out.append((p[form_idx].strip().strip("'"), code))
        return out

    def tokens(self):
        with open(self.dcs / "0.csv", encoding="utf-8") as f:
            for ln in f:
                i = ln.rfind(";")
                if i < 0:
                    continue
                yield from unicodedata.normalize("NFC", ln[i + 1:]).split()

    def forms(self, how):
        table = self.tables[how["file"]]
        codes = how.get("codes")
        yield from ((f, c) for f, c in table if codes is None or c in codes)

    def timws(self):
        tok, label = {}, {}
        for ln in (self.dcs / "timws.csv").read_text(encoding="utf-8").splitlines()[1:]:
            m = re.match(r"\s*(\d+):(.*):(\d+)\s*$", ln)
            if m:
                tok[int(m.group(1))] = int(m.group(3)); label[int(m.group(1))] = m.group(2).strip()
        return {"precative": tok.get(14), "frequentative_note": "inside Present codes",
                "aorist_total": sum(tok.get(c, 0) for c in AOR)}

    def describe(self):
        return {"_source": "DCS-2021 (Oliver Hellwig, CC BY) via VisualDCS/src/DCS-data-2021",
                "_dcs_dir": str(self.dcs)}


class SqliteDcs:
    """DCS sqlite snapshot (gasyoun/dcs-conllu): sentence.text_sandhied + token features.

    feat_tense has no aorist/perfect distinction (both are 'Past') and there are no
    tense codes, so coded aorist/perfect type probes are SKIPPED (recorded), not
    guessed. Precative is feat_mood='Prec'.
    """

    kind = "sqlite-dcs"
    SKIP = "skipped: sqlite snapshot exposes Past for aorist+perfect and carries no tense codes"

    def __init__(self, path):
        self.path = path
        self.db = sqlite3.connect(str(path))

    def tokens(self):
        for (text,) in self.db.execute(
                "select text_sandhied from sentence where text_sandhied is not null"):
            yield from unicodedata.normalize("NFC", text).split()

    def forms(self, how):
        codes = how.get("codes")
        if codes and codes & (AOR | PERF):
            return None                      # not decidable on this snapshot
        if codes == {14}:
            rows = self.db.execute("select form from token where feat_mood='Prec'")
        else:
            rows = self.db.execute("select form from token")
        return (r[0] for r in rows if r[0])

    def timws(self):
        prec = self.db.execute("select count(*) from token where feat_mood='Prec'").fetchone()[0]
        return {"precative": prec, "frequentative_note": "inside Present codes",
                "aorist_total": None}

    def describe(self):
        prov = dict(self.db.execute("select key, value from provenance"))
        return {"_source": f"DCS sqlite snapshot ({prov.get('source_repo', '?')} @ "
                            f"{(prov.get('source_commit') or '?')[:12]}, Oliver Hellwig, CC BY)",
                "_dcs_dir": str(self.path),
                "_source_imported": prov.get("imported_at")}


def main():
    sqlite_path, check = parse_args(sys.argv[1:])
    src = SqliteDcs(sqlite_path) if sqlite_path else CsvDcs(resolve_csv_dir())

    stats = {**src.describe(), "_source_kind": src.kind,
             "_note": "token counts = running-text surface (IAST); "
                      "distinct = type-table forms (codes: 10-13 aorist, 15 perfect, 14 precative)",
             "tokens": {}, "distinct_forms": {}, "vowel_rare": {}}

    compiled = {cid: [(lbl, re.compile(rx)) for lbl, rx in probes]
                for cid, probes in TOKEN_PROBES.items()}
    counts = {cid: Counter() for cid in TOKEN_PROBES}
    rare_vowels = Counter()
    n_tokens = 0
    for t in src.tokens():
        n_tokens += 1
        if "ḷ" in t:
            rare_vowels["ḷ"] += t.count("ḷ")
        if "ḹ" in t:
            rare_vowels["ḹ"] += t.count("ḹ")
        for cid, probes in compiled.items():
            for lbl, rx in probes:
                if rx.search(t):
                    counts[cid][lbl] += 1
    stats["tokens"]["_corpus_tokens_total"] = n_tokens
    for cid, ctr in counts.items():
        stats["tokens"][cid] = dict(ctr)
    stats["vowel_rare"] = {"ḷ": rare_vowels["ḷ"], "ḹ": rare_vowels["ḹ"]}

    for cid, probes in FORM_PROBES.items():
        stats["distinct_forms"][cid] = {}
        for lbl, rx, how in probes:
            forms = src.forms(how)
            if forms is None:
                stats["distinct_forms"][cid][lbl] = {"n": None, "skipped": src.SKIP}
                continue
            rx = re.compile(rx)
            hits = [f for f in forms if rx.search(f)]
            stats["distinct_forms"][cid][lbl] = {"n": len(hits),
                                                "examples": sorted(set(hits))[:8]}

    stats["timws"] = src.timws()

    if not check:
        (HERE / STATS_NAME).write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"DCS source: {src.kind} ({stats['_dcs_dir']})")
    print(f"corpus surface tokens: {n_tokens:,}; rare vowels: {dict(rare_vowels)}\n")
    for cid in stats["tokens"]:
        if cid.startswith("_"):
            continue
        print(f"[tokens] {cid}")
        for lbl, n in stats["tokens"][cid].items():
            print(f"   {n:6,}  {lbl}")
    for cid, rows in stats["distinct_forms"].items():
        print(f"[distinct] {cid}")
        for lbl, d in rows.items():
            if d.get("n") is None:
                print(f"        skip  {lbl}   ({d['skipped']})")
            else:
                print(f"   {d['n']:6,}  {lbl}   ex: {', '.join(d['examples'][:5])}")
    tw = stats["timws"]
    print(f"\ntimws: precative tokens={tw['precative']}, aorist total={tw['aorist_total']}")


if __name__ == "__main__":
    main()
