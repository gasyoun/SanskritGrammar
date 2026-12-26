import csv, json, re, sys, yaml
from pathlib import Path

root = Path.cwd()
S = Path('BuhlerLeitfaden_1923/Buhler_Unicode.mdx').read_text(encoding='utf8').splitlines()

lessons = [('XVIII',2302,2350,2424,2426,[('kṛ','kf','kārayati',2322),('śru','Sru','śrāvayati',2322)]),
           ('XXX',4125,4269,4327,4329,[('tap','tap','taptum',4327),('dṛś','dfS','draṣṭum',4327)])]

def load_jsonl(p):
    out = []
    if Path(p).exists():
        for lineno, line in enumerate(Path(p).read_text(encoding='utf8').splitlines(), 1):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    print(f"[warn] {p}:{lineno}: skipping invalid JSONL: {exc}", file=sys.stderr)
    return out

def load_md(p):
    return Path(p).read_text(encoding='utf8') if Path(p).exists() else ''

def iso_invent(lo,hi):
    items=[]
    for i in range(lo,hi+1):
        line=S[i-1] if i-1 < len(S) else ''
        st=line.strip()
        if not st: continue
        if st.startswith('```'): continue
        if re.fullmatch(r'\|?[\s:\-|]+\|?',st): continue
        items.append((i,st))
    return items

def exercises(lesson, sa, ru):
    # Load global S
    global S
    # Split sa by । or ॥
    sa_text = S[sa-1]
    sa_items = re.split(r'[।॥]', sa_text)
    sa_items = [x.strip() for x in sa_items if x.strip()]
    if lesson == 'XVIII':
        joined = S[2419] + ' ' + S[2421]
        sa_items.insert(0, joined)
    # Split ru by .!? outside parentheses
    ru_text = S[ru-1]
    ru_items = []
    depth = 0
    buf = []
    for ch in ru_text:
        if ch == '(':
            depth += 1
            buf.append(ch)
        elif ch == ')':
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch in '.!?' and depth == 0:
            cur = ''.join(buf).strip()
            if cur:
                ru_items.append(cur)
            buf = []
        else:
            buf.append(ch)
    cur = ''.join(buf).strip()
    if cur:
        ru_items.append(cur)
    return sa_items, ru_items


def load_claims(lesson):
    path = Path('BuhlerLeitfaden_1923/claims.yml')
    data = yaml.safe_load(path.read_text(encoding='utf-8'))
    entries = data.get('entries', [])
    prefix = 'Урок ' + lesson + ' /'
    whitney_list = []
    panini_list = []
    total = 0
    for e in entries:
        loc = e.get('loc', '') or ''
        if loc.startswith(prefix):
            total += 1
            sources = e.get('sources', []) or []
            tup = (e.get('id'), e.get('ref', ''), e.get('number', ''))
            is_w = any('whitney' in s for s in sources if isinstance(s, str))
            is_p = any('panini' in s for s in sources if isinstance(s, str))
            if is_w:
                whitney_list.append(tup)
            if is_p:
                panini_list.append(tup)
    return whitney_list, panini_list, total


def corpus_layer(lesson):
    path = Path('BuhlerLeitfaden_1923/corpus_layer/corpus_layer.tsv')
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        rows = [r for r in reader if r.get('lesson') == lesson]
    return rows


def render_words(words, L):
    import json, os
    for (iast, key, form, lineno) in words:
        L.append(f'<a id="word-{key}"></a>')
        L.append(f'[{form}](#dict-{key})')
        src = f'[источник]({link(lineno)})'
        note = ''
        if key.startswith('kf') or key.startswith('Sru'):
            note = ' (каузатив)'
        elif key.startswith('tap') or key.startswith('dfS'):
            note = ' (инфинитив цели)'
        L.append(src + note if note else src)
        L.append(f'<a id="dict-{key}"></a>')
        para = json.loads(Path('reports/buhler-2027-first-batch/ru_decisions.json').read_text(encoding='utf8'))['decisions'][key]
        para = re.sub(r'\[([KF])(\d+)\]', lambda m: f"[{m.group(0)[1:-1]}]({dict_source_link('kochergina' if m.group(1)=='K' else 'frish', int(m.group(2))-1)})", para)
        L.append(f"{para} [↑](#word-{key})")
        L.append("**Словарные кандидаты**\n")
        for name in ('frish', 'kochergina', 'kossovich'):
            path = os.path.join('../SamudraManthanam/web/corpus_builder/jsonl', name + '.jsonl')
            seen = set()
            n = 0
            with open(path, encoding='utf8') as f:
                for i, line in enumerate(f):
                    row = json.loads(line)
                    match = False
                    if name == 'frish':
                        parts = (row.get('text', '') + '\t').split('\t')
                        if len(parts) > 1 and '/' in parts[1]:
                            cmp = parts[1].split('/')[1]
                            match = (iast == cmp)
                    else:
                        match = (key == row.get('slp1'))
                    if match:
                        rid = row.get('id', i)
                        text = (row.get('text') or '')[:90].replace('\n', ' ')
                        L.append(f'[{rid}]({dict_source_link(name,i)}) {text} [назад](#word-{key})')
                        seen.add(i)
                        n += 1
            L.append(f'- {name} · записей {n}')
        metadata = json.loads(Path("reports/buhler-2027-first-batch/akshara_verified.json").read_text(encoding="utf8"))
        for d in ("mw", "apte", "pwg"):
            row = metadata[key + "|" + d + "_ru"]
            target = "kṛ → kar (перекрёстная ссылка)" if row["relation"] == "cross_reference" else row["head"]
            if (key, d) == ("dfS", "pwg"):
                target += " (именная статья, не подтверждает инфинитив)"
            L.append(f"- [{d}_ru]({row['url']}) → {target} ([↩](#word-{key}))")

def catalog(lesson):
    p=Path('Concordance/catalog.mdx')
    if not p.exists(): return [],[]
    lines=p.read_text(encoding='utf8').splitlines()
    kn=[];ko=[]
    for ln in lines:
        st=ln.strip()
        if not st.startswith('|'): continue
        if re.fullmatch(r'\|?[\s:\-|]+\|?',st): continue
        cells=[c.strip() for c in st.strip('|').split('|')]
        if len(cells)<6: continue
        if cells[3]!=lesson: continue
        kn_val=cells[4] if cells[4] not in ('—','-','') else None
        ko_val=cells[5] if cells[5] not in ('—','-','') else None
        if kn_val: kn.append((cells[0],kn_val))
        if ko_val: ko.append((cells[0],ko_val))
    return kn,ko

def link(i): return f'https://github.com/gasyoun/SanskritGrammar/blob/0121a731d52ab8f68a065e550a1a8239e21275b3/BuhlerLeitfaden_1923/Buhler_Unicode.mdx#L{i}'

def dict_source_link(name,j): return f'https://github.com/gasyoun/SamudraManthanam/blob/f9073a84e2daf4134797507ce0fa026c2b4d24c7/web/corpus_builder/jsonl/{name}.jsonl#L{j+1}'

outdir=Path('reports/buhler-2027-first-batch')
outdir.mkdir(parents=True,exist_ok=True)

for lesson,lo,hi,sa,ru,words in lessons:
    L=[]
    L.append(f'# Buhler Урок {lesson} — Стокгольм, 1923 · электронная редакция 2008\n')
    L.append('## Инвентаризация строк\n')
    inv=iso_invent(lo,hi)
    for i,t in inv:
        L.append(f'- [{i}]({link(i)}) `{t}`')
    L.append(f'\nСтрок источника, включая таблицу: {len(inv)}\n')

    s_src,s_ru=exercises(lesson,sa,ru)
    L.append('## Упражнения\n')
    L.append(f'Источник упр.: [{sa}]({link(sa)}); рус.: [{ru}]({link(ru)})\n')
    L.append('### Направление санскрит→русский\n')
    for k,x in enumerate(s_src,1):
        L.append(f'{k}. `{x}`')
    L.append(f'\nВсего: {len(s_src)}\n')
    L.append('### Направление русский→санскрит\n')
    for k,x in enumerate(s_ru,1):
        L.append(f'{k}. {x}')
    L.append(f'\nВсего: {len(s_ru)}\n')

    L.append('## Слова и словарные кандидаты\n')
    render_words(words,L)
    L.append('## Ссылки на конкорданс\n')
    L.append('- [occurrence_roundtrip.mdx](../../LessonConcordance/occurrence_roundtrip.mdx)')
    L.append(f'- [RU_CONCORDANCE_{lesson}.md](../../LessonConcordance/reports/RU_CONCORDANCE_{lesson}.md)\n')

    L.append('## Грамматические темы\n')
    tp=Path('LessonConcordance/typed_link_buhler_lessons.tsv')
    if tp.exists():
        for r in csv.DictReader(tp.read_text(encoding='utf8').splitlines(),delimiter='\t'):
            anchor=str(r.get('anchor_id',''))
            if anchor.startswith('buhler-topic:'+lesson+'.'):
                L.append(f'- anchor_id=`{anchor}` target_locus=`{r.get("target_locus","")}`')
    L.append('')

    L.append('## Ссылки в реестре утверждений · описание и выводимость\n')
    w,pn,total=load_claims(lesson)
    L.append(f'Whitney: {len(w)}/{total}; Panini: {len(pn)}/{total}')
    for sid,ref,num in w:
        L.append(f'- W id=`{sid}` ref=`{ref}` number=`{num}`')
    for sid,ref,num in pn:
        L.append(f'- P id=`{sid}` ref=`{ref}` number=`{num}`')
    L.append('')

    L.append('## corpus_layer.tsv\n')
    cl=corpus_layer(lesson)
    L.append(f'Записей: {len(cl)}')
    for r in cl:
        form=r.get('form','')
        ex_iast=r.get('example_iast','')
        L.append(f'- form=`{form}` example_iast=`{ex_iast}` dcs_locus=`{r.get("dcs_locus","")}` (corpus only)')
    if any('kāraya' in str(r.get('form','')) or 'kāraya' in str(r.get('example_iast','')) for r in cl):
        L.append('- **kāraya**: только в корпусе (corpus only, DCS)')
    if lesson=='XXX':
        L.append('- **taptum**: пилот (pilot) для урока XXX')
    L.append('')

    L.append('## Concordance/catalog.mdx\n')
    kn,ko=catalog(lesson)
    L.append(f'Кнауэр: {len(kn)}')
    for cid,loc in kn:
        L.append(f'- `{cid}` locus=`{loc}`')
    L.append(f'Кочергина: {len(ko)}')
    for cid,loc in ko:
        L.append(f'- `{cid}` locus=`{loc}`')
    L.append('')

    (outdir/f'buhler_{lesson}_ru.md').write_text('\n'.join(L),encoding='utf8')
