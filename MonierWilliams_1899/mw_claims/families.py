"""mw_claims.families — the twelve families of grammatical statements and the patterns that
recognise them in the labelled text of an article (H6058 stage 1).

  GEN      gender of a nominal article ("m.", "m. n.", "mf(ā)n.")          — gender.py
  CLASS    present class of a root ("cl. 4.")
  VOICE    parasmaipada / ātmanepada of a simple present ("P.", "Ā.", "rarely Ā.")
  DERIV    derived conjugation ("Caus.", "Pass.", "Desid.", "Intens.", "Denom.")
  GOV      case government ("(acc.)", "with instr.", "(gen. or loc.)", "(two acc.)", "(comp.)")
  POSITION compound position ("ifc.", "ibc.", "in comp.", "at the end of compounds")
  PERIOD   period or register attached to a form or a grammatical label
  NUMBER   number restriction ("m. pl.", "n. du.", "(also pl.)")
  FEM      feminine formation ("f(ā).", "f(ī).")
  MORPH    form analysis ("instr. pl. of …", "Impv. 2. sg. of …")
  CITE     a rule citation with a sūtra number ("Pāṇ. vii, 3, 74")
  RESTRICT absolute restriction of a word to a grammatical environment
"""
from __future__ import annotations

import re

DIA = "āīūṛṝḷṃḥṅñṭḍṇśṣ"
C = r"(?i:nom|acc|instr|gen|loc|abl|dat|voc)"  # MW writes 'acc.' and 'Acc.' alike
G = r"(?:m|f|n|mfn|mf|mn|fn)"
QUAL = r"(?:generally|mostly|usually|often|only|rarely|very rarely|esp\.|always|commonly|sometimes)"
QUAL_CLASS = {"generally": "mostly", "mostly": "mostly", "usually": "mostly", "commonly": "mostly",
              "often": "sometimes", "sometimes": "sometimes", "rarely": "rarely", "very rarely": "rarely",
              "only": "only", "always": "always", "esp.": None}

CLASS = re.compile(r"\bcl\.\s*(?P<cls>\d{1,2})\.(?P<more>(?:\s*\d{1,2}\.)*)")
VOICE = re.compile(r"(?<![A-Za-z])(?:(?P<d>Caus\.|Desid\.|Intens\.|Denom\.|Int\.)\s*)?(?P<v>P|Ā)\.")
VOICE_Q = re.compile(r"(?P<q>(?:Ved\.\s+)?ep\.\s+also|Ved\.|rarely|occasionally|sometimes|generally|mostly|"
                     r"usually|also|often|only)\s*$")
VOICE_Q_CLASS = {"ep. also": "ep-also", "Ved. ep. also": "ep-also", "Ved.": "Ved", "rarely": "rarely",
                 "occasionally": "rarely", "sometimes": "sometimes", "generally": "mostly", "mostly": "mostly",
                 "usually": "mostly", "also": "also", "often": "sometimes", "only": "only"}
DERIV = re.compile(r"\b(?P<d>Caus\.|Desid\.|Intens\.|Denom\.|Int\.)(?!\s*(?:\(P\.\)\s*)?(?:P|Ā)\.)")
PASS = re.compile(r"(?P<d>Pass\.)")
GOV_PAREN = re.compile(r"\(\s*(?:(?P<w>with|two|three|both)\s+)?(?:(?P<c1>" + C + r")\.|(?P<cp>comp\.))"
                       r"(?P<alt>(?:\s*(?:or|and)\s*(?:(?:with|two|three|both)\s+)?(?:comp\.|" + C + r"\.))*)\s*\)")
GOV_WITH = re.compile(r"\bwith\s+(?P<c1>" + C + r")\."
                      r"(?P<alt>(?:\s*(?:or|and)\s*(?:(?:with|two|three|both)\s+)?(?:comp\.|" + C + r"\.))*)")
GOV_TAIL = re.compile(C + r"\.\s*(?:or|and)\s*$")
POS_KEY = {"comp.": "in-compound", "ifc.": "final-member", "ibc.": "initial-member"}
POSITION = re.compile(r"(?:(?P<q>(?:" + QUAL + r")\s+)+)?(?:(?P<pr>in|at)\s+)?(?P<k>comp\.|ifc\.|ibc\.)")
POSITION_PHRASE = re.compile(r"(?:(?P<q>(?:" + QUAL + r")\s+)?at the (?:(?:very )?end|beginning) of (?:all )?compounds)")
PERIODS = r"Ved\.|Vedic|ep\.|Class\.|in later language|later|in the Brāhmaṇas|in the epics|in the Purāṇas"
PERIOD_FORM = re.compile(r"\b(?P<p>" + PERIODS + r")\s+(?:(?:ep\.|also|only|generally|rarely|even|again)\s+)*"
                         r"(?P<f>[˚-][\w" + DIA + r"]+)")
PERIOD_LABEL = re.compile(r"\b(?P<p>Ved\.|Vedic|ep\.|Class\.|in later language|later)\s+"
                          r"(?:(?:also|only|generally|rarely)\s+)?(?P<c>nom|acc|instr|gen|loc|abl|dat|voc|"
                          r"Impv|Pot|Prec|Subj|pf|aor|impf|fut|inf|p|du|pl|sg)\.")
NUMBER = re.compile(r"\b(?P<g>" + G + r")\.\s*(?P<num>pl|du)\.|\(\s*(?:(?P<also>also|mostly|generally|only|usually)\s+)?"
                    r"(?P<num2>pl|du)\.(?=\s|\))")
FEM = re.compile(r"f\((?P<t>ā|ī)\)\.")
IFC_NEAR = re.compile(r"ifc\.\s*$")
MORPH_CASE = re.compile(r"\b(?P<cases>(?:" + C + r"\.\s*)+)(?P<n>sg|du|pl)\.?\s+of\b")  # 'acc. dat. gen. pl. of'
MORPH_MOOD = re.compile(r"\b(?P<t>Impv|Pot|Prec|Subj|impf|perf|aor|fut|inf)\.\s+(?:[123]\.\s+)?(?P<n>sg|du|pl)\.?\s+of\b")
MORPH_NAME = re.compile(r"\b(?P<k>imperative|infinitive|potential|precative|subjunctive|aorist|perfect|future|"
                        r"gerund|participle)\s+of\b")
CITE = re.compile(r"\b(?:(?P<au>Pāṇ\.|Kāś\.|Pat\.|Vārtt\.|Uṇ\.)|(?P<pan>P(?=\.\s*[IVXivx]+,\s*\d))\.)")
CITE_REF = re.compile(r"\s*([IVXivx]+,\s*\d{1,2},\s*\d{1,3}(?:\s*(?:&|and|,)\s*\d{1,3})*)")
RESTRICT = re.compile(r"\b(?P<v>only|always|never|exclusively)\s+"
                      r"(?P<w>in|at|before|after|with|when|as|followed|preceded|used|found|occurring|written)\b")
# The scope list of the first frame (H6058), frozen: it still paces the shared sampling stream
# (frame.py), so it must never change. The working list is RESTRICT_SCOPE below.
RESTRICT_SCOPE_V1 = re.compile(r"comp|ifc\.|ibc\.|pl\.|du\.|sg\.|pf\.|pr\. p\.|aor\.|impf\.|fut\.|inf\.|Impv\.|Pot\.|"
                               r"Pass\.|Caus\.|beginning|end of|the Veda|RV\.|AV\.|MBh\.|Bhaṭṭ\.|the forms|derivative|"
                               r"weak stem|strong|Pāda|nominative|genitive|locative|instrumental|accusative|dative|"
                               r"ablative|[123]\. |sf\.|the above|following|˚|sense|Ved\.|ep\.")
# v2 (H8709): the categories MW writes in abbreviation are named as MW writes them — the cases,
# strong/weak cases, the tense or base a form belongs to, the preverb, the Veda without the article.
# Abbreviations are anchored at a word boundary ('ep.' no longer reaches into 'prep.', 'comp' into
# 'company'), and the bare caret '˚' is gone from the list: inside a Sanskrit span it reaches the
# trigger through the span itself, and in an English gloss ('eating only at n˚') it abbreviates the
# headword, not a category.
RESTRICT_SCOPE = re.compile(r"\bcomp\b|compound|compar\.|ifc\.|ibc\.|pl\.|du\.|sg\.|pf\.|pr\. p\.|aor\.|impf\.|fut\.|"
                            r"inf\.|Impv\.|Pot\.|Pass\.|Caus\.|prep\.|beginning|end of|the Veda|\bVeda\b|Vedic|"
                            r"\bRV\.|\bAV\.|\bMBh\.|Bhaṭṭ\.|the forms|derivative|weak(?:est)? cases|tenses|pres\.|"
                            r"present (?:base|stem)|weak stem|strong|Pāda|nominative|genitive|locative|instrumental|"
                            r"accusative|dative|ablative|[123]\. |sf\.|the above|following|sense|\bVed\.|\bep\.|" + C + r"\.")
# The scope is read in the trigger's own segment: up to a comma, a semicolon, a colon or a closing
# bracket — a comma followed by 'and' or 'or' continues the segment ('only in f. inī, and at the end
# of a Śloka'). A literature citation after a comma ('never at any time, RV.') is not a scope.
RESTRICT_SEGMENT = re.compile(r"[,;:\)\]]")
RESTRICT_CONTINUES = re.compile(r",\s*(?:and|or)\b")
RESTRICT_WINDOW = 45
