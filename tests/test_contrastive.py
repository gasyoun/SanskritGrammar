import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'kontragram'
DATA = PACKAGE / 'data' / 'contrastive'


def test_contrastive_data_valid():
    r = subprocess.run(
        [
            sys.executable,
            str(PACKAGE / 'scripts' / 'validate_contrastive.py'),
            '--root', str(ROOT),
            '--data', str(DATA),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding='utf-8',
    )
    assert r.returncode == 0, r.stdout + r.stderr
