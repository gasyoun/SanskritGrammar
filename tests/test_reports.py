"""The derived reports (worksheet, matrix, consistency, status) must cover the data they are derived from."""
import csv, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'kontragram' / 'data' / 'contrastive'
SCRIPTS = ROOT / 'kontragram' / 'scripts'


def rd(path):
    return list(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'))


def run(script, *args):
    subprocess.run([sys.executable, str(SCRIPTS / script), '--data', str(DATA), *args], check=True, capture_output=True)


def test_relation_worksheet_has_one_row_per_relation(tmp_path):
    run('relation_worksheet.py', '--out', str(tmp_path / 'w.tsv'))
    rows = rd(tmp_path / 'w.tsv')
    assert len(rows) == len(rd(DATA / 'relations.tsv'))
    assert all(r['author_relation'] == '' and r['side_state'] for r in rows)


def test_root_list_matrix_lists_every_root(tmp_path):
    run('root_list_matrix.py', '--out-dir', str(tmp_path))
    ids = {r['root_id'] for r in rd(tmp_path / 'root_list_matrix.tsv')}
    assert {r['root_id'] for r in rd(DATA / 'roots.tsv')} <= ids
    assert (tmp_path / 'root_list_matrix.md').read_text(encoding='utf-8').startswith('# Root lists by class')


def test_rating_consistency_only_lists_places_rated_twice(tmp_path):
    run('rating_report.py', '--out-dir', str(tmp_path))
    rows = rd(tmp_path / 'rating_consistency.tsv')
    assert rows and all(r['categories'].count('=') >= 2 for r in rows)
    assert all(r['labels_differ'] in ('yes', 'no') for r in rows)


def test_package_status_counts_match_the_ratings(tmp_path):
    run('package_status.py', '--out', str(tmp_path / 's.md'))
    text = (tmp_path / 's.md').read_text(encoding='utf-8')
    assert text.startswith('# Package status') and f"rated: {len(rd(DATA / 'ratings.tsv'))} of" in text
