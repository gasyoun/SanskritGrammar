"""ratings.tsv (rule_status + argument, the only place to edit them) and its copy in loci.tsv."""
import csv, shutil, subprocess, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'kontragram' / 'data' / 'contrastive'
SCRIPTS = ROOT / 'kontragram' / 'scripts'


def run(data):
    p = subprocess.run([sys.executable, str(SCRIPTS / 'validate_contrastive.py'), '--root', str(ROOT), '--data', str(data)],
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


def unrated(rows):
    return next(r for r in rows if r['role'] == 'primary' and not r['rule_status'])


@pytest.mark.parametrize('name,fn,needle', [
    ('ratings.tsv', lambda rs: rs[0].update(rule_status='class_property'), 'bad rule_status'),
    ('ratings.tsv', lambda rs: rs[0].update(argument=''), 'argument is empty'),
    ('ratings.tsv', lambda rs: rs[0].update(binding_id='SANDHI.x|whitney|whitney-sec:1'), 'binding does not exist'),
    ('ratings.tsv', lambda rs: rs[0].update(argument_source='guess'), 'bad argument_source'),
    ('ratings.tsv', lambda rs: rs[0].update(rating_source='guess'), 'bad rating_source'),
    ('ratings.tsv', lambda rs: rs[0].update(rating_source='draft', argument_source='author'), 'cannot carry an argument marked as the author'),
    ('ratings.tsv', lambda rs: rs.append(dict(rs[0])), 'duplicate rating'),
    ('ratings.tsv', lambda rs: rs[0].update(rule_status='exclusion' if rs[0]['rule_status'] != 'exclusion' else 'rule'), 'loci.tsv differs from ratings.tsv'),
    ('loci.tsv', lambda rs: unrated(rs).update(rule_status='rule', argument='x'), 'missing from ratings.tsv'),
    ('loci.tsv', lambda rs: unrated(rs).update(rule_status='rule'), 'rule_status without an argument'),
    ('loci.tsv', lambda rs: unrated(rs).update(argument='x'), 'argument without a rule_status'),
])
def test_rule_fires(tmp_path, name, fn, needle):
    code, out = run(mutate(tmp_path, name, fn))
    assert code == 1 and needle in out, out


def test_apply_ratings_rebuilds_the_columns(tmp_path):
    d = mutate(tmp_path, 'loci.tsv', lambda rs: [r.update(rule_status='', argument='') for r in rs])
    subprocess.run([sys.executable, str(SCRIPTS / 'apply_ratings.py'), '--data', str(d)], check=True, capture_output=True)
    assert (d / 'loci.tsv').read_bytes() == (DATA / 'loci.tsv').read_bytes()


def test_every_rating_carries_a_marked_draft_or_an_author_argument():
    rows = list(csv.DictReader(open(DATA / 'loci.tsv', encoding='utf-8'), delimiter='\t'))
    rated = [r for r in rows if r['rule_status']]
    assert rated and all(r['argument'].strip() for r in rated)


def test_review_pile_lists_exactly_the_drafted_ratings(tmp_path):
    out = tmp_path / 'pile.tsv'
    subprocess.run([sys.executable, str(SCRIPTS / 'review_pile.py'), '--data', str(DATA), '--out', str(out)], check=True, capture_output=True)
    pile = list(csv.DictReader(open(out, encoding='utf-8'), delimiter='\t'))
    drafted = [r for r in csv.DictReader(open(DATA / 'ratings.tsv', encoding='utf-8'), delimiter='\t') if r['rating_source'] == 'draft']
    assert len(pile) == len(drafted) and {p['binding_id'] for p in pile} == {r['binding_id'] for r in drafted}
    assert all(p['author_label'] == '' and p['draft_argument'] for p in pile)


def test_rating_report_covers_every_rating(tmp_path):
    subprocess.run([sys.executable, str(SCRIPTS / 'rating_report.py'), '--data', str(DATA), '--out-dir', str(tmp_path)], check=True, capture_output=True)
    ratings = list(csv.DictReader(open(DATA / 'ratings.tsv', encoding='utf-8'), delimiter='\t'))
    conc = list(csv.DictReader(open(tmp_path / 'rating_concordance.tsv', encoding='utf-8'), delimiter='\t'))
    assert sum(int(r['rows']) for r in conc) == len(ratings)
    queue = list(csv.DictReader(open(tmp_path / 'panini_verification_queue.tsv', encoding='utf-8'), delimiter='\t'))
    assert queue and all(q['status'] for q in queue)
    assert (tmp_path / 'rating_stats.md').read_text(encoding='utf-8').startswith('# Rule / exclusion statistics')


def test_panini_checks_rules(tmp_path):
    cases = [(lambda rs: rs[0].update(check_level='guess'), 'bad check_level'),
             (lambda rs: rs[0].update(sutra='9.9.9'), 'not in the pinned Panini ID snapshot'),
             (lambda rs: rs.append(dict(rs[0])), 'duplicate sutra'),
             (lambda rs: rs[0].update(source=''), 'required')]
    for k, (fn, needle) in enumerate(cases):
        sub = tmp_path / f'case{k}'; sub.mkdir()
        code, out = run(mutate(sub, 'panini_checks.tsv', fn))
        assert code == 1 and needle in out, out
