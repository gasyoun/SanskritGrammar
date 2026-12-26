"""loci schema v2 (places.tsv + loci.tsv bindings + id_crosswalk.tsv): each rule must fail on a mutated copy of the data."""
import csv, shutil, subprocess, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'kontragram' / 'data' / 'contrastive'
SCRIPT = ROOT / 'kontragram' / 'scripts' / 'validate_contrastive.py'


LIVE_ID = next(csv.DictReader(open(DATA / 'loci.tsv', encoding='utf-8'), delimiter='\t'))['binding_id']


def run(data, *extra):
    p = subprocess.run([sys.executable, str(SCRIPT), '--root', str(ROOT), '--data', str(data), *extra],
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


def first(rows, **cond):
    return next(r for r in rows if all(r[k] == v for k, v in cond.items()))


def test_every_old_positional_id_is_in_the_crosswalk(tmp_path):
    cw = [r for r in csv.DictReader(open(DATA / 'id_crosswalk.tsv', encoding='utf-8'), delimiter='\t') if r['entity'] == 'locus' and r['old_id'].startswith('PL')]  # the original positional IDs
    baseline = tmp_path / 'old.tsv'
    baseline.write_text('locus_id\n' + ''.join(f"{r['old_id']}\n" for r in cw), encoding='utf-8')
    assert len(cw) == 1828
    code, out = run(DATA, '--baseline-loci', str(baseline))
    assert code == 0, out


@pytest.mark.parametrize('name,fn,needle', [
    ('loci.tsv', lambda rs: rs[0].update(binding_id='SANDHI.x|whitney|whitney-sec:1'), 'binding_id differs from its fields'),
    ('loci.tsv', lambda rs: rs[0].update(place_id='nowhere|x'), 'unknown place_id'),
    ('loci.tsv', lambda rs: first(rs, role='primary').update(role='commentary_on:nope'), 'role points to missing'),
    ('loci.tsv', lambda rs: rs.append(dict(rs[0])), 'duplicate binding_id'),
    ('places.tsv', lambda rs: first(rs, place_id='whitney|whitney-sec:170|a').update(locator='b'), 'place_id differs from its fields'),
    ('places.tsv', lambda rs: first(rs, book='ag80_1980_v1').update(locator='«Позиционные изменения гласных в заударных слогах»'), 'matches paragraphs'),
    ('places.tsv', lambda rs: rs.append(dict(rs[0])), 'duplicate place_id'),
    ('id_crosswalk.tsv', lambda rs: rs[0].update(old_id=LIVE_ID), 'still in use'),
    ('id_crosswalk.tsv', lambda rs: rs[0].update(new_id='SANDHI.x|nowhere'), 'does not resolve'),
])
def test_rule_fires(tmp_path, name, fn, needle):
    code, out = run(mutate(tmp_path, name, fn))
    assert code == 1 and needle in out, out


def test_gone_id_needs_crosswalk_entry(tmp_path):
    baseline = tmp_path / 'old.tsv'
    baseline.write_text('binding_id\nSANDHI.gone|whitney|whitney-sec:1\n', encoding='utf-8')
    code, out = run(DATA, '--baseline-loci', str(baseline))
    assert code == 1 and 'disappeared without an id_crosswalk.tsv entry' in out, out


def test_missing_places_file_fails_closed(tmp_path):
    d = tmp_path / 'c'; shutil.copytree(DATA, d); (d / 'places.tsv').unlink()
    code, out = run(d)
    assert code == 1 and 'places.tsv not found' in out, out
