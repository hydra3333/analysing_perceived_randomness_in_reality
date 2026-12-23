"""R-052 stage 3: every physical heading of the three kinds of ranking CSV, both games, and what becomes of it.

What this file is for
    The reviewer found that v0.2's list (list_report_headings.py) showed candidate names, not what is stored: it
    gave "line" the field trk_line, though the model stores it as the key trk_var_identity, and gave
    foreign_lists_ignored a field, though it is never imported. This list gives every heading exactly one of five
    dispositions, by a few shared patterns and named exceptions:
        KEY          part of the row's key, under the model's own name
        ONCE         a fact of the file, the same on every row: validated the same on every row, stored once
        VALIDATED    checked on every row and not stored (it can only repeat what the database already says)
        NOT IMPORTED read for the file's form only; its contents are never stored
        ROW          stored on the row, under the name the rule gives
    It imports the reporting part of a_p_r_i_r_DEV in this repository and asks it for its own column lists. It
    reads no result, no report and no tree's data, and writes nothing but what it prints.
The rule for a ROW field's name (paper A, section 3; nothing is settled)
    A heading's '.' and '-' are written '_', and the table's acronym is put first: MR7.MAIN.Z_low becomes
    trk_MR7_MAIN_Z_low. A sort's rank column <sort>.rank becomes <acronym>_RANKING_<sort>; its tags column
    <sort>.tags becomes <acronym>_RANKTAGS_<sort>.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, sections 3, 5.2 and 7.2A.
Which of the project's own modules it uses
    reporting.fair_laws, hit_rates, method_reports, ranking_reports (a_p_r_i_r_DEV/src): the columns themselves.
    sketch_reader_v0_3 (beside this file): the sketch's fields, to hold this list against.
What uses it
    Nothing: its printed output is evidence for the design paper.
    Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/map_report_headings_v0_3.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'a_p_r_i_r_DEV' / 'src'), str(ROOT / 'a_p_r_i_r_DEV' / 'src' / 'methods'),
                str(Path(__file__).resolve().parent)]

from reporting import fair_laws, hit_rates, method_reports, ranking_reports      # noqa: E402
import sketch_reader_v0_3 as reader                                              # noqa: E402

GAMES = ('POWERBALL', 'OZLOTTO')
KEY, ONCE, VALIDATED, NOT_IMPORTED, ROW = 'KEY', 'ONCE', 'VALIDATED', 'NOT IMPORTED', 'ROW'
# Each kind of CSV: its row table's acronym, and the headings that are NOT stored on the row by the rule, each
# with its disposition and where it goes or what it is checked against.
GAME_CHECK = (VALIDATED, 'must be this database\'s game (gam_id) on every row')
RETIRED_CHECK = (VALIDATED, 'must be "-" on every retained row: an included variant is not retired')
ROLE = (ONCE, 'rcv_file_tree_role')
KINDS = {
    'tracks': ('trk', {
        'game': GAME_CHECK, 'draw': (KEY, 'trk_drw_number'), 'line': (KEY, 'trk_var_identity'),
        'readout': (KEY, 'trk_type'), 'tree_role': ROLE, 'tree_root': (ONCE, 'trr_tree_root'),
        'foreign_lists_ignored': (NOT_IMPORTED, 'it names omitted methods (coverage 2.7, B1); its heading stays here'),
        'results_not_current_from': (ONCE, 'trr_results_not_current_from'), 'tracks': (ONCE, 'trr_tracks'),
        'tracks_with_scores': (ONCE, 'trr_tracks_with_scores'), 'tests_a_track': (ONCE, 'trr_tests_a_track'),
        'tests_in_scope': (ONCE, 'trr_tests_in_scope'),
        'yardstick_illustrative': (ONCE, 'trr_yardstick_illustrative'),
        'yardstick_list_one_end': (ONCE, 'trr_yardstick_list_one_end'),
        'yardstick_list_both_ends': (ONCE, 'trr_yardstick_list_both_ends'),
        'yardstick_game_both_ends': (ONCE, 'trr_yardstick_game_both_ends'),
        'retired_from': RETIRED_CHECK, 'retired_reason': RETIRED_CHECK}),
    'methods': ('mth', {
        'game': GAME_CHECK, 'draw': (KEY, 'mth_drw_number'), 'line': (KEY, 'mth_var_identity'), 'tree_role': ROLE,
        'methods': (ONCE, 'mtr_methods'), 'methods_with_scores': (ONCE, 'mtr_methods_with_scores'),
        'tests_a_method': (ONCE, 'mtr_tests_a_method'), 'tests_in_scope': (ONCE, 'mtr_tests_in_scope'),
        'approximate_tests': (ONCE, 'mtr_approximate_tests'),
        'yardstick_illustrative': (ONCE, 'mtr_yardstick_illustrative'),
        'yardstick_list_one_end': (ONCE, 'mtr_yardstick_list_one_end'),
        'yardstick_list_both_ends': (ONCE, 'mtr_yardstick_list_both_ends'),
        'yardstick_game_both_ends': (ONCE, 'mtr_yardstick_game_both_ends'),
        'retired_from': RETIRED_CHECK, 'retired_reason': RETIRED_CHECK}),
    'hit rates': ('hit', {
        'game': GAME_CHECK, 'draw': (KEY, 'hit_drw_number'), 'line': (KEY, 'hit_var_identity'),
        'readout': (KEY, 'hit_type'), 'event': (KEY, 'hit_evt_id'), 'tree_role': ROLE,
        'event_title': (ONCE, 'evt_title'), 'same_test_as': (ONCE, 'evt_same_test_as_mea_id')})}
# The one field of a row table that the loader works out from the file's cells, and from which cells.
LOADER_FIELDS = {'hit_k_3_is_attainable': 'k_3, needed_rate, needed_ratio, power_1.5x, power_2x'}


def name_of(column) -> str:
    """A column's heading, whether the reporting part gives it as text or as an object with a name."""
    return column if isinstance(column, str) else column.name


def field_of(acronym: str, heading: str) -> str:
    """The field a ROW heading becomes, by the rule at the head of this file."""
    for ending, word in (('.rank', 'RANKING'), ('.tags', 'RANKTAGS')):
        if heading.endswith(ending):
            return f'{acronym}_{word}_' + heading[:-len(ending)].replace('.', '_').replace('-', '_')
    return f'{acronym}_' + heading.replace('.', '_').replace('-', '_')


def mapping_of(kind: str, headings: list) -> list:
    """Every heading of one CSV with what becomes of it: [(heading, disposition, field or words), ...]."""
    acronym, special = KINDS[kind]
    return [(heading, *special[heading]) if heading in special else (heading, ROW, field_of(acronym, heading))
            for heading in headings]


def main() -> int:
    """Print the summary and its checks, then every heading with its disposition. Returns 0 if every check
    holds, else 1."""
    things, _ = reader.read_sketch(reader.open_sketch('POWERBALL'), 'POWERBALL')
    sketch = {f[0] for thing in things for f in thing.fields}
    wrong, listing = [], []
    for game in GAMES:
        laws = fair_laws.laws_of_game(game)
        kinds = {'tracks': [name_of(c) for c in ranking_reports.csv_header(laws)],
                 'methods': [name_of(c) for c in method_reports.columns(laws)],
                 'hit rates': [name_of(c) for c in hit_rates.columns()]}
        for kind, headings in kinds.items():
            acronym, special = KINDS[kind]
            mapping = mapping_of(kind, headings)
            counts = {word: sum(1 for row in mapping if row[1] == word) for word in (KEY, ONCE, VALIDATED,
                                                                                    NOT_IMPORTED, ROW)}
            stored = [row[2] for row in mapping if row[1] in (KEY, ROW)]
            print(f'{game:9} {kind:9}: {len(headings):3} headings = {counts[KEY]} key + {counts[ONCE]} once + '
                  f'{counts[VALIDATED]} validated + {counts[NOT_IMPORTED]} not imported + {counts[ROW]} on the row')
            if len(set(headings)) != len(headings):
                wrong.append(f'{game} {kind}: a heading is repeated')
            if sorted(special) != sorted(h for h in headings if h in special):
                wrong.append(f'{game} {kind}: an exception names a heading the CSV does not have: '
                             + ', '.join(sorted(set(special) - set(headings))))
            if len({name.lower() for name in stored}) != len(stored):
                wrong.append(f'{game} {kind}: two stored fields are the same when case is ignored')
            targets = [row[2] for row in mapping if row[1] in (KEY, ONCE)]
            if [name for name in targets if name not in sketch]:
                wrong.append(f'{game} {kind}: not a field of the sketch: '
                             + ', '.join(name for name in targets if name not in sketch))
            of_table = {name for name in sketch if name.startswith(acronym + '_')} - set(LOADER_FIELDS)
            stray = sorted(of_table - set(stored))
            if stray:
                wrong.append(f'{game} {kind}: the sketch has fields this CSV does not give: ' + ', '.join(stray))
            if kind == 'hit rates' and of_table != set(stored):
                wrong.append(f'{game} {kind}: the sketch\'s table and the CSV\'s stored fields differ: '
                             + ', '.join(sorted(of_table ^ set(stored))))
            listing.append((game, kind, mapping))
    print()
    for line in ('every heading has exactly one disposition; none is repeated',
                 'no two stored fields are the same when compared without regard to case',
                 'every KEY and ONCE target is a field of the sketch v0.3',
                 'every field the sketch shows for the two wide tables is among that CSV\'s stored fields, in both '
                 'games',
                 'the hit-rate table of the sketch is exactly the CSV\'s stored fields, with the one field the '
                 'loader works out'):
        print('  ' + ('yes' if not wrong else 'NO ') + '  ' + line)
    for name, cells in LOADER_FIELDS.items():
        print(f'         {name}, from the cells {cells}')
    for line in wrong:
        print('  NO   ' + line)
    print('REPORT HEADINGS v0.3 - SUMMARY - ' + ('every line yes' if not wrong else f'{len(wrong)} FAULTS'))
    for game, kind, mapping in listing:
        print(f'\n{game}, {kind}: heading -> disposition: the field, or what it is checked against')
        for heading, disposition, where in mapping:
            print(f'  {heading} -> {disposition}: {where}')
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main())
