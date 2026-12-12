"""Evidence / root / root-list IDs, id_crosswalk.tsv entities and the append-only id_ledger.tsv."""
import csv, shutil, subprocess, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'kontragram' / 'data' / 'contrastive'
SCRIPTS = ROOT / 'kontragram' / 'scripts'


def run(data, *extra):
    p = subprocess.run([sys.executable, str(SCRIPTS / 'validate_contrastive.py'), '--root', str(ROOT), '--data', str(data), *extra],
                       capture_output=True, text=True, encoding='utf-8')
    return p.returncode, p.stdout


def mutate(tmp_path, name, fn):
    d = tmp_path / 'c'; shutil.copytree(DATA, d)
    path = d / name
    rows = list(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'))
    hdr = list(rows[0].keys())
    fn(rows)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=hdr, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
    return d


@pytest.mark.parametrize('name,fn,needle', [
    ('evidence.tsv', lambda rs: rs[0].update(date='2026-12-05'), 'evidence_id differs from its fields'),
    ('evidence.tsv', lambda rs: rs[0].update(query='no stratum here'), 'cannot read the stratum'),
    ('root_lists.tsv', lambda rs: rs[0].update(locator='9.9.9'), 'list_id differs from its fields'),
    ('roots.tsv', lambda rs: rs[0].update(root_id='R0001'), 'root_id must be root:<Whitney form>'),
    ('roots.tsv', lambda rs: rs[0].update(whitney='rih / lih'), 'is not a plain root'),
    ('roots.tsv', lambda rs: rs[0].update(whitney='\u2014'), 'belong in roots_outside_whitney.tsv'),
    ('roots.tsv', lambda rs: rs.append(dict(rs[0])), 'duplicate root_id'),
    ('roots.tsv', lambda rs: rs.__setitem__(slice(None), [r for r in rs if r['root_id'] != 'root:yaj']), 'matches no root'),
    ('root_lists.tsv', lambda rs: rs[0].update(root_id='root:nowhere'), 'root_id differs from the derived key'),
    ('root_lists.tsv', lambda rs: rs[0].update(root='zzzq'), 'matches no root'),
    ('id_crosswalk.tsv', lambda rs: rs[0].update(entity='verse'), 'unknown entity'),
    ('id_ledger.tsv', lambda rs: rs.append({'entity': 'root', 'id': 'root:gone'}), 'is gone but has no id_crosswalk.tsv entry'),
    ('id_ledger.tsv', lambda rs: rs.pop(), 'is not registered in id_ledger.tsv'),
])
def test_rule_fires(tmp_path, name, fn, needle):
    code, out = run(mutate(tmp_path, name, fn))
    assert code == 1 and needle in out, out


def test_update_ledger_registers_new_ids_and_never_removes(tmp_path):
    d = mutate(tmp_path, 'id_ledger.tsv', lambda rs: rs.pop())
    code, out = run(d, '--update-ledger')
    assert code == 0 and 'registered 1 new IDs' in out, out
    assert (d / 'id_ledger.tsv').read_text(encoding='utf-8').count('\n') == (DATA / 'id_ledger.tsv').read_text(encoding='utf-8').count('\n')


def test_root_list_generator_reproduces_the_data(tmp_path):
    for name in ('roots.tsv', 'roots_outside_whitney.tsv'):  # the generator keys list rows to these two tables
        shutil.copy(DATA / name, tmp_path / name)
    subprocess.run([sys.executable, str(SCRIPTS / 'build_root_lists.py'), str(tmp_path)], check=True, capture_output=True)
    assert (tmp_path / 'root_lists.tsv').read_bytes() == (DATA / 'root_lists.tsv').read_bytes()
