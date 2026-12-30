"""Tests of which ranking CSVs a build of a results database (R-052) may load: the inventory, the settings, the
endpoints, and what is current.

Invented trees are worked by the real research job and the real reports job; then the tree's records are changed as
a stopped run, a switched-off format, a changed input or a lost inventory would leave them, and the loader's reading
of each draw and kind is held against doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193),
section 7.2A: the facts kept apart (eligible; held, pending, asked; present; current), "not known" never taken for
"no", a short list of reasons in plain words, and nothing of the tree changed.

Which of the project's own modules it uses
    db_report_state, db_acceptance, db_report_fields (DB/system/)   the code under test, and what it rests on
    reporting.inventory, reporting.report_job, reporting.report_settings, reporting.printouts   the tree's records
    file_form (deploy/)                   the project's checker of a file's form
    research_fixtures (tests/)            invented trees and the real job run in them
    test_research_db_definitions (tests/) the definition's text

What uses it
    The project's test suite.
"""
import io
import contextlib
import shutil
import sqlite3
import sys
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_acceptance                                        # noqa: E402  (after the path lines above)
import db_report_state as state_of_reports                  # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from db_report_fields import HIT_RATES, KINDS, METHODS, TRACKS         # noqa: E402
from db_report_files import FileFault                       # noqa: E402
from reporting import inventory, printouts, report_job, report_settings   # noqa: E402
from test_research_db_definitions import definition_text    # noqa: E402

GAME = fx.GAME
LAST = fx.LAST_AT_START
FIRST = 1144                                    # Powerball's first draw
DRAWS = range(FIRST, LAST + 2)                  # every draw of a database of this tree: the first through N + 1


def run_reports(tree: Path, request=report_job.Request()) -> list:
    """Run the reports job in an invented tree at the fixed time; return what it said."""
    said = []
    with fx.ImportPath(tree), contextlib.redirect_stdout(io.StringIO()):
        report_job.run_reports(tree, (GAME,), request, now=lambda: fx.FIXED_TIME, say=said.append)
    return said


class TheStateOfTheReports(fx.JobCase):

    def setUp(self):
        super().setUp()
        self.made = self.tree()
        code, said = fx.run_job(self.made)
        self.assertEqual(code, 0, said[-3:])
        self.folder = printouts.reports_root(self.made, GAME)

    def look(self):
        accepted = db_acceptance.accept(self.made, GAME, 'DEV')
        self.assertEqual(accepted.refusals, [])
        return state_of_reports.look(self.made, accepted, DRAWS)

    def change_inventory(self, change) -> None:
        noted = inventory.read_inventory(self.folder)
        change(noted)
        inventory.write_inventory(self.folder, noted)

    def of(self, state, draw: int, kind: str = TRACKS):
        return state.coverage[draw, kind]

    def test_after_a_job_the_latest_draw_is_current_the_earlier_scored_draws_have_none_and_the_rest_cannot(self):
        before = fx.files_under(self.made, folder='.', leave_out=())
        state = self.look()
        self.assertEqual(fx.files_under(self.made, folder='.', leave_out=()), before, 'looking changed a file')
        self.assertEqual((state.inventory_state, len(state.inventory_sha256)), (state_of_reports.READ, 64))
        self.assertEqual(len(state.coverage), len(DRAWS) * 3)
        self.assertEqual(state.scored[-1], LAST)
        first_scored = state.scored[0]
        self.assertGreater(first_scored, FIRST)
        for kind in KINDS:
            latest = self.of(state, LAST, kind)
            self.assertEqual((latest.eligible, latest.present, latest.current, latest.reason, latest.status),
                             (True, True, True, None, 'current'), kind)
            self.assertTrue((self.folder / latest.name).is_file())
            earlier = self.of(state, LAST - 1, kind)
            self.assertEqual((earlier.eligible, earlier.present, earlier.current, earlier.reason),
                             (True, False, None, state_of_reports.NONE_KEPT))
            for draw in (FIRST, first_scored - 1, LAST + 1):
                never = self.of(state, draw, kind)
                self.assertEqual((never.eligible, never.present, never.current, never.reason),
                                 (False, False, None, state_of_reports.NOT_ELIGIBLE), draw)
        self.assertEqual(state.elsewhere, [])
        self.assertEqual({item.name.rsplit('_', 1)[-1] for item in state.coverage.values() if item.draw == LAST},
                         {f'd{LAST:05d}.csv', 'rates.csv', 'methods.csv'})

    def test_after_all_every_draw_a_report_can_run_to_is_held_and_current(self):
        run_reports(self.made, report_job.Request(mode=report_job.ALL))
        state = self.look()
        for draw in state.scored:
            for kind in KINDS:
                item = self.of(state, draw, kind)
                self.assertEqual((item.present, item.current, item.reason), (True, True, None), (draw, kind))
        rows = state_of_reports.state_rows(state, DRAWS)
        held = {row['rep_drw_number'] for row in rows['report_endpoint'] if row['rep_is_held']}
        self.assertEqual(held, set(state.scored))
        self.assertEqual(rows['report_inventory'][0]['rin_is_complete'], 1)

    def test_the_rows_say_what_the_inventory_and_the_settings_say_and_go_into_the_database(self):
        run_reports(self.made, report_job.Request(mode=report_job.DRAW, draw=LAST - 2))
        self.change_inventory(lambda noted: noted.pending.add(LAST - 2))
        state = self.look()
        rows = state_of_reports.state_rows(state, DRAWS)
        one = rows['report_inventory'][0]
        self.assertEqual((one['rin_id'], one['rin_format'], one['rin_made_in_role'], one['rin_made_in_tree_root'],
                          one['rin_reported_to_drw_number'], one['rin_is_complete']),
                         (1, 'REPORT_INVENTORY_V1', 'DEV', str(self.made), LAST, 0))
        self.assertEqual(len(one['rin_reporting_fingerprint']), 64)
        settings = {row['rst_name']: row['rst_value'] for row in rows['report_setting']}
        self.assertEqual({name: value for name, value in settings.items() if name.startswith('format.')},
                         {'format.text': 'on', 'format.csv': 'on', 'format.workbook': 'on'})
        self.assertIn('text_sort.MR0', settings)
        self.assertIn('text_sort.MR5.MAIN.Z', settings)
        endpoints = {row['rep_drw_number']: row for row in rows['report_endpoint']}
        self.assertEqual(sorted(endpoints), list(DRAWS))
        self.assertEqual([endpoints[draw][key] for draw in (LAST, LAST - 2, LAST - 1, FIRST)
                          for key in ('rep_is_eligible', 'rep_is_held', 'rep_is_pending', 'rep_workbook_was_asked')],
                         [1, 1, 0, 0,  1, 1, 1, 1,  1, 0, 0, 0,  0, 0, 0, 0])
        database = sqlite3.connect(':memory:')
        self.addCleanup(database.close)
        database.executescript(definition_text(GAME))
        database.execute('PRAGMA foreign_keys = OFF')       # the draws themselves are another module's rows
        rows['report_coverage'] = state_of_reports.coverage_rows(state)
        for table, found in rows.items():
            for row in found:
                database.execute(f'INSERT INTO {table} ({", ".join(row)}) VALUES ({", ".join("?" * len(row))})',
                                 list(row.values()))
        self.assertEqual(database.execute('SELECT count(*), sum(rcv_is_loaded), count(rcv_reason) FROM '
                                          'report_coverage').fetchone(), (len(DRAWS) * 3, 0, len(DRAWS) * 3))

    def test_the_guides_words_are_given_for_the_fields_of_each_kind_whose_guide_the_tree_has(self):
        state = self.look()
        words = state_of_reports.guide_words(state)
        self.assertTrue(words['trk_scored'].startswith('n: how many draws the track has a score for'))
        self.assertIn('trk_RANKING_MR7_MAIN_Z', words)
        self.assertIn('mth_scored', words)
        self.assertIn('hit_fair_rate', words)
        self.assertIn('trr_tracks', words)
        self.assertNotIn('trk_foreign_lists_ignored', words, 'a heading that is not kept has no field')
        (self.folder / 'rank_POWERBALL_methods_csv_columns.txt').unlink()
        (self.folder / 'rank_POWERBALL_hit_rates_csv_columns.txt').unlink()
        words = state_of_reports.guide_words(self.look())
        self.assertIn('trk_scored', words)
        self.assertEqual([name for name in words if name.startswith(('mth_', 'mtr_', 'hit_'))], [],
                         'where the tree has no guide of a kind, that kind\'s fields have no words')

    def test_with_no_inventory_nothing_is_known_and_a_file_that_is_there_is_not_called_current(self):
        inventory.inventory_path(self.folder).unlink()
        for state_word, damage in ((state_of_reports.ABSENT, None), (state_of_reports.UNREADABLE, b'{ not json')):
            if damage:
                inventory.inventory_path(self.folder).write_bytes(damage)
            state = self.look()
            with self.subTest(state=state_word):
                self.assertEqual((state.inventory_state, state.inventory_sha256, state.noted, state.stale),
                                 (state_word, None, None, None))
                latest = self.of(state, LAST)
                self.assertEqual((latest.present, latest.current, latest.reason),
                                 (True, None, state_of_reports.NO_INVENTORY[state_word]))
                self.assertEqual(self.of(state, LAST - 1).reason, state_of_reports.NONE_KEPT)
                rows = state_of_reports.state_rows(state, DRAWS)
                self.assertEqual(rows['report_inventory'], [])
                self.assertEqual({(row['rep_is_held'], row['rep_is_pending'], row['rep_workbook_was_asked'])
                                  for row in rows['report_endpoint']}, {(None, None, None)},
                                 'not known is never three false "no"s')
                self.assertEqual(sum(row['rep_is_eligible'] for row in rows['report_endpoint']), len(state.scored))

    def test_a_pending_draw_is_not_called_current_though_its_files_are_sound(self):
        self.change_inventory(lambda noted: noted.pending.add(LAST))
        latest = self.of(self.look(), LAST, METHODS)
        self.assertEqual((latest.present, latest.current, latest.reason), (True, None, state_of_reports.PENDING))

    def test_with_the_csv_format_off_or_the_settings_unreadable_no_csv_is_called_current(self):
        path = self.made / report_settings.SETTINGS_NAME
        path.write_bytes(b'[formats]\r\ncsv = off\r\n')
        state = self.look()
        self.assertEqual((self.of(state, LAST).current, self.of(state, LAST).reason),
                         (None, state_of_reports.CSV_OFF))
        rows = state_of_reports.state_rows(state, DRAWS)
        self.assertIn({'rst_name': 'format.csv', 'rst_value': 'off'}, rows['report_setting'])
        path.write_bytes(b'[formats]\r\ncsv = perhaps\r\n')
        state = self.look()
        self.assertIsNone(state.settings)
        self.assertIn('perhaps', state.settings_fault)
        self.assertEqual((self.of(state, LAST).current, self.of(state, LAST).reason),
                         (None, state_of_reports.SETTINGS_REFUSED))
        self.assertEqual(state_of_reports.state_rows(state, DRAWS)['report_setting'], [])

    def test_a_report_whose_inputs_changed_is_stale_by_the_reviewed_rule_with_its_reason(self):
        self.change_inventory(lambda noted: noted.made_from.update(reporting='0' * 64))
        latest = self.of(self.look(), LAST, HIT_RATES)
        self.assertEqual((latest.present, latest.current), (True, False))
        self.assertEqual((latest.reason, latest.detail), (state_of_reports.STALE, 'the reporting part changed'))
        state = self.look()
        rows = state_of_reports.coverage_rows(state)
        self.assertIn(state_of_reports.STALE[0], {row['rcv_reason'] for row in rows})
        self.assertIn(f'    why:    {state_of_reports.STALE[0]} (the reporting part changed)',
                      state_of_reports.head_lines(state))

    def test_a_method_that_made_a_report_stale_is_named_in_the_validation_report_and_not_in_the_database(self):
        name = next(iter(self.look().noted.lists))
        self.change_inventory(lambda noted: noted.lists[name].update(forecasts=[1, '0' * 64]))
        state = self.look()
        rows = state_of_reports.coverage_rows(state)
        self.assertFalse(any(name in str(row['rcv_reason']) for row in rows), 'no name is stored')
        self.assertIn(f'({name}: its forecasts list changed before its end)', '\n'.join(state_of_reports.head_lines(state)))

    def test_draws_that_lack_different_kinds_for_one_reason_are_told_apart(self):
        state = self.look()
        for (draw, kind), item in state.coverage.items():
            lost = (draw, kind) in ((LAST - 3, TRACKS), (LAST - 2, METHODS), (LAST - 1, METHODS))
            item.eligible, item.reason, item.detail = draw >= LAST - 3, None, ''
            if lost:
                item.reason = state_of_reports.HELD_MISSING
        text = [line for line in state_of_reports.head_lines(state) if line.startswith('  POWERBALL draw')]
        self.assertEqual(text, [f'  POWERBALL draw {LAST - 3}: tracks', f'  POWERBALL draws {LAST - 2} to {LAST - 1} (2 draws): methods'])

    def test_a_file_held_and_missing_a_file_not_held_and_files_of_no_draw_are_each_told_apart(self):
        state = self.look()
        (self.folder / self.of(state, LAST, METHODS).name).unlink()
        stray_draw = LAST - 1
        target = self.folder / self.of(state, stray_draw).name
        target.parent.mkdir()
        shutil.copyfile(self.folder / self.of(state, LAST).name, target)
        never = self.folder / self.of(state, FIRST).name
        never.parent.mkdir()
        shutil.copyfile(self.folder / self.of(state, LAST).name, never)
        beyond = self.folder / 'rankings' / 'd09999' / 'rank_POWERBALL_d09999.csv'
        beyond.parent.mkdir()
        beyond.write_bytes(b'x')
        (beyond.parent / 'rank_POWERBALL_d09999.xlsx').write_bytes(b'x')
        state = self.look()
        missing = self.of(state, LAST, METHODS)
        self.assertEqual((missing.present, missing.current, missing.reason),
                         (False, True, state_of_reports.HELD_MISSING))
        stray = self.of(state, stray_draw)
        self.assertEqual((stray.present, stray.current, stray.reason), (True, None, state_of_reports.STRAY))
        cannot = self.of(state, FIRST)
        self.assertEqual((cannot.eligible, cannot.present, cannot.reason),
                         (False, True, state_of_reports.NOT_ELIGIBLE))
        self.assertEqual(state.elsewhere, ['rankings/d09999/rank_POWERBALL_d09999.csv'])
        state_of_reports.coverage_rows(state)
        head = '\n'.join(state_of_reports.head_lines(state))
        self.assertIn('RANKING CSV FILES FOUND FOR A DRAW THAT CANNOT HAVE A REPORT, OR FOR NO DRAW OF THIS '
                      'DATABASE (never loaded): 2', head)
        self.assertIn(f'  rankings/d{FIRST:05d}/rank_POWERBALL_d{FIRST:05d}.csv', head)
        self.assertIn('  rankings/d09999/rank_POWERBALL_d09999.csv', head)

    def test_a_file_is_loaded_only_if_present_current_and_valid_and_otherwise_has_its_reason(self):
        state = self.look()
        examined = {(LAST, TRACKS): (True, 'DEV', None), (LAST, METHODS): (
            False, 'QA', FileFault('its headings are not the set expected', 'E_901/TOY_X_V1 is missing'))}
        rows = {(row['rcv_drw_number'], row['rcv_kind']): row for row in
                state_of_reports.coverage_rows(state, examined)}
        self.assertEqual(len(rows), len(DRAWS) * 3)
        loaded = rows[LAST, TRACKS]
        self.assertEqual((loaded['rcv_file_is_present'], loaded['rcv_is_current'], loaded['rcv_is_valid'],
                          loaded['rcv_is_loaded'], loaded['rcv_file_tree_role'], loaded['rcv_reason'],
                          loaded['rcv_made_times_status']), (1, 1, 1, 1, 'DEV', None, 'current'))
        failed = rows[LAST, METHODS]
        self.assertEqual((failed['rcv_is_valid'], failed['rcv_is_loaded'], failed['rcv_file_tree_role'],
                          failed['rcv_reason']),
                         (0, 0, None, 'the file failed a check: its headings are not the set expected'), 'and no name in it')
        unread = rows[LAST, HIT_RATES]
        self.assertEqual((unread['rcv_is_valid'], unread['rcv_is_loaded'], unread['rcv_reason']),
                         (None, 0, state_of_reports.NOT_EXAMINED[0]))
        none = rows[LAST - 1, TRACKS]
        self.assertEqual((none['rcv_file_is_present'], none['rcv_is_current'], none['rcv_is_valid'],
                          none['rcv_is_loaded'], none['rcv_reason']),
                         (0, None, None, 0, state_of_reports.NONE_KEPT[0]))
        self.assertTrue(all((row['rcv_is_loaded'] == 1) == (row['rcv_reason'] is None) for row in rows.values()))
        head = state_of_reports.head_lines(state)
        self.assertTrue(head[0].startswith('RANKING REPORTS LOADED: 1 files of 1 draws. Each is current by this '
                                           'tree\'s report inventory and settings'))
        self.assertIn('That is not proof of where a file came from', head[0])
        text = '\n'.join(head)
        self.assertIn(f'RANKING REPORTS NOT LOADED: {len(state.scored) * 3 - 1} files of {len(state.scored)} draws, '
                      f'of the {len(state.scored)} draws a report can run to.', text)
        self.assertIn(f'  POWERBALL draw {LAST}: methods\n    where:  results\\research\\POWERBALL\\reports\\'
                      f'rankings\\d<draw>\\\n    why:    the file failed a check: its headings are not the set expected '
                      f'(E_901/TOY_X_V1 is missing)\n', text)
        self.assertIn('    to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report again, then '
                      'DB_BUILD.bat POWERBALL; if the same file fails again, report it', text)
        self.assertNotIn('no report can run to this draw', text, 'a draw that cannot have a report is no lost report')

    def test_the_status_file_is_read_for_its_status_alone_and_decides_nothing(self):
        path = self.folder / printouts.MADE_TIMES_NAME
        name = self.of(self.look(), LAST).name
        lines = path.read_bytes().decode('utf-8').split('\r\n')
        place = next(index for index, line in enumerate(lines) if line.startswith(name + ','))
        self.assertTrue(lines[place].endswith(',current'), lines[place])
        lines[place] = lines[place][:-len('current')] + 'NOT CURRENT: planted'
        path.write_bytes('\r\n'.join(lines).encode('utf-8'))
        state = self.look()
        self.assertEqual((self.of(state, LAST).status, self.of(state, LAST).current),
                         ('NOT CURRENT: planted', True), 'the status is kept as it is, and corroborates only')
        self.assertEqual(self.of(state, LAST, METHODS).status, 'current')
        path.unlink()
        state = self.look()
        self.assertEqual((self.of(state, LAST).status, self.of(state, LAST).current), (None, True))
        path.write_bytes(b'\xff\xfe')
        self.assertEqual(state_of_reports.read_statuses(self.folder), {})

    def test_the_loud_notice_names_the_draws_and_each_remedy_once_and_is_nothing_where_nothing_is_missing(self):
        # The owner's S6-1 (decision log entry 1461). Every reason a row can hold has its own remedy.
        module = state_of_reports
        reasons = [module.NONE_KEPT, module.HELD_MISSING, module.STRAY, module.PENDING, module.STALE, module.CSV_OFF,
                   module.SETTINGS_REFUSED, module.NOT_EXAMINED, *module.NO_INVENTORY.values()]
        for why, fix in reasons:
            self.assertEqual(module.fix_of(why), fix, why)
        self.assertEqual(module.fix_of(f'{module.FAILED}: its heading'), module.REMAKE)
        self.assertEqual(module.fix_of('words of a later version'), module.UNKNOWN_FIX)
        self.assertEqual(module.notice_lines(GAME, self.made, {}, 14, 'there'), [])
        state = self.look()
        module.coverage_rows(state)
        missing, eligible = module.lacking(state)
        self.assertEqual(missing, {module.NONE_KEPT[0]: set(state.scored) - {LAST}, module.NOT_EXAMINED[0]: {LAST}},
                         'no examination was handed in here, so the latest draw\'s files are not called loaded')
        self.assertEqual(eligible, len(state.scored))
        absent, unreadable = (words for words, _ in module.NO_INVENTORY.values())
        missing = {module.NONE_KEPT[0]: {1150, 1151}, absent: {1153}, module.STALE[0]: {1151, 1158}, unreadable: {1155},
                   f'{module.FAILED}: its heading': {1159}}
        lines = module.notice_lines(GAME, self.made, missing, 14, 'there')
        self.assertEqual(lines[0], 'POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 6 OF THE '
                                   '14 DRAWS THAT CAN HAVE THEM.')
        to_do = lines[lines.index('WHAT TO DO:') + 1:-3]
        self.assertEqual(to_do, [
            '  draws 1150 to 1151 (2 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then '
            'DB_BUILD.bat POWERBALL',
            '  draws 1153, 1155: Run_Reports.bat ALL --game POWERBALL makes every ranking report and the inventory '
            'again, then DB_BUILD.bat POWERBALL',
            '  draws 1151, 1158: run Run_Reports.bat --game POWERBALL, which makes stale reports again, then '
            'DB_BUILD.bat POWERBALL',
            '  draw 1159: Run_Reports.bat ALL --game POWERBALL makes every ranking report again, then DB_BUILD.bat '
            'POWERBALL; if the same file fails again, report it'])
        self.assertEqual(lines[-3:], [f'(Run_Reports.bat is in the tree\'s own folder, {self.made}; DB_BUILD.bat is '
                                      f'in its DB folder.)', '', 'Why, draw by draw: there.'])


class TheForm(unittest.TestCase):

    def test_the_module_and_these_tests_are_in_their_form_and_the_module_writes_nothing(self):
        paths = ['DB/system/db_report_state.py', 'tests/test_research_db_report_state.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        source = (REPOSITORY_ROOT / paths[0]).read_bytes().decode('utf-8')
        self.assertFalse('write_bytes' in source or 'write_text' in source or 'unlink' in source or "'w" in source)
        for path in paths:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)


if __name__ == '__main__':
    unittest.main()
