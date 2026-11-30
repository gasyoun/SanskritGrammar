import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'kontragram'
DATA = PACKAGE / 'data' / 'contrastive'


def run_validator(*args):
    return subprocess.run(
        [
            sys.executable,
            str(PACKAGE / 'scripts' / 'validate_contrastive.py'),
            '--root', str(ROOT),
            '--data', str(DATA),
            *args,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding='utf-8',
    )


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
