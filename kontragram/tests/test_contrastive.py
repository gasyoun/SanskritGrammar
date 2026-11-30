import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_contrastive_data_valid():
    r = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'validate_contrastive.py'), '--root', str(ROOT)],
                       capture_output=True, text=True, encoding='utf-8')
    assert r.returncode == 0, r.stdout + r.stderr
