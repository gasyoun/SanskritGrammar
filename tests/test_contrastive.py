import csv
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'kontragram'
DATA = PACKAGE / 'data' / 'contrastive'


def run_validator(*args, data=DATA):
    return subprocess.run(
        [
            sys.executable,
            str(PACKAGE / 'scripts' / 'validate_contrastive.py'),
            '--root', str(ROOT),
            '--data', str(data),
            *args,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding='utf-8',
    )


def copy_contrastive_data(tmp_path):
    copied = tmp_path / 'contrastive'
    shutil.copytree(DATA, copied)
    return copied


def edit_loci(data, edit):
    path = data / 'loci.tsv'
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        fieldnames = reader.fieldnames
        rows = list(reader)
    edit(rows)
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def test_contrastive_data_valid():
    result = run_validator()
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'Panini check skipped' not in result.stdout


def test_contrastive_data_rejects_unpinned_panini_id(tmp_path):
    snapshot = tmp_path / 'panini_sutra_ids.txt'
    snapshot.write_text('8.4.55\n', encoding='utf-8')

    result = run_validator('--panini-ids', str(snapshot))

    assert result.returncode == 1
    assert 'not in pinned Panini ID snapshot' in result.stdout


def test_contrastive_data_requires_panini_snapshot(tmp_path):
    missing = tmp_path / 'missing-panini-ids.txt'

    result = run_validator('--panini-ids', str(missing))

    assert result.returncode == 1
    assert 'Panini ID snapshot not found' in result.stdout


def test_contrastive_data_rejects_malformed_panini_snapshot(tmp_path):
    snapshot = tmp_path / 'panini_sutra_ids.txt'
    snapshot.write_text('not-a-sutra-id\n', encoding='utf-8')

    result = run_validator('--panini-ids', str(snapshot))

    assert result.returncode == 1
    assert 'invalid sutra ID' in result.stdout


def test_contrastive_data_rejects_duplicate_panini_snapshot_ids(tmp_path):
    snapshot = tmp_path / 'panini_sutra_ids.txt'
    snapshot.write_text('8.4.55\n8.4.55\n', encoding='utf-8')

    result = run_validator('--panini-ids', str(snapshot))

    assert result.returncode == 1
    assert 'duplicate sutra ID 8.4.55' in result.stdout


def test_contrastive_data_checks_optional_live_panini_source(tmp_path):
    source = tmp_path / 'sutrANi.tsv'
    source.write_text('8.4.55\tfixture\n', encoding='utf-8')

    result = run_validator('--panini', str(source))

    assert result.returncode == 1
    assert 'not in ' + str(source) in result.stdout


def test_contrastive_data_rejects_missing_optional_panini_source(tmp_path):
    missing = tmp_path / 'missing-sutrANi.tsv'

    result = run_validator('--panini', str(missing))

    assert result.returncode == 1
    assert 'Panini source file not found' in result.stdout


def test_contrastive_data_rejects_duplicate_locus_ids(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_loci(data, lambda rows: rows.append(dict(rows[0])))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'duplicate locus_id' in result.stdout


def test_contrastive_data_rejects_unknown_category(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_loci(data, lambda rows: rows[0].__setitem__('cat_id', 'SANDHI.unknown'))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'unknown cat_id SANDHI.unknown' in result.stdout


def test_contrastive_data_rejects_broken_commentary_link(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_commentary(rows):
        row = next(r for r in rows if r['role'].startswith('commentary_on:'))
        row['role'] = 'commentary_on:PL999999'

    edit_loci(data, break_commentary)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'role points to missing PL999999' in result.stdout


def test_contrastive_data_rejects_malformed_panini_reference(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_panini_ref(rows):
        row = next(r for r in rows if r['book'] == 'panini')
        row['ref'] = 'panini:not-a-sutra-id'

    edit_loci(data, break_panini_ref)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'invalid Panini reference' in result.stdout
