import re
import sys
import time
from pathlib import Path
from datetime import datetime, timezone

KOSHA = Path(__file__).resolve().parents[2] / "kosha"
sys.path.insert(0, str(KOSHA / "scripts"))

from akshara_full_crawl import raw_filename
from akshara_pilot_parse import extract_articles
from akshara_pilot_crawl import UA, ALLOWED_URL


FLOOR = datetime(2026, 12, 19, 8, 0, 0, tzinfo=timezone.utc)
CACHE = Path.home() / ".cache" / "buhler-akshara"
KOSHA_RAW = KOSHA / "data" / "raw_akshara_full"

ROOTS = ('kf', 'Sru', 'tap', 'dfS')
DICTS = ('mw_ru', 'apte_ru', 'pwg_ru')

_STRIP_RE = re.compile(r"<[^>]*>")
_CYR_RE = re.compile(r"[\u0400-\u04FF]")
_MARK_RE = re.compile(r'data-q-slp1="([^"]*)"')


def _cache_path(root, d):
    return CACHE / raw_filename(root + '|' + d)


def _raw_path(root, d):
    return KOSHA_RAW / raw_filename(root + '|' + d)


def _read_text(p):
    try:
        return p.read_bytes().decode('utf-8', errors='replace')
    except OSError:
        return None


def valid(body, root, d):
    if not isinstance(body, str):
        return False
    markers = set(_MARK_RE.findall(body))
    if markers != {root}:
        return False
    arts = extract_articles(body) or {}
    text = arts.get(d, '') or ''
    text = _STRIP_RE.sub('', text)
    if not _CYR_RE.search(text):
        return False
    return True


def _missing_offline(root, d):
    for p in (_raw_path(root, d), _cache_path(root, d)):
        txt = _read_text(p)
        if txt is not None and valid(txt, root, d):
            return False
    return True


def _list_missing():
    missing = []
    for root in ROOTS:
        for d in DICTS:
            if _missing_offline(root, d):
                missing.append((root, d))
    return missing


def _acquire_lock():
    CACHE.mkdir(parents=True, exist_ok=True)
    lock = CACHE / 'busy'
    try:
        fd = open(lock, 'x')
        return (fd, lock)
    except FileExistsError:
        return (None, lock)


def _fetch_one(root, d):
    import requests
    url = 'https://akshara.ru/kosha?q={root}&dict={d}&script=slp1'.format(root=root, d=d)
    if not ALLOWED_URL.fullmatch(url):
        return False
    try:
        resp = requests.get(url, headers={'User-Agent': UA}, timeout=30, allow_redirects=False)
    except Exception:
        return False
    time.sleep(3)
    if resp.status_code != 200:
        return False
    try:
        text = resp.content.decode('utf-8')
    except Exception:
        return False
    if not valid(text, root, d):
        return False
    import tempfile
    tmp = tempfile.NamedTemporaryFile(dir=str(CACHE), delete=False)
    try:
        tmp.write(resp.content)
        tmp.flush()
        tmp.close()
    except Exception:
        try:
            tmp.close()
        except Exception:
            pass
        try:
            Path(tmp.name).unlink()
        except OSError:
            pass
        return False
    dest = _cache_path(root, d)
    try:
        Path(tmp.name).replace(dest)
    except OSError:
        try:
            Path(tmp.name).unlink()
        except OSError:
            pass
        return False
    return True



def _elapsed_ok():
    try:
        mtime = (CACHE / 'attempt').stat().st_mtime
    except FileNotFoundError:
        return True
    except OSError:
        return False
    return time.time() - mtime >= 604800


def _do_fetch(missing):
    if datetime.now(timezone.utc) < FLOOR:
        print('cooldown', file=sys.stderr)
        return False
    fd, lock = _acquire_lock()
    if fd is None:
        return False
    try:
        if not _elapsed_ok():
            return False
        try:
            (CACHE / 'attempt').touch()
        except OSError:
            return False
        return all(_fetch_one(r, d) for r, d in missing)
    finally:
        fd.close()
        lock.unlink()


def run(fetch=False):
    missing = _list_missing()
    if missing and fetch:
        _do_fetch(missing)
    missing = _list_missing()
    print(' '.join(f'{r}|{d}' for r, d in missing))
    return int(bool(missing))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--fetch', action='store_true')
    args = ap.parse_args()
    sys.exit(run(fetch=args.fetch))


if __name__ == '__main__':
    main()
