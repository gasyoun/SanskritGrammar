#!/usr/bin/env python3
"""Build a standalone, strictly blinded HTML review sheet for A64 adjudication.

Reads ONLY the blinded contested queue TSV (zero model labels!) and emits a
single offline HTML file with:
  - inline Leitan / Pāṇinian codebook quick-reference
  - coarse & fine dropdowns matching the exact ASCII enum schema
  - vigraha + scholarly notes fields
  - localStorage autosave + live progress counter
  - one-click export to a64_human_decisions.json

Never fabricates human verdicts; every row initializes blank.
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = pathlib.Path(__file__).resolve().parents[1]
A64_DIR = ROOT / "TolchelnikovTalmud_2026" / "papers" / "CompoundTypeKappa_A64"
QUEUE_TSV = A64_DIR / "data" / "human_adjudication_queue_32.tsv"
OUT_HTML = A64_DIR / "human_adjudication_sheet_32.html"

COARSE_OPTS = ["", "tatpurusa", "bahuvrihi", "dvandva", "avyayibhava", "kevala-samasa", "unclear"]
FINE_OPTS = [
    "",
    "n/a",
    "tat-dvitiya",
    "tat-trtiya",
    "tat-caturthi",
    "tat-pancami",
    "tat-sasthi",
    "tat-saptami",
    "karmadharaya",
    "dvigu",
    "nan",
    "pradi",
    "gati",
    "upapada",
    "tat-other",
]

FORBIDDEN_COLS = {"coarse", "fine", "pass", "pass_a", "pass_b", "pass_c", "pass_d", "model", "confidence"}


def build_html(rows: list[dict[str, str]], queue_name: str) -> str:
    # Hard anti-leak check: refuse to render if any model label column slipped in
    if rows:
        bad = sorted(set(rows[0].keys()) & FORBIDDEN_COLS)
        if bad:
            raise ValueError(f"Refusing to build blinded sheet — forbidden columns present: {bad}")

    items_json = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    coarse_json = json.dumps(COARSE_OPTS)
    fine_json = json.dumps(FINE_OPTS)
    title = html.escape(f"A64 Blind Human Adjudication Sheet ({len(rows)} items)")

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
  :root {{ --bg:#faf8f4; --card:#fff; --ink:#1e1d1b; --muted:#615d55; --accent:#7c3f1d; --line:#e3ddd2; --ok:#22543d; --warn:#744210; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif; background:var(--bg); color:var(--ink); }}
  header {{ position:sticky; top:0; z-index:10; background:#fffdf9; border-bottom:1px solid var(--line); padding:12px 20px; display:flex; flex-wrap:wrap; gap:12px; align-items:center; justify-content:space-between; }}
  header h1 {{ margin:0; font-size:17px; color:var(--accent); }}
  .controls {{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; }}
  .badge {{ font-size:12px; background:#efe9de; padding:3px 9px; border-radius:99px; color:#3d3830; }}
  button {{ background:var(--accent); color:#fff; border:none; padding:7px 13px; border-radius:6px; cursor:pointer; font-size:13px; }}
  button.secondary {{ background:#ede7dc; color:var(--ink); }}
  main {{ max-width:980px; margin:18px auto; padding:0 16px 60px; }}
  details.rubric {{ background:#f4efe6; border:1px solid var(--line); border-radius:8px; padding:10px 14px; margin-bottom:16px; }}
  details.rubric summary {{ cursor:pointer; font-weight:600; color:var(--accent); }}
  .rubric table {{ width:100%; border-collapse:collapse; margin-top:8px; font-size:13px; }}
  .rubric th, .rubric td {{ border-bottom:1px solid var(--line); text-align:left; padding:4px 6px; }}
  .card {{ background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px 16px; margin-bottom:14px; }}
  .card.done {{ border-left:4px solid var(--ok); }}
  .meta {{ display:flex; flex-wrap:wrap; gap:8px; align-items:baseline; margin-bottom:6px; }}
  .cpd {{ font-size:18px; font-weight:700; color:#2b1e14; }}
  .id {{ font-family:ui-monospace,monospace; font-size:12px; color:var(--muted); }}
  .locus {{ font-size:13px; color:var(--muted); }}
  .parts {{ font-size:13px; background:#faf7f1; padding:7px 10px; border-radius:6px; margin:6px 0; }}
  .sent {{ font-style:italic; font-size:13.5px; color:#38342e; margin:6px 0 10px; overflow-wrap:anywhere; }}
  .form-row {{ display:grid; grid-template-columns:180px 180px 1fr; gap:8px; margin-top:6px; }}
  @media (max-width:720px) {{ .form-row {{ grid-template-columns:1fr; }} }}
  label {{ font-size:12px; color:var(--muted); display:block; }}
  select, input[type=text] {{ width:100%; padding:6px 8px; border:1px solid #cfc6b8; border-radius:6px; font:inherit; font-size:13px; background:#fff; }}
  .flag {{ font-size:11px; color:var(--warn); background:#fef6e6; border:1px solid #ebd7aa; padding:2px 6px; border-radius:4px; }}
  footer {{ text-align:center; color:var(--muted); font-size:12px; margin-top:20px; }}
</style>
</head>
<body>
<header>
  <div>
    <h1>{title}</h1>
    <div style="font-size:12px;color:var(--muted)">Strictly blinded: zero model labels shown · Source: <code>{html.escape(queue_name)}</code></div>
  </div>
  <div class="controls">
    <span class="badge" id="progress">0 / {len(rows)} coded</span>
    <input type="text" id="annotator" placeholder="Annotator ID / initials" style="width:170px">
    <button class="secondary" id="exportBtn">Export decisions.json</button>
    <button class="secondary" id="resetBtn">Reset</button>
  </div>
</header>
<main>
  <details class="rubric">
    <summary>Leitan / Pāṇinian Codebook Quick Reference (click to expand)</summary>
    <table>
      <tr><th>Coarse label</th><th>Definition / vigraha test</th></tr>
      <tr><td><code>tatpurusa</code></td><td>uttarapadārthapradhāna — right member dominant (includes <em>karmadhāraya</em> &amp; <em>dvigu</em>)</td></tr>
      <tr><td><code>bahuvrihi</code></td><td>anyapadārthapradhāna — exocentric / possessive ("one whose…")</td></tr>
      <tr><td><code>dvandva</code></td><td>ubhayapadārthapradhāna — coordinate ("X and Y")</td></tr>
      <tr><td><code>avyayibhava</code></td><td>pūrvapadārthapradhāna — left member dominant, indeclinable/adverbial</td></tr>
      <tr><td><code>kevala-samasa</code></td><td>residual compound outside the four coordinate classes</td></tr>
      <tr><td><code>unclear</code></td><td>evidence insufficient or DCS artifact (e.g., taddhita suffix <code>-tva</code>)</td></tr>
    </table>
    <p style="font-size:12.5px;margin:8px 0 0"><strong>Fine (iff coarse = <code>tatpurusa</code>):</strong> <code>tat-dvitiya</code> (acc) · <code>tat-trtiya</code> (ins) · <code>tat-caturthi</code> (dat) · <code>tat-pancami</code> (abl) · <code>tat-sasthi</code> (gen) · <code>tat-saptami</code> (loc) · <code>karmadharaya</code> (same case) · <code>dvigu</code> (numeral first) · <code>nan</code> (negation) · <code>pradi</code> · <code>gati</code> · <code>upapada</code> (kṛt head) · <code>tat-other</code>. Otherwise set fine to <code>n/a</code>.</p>
  </details>
  <div id="list"></div>
  <footer>Autosaved locally in browser <code>localStorage</code>. Nothing leaves your machine until you click Export.</footer>
</main>
<script>
const ITEMS = {items_json};
const COARSE = {coarse_json};
const FINE = {fine_json};
const KEY = 'a64_blind_adj_v1';
let state = JSON.parse(localStorage.getItem(KEY) || '{{"annotator":"","decisions":{{}}}}');
const annotInput = document.getElementById('annotator');
annotInput.value = state.annotator || '';
annotInput.addEventListener('input', () => {{ state.annotator = annotInput.value.trim(); save(); }});

function save() {{
  localStorage.setItem(KEY, JSON.stringify(state));
  const done = ITEMS.filter(it => {{
    const d = state.decisions[it.cpd_token_id] || {{}};
    return d.coarse && (d.coarse === 'tatpurusa' ? (d.fine && d.fine !== 'n/a') : d.fine === 'n/a');
  }}).length;
  document.getElementById('progress').textContent = `${{done}} / ${{ITEMS.length}} coded`;
}}

function esc(s) {{
  return String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}}

function render() {{
  const root = document.getElementById('list');
  root.innerHTML = '';
  ITEMS.forEach((it, idx) => {{
    const id = it.cpd_token_id;
    const d = state.decisions[id] || {{ coarse:'', fine:'', vigraha:'', notes:'' }};
    const isDone = d.coarse && (d.coarse === 'tatpurusa' ? (d.fine && d.fine !== 'n/a') : d.fine === 'n/a');
    const card = document.createElement('section');
    card.className = 'card' + (isDone ? ' done' : '');
    const tvaFlag = it.head_lemma === 'tva' ? '<span class="flag">DCS head=-tva suffix</span>' : '';
    card.innerHTML = `
      <div class="meta">
        <span class="id">#${{idx+1}} · id=${{esc(id)}}</span>
        <span class="cpd">${{esc(it.compound_reconstructed)}}</span>
        <span class="locus">${{esc(it.locus)}}</span>
        ${{tvaFlag}}
      </div>
      <div class="parts">
        <strong>member1:</strong> ${{esc(it.member1_unsandhied)}} (lemma <code>${{esc(it.member1_lemma)}}</code>, ${{esc(it.member1_upos)}}, ${{esc(it.member1_dict_grammar)}}) &nbsp;|&nbsp;
        <strong>head:</strong> ${{esc(it.head_unsandhied)}} (lemma <code>${{esc(it.head_lemma)}}</code>, ${{esc(it.head_upos)}}, ext. case=${{esc(it.head_case)}} ${{esc(it.head_gender)}} ${{esc(it.head_number)}})
      </div>
      <div class="sent">${{esc(it.sentence_text)}}</div>
      <div class="form-row">
        <div><label>coarse</label><select data-id="${{esc(id)}}" data-k="coarse">${{COARSE.map(o => `<option value="${{o}}" ${{d.coarse===o?'selected':''}}>${{o||'— select —'}}</option>`).join('')}}</select></div>
        <div><label>fine</label><select data-id="${{esc(id)}}" data-k="fine">${{FINE.map(o => `<option value="${{o}}" ${{d.fine===o?'selected':''}}>${{o||'— select —'}}</option>`).join('')}}</select></div>
        <div><label>vigraha (IAST)</label><input type="text" data-id="${{esc(id)}}" data-k="vigraha" value="${{esc(d.vigraha)}}" placeholder="e.g. rājñaḥ sevakaḥ"></div>
      </div>
      <div style="margin-top:6px"><label>notes (optional)</label><input type="text" data-id="${{esc(id)}}" data-k="notes" value="${{esc(d.notes)}}" placeholder="rationale or ambiguity note"></div>
    `;
    root.appendChild(card);
  }});
  root.querySelectorAll('select, input').forEach(el => {{
    el.addEventListener('change', onEdit);
    el.addEventListener('input', onEdit);
  }});
  save();
}}

function onEdit(ev) {{
  const id = ev.target.dataset.id;
  const k = ev.target.dataset.k;
  if (!state.decisions[id]) state.decisions[id] = {{ coarse:'', fine:'', vigraha:'', notes:'' }};
  state.decisions[id][k] = ev.target.value;
  if (k === 'coarse' && ev.target.value && ev.target.value !== 'tatpurusa') {{
    state.decisions[id].fine = 'n/a';
    const fs = document.querySelector(`select[data-id="${{id}}"][data-k="fine"]`);
    if (fs) fs.value = 'n/a';
  }}
  const card = ev.target.closest('.card');
  const d = state.decisions[id];
  const isDone = d.coarse && (d.coarse === 'tatpurusa' ? (d.fine && d.fine !== 'n/a') : d.fine === 'n/a');
  card.classList.toggle('done', !!isDone);
  save();
}}

document.getElementById('exportBtn').addEventListener('click', () => {{
  const out = {{
    sheet: 'a64_blind_human_adjudication',
    queue_source: {json.dumps(queue_name)},
    exported_utc: new Date().toISOString(),
    annotator: state.annotator || 'UNSPECIFIED',
    n_items: ITEMS.length,
    decisions: state.decisions,
  }};
  const blob = new Blob([JSON.stringify(out, null, 2) + '\\n'], {{ type:'application/json' }});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'a64_human_decisions.json';
  a.click();
}});

document.getElementById('resetBtn').addEventListener('click', () => {{
  if (confirm('Clear all local decisions?')) {{
    state = {{ annotator: annotInput.value.trim(), decisions: {{}} }};
    save();
    render();
  }}
}});

render();
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=pathlib.Path, default=QUEUE_TSV)
    parser.add_argument("--out", type=pathlib.Path, default=OUT_HTML)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    with args.queue.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    html_text = build_html(rows, args.queue.name)
    if args.check:
        if not args.out.exists() or args.out.read_text(encoding="utf-8") != html_text:
            print(f"CHECK FAIL — drift in {args.out}", file=sys.stderr)
            return 1
        print(f"CHECK PASS — {args.out.name} matches byte-identically.")
        return 0
    args.out.write_text(html_text, encoding="utf-8", newline="\n")
    print(f"Wrote {args.out} ({len(rows)} blinded items, {len(html_text.encode('utf-8'))} B)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
