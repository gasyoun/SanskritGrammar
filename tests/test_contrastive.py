import csv
import pathlib
import shutil
import subprocess
import sys

import pytest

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


def edit_tsv(data, filename, edit):
    path = data / filename
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        fieldnames = reader.fieldnames
        rows = list(reader)
    edit(rows)
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def edit_loci(data, edit):
    edit_tsv(data, 'loci.tsv', edit)


def edit_places(data, edit):
    edit_tsv(data, 'places.tsv', edit)


def edit_place_locator(data, match, locator):
    """Change a place locator only: place_id is derived, so the validator also reports the ID mismatch.
    The locator-specific warning is what these tests check."""
    def edit(rows):
        row = next(r for r in rows if match(r))
        row['locator'] = locator
    edit_places(data, edit)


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


def test_contrastive_data_rejects_duplicate_binding_ids(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_loci(data, lambda rows: rows.append(dict(rows[0])))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'duplicate binding_id' in result.stdout


def test_contrastive_data_rejects_unknown_category(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_loci(data, lambda rows: rows[0].__setitem__('cat_id', 'SANDHI.unknown'))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'unknown cat_id SANDHI.unknown' in result.stdout


def test_contrastive_data_rejects_duplicate_category_ids(tmp_path):
    data = copy_contrastive_data(tmp_path)
    path = data / 'categories.yml'
    lines = path.read_text(encoding='utf-8').splitlines()
    category_lines = [i for i, line in enumerate(lines) if line.startswith('- cat_id: ')]
    second_id = lines[category_lines[1]].split(': ', 1)[1]
    lines[category_lines[0]] = f'- cat_id: {second_id}'
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    result = run_validator(data=data)

    assert result.returncode == 1
    assert f'duplicate cat_id {second_id}' in result.stdout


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

    edit_places(data, break_panini_ref)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'invalid Panini reference' in result.stdout


@pytest.mark.parametrize(
    ('field', 'value', 'message'),
    [
        ('status', 'approved', 'bad status approved'),
        ('layer', 'historical', 'bad layer historical'),
        ('q', 'maybe', 'q must be empty or (?)'),
        ('rule_status', 'general_rule', 'bad rule_status general_rule'),
    ],
)
def test_contrastive_data_rejects_invalid_locus_fields(tmp_path, field, value, message):
    data = copy_contrastive_data(tmp_path)
    edit_loci(data, lambda rows: rows[0].__setitem__(field, value))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert message in result.stdout


def test_contrastive_data_rejects_unknown_category_parent(tmp_path):
    data = copy_contrastive_data(tmp_path)
    path = data / 'categories.yml'
    content = path.read_text(encoding='utf-8')
    content = content.replace('parent: SANDHI.visarga\n', 'parent: SANDHI.missing\n', 1)
    path.write_text(content, encoding='utf-8')

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'parent SANDHI.missing' in result.stdout


def test_contrastive_data_rejects_bad_whitney_locator(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_locator(rows):
        row = next(r for r in rows if r['book'] == 'whitney')
        row['locator'] = 'zz'

    edit_places(data, break_locator)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'bad Whitney locator zz' in result.stdout


def test_contrastive_data_rejects_descending_whitney_locator_range(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def reverse_range(rows):
        row = next(r for r in rows if r['book'] == 'whitney')
        row['locator'] = 'd-a'

    edit_places(data, reverse_range)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'bad Whitney locator d-a' in result.stdout


def test_contrastive_data_rejects_duplicate_root_ids(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def duplicate_root(rows):
        rows[1]['root_id'] = rows[0]['root_id']

    edit_tsv(data, 'roots.tsv', duplicate_root)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'roots.tsv: duplicate root_id' in result.stdout


def test_contrastive_data_rejects_invalid_root_question_marker(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_tsv(data, 'roots.tsv', lambda rows: rows[0].__setitem__('q', 'maybe'))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'q must be empty or (?)' in result.stdout


def test_contrastive_data_rejects_bad_root_list_role(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_tsv(data, 'root_lists.tsv', lambda rows: rows[0].__setitem__('role', 'invented_role'))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'bad role invented_role' in result.stdout


def test_contrastive_data_rejects_duplicate_root_list_ids(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_tsv(data, 'root_lists.tsv', lambda rows: rows.append(dict(rows[0])))

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'root_lists.tsv: duplicate list_id' in result.stdout


def test_contrastive_data_rejects_unknown_zalizniak_1978_section(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_reference(rows):
        row = next(r for r in rows if r['book'] == 'zalizniak_ocherk_1978')
        row['ref'] = 'zalizniak-1978-sec:99999'

    edit_places(data, break_reference)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'Zalizniak 1978 ref zalizniak-1978-sec:99999 not found' in result.stdout


def test_contrastive_data_rejects_bad_zalizniak_1978_locator(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_locator(rows):
        row = next(r for r in rows if r['book'] == 'zalizniak_ocherk_1978')
        row['locator'] = 'nonsense'

    edit_places(data, break_locator)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'bad locator nonsense' in result.stdout


def test_contrastive_data_rejects_unregistered_zalizniak_2004_locus(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_reference(rows):
        row = next(r for r in rows if r['book'] == 'zalizniak_konspekt_2004')
        row['ref'] = 'zalizniak-2004:missing_slug'

    edit_places(data, break_reference)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'Zalizniak 2004 locus zalizniak-2004:missing_slug not in registry' in result.stdout


def test_contrastive_data_reports_question_without_note_as_warning(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def remove_question_note(rows):
        row = next(r for r in rows if r['q'] == '(?)')
        row['note'] = ''

    edit_loci(data, remove_question_note)
    result = run_validator(data=data)

    assert result.returncode == 0
    assert 'WARN ' in result.stdout and '(?) without note' in result.stdout


def test_contrastive_data_reports_root_question_without_note_as_warning(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def remove_question_note(rows):
        row = next(r for r in rows if r['q'] == '(?)')
        row['note'] = ''

    edit_tsv(data, 'roots.tsv', remove_question_note)
    result = run_validator(data=data)

    assert result.returncode == 0
    assert 'roots.tsv ' in result.stdout and '(?) without note' in result.stdout


def test_contrastive_data_accepts_live_panini_source_with_all_cited_sutras(tmp_path):
    source = tmp_path / 'sutrANi.tsv'
    snapshot = (DATA / 'panini_sutra_ids.txt').read_text(encoding='utf-8')
    source.write_text(
        ''.join(f'{line}\tfixture\n' for line in snapshot.splitlines() if line and not line.startswith('#')),
        encoding='utf-8',
    )

    result = run_validator('--panini', str(source))

    assert result.returncode == 0, result.stdout + result.stderr
    assert 'not in ' + str(source) not in result.stdout


def test_contrastive_data_warns_when_whitney_locator_letter_is_absent(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_place_locator(data, lambda r: r['book'] == 'whitney' and r['locator'], 'z')
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'WARN ' in result.stdout and 'letter z. not found in whitney §' in result.stdout


def test_contrastive_data_warns_when_zalizniak_1978_point_is_absent(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_place_locator(data, lambda r: r['book'] == 'zalizniak_ocherk_1978' and r['locator'], 'п.999999')
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'WARN ' in result.stdout and 'point п.999999 not found as numbered line' in result.stdout


def test_contrastive_data_warns_when_zalizniak_1978_heading_is_absent(tmp_path):
    data = copy_contrastive_data(tmp_path)
    edit_place_locator(data, lambda r: r['book'] == 'zalizniak_ocherk_1978' and r['locator'], 'Я')
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'WARN ' in result.stdout and 'heading Я. not found in §' in result.stdout


def test_contrastive_data_rejects_ag80_locus_phrase_absent(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def set_absent_phrase(rows):
        row = next(r for r in rows if r['book'] == 'ag80_1980_v1')
        row['locator'] = 'контрольная фраза отсутствует в источнике'

    edit_places(data, set_absent_phrase)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'phrase matches paragraphs none' in result.stdout


def test_contrastive_data_normalizes_ag80_locus_phrase(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def add_soft_hyphen_and_extra_spacing(rows):
        row = next(r for r in rows if r['book'] == 'ag80_1980_v1' and r['locator'])
        row['locator'] = row['locator'].replace(' ', ' \u00ad  ', 1)

    edit_places(data, add_soft_hyphen_and_extra_spacing)
    result = run_validator(data=data)

    assert result.returncode == 0, result.stdout + result.stderr


def test_contrastive_data_rejects_unknown_ag80_locus_section(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def set_unknown_section(rows):
        row = next(r for r in rows if r['book'] == 'ag80_1980_v1')
        row['ref'] = 'ag80-1980-v1:99999'

    edit_places(data, set_unknown_section)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'АГ-80 §99999 text is not available' in result.stdout


def test_contrastive_data_rejects_commentary_link_to_non_rule(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def point_to_primary(rows):
        row = next(r for r in rows if r['role'].startswith('commentary_on:'))
        primary = next(r for r in rows if r['role'] == 'primary')
        row['role'] = 'commentary_on:' + primary['binding_id']

    edit_loci(data, point_to_primary)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'role points to non-rule' in result.stdout


def test_contrastive_data_rejects_malformed_commentary_role(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_role(rows):
        row = next(r for r in rows if r['role'].startswith('commentary_on:'))
        row['role'] = 'commentary_on:'

    edit_loci(data, break_role)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'bad role commentary_on:' in result.stdout


def test_contrastive_data_rejects_malformed_whitney_reference(tmp_path):
    data = copy_contrastive_data(tmp_path)

    def break_reference(rows):
        row = next(r for r in rows if r['book'] == 'whitney')
        row['ref'] = 'whitney:67'

    edit_places(data, break_reference)
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'Whitney ref whitney:67 not found' in result.stdout


def test_contrastive_data_rejects_loci_header_with_extra_column(tmp_path):
    data = copy_contrastive_data(tmp_path)
    path = data / 'loci.tsv'
    content = path.read_text(encoding='utf-8')
    path.write_text(content.replace('\n', '\textra\n', 1), encoding='utf-8')

    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'loci.tsv header differs' in result.stdout


@pytest.mark.parametrize(
    ('filename', 'missing_column'),
    [
        ('loci.tsv', 'note'),
        ('roots.tsv', 'q'),
        ('relations.tsv', 'scope'),
        ('root_lists.tsv', 'role'),
    ],
)
def test_contrastive_data_rejects_missing_required_tsv_column(tmp_path, filename, missing_column):
    data = copy_contrastive_data(tmp_path)
    path = data / filename
    lines = path.read_text(encoding='utf-8').splitlines()
    header = lines[0].split('\t')
    header.remove(missing_column)
    path.write_text('\t'.join(header) + '\n' + '\n'.join(lines[1:]) + '\n', encoding='utf-8')

    result = run_validator(data=data)

    assert result.returncode == 1
    assert f'{filename} header differs' in result.stdout
    assert 'Traceback' not in result.stderr


@pytest.mark.parametrize(
    ('filename', 'row_shape'),
    [
        (filename, row_shape)
        for filename in ('loci.tsv', 'roots.tsv', 'relations.tsv', 'root_lists.tsv')
        for row_shape in ('extra', 'missing')
    ],
)
def test_contrastive_data_rejects_tsv_row_with_wrong_column_count(tmp_path, filename, row_shape):
    data = copy_contrastive_data(tmp_path)
    path = data / filename
    lines = path.read_text(encoding='utf-8').splitlines()
    if row_shape == 'extra':
        lines[1] += '\textra-value'
    else:
        lines[1] = lines[1].rsplit('\t', 1)[0]
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    result = run_validator(data=data)

    assert result.returncode == 1
    assert f'{filename}:2: row has wrong number of columns' in result.stdout
    assert 'Traceback' not in result.stderr


def test_contrastive_data_warns_when_zalizniak_subitem_is_absent(tmp_path):
    data = copy_contrastive_data(tmp_path)

    edit_place_locator(
        data,
        lambda r: r['book'] == 'zalizniak_ocherk_1978' and r['ref'] == 'zalizniak-1978-sec:41' and r['locator'] == 'п.2',
        'п.2 а)',
    )
    result = run_validator(data=data)

    assert result.returncode == 1
    assert 'WARN ' in result.stdout and 'sub-item а) not found in §41' in result.stdout
