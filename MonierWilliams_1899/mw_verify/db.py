"""mw_verify.db — read access to the pinned DCS SQLite master (H6058 stage 2).

The snapshot is opened mode=ro&immutable=1: never written to, no -wal/-shm files created
beside it. `check_pin` refuses a database whose provenance is not the pre-registered pin.
All queries below are the ones recorded, verbatim, in the register's `ref` fields.
"""
from __future__ import annotations

import os
import sqlite3
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

DEFAULT_DB = Path.home() / "Documents" / "GitHub" / "VisualDCS" / "src" / "DCS-data-2026" / "dcs_full.sqlite"

# one row per token of the lemmas: case, the preceding token's case, agreement features,
# verbal features, the last ten letters of the unsandhied form, the text and its tree flag
TOKEN_SQL = """
select l.lemma, t.upos, t.feat_case, p.feat_case, t.feat_gender, t.feat_number, t.feat_verbform, t.feat_voice,
       t.feat_tense, t.feat_mood, t.feat_person, substr(t.m_unsandhied, -10), x.name, x.has_dependencies
from token t
left join token p on p.sentence_id = t.sentence_id and p.idx = t.idx - 1
join lemma l on l.lemma_id = t.lemma_id
join sentence s on s.id = t.sentence_id
join chapter c on c.chapter_id = s.chapter_id
join text x on x.text_id = c.text_id
where t.lemma_id in (select lemma_id from lemma where lemma in ({q}))
"""
DEP_SQL = """
select l.lemma, d.upos, d.feat_case, d.deprel, count(*)
from token g
join lemma l on l.lemma_id = g.lemma_id
join token d on d.sentence_id = g.sentence_id and d.head = g.idx
join sentence s on s.id = g.sentence_id
join chapter c on c.chapter_id = s.chapter_id
join text x on x.text_id = c.text_id
where g.lemma_id in (select lemma_id from lemma where lemma in ({q})) and x.has_dependencies = 1
  and d.upos in ('NOUN', 'PRON', 'ADJ', 'NUM', 'PROPN') and d.feat_case is not null
group by 1, 2, 3, 4
"""
TREE_TOKENS_SQL = """
select l.lemma, count(*)
from token g join lemma l on l.lemma_id = g.lemma_id
join sentence s on s.id = g.sentence_id join chapter c on c.chapter_id = s.chapter_id
join text x on x.text_id = c.text_id
where g.lemma_id in (select lemma_id from lemma where lemma in ({q})) and x.has_dependencies = 1
group by 1
"""
FORM_SQL = """
select feat_case, feat_number, feat_verbform, feat_mood, feat_tense, feat_person, count(*)
from token where m_unsandhied = ? group by 1, 2, 3, 4, 5, 6
"""
NEIGHBOUR_SQL = """
select lp.lemma, count(*)
from token t join token p on p.sentence_id = t.sentence_id and p.idx = t.idx {side} 1
join lemma lp on lp.lemma_id = p.lemma_id
where t.lemma_id in (select lemma_id from lemma where lemma in ({q}))
group by 1
"""


def open_dcs(path: str | Path | None = None) -> sqlite3.Connection:
    p = Path(path or os.environ.get("DCS_SQLITE") or DEFAULT_DB).expanduser()
    if not p.is_file():
        sys.exit(f"verify_mw_claims_dcs: DCS SQLite master not found (set DCS_SQLITE): {p}")
    return sqlite3.connect(f"file:{p}?mode=ro&immutable=1", uri=True)


def provenance(con: sqlite3.Connection) -> dict:
    return dict(con.execute("select key, value from provenance"))


def check_pin(con: sqlite3.Connection, pin: str, expected: dict) -> dict:
    """Refuse anything but the pre-registered snapshot; return its provenance block."""
    prov = provenance(con)
    if not prov.get("source_commit", "").startswith(pin[:40]):
        sys.exit(f"verify_mw_claims_dcs: snapshot is not the pre-registered pin {pin[:12]}… "
                 f"(provenance says {prov.get('source_commit')!r})")
    for key, want in expected.items():
        if str(prov.get(key)) != str(want):
            sys.exit(f"verify_mw_claims_dcs: provenance {key} = {prov.get(key)!r}, expected {want}")
    return prov


def lemma_rows(con: sqlite3.Connection, lemmas) -> list[tuple]:
    q = ",".join("?" * len(lemmas))
    return con.execute(f"select lemma_id, lemma, grammar, preverbs from lemma where lemma in ({q})", list(lemmas)).fetchall()


def token_rows(con: sqlite3.Connection, lemmas) -> list[tuple]:
    q = ",".join("?" * len(lemmas))
    return con.execute(TOKEN_SQL.format(q=q), list(lemmas)).fetchall()


def dep_rows(con: sqlite3.Connection, lemmas) -> list[tuple]:
    q = ",".join("?" * len(lemmas))
    return con.execute(DEP_SQL.format(q=q), list(lemmas)).fetchall()


def tree_tokens(con: sqlite3.Connection, lemmas) -> dict:
    q = ",".join("?" * len(lemmas))
    return dict(con.execute(TREE_TOKENS_SQL.format(q=q), list(lemmas)).fetchall())


def form_rows(con: sqlite3.Connection, form: str) -> list[tuple]:
    return con.execute(FORM_SQL, (form,)).fetchall()


def neighbour_rows(con: sqlite3.Connection, lemmas, side: str) -> list[tuple]:
    """side 'prev' | 'next': lemma of the token before / after each token of the lemmas."""
    q = ",".join("?" * len(lemmas))
    rel = "-" if side == "prev" else "+"
    return con.execute(NEIGHBOUR_SQL.format(q=q, side=rel), list(lemmas)).fetchall()


def fem_lemmas(con: sqlite3.Connection, forms: list[str], like: str | None) -> list[tuple]:
    """f-lemmas of the feminine: one of the plain forms (celā for cela + ā), or — for the
    compound feminine — any feminine lemma ending in it ('%saṃkāśā')."""
    q = ",".join("?" * len(forms))
    sql = f"select lemma_id, lemma from lemma where grammar = 'f' and (lemma in ({q})"
    args = list(forms)
    if like:
        sql += " or lemma like ?"
        args.append(like)
    return con.execute(sql + ")", args).fetchall()


def fem_tokens(con: sqlite3.Connection, lemma_ids: list[int]) -> int:
    if not lemma_ids:
        return 0
    q = ",".join("?" * len(lemma_ids))
    return con.execute(f"select count(*) from token where lemma_id in ({q}) and feat_gender = 'Fem'", lemma_ids).fetchone()[0]
