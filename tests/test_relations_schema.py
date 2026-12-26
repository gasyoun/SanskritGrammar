"""relations.tsv schema v2: each rule of validate_relations.py must fail on a mutated copy of the data."""
import csv, shutil, subprocess, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'kontragram' / 'data' / 'contrastive'
SCRIPT = ROOT / 'kontragram' / 'scripts' / 'validate_contrastive.py'
PILOT = 'SANDHI.stop.voicing_before_sonant'  # a category whose pairs are all still stubs (the devoicing pilot is judged)


def run(data):
    p = subprocess.run([sys.executable, str(SCRIPT), '--root', str(ROOT), '--data', str(data)], capture_output=True, text=True)
    return p.returncode, p.stdout


def mutate(tmp_path, fn):
    d = tmp_path / 'c'; shutil.copytree(DATA, d)
    path = d / 'relations.tsv'
    rows = list(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'))
    hdr = list(rows[0].keys())
    fn(rows)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=hdr, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
    return d


def row(rows, cat=PILOT, pair='ag80~panini'):  # stub row of that category
    return next(r for r in rows if r['relation_id'] == f'{cat}|{pair}')


def judged(r, **kw):
    r.update(relation='partial', status='draft', rationale='test rationale'); r.update(kw)


def test_real_data_is_clean():
    code, out = run(DATA)
    assert code == 0, out


@pytest.mark.parametrize('name,fn,needle', [
    ('parent category', lambda rs: rs.append({**row(rs), 'cat_id': 'SANDHI.nasal', 'relation_id': 'SANDHI.nasal|ag80~whitney'}), 'not a leaf'),
    ('unknown pair', lambda rs: row(rs).update(pair='ag80~kashika'), 'unknown pair'),
    ('usage scope', lambda rs: row(rs).update(scope='usage'), 'scope=usage'),
    ('tbd as draft', lambda rs: row(rs).update(status='draft'), 'stub must go together'),
    ('draft without rationale', lambda rs: judged(row(rs), rationale=''), 'rationale required'),
    ('partial without loci', lambda rs: judged(row(rs), ru_loci=''), 'needs loci on both sides'),
    ('wrong source in skt_loci', lambda rs: judged(row(rs, pair='ag80~whitney'), skt_loci=row(rs, pair='ag80~panini')['skt_loci']), 'pair ag80~whitney needs whitney'),
    ('unresolved locus id', lambda rs: judged(row(rs), skt_loci='SANDHI.nowhere|whitney|whitney-sec:1'), 'not a primary/rule binding'),
    ('reviewed without reviewer', lambda rs: judged(row(rs), status='reviewed'), 'reviewed_by required'),
    ('reviewed above locus status', lambda rs: judged(row(rs), status='reviewed', reviewed_by='x', reviewed_on='2026-12-05'), 'cited locus'),
    ('review fields on draft', lambda rs: judged(row(rs), reviewed_by='x'), 'review fields must be empty'),
])
def test_rule_fires(tmp_path, name, fn, needle):
    code, out = run(mutate(tmp_path, fn))
    assert code == 1 and needle in out, out
