"""Tests of slices S1 and S3 of the reporting work: the print-outs moved out of the engine, the science identity,
Run_Reports.bat without a research job; and which ranking reports a run makes, keeps current and removes.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented draws; no
test lets the real updater run.
(doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md, RAT-74, A2, A9, A10, A11,
A12 and A15; the code plan v0.2 sections 3, 5, 6 and 10, with the reviewer's C03 and C04; decision log entries 426
and 428; doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md, RAT-80, reading 7.)
"""
import hashlib
import json
import shutil
import time
import unittest
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from reporting import hit_rates, inventory, method_reports, ranking_reports, report_job
from research import code_identity, method_flags, science_identity

GAMES = ('POWERBALL', 'OZLOTTO')
# The invented history of the same-bytes test: last draws on file at the first and the second job, and the
# retirement made between them.
FIRST_LAST = {'POWERBALL': 1160, 'OZLOTTO': 1490}
SECOND_LAST = {'POWERBALL': 1164, 'OZLOTTO': 1494}
RETIRED_FROM = {'POWERBALL': 1163, 'OZLOTTO': 1493}
# The SHA-256 over the sorted lines '<file><TAB><sha256 of its bytes, the tree's path as <TREE>><LF>' of every
# report and series file that history gives. It was made once, with the engine as it was before S1 (commit
# 7b30d26), and S1's moved code gave the same: 94 files, the league, next-draw and OV-1 print-outs and the README
# of both games, and both games' series. Slice S3 replaced the league by the ranking reports and changed the README
# and made_times.csv on purpose, so from S3 the test holds the files S3 must leave alone: the next-draw and OV-1
# print-outs and both series, 20 files. Their digest was taken from the code of S2 (a7c096b), which gave the 94
# files of BEFORE_S1, before S3 changed anything.
BEFORE_S1 = ('fa26bb6b470d91cdd6c1dc4800a9a68eddb2b38e549e5fcdc637e1b12f723f8b', 20)
# The report folders that test holds (with both series beside them).
MOVED_PRINTOUTS = ('next', 'ov1')


def report_and_series_files(tree: Path) -> dict:
    """{path from the tree: sha256} of every report and series file of both games, the tree's own path in the
    files replaced by <TREE> (every report names the tree that made it)."""
    found = {}
    for game_id in GAMES:
        for folder in ('reports', 'ov1'):
            for name, data in fx.files_under(tree, f'results/research/{game_id}/{folder}').items():
                found[name] = hashlib.sha256(data.replace(str(tree).encode(), b'<TREE>')).hexdigest()
    return found


def combined(found: dict) -> tuple:
    """(one SHA-256 over the sorted name and digest lines, how many files)."""
    text = ''.join(f'{name}\t{digest}\n' for name, digest in sorted(found.items()))
    return hashlib.sha256(text.encode('utf-8')).hexdigest(), len(found)


def run_reports(tree: Path, games=GAMES, request=report_job.Request()) -> tuple:
    """Run Run_Reports.bat's program in an invented tree at the fixed time. Returns (exit code, lines said)."""
    said = []
    with fx.ImportPath(tree):
        code = report_job.run_reports(tree, games, request, now=lambda: fx.FIXED_TIME, say=said.append)
    return code, said


def command(tree: Path, *words) -> tuple:
    """Run_Reports.bat's command line in an invented tree. Returns (exit code, lines said)."""
    said = []
    with fx.ImportPath(tree), mock.patch.object(report_job, 'run_reports',
                                                lambda *a, **k: _real_run_reports(*a, **dict(k, now=lambda: fx.FIXED_TIME))):
        code = report_job.main(list(words), tree, say=said.append)
    return code, said


_real_run_reports = report_job.run_reports
_real_csv_report = report_job.ranking_reports.csv_report


def reports_folder(tree: Path, game_id: str = fx.GAME) -> Path:
    """A game's reports folder."""
    return tree / 'results/research' / game_id / 'reports'


def held(tree: Path, game_id: str = fx.GAME):
    """The inventory of a game, as read."""
    return inventory.read_inventory(reports_folder(tree, game_id))


def ranked_draws(tree: Path, game_id: str = fx.GAME) -> list:
    """The draws that have a ranking folder on disk."""
    folder = reports_folder(tree, game_id) / ranking_reports.RANKINGS_FOLDER
    return sorted(int(path.name[1:]) for path in folder.iterdir()) if folder.is_dir() else []


def ranking_bytes(tree: Path, draw: int, game_id: str = fx.GAME) -> dict:
    """{file name: bytes} of one draw's ranking files."""
    folder = reports_folder(tree, game_id) / ranking_reports.draw_folder(draw)
    return {path.name: path.read_bytes() for path in sorted(folder.iterdir())} if folder.is_dir() else {}


class TheMove(fx.JobCase):
    """S1 is a pure move: every report comes out with the same bytes as before it, and the engine no longer
    makes or deletes reports itself."""

    def history(self) -> Path:
        """The invented history of BEFORE_S1: three methods in both games, two jobs, and a retirement between
        them, so that the league, next-draw reports, both OV-1 series and a retired method are all exercised."""
        tree = fx.make_tree(self.root / 'same_bytes')
        for game_id in GAMES:
            fx.write_results(tree, game_id, FIRST_LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', behaviour={'reverse': True})
        fx.add_toy_variant(tree, 'E_902', 'TOY_C_V1', minimum=5, behaviour={'rotate': 3})
        code, said = fx.run_job(tree, games=GAMES)
        self.assertEqual(code, 0, said)
        for game_id in GAMES:
            fx.write_results(tree, game_id, SECOND_LAST[game_id])
        method_flags.write_retired(fx.method_folder(tree, 'E_902', 'TOY_C_V1'), RETIRED_FROM,
                                   'an invented retirement for the test')
        code, said = fx.run_job(tree, games=GAMES)
        self.assertEqual(code, 0, said)
        return tree

    def test_every_moved_printout_has_the_same_bytes_as_before_the_move(self):
        tree = self.history()
        moved = {name: digest for name, digest in report_and_series_files(tree).items()
                 if '/reports/' not in name or name.split('/reports/')[1].split('/')[0] in MOVED_PRINTOUTS}
        self.assertEqual(combined(moved), BEFORE_S1)

    def test_run_reports_alone_makes_the_same_report_bytes_as_the_job(self):
        tree = self.history()
        made_by_the_job = report_and_series_files(tree)
        for game_id in GAMES:
            shutil.rmtree(tree / 'results/research' / game_id / 'reports')
        code, said = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        made_alone = report_and_series_files(tree)
        # A reports folder deleted by hand starts again with LAST: the latest draw's rankings alone, where the
        # job had kept every draw reported since its first run. Every file both made has the same bytes, but the
        # side file of making times and the inventory, which say when and how far.
        both = set(made_alone) & set(made_by_the_job)
        self.assertEqual(set(made_alone) - set(made_by_the_job), set())
        bookkeeping = [name for name in both if name.endswith(('made_times.csv', 'REPORT_INVENTORY.json'))]
        self.assertEqual(sorted(bookkeeping), [f'results/research/{game_id}/reports/REPORT_INVENTORY.json'
                                               for game_id in sorted(GAMES)])
        self.assertEqual({name: made_alone[name] for name in both - set(bookkeeping)},
                         {name: made_by_the_job[name] for name in both - set(bookkeeping)})
        for game_id in GAMES:
            self.assertTrue(any(f'{game_id}/reports/rankings/d{SECOND_LAST[game_id]:05d}/' in name for name in both))
            self.assertFalse(any(f'{game_id}/reports/rankings/d{SECOND_LAST[game_id] - 1:05d}/' in name
                                 for name in made_alone))

    def test_an_engine_rebuild_leaves_the_reports_folder_to_the_reporting_part(self):
        tree = self.tree()
        fx.run_job(tree)
        keep = tree / 'results/research' / fx.GAME / 'reports' / 'KEEP_ME.txt'
        keep.write_bytes(b'a file the reporting part did not make\r\n')
        code, said = fx.run_job(tree, rebuild_all=True)
        self.assertEqual(code, 0, said)
        self.assertTrue(any('REBUILT' in line and 'everything' in line for line in said), said)
        self.assertTrue(keep.is_file(), 'the engine deleted the reports folder')

    def test_a_fault_in_the_reporting_part_leaves_the_science_and_ends_not_cleanly(self):
        tree = self.tree()
        with mock.patch.object(report_job, 'make_reports', side_effect=RuntimeError('a planted fault')):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any('THE REPORTS WERE NOT MADE' in line and 'a planted fault' in line for line in said), said)
        self.assertTrue(fx.list_lines(tree, 'E_901', 'TOY_A_V1', 'scores'), 'the scores stand')
        self.assertIsNotNone(science_identity.read_identity(tree, fx.GAME), 'the identity stands')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)

    def test_the_reporting_part_is_not_part_of_the_engines_fingerprint_but_has_its_own(self):
        tree = self.tree()
        engine, reporting = code_identity.infrastructure_fingerprint(tree), code_identity.reporting_fingerprint(tree)
        (tree / 'src' / 'reporting').mkdir()
        (tree / 'src' / 'reporting' / 'printouts.py').write_text('# an invented print-out\n', encoding='ascii')
        self.assertEqual(code_identity.infrastructure_fingerprint(tree), engine)
        self.assertNotEqual(code_identity.reporting_fingerprint(tree), reporting)
        self.assertEqual(code_identity.reporting_files(tree), ['src/reporting/printouts.py'])


class TheScienceIdentity(fx.JobCase):
    """The reviewer's C03: what each game's stored science was made from is written by the job when, and only
    when, the game's scientific work has finished; the reporting part makes nothing unless it still holds."""

    def test_it_is_written_when_a_game_finishes_with_the_engine_and_every_methods_status(self):
        tree = self.tree()
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1158},
                                   'an invented reason')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        stored = science_identity.read_identity(tree, fx.GAME)
        self.assertEqual(stored['engine_fingerprint'], code_identity.infrastructure_fingerprint(tree))
        self.assertIn(science_identity.BLOCKED_KEY, stored)
        self.assertIsNone(stored[science_identity.BLOCKED_KEY], 'no block is an explicit null')
        methods = {method['identity']: method for method in stored['methods']}
        self.assertEqual((methods['E_901/TOY_B_V1']['retired_from'], methods['E_901/TOY_B_V1']['retired_reason']),
                         (1158, 'an invented reason'))
        self.assertEqual(methods['E_901/TOY_A_V1']['last_scored'], fx.LAST_AT_START)
        self.assertEqual(methods['E_901/TOY_A_V1']['last_target'], fx.LAST_AT_START + 1)
        raw = science_identity.identity_path(tree, fx.GAME).read_bytes()
        self.assertTrue(raw.endswith(b'\r\n') and b'\n' not in raw.replace(b'\r\n', b''), 'CRLF, the standard')

    def test_a_missing_blocked_key_is_not_an_identity(self):
        tree = self.tree()
        fx.run_job(tree)
        path = science_identity.identity_path(tree, fx.GAME)
        document = json.loads(path.read_bytes())
        del document[science_identity.BLOCKED_KEY]
        path.write_bytes(json.dumps(document).encode('ascii'))
        self.assertIsNone(science_identity.read_identity(tree, fx.GAME))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('no usable record of what its stored science was made from' in line for line in said))

    def test_a_game_that_stops_once_its_results_were_read_leaves_no_identity(self):
        tree = self.tree()
        fx.run_job(tree)
        self.assertIsNotNone(science_identity.read_identity(tree, fx.GAME))
        from research import research_job
        with mock.patch.object(research_job, 'complete_draw', side_effect=RuntimeError('a fault in the game\'s work')):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any('STOPPED' in line for line in said), said)
        self.assertIsNone(science_identity.read_identity(tree, fx.GAME),
                          'removed when the results were read, and written again only when all is done')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('no usable record of what its stored science was made from' in line for line in said))

    def test_a_game_whose_results_cannot_be_read_keeps_its_identity_and_the_reports_are_refused_all_the_same(self):
        # RAT-157 section 2.8: when the results cannot be read the job changes nothing of the game's science, and
        # the identity stays: it is the evidence, for the results updater, that this tree has worked the game.
        # Leaving it is safe: the reports read the results before they look at the identity.
        tree = self.tree()
        fx.run_job(tree)
        kept = science_identity.identity_path(tree, fx.GAME).read_bytes()
        before = report_and_series_files(tree)
        (tree / 'source_data' / f'{fx.GAME}_results_master.csv').write_bytes(b'not a results file\n')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any('STOPPED' in line for line in said), said)
        self.assertEqual(science_identity.identity_path(tree, fx.GAME).read_bytes(), kept)
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertEqual(report_and_series_files(tree), before, 'no report was made or certified from the kept identity')

    def test_results_whose_ledger_line_was_cut_short_stop_the_job_and_the_reports_and_change_nothing(self):
        # The build review's R157-B01: a ledger line cut short by an interrupted update (its first six fields
        # are there, and name the results file's SHA-256 and last draw) is accepted by nothing that reads the
        # accepted results: not by the job, and not by the reports.
        tree = self.tree()
        fx.run_job(tree)
        kept = science_identity.identity_path(tree, fx.GAME).read_bytes()
        before = report_and_series_files(tree)
        ledger = tree / 'source_data' / f'{fx.GAME}_results_master_ledger.csv'
        lines = ledger.read_bytes().split(b'\r\n')
        ledger.write_bytes(b'\r\n'.join(lines[:-2] + [b','.join(lines[-2].split(b',')[:6])]))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any('STOPPED' in line and 'does not end with a complete line' in line for line in said), said)
        self.assertEqual(science_identity.identity_path(tree, fx.GAME).read_bytes(), kept)
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('does not end with a complete line' in line for line in said), said)
        self.assertEqual(report_and_series_files(tree), before, 'no report or series line was made from them')

    def test_a_corrected_supplementary_number_is_refused_until_the_job_has_run(self):
        tree = fx.make_tree(self.root / 'oz')
        fx.write_results(tree, 'OZLOTTO', 1490)
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1', games=('OZLOTTO',))
        code, said = fx.run_job(tree, games=('OZLOTTO',))
        self.assertEqual(code, 0, said)
        results = tree / 'source_data' / 'OZLOTTO_results_master.csv'
        rows = results.read_bytes().split(b'\n')
        fields = rows[-2].split(b',')                     # the last draw; its last field is a supplementary number
        main_and_supplementary = {int(field) for field in fields[2:]}
        fields[-1] = str(next(n for n in range(1, 48) if n not in main_and_supplementary)).encode('ascii')
        rows[-2] = b','.join(fields)
        fx.write_results(tree, 'OZLOTTO', 1490)            # the version ledger, then the corrected bytes over it
        results.write_bytes(b'\n'.join(rows))
        ledger = tree / 'source_data' / 'OZLOTTO_results_master_ledger.csv'
        lines = ledger.read_bytes().split(b'\n')
        cells = lines[1].split(b',')
        cells[3] = hashlib.sha256(results.read_bytes()).hexdigest().encode('ascii')
        lines[1] = b','.join(cells)
        ledger.write_bytes(b'\n'.join(lines))
        reports_before = report_and_series_files(tree)
        code, said = run_reports(tree, ('OZLOTTO',))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('the accepted results file' in line for line in said), said)
        self.assertEqual(report_and_series_files(tree), reports_before, 'a refused game is left as it was')
        code, said = fx.run_job(tree, games=('OZLOTTO',))
        self.assertEqual(code, 0, said)
        code, said = run_reports(tree, ('OZLOTTO',))
        self.assertEqual(code, report_job.EXIT_DONE, said)

    def test_a_changed_score_list_is_refused_until_the_job_has_run(self):
        tree = self.tree()
        fx.run_job(tree)
        scores = tree / 'results/research' / fx.GAME / 'variants' / 'E_901' / 'TOY_A_V1' / 'scores.jsonl'
        fx.alter_list_line(scores, 2, lambda line: line['content']['matches']['MAIN'].update(top=7))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('E_901/TOY_A_V1: scores' in line for line in said), said)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(run_reports(tree, (fx.GAME,))[0], report_job.EXIT_DONE)

    def test_a_method_installed_since_the_last_job_is_refused_until_the_job_has_run(self):
        tree = self.tree()
        fx.run_job(tree)
        self.add_variant(tree, 'TOY_NEW_V1')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('E_901/TOY_NEW_V1: a method now installed' in line for line in said), said)

    def test_a_readable_file_of_another_form_is_not_an_identity_and_raises_nothing(self):
        tree = self.tree()
        fx.run_job(tree)
        path = science_identity.identity_path(tree, fx.GAME)
        good = json.loads(path.read_bytes())
        self.assertTrue(science_identity.well_formed(good, fx.GAME))
        for label, change in (
                ('not a record', lambda d: []),
                ('methods is a text', lambda d: {**d, 'methods': 'none'}),
                ('a method without its identity', lambda d: {**d, 'methods': [{'fingerprint': 'ab'}]}),
                ('no series', lambda d: {k: v for k, v in d.items() if k != 'series'}),
                ('a series file recorded as absent', lambda d: {**d, 'series': {**d['series'], 'prevailing': None}}),
                ('the blocked reason is a number', lambda d: {**d, science_identity.BLOCKED_KEY: 7}),
                ('another game', lambda d: {**d, 'game': 'OZLOTTO'}),
                ('no results part', lambda d: {**d, 'results': None})):
            path.write_bytes(json.dumps(change(dict(good))).encode('ascii'))
            self.assertIsNone(science_identity.read_identity(tree, fx.GAME), label)
            code, said = run_reports(tree, (fx.GAME,))
            self.assertEqual(code, report_job.EXIT_REFUSED, (label, said))
            self.assertTrue(any('no usable record' in line for line in said), (label, said))
        path.write_bytes(json.dumps({**good, science_identity.BLOCKED_KEY: 'a reason in words'}).encode('ascii'))
        self.assertEqual(science_identity.read_identity(tree, fx.GAME)[science_identity.BLOCKED_KEY],
                         'a reason in words')

    def test_a_series_with_no_line_is_reported_and_a_missing_series_file_is_refused(self):
        tree = self.tree()
        code, said = fx.run_job(tree)
        self.assertTrue(any('prevailing OV-1: starts at draw' in line and 'no line yet' in line for line in said), said)
        self.assertEqual(fx.ledger_lines(tree), [], 'the second series holds its header line and no other')
        self.assertEqual(run_reports(tree, (fx.GAME,))[0], report_job.EXIT_DONE)
        (tree / 'results/research' / fx.GAME / 'ov1' / 'prevailing.jsonl').unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('the prevailing OV-1 series: its file is missing' in line for line in said), said)

    def test_a_method_that_fails_keeps_its_valid_lines_and_the_identity_shows_how_far_they_run(self):
        # The reviewer's S1-C02: a finished scientific pass with a valid but shorter history is not an
        # interrupted one. Its identity is written, and says how far each method's lines run.
        tree = self.tree(variants=('TOY_A_V1', ('TOY_B_V1', {'crash_at': [1156]})))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        stored = science_identity.read_identity(tree, fx.GAME)
        methods = {method['identity']: method for method in stored['methods']}
        self.assertEqual(methods['E_901/TOY_A_V1']['last_scored'], fx.LAST_AT_START)
        self.assertEqual(methods['E_901/TOY_B_V1']['last_scored'], 1155)
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)

    def test_a_fault_in_one_games_reports_does_not_keep_the_other_game_from_its_reports(self):
        tree = fx.make_tree(self.root / 'both')
        for game_id in GAMES:
            fx.write_results(tree, game_id, FIRST_LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.run_job(tree, games=GAMES)
        real = report_job.make_reports

        def faulty(records, exploratory, made_at, request=report_job.Request(), *rest):
            """Fail for the first game only."""
            if records.game_id == 'POWERBALL':
                raise OSError('a planted fault while writing')
            return real(records, exploratory, made_at, request, *rest)

        with mock.patch.object(report_job, 'make_reports', side_effect=faulty):
            code, said = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        self.assertTrue(any('POWERBALL: THE REPORTS WERE NOT MADE' in line and 'may not be current' in line
                            for line in said), said)
        self.assertTrue(any(line.startswith('OZLOTTO: reports made') for line in said), said)
        with mock.patch.object(report_job, 'make_reports', side_effect=OSError('planted')):
            code, said = run_reports(tree, ('POWERBALL',))
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, 'a fault part way is never "nothing was written"')

    def test_one_game_refused_and_one_made_is_incomplete(self):
        tree = fx.make_tree(self.root / 'both')
        for game_id in GAMES:
            fx.write_results(tree, game_id, FIRST_LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.run_job(tree, games=GAMES)
        science_identity.remove_identity(tree, 'OZLOTTO')
        code, said = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        self.assertTrue(any(line.startswith('POWERBALL: reports made') for line in said), said)
        self.assertTrue(any(line.startswith('OZLOTTO: REFUSED') for line in said), said)


class WhichDrawsAreReported(fx.JobCase):
    """A10: LAST, DRAW n and ALL; the first migration; a job that catches up; coverage kept; the inventory."""

    def test_the_first_run_removes_the_old_league_and_makes_the_latest_draw_alone(self):
        tree = self.tree()
        league = reports_folder(tree) / 'league'
        league.mkdir(parents=True)
        (league / f'league_{fx.GAME}_d01159.txt').write_bytes(b'an old league report\r\n')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertFalse(league.exists(), 'the league reports are not requests: they are removed')
        self.assertEqual(ranked_draws(tree), [fx.LAST_AT_START])
        self.assertEqual(len(ranking_bytes(tree, fx.LAST_AT_START)), 30,
                         'nineteen track text sorts and seven method ones, the three CSVs, the workbook')
        noted = held(tree)
        self.assertEqual((noted.held, noted.reported_to, noted.complete), ({fx.LAST_AT_START}, fx.LAST_AT_START, False))

    def test_a_job_that_catches_up_several_draws_reports_each_of_them(self):
        tree = self.tree()
        fx.run_job(tree)
        fx.write_results(tree, fx.GAME, fx.LAST_AFTER_NEW)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(ranked_draws(tree), list(range(fx.LAST_AT_START, fx.LAST_AFTER_NEW + 1)))
        self.assertEqual(held(tree).reported_to, fx.LAST_AFTER_NEW)

    def test_a_reports_folder_deleted_by_hand_starts_again_with_the_latest_draw(self):
        tree = self.tree()
        fx.run_job(tree)
        fx.write_results(tree, fx.GAME, fx.LAST_AFTER_NEW)
        fx.run_job(tree)
        shutil.rmtree(reports_folder(tree))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(ranked_draws(tree), [fx.LAST_AFTER_NEW])

    def test_draw_n_makes_that_draw_keeps_it_and_asks_for_its_workbook(self):
        tree = self.tree()
        fx.run_job(tree)
        code, said = command(tree, 'DRAW', '1152', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(ranked_draws(tree), [1152, fx.LAST_AT_START])
        rows = (reports_folder(tree) / ranking_reports.csv_name(fx.GAME, 1152)).read_text().split('\n')[1:-1]
        self.assertTrue(rows and all(row.startswith(f'{fx.GAME},1152,') for row in rows), rows)
        self.assertEqual(held(tree).workbooks_asked, {1152})
        fx.write_results(tree, fx.GAME, fx.LAST_AT_START + 1)
        fx.run_job(tree)
        self.assertEqual(ranked_draws(tree), [1152, fx.LAST_AT_START, fx.LAST_AT_START + 1], 'a held draw is kept')

    def test_a_draw_of_both_games_an_unscored_draw_or_workbooks_without_all_is_refused_and_writes_nothing(self):
        tree = self.tree()
        fx.run_job(tree)
        before = fx.files_under(tree, f'results/research/{fx.GAME}/reports', leave_out=())
        for words, wanted in ((('DRAW', '1152'), 'DRAW needs one game'),
                              (('DRAW', '1100', '--game', fx.GAME), 'draw 1100 has no scored forecast'),
                              (('LAST', '--workbooks'), '--workbooks goes with ALL only'),
                              (('SOMETIMES',), 'is not something the reports can be asked for')):
            code, said = command(tree, *words)
            self.assertEqual(code, report_job.EXIT_REFUSED, (words, said))
            self.assertTrue(any(wanted in line for line in said), (words, said))
        self.assertEqual(fx.files_under(tree, f'results/research/{fx.GAME}/reports', leave_out=()), before)

    def test_all_makes_every_scored_draw_and_coverage_once_established_is_kept(self):
        tree = self.tree()
        fx.run_job(tree)
        code, said = command(tree, 'ALL', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(ranked_draws(tree), list(range(fx.FIRST_TOY_TARGET, fx.LAST_AT_START + 1)))
        self.assertTrue(held(tree).complete)
        # A newly installed method with scores at earlier draws: every earlier report is stale and includes it.
        self.add_variant(tree, 'TOY_C_V1', behaviour={'rotate': 2})
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        early = (reports_folder(tree) / ranking_reports.csv_name(fx.GAME, fx.FIRST_TOY_TARGET + 1)).read_text()
        self.assertIn('E_901/TOY_C_V1', early)
        self.assertEqual(ranked_draws(tree), list(range(fx.FIRST_TOY_TARGET, fx.LAST_AT_START + 1)))
        # A method whose first target is before every draw held: its earlier scored draws newly become available,
        # and complete coverage, once established, makes their reports too.
        self.add_variant(tree, 'TOY_D_V1', minimum=1)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(ranked_draws(tree), list(range(fx.FIRST_TOY_TARGET - 2, fx.LAST_AT_START + 1)))

    def test_all_with_workbooks_asks_for_every_scored_draws_workbook(self):
        tree = self.tree()
        fx.run_job(tree)
        code, said = command(tree, 'ALL', '--workbooks', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(held(tree).workbooks_asked, set(range(fx.FIRST_TOY_TARGET, fx.LAST_AT_START + 1)))

    def test_a_game_with_no_scored_draw_makes_no_ranking_endpoint(self):
        tree = self.tree(variants=())
        self.add_variant(tree, 'TOY_A_V1', minimum=100)          # its first target lies beyond the results
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(ranked_draws(tree), [])
        self.assertEqual(held(tree).held, set())

    def test_the_inventory_survives_an_engine_rebuild_and_nothing_held_is_lost(self):
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        code, said = fx.run_job(tree, rebuild_all=True)
        self.assertEqual(code, 0, said)
        self.assertEqual(held(tree).held, {1152, fx.LAST_AT_START})
        self.assertEqual(ranked_draws(tree), [1152, fx.LAST_AT_START])

    def test_a_damaged_inventory_is_said_and_with_reports_on_disk_every_ranking_report_is_made(self):
        # Changed by the integrated design (S4 v0.4 section 2, REQ-12, RAT-163): today's LAST became ALL, with the
        # workbooks found on disk, when earlier reports show the game was reported (test_research_reporting_recovery).
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        inventory.inventory_path(reports_folder(tree)).write_bytes(b'{"format": "something else"}\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('the inventory cannot be read' in line and 'every ranking report is made (ALL)' in line
                            for line in said), said)
        self.assertEqual(held(tree).workbooks_asked, {1152})
        self.assertGreater(len(ranked_draws(tree)), 2)


class TheSummaryLines(fx.JobCase):
    """What Run_Reports.bat says of each game: each count and each second is its own (entries 460 and 461)."""

    def test_the_seconds_line_gives_the_rows_and_the_csv_each_its_own_figure(self):
        counts = report_job.ReportCounts()
        counts[report_job.TABLE_ROWS_SECONDS], counts['seconds ' + inventory.TABLES] = 1.25, 2.5
        counts['seconds ' + inventory.TEXT], counts['seconds ' + inventory.WORKBOOKS] = 4.0, 8.0
        counts['seconds laws'], counts['seconds print-outs'] = 16.0, 0.5
        self.assertEqual(report_job.timing_line(fx.GAME, counts, 0.75),
                         f'{fx.GAME}: seconds: reading 0.8, laws 16.0, tables 1.2, text 4.0, CSV 2.5, workbooks 8.0, '
                         f'print-outs 0.5')

    def test_a_real_run_times_the_rows_apart_from_the_csv(self):
        tree = self.tree()
        fx.run_job(tree)
        with mock.patch.object(report_job.ranking_reports, 'csv_report',
                               side_effect=lambda made: (time.sleep(0.3), _real_csv_report(made))[1]):
            code, said = run_reports(tree, (fx.GAME,), report_job.Request(mode=report_job.ALL))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        line = next(line for line in said if line.startswith(f'{fx.GAME}: seconds: '))
        figures = dict(part.rsplit(' ', 1) for part in line.split(': ', 2)[2].split(', '))
        self.assertGreater(float(figures['CSV']), 0.3 * 14 - 0.1, line)
        self.assertLess(float(figures['tables']), float(figures['CSV']) / 2, line)

    def test_other_report_files_does_not_count_the_ranking_reports(self):
        tree = self.tree()
        fx.run_job(tree)
        code, said = run_reports(tree, (fx.GAME,), report_job.Request(mode=report_job.ALL))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        # 14 draws of 26 text reports (19 of the tracks, 7 of the methods) and three CSVs, and the latest draw's
        # workbook: 407 ranking files
        self.assertIn(f'{fx.GAME}: reports made: 407 ranking files written for 14 draws, 30 removed; 0 other report '
                      f'files written, 0 removed', said, 'the print-outs were made by the job and are unchanged')
        for name in reports_folder(tree).glob('next/*'):
            name.unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertIn(f'{fx.GAME}: reports made: 0 ranking files written for 0 draws, 0 removed; 2 other report '
                      f'files written, 0 removed', said)


class KeepingReportsCurrent(fx.JobCase):
    """A10: what makes a report stale; what is made again; failures; copies; the settings."""

    def test_making_more_again_than_is_stale_gives_the_same_bytes(self):
        tree = self.tree()
        fx.run_job(tree)
        by_the_job = ranking_bytes(tree, fx.LAST_AT_START)
        command(tree, 'ALL', '--game', fx.GAME)
        self.assertEqual(ranking_bytes(tree, fx.LAST_AT_START), by_the_job)

    def test_a_retirement_leaves_reports_through_earlier_draws_unchanged_and_marks_those_through_its_draw(self):
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'ALL', '--game', fx.GAME)
        earlier, later = ranking_bytes(tree, 1154), ranking_bytes(tree, 1156)
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1155}, 'an invented reason')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(ranking_bytes(tree, 1154), earlier, 'a retirement from 1155 changes nothing through 1154')
        self.assertNotEqual(ranking_bytes(tree, 1156), later)
        csv_text = (reports_folder(tree) / ranking_reports.csv_name(fx.GAME, 1155)).read_text()
        self.assertIn('RETIRED from draw 1155: an invented reason', csv_text)

    def test_an_output_that_fails_is_left_absent_named_and_made_at_the_next_run(self):
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        name = ranking_reports.csv_name(fx.GAME, 1152)
        (reports_folder(tree) / name).unlink()             # a file of a held draw that is missing is made again
        real = ranking_reports.csv_report

        def faulty(table):
            """A planted fault in one draw's CSV."""
            if table.draw == 1152:
                raise OSError('a planted fault while writing')
            return real(table)

        with mock.patch.object(ranking_reports, 'csv_report', side_effect=faulty):
            code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        self.assertTrue(any('INCOMPLETE' in line and 'draw 1152, CSV' in line and 'a planted fault' in line
                            for line in said), said)
        self.assertFalse((reports_folder(tree) / name).exists())
        self.assertEqual(held(tree).pending, {1152})
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue((reports_folder(tree) / name).is_file())
        self.assertEqual(held(tree).pending, set())

    def test_a_run_stopped_part_way_leaves_the_draws_it_was_making_pending_for_the_next_run(self):
        tree = self.tree()
        fx.run_job(tree)
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1159}, 'invented')

        class Stopped(BaseException):
            """A run stopped from outside, part way."""

        with mock.patch.object(ranking_reports, 'make_table', side_effect=Stopped()):
            with self.assertRaises(Stopped):
                fx.run_job(tree)
        self.assertEqual(held(tree).pending, {fx.LAST_AT_START})
        self.assertEqual(ranked_draws(tree), [], 'the stale reports were removed first')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(ranked_draws(tree), [fx.LAST_AT_START])
        self.assertEqual(held(tree).pending, set())

    def test_a_run_stopped_before_it_removed_anything_still_makes_again_what_it_had_found_stale(self):
        tree = self.tree()
        fx.run_job(tree)
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1159}, 'invented')

        class Stopped(BaseException):
            """A run stopped from outside, part way."""

        with mock.patch.object(report_job, 'remove_file', side_effect=Stopped()):
            with self.assertRaises(Stopped):
                fx.run_job(tree)
        self.assertEqual(held(tree).pending, {fx.LAST_AT_START})
        self.assertNotIn('RETIRED', (reports_folder(tree) / ranking_reports.csv_name(fx.GAME, fx.LAST_AT_START))
                         .read_text(), 'the old report is still there, and the inventory says it must be made again')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertIn('RETIRED from draw 1159', (reports_folder(tree) / ranking_reports.csv_name(fx.GAME,
                                                                                                   fx.LAST_AT_START))
                      .read_text())

    def test_reports_copied_from_another_tree_are_all_made_again_by_the_tree_that_holds_them(self):
        tree = self.tree()
        fx.run_job(tree)
        path = inventory.inventory_path(reports_folder(tree))
        document = json.loads(path.read_bytes())
        document['made_from']['tree'] = ['PROD', 'G:\\a_p_r_i_r_PROD']
        path.write_bytes(json.dumps(document).encode('ascii'))
        csv_path = reports_folder(tree) / ranking_reports.csv_name(fx.GAME, fx.LAST_AT_START)
        csv_path.write_bytes(csv_path.read_bytes().replace(str(tree).encode('ascii'), b'G:\\a_p_r_i_r_PROD'))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('reports held are stale: the tree\'s role changed' in line for line in said), said)
        self.assertIn(str(tree), csv_path.read_text())
        self.assertNotIn('a_p_r_i_r_PROD', csv_path.read_text())

    def test_a_failure_of_the_calculation_the_draws_share_names_them_all_leaves_them_pending_and_is_retried(self):
        # The reviewer's S3-C04: the track table and the fair-draw laws are worked once for all the draws of a run.
        from reporting import fair_laws
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1150}, 'invented')
        (reports_folder(tree) / f'ov1/ov1_prevailing_{fx.GAME}.txt').unlink()
        with mock.patch.object(fair_laws, 'answer', side_effect=fair_laws.LawFault('a planted fault in a law')):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, 'the science stands and the job ends not clean')
        self.assertEqual(held(tree).pending, {1152, fx.LAST_AT_START})
        self.assertEqual(ranked_draws(tree), [], 'no stale report is left posing as current')
        self.assertTrue((reports_folder(tree) / f'ov1/ov1_prevailing_{fx.GAME}.txt').is_file(),
                        'the print-outs that do not need the laws are still made')
        with mock.patch.object(fair_laws, 'answer', side_effect=fair_laws.LawFault('a planted fault in a law')):
            code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        line = next(line for line in said if 'INCOMPLETE' in line)
        for wanted in (f'{fx.GAME} draws 1152, {fx.LAST_AT_START}, text and CSV and workbook', 'reports share',
                       'LawFault: a planted fault in a law', 'none of them was made and each stays pending',
                       'Each is made at the next run'):
            self.assertIn(wanted, line)
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual((ranked_draws(tree), held(tree).pending), ([1152, fx.LAST_AT_START], set()))

    def test_the_draws_of_a_message_are_named_briefly(self):
        self.assertEqual(report_job.draws_in_words({1160}), 'draw 1160')
        self.assertEqual(report_job.draws_in_words(range(1147, 1161)), 'draws 1147 to 1160 (14 draws)')
        self.assertEqual(report_job.draws_in_words({1160, 1152}), 'draws 1152, 1160')
        self.assertEqual(report_job.draws_in_words(set(range(1147, 1160)) | {1190}), '14 draws from 1147 to 1190')

    def test_a_run_with_a_format_off_says_which_complete_format_is_still_written_or_that_none_is(self):
        # A9, the reviewer's S3-C04; the workbook's words completed in slice S4.
        from reporting import report_settings

        def notes(text: str) -> list:
            """What a run says for these settings."""
            return report_job.format_notes(fx.GAME, report_settings.settings_from_text(text, 'REPORT_SETTINGS.ini'))

        self.assertEqual(notes(''), [], 'nothing is said when every format is on')
        only = notes('[formats]\ntext = off\n')
        self.assertEqual(len(only), 1)
        self.assertIn(f'{fx.GAME}: switched off in REPORT_SETTINGS.ini: text. The CSV, a complete format, is still '
                      f'written', only[0])
        self.assertIn('The workbook is the complete format still written, for the latest scored draw and for each '
                      'draw asked for', notes('[formats]\ncsv = off\n')[0])
        neither = notes('[formats]\ncsv = off\nworkbook = off\n')[0]
        self.assertIn('switched off in REPORT_SETTINGS.ini: csv, workbook. Neither complete format', neither)
        self.assertIn('only the text reading view is written', neither)
        self.assertIn('No format is asked for', notes('[formats]\ntext = off\ncsv = off\nworkbook = off\n')[0])
        tree = self.tree()
        fx.run_job(tree)
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[formats]\r\ncsv = off\r\nworkbook = off\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('Neither complete format (csv, workbook) is asked for' in line for line in said), said)

    def test_the_csv_has_one_companion_text_a_game_that_goes_when_the_csv_is_switched_off(self):
        # The reviewer's S3-C02: what every column holds, once for the game, whatever the text sorts.
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        explainer = reports_folder(tree) / ranking_reports.csv_columns_name(fx.GAME)
        self.assertEqual(explainer.name, f'rank_{fx.GAME}_csv_columns.txt')
        text = explainer.read_bytes()
        self.assertIn(b'THE COLUMNS OF THE RANKING CSV - ' + fx.GAME.encode('ascii') + b'\r\n', text)
        hit_rates_explainer = reports_folder(tree) / hit_rates.columns_name(fx.GAME)
        methods_explainer = reports_folder(tree) / method_reports.columns_name(fx.GAME)
        self.assertEqual(sorted(path.name for path in reports_folder(tree).rglob('*csv_columns*')),
                         sorted([explainer.name, hit_rates_explainer.name, methods_explainer.name]),
                         'one for each CSV of the game, not a draw')
        self.assertIn(b'THE COLUMNS OF THE METHOD CSV - ' + fx.GAME.encode('ascii') + b'\r\n',
                      methods_explainer.read_bytes())
        self.assertIn(b'THE COLUMNS OF THE HIT-RATE CSV - ' + fx.GAME.encode('ascii') + b'\r\n',
                      hit_rates_explainer.read_bytes())
        readme = fx.report_text(tree, 'README.txt')
        self.assertIn(explainer.name, readme)
        self.assertIn(hit_rates_explainer.name, readme)
        self.assertIn(f'rank_{fx.GAME}_d<draw>_hit_rates.csv', readme)
        self.assertIn(f'rank_{fx.GAME}_d<draw>_methods.csv', readme)
        self.assertIn(methods_explainer.name, readme)
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[formats]\r\ntext = off\r\n')
        run_reports(tree, (fx.GAME,))
        self.assertEqual(explainer.read_bytes(), text, 'it does not depend on the text format')
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[formats]\r\ncsv = off\r\n')
        run_reports(tree, (fx.GAME,))
        self.assertFalse(explainer.exists())
        self.assertFalse(hit_rates_explainer.exists())
        self.assertFalse(methods_explainer.exists())

    def test_a_change_of_text_sorts_makes_the_text_again_and_leaves_the_csv_untouched(self):
        tree = self.tree()
        fx.run_job(tree)
        csv_path = reports_folder(tree) / ranking_reports.csv_name(fx.GAME, fx.LAST_AT_START)
        csv_before = (csv_path.read_bytes(), csv_path.stat().st_mtime_ns)
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[text_sorts]\r\nMR1-T = off\r\nMR4.ANY.RATE = on\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        names = set(ranking_bytes(tree, fx.LAST_AT_START))
        self.assertFalse(any('_MR1_T_' in name for name in names), 'a sort switched off has its files removed')
        self.assertTrue(any('_MR4_ANY_RATE_' in name for name in names))
        text = next(data for name, data in ranking_bytes(tree, fx.LAST_AT_START).items() if '_MR7_MAIN_Z_' in name)
        heading = next(line for line in text.decode('ascii').split('\r\n') if line.startswith('#  line'))
        self.assertIn('MR4.ANY.RATE', heading)
        self.assertNotIn('MR1-T ', heading + ' ')
        self.assertEqual((csv_path.read_bytes(), csv_path.stat().st_mtime_ns), csv_before)
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[formats]\r\ncsv = off\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertFalse(csv_path.exists(), 'a format switched off has its files removed')
        self.assertEqual(held(tree).held, {fx.LAST_AT_START}, 'the endpoints held are still known')

    def test_an_unknown_setting_refuses_the_reports_and_writes_nothing(self):
        tree = self.tree()
        fx.run_job(tree)
        before = fx.files_under(tree, f'results/research/{fx.GAME}/reports', leave_out=())
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[text_sorts]\r\nMR7.MAIN.ZZ = on\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_REFUSED, said)
        self.assertTrue(any('REFUSED' in line and 'MR7.MAIN.Z' in line and 'cannot be certified current' in line
                            for line in said), said)
        self.assertEqual(fx.files_under(tree, f'results/research/{fx.GAME}/reports', leave_out=()), before)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, 'inside a job the science stands and the job ends not clean')

    def test_one_game_refused_while_the_other_is_made_ends_incomplete_and_both_refused_ends_refused(self):
        tree = fx.make_tree(self.root / 'both')
        for game_id in GAMES:
            fx.write_results(tree, game_id, FIRST_LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.run_job(tree, games=GAMES)
        science_identity.identity_path(tree, 'OZLOTTO').unlink()
        code, said = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        science_identity.identity_path(tree, 'POWERBALL').unlink()
        code, said = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_REFUSED, said)


class TheStalenessCheck(fx.JobCase):
    """The code plan's section 6, the reviewer's C04, and RAT-80 reading 7: which reports held are stale."""

    def noted_and_now(self, tree: Path):
        """(the inventory as noted after a job, the inventory the records give now)."""
        from reporting.report_inputs import load_game
        records, _ = load_game(tree, fx.GAME)
        records.role = 'DEV'
        identity = science_identity.read_identity(tree, fx.GAME)
        now = inventory.new_inventory(records, identity, code_identity.reporting_fingerprint(tree),
                                      held(tree).text_sorts)
        return held(tree), now, records

    def append_line(self, tree: Path, which: str, target: int) -> None:
        """Add one line for a target at the end of TOY_A_V1's list, as the job would."""
        from research import variant_lists
        forecasts, scores = variant_lists.variant_list_paths(tree, fx.GAME, 'E_901', 'TOY_A_V1')
        path = forecasts if which == 'forecasts' else scores
        line = json.dumps({'line': 'TARGET' if which == 'forecasts' else 'SCORE', 'content': {'target': target}})
        with open(path, 'ab') as stream:
            stream.write(line.encode('ascii') + b'\r\n')

    def test_a_forecast_added_for_the_next_draw_makes_only_the_latest_workbook_stale(self):
        tree = self.tree()
        fx.run_job(tree)
        noted, _, records = self.noted_and_now(tree)
        self.append_line(tree, 'forecasts', fx.LAST_AT_START + 2)
        from research.science_identity import identity_of
        identity = identity_of(records, code_identity.infrastructure_fingerprint(tree))
        now = inventory.new_inventory(records, identity, code_identity.reporting_fingerprint(tree), noted.text_sorts)
        found = inventory.staleness(noted, now, records)
        self.assertEqual((found.tables, found.text, found.workbooks),
                         (fx.LAST_AT_START + 2, fx.LAST_AT_START + 2, fx.LAST_AT_START + 1))
        self.assertTrue(found.is_stale(inventory.WORKBOOKS, fx.LAST_AT_START + 1))
        self.assertFalse(found.is_stale(inventory.WORKBOOKS, fx.LAST_AT_START))
        self.assertFalse(found.is_stale(inventory.TABLES, fx.LAST_AT_START + 1))

    def test_a_score_added_for_a_draw_makes_that_draws_reports_stale_and_no_earlier_workbook(self):
        tree = self.tree()
        fx.run_job(tree)
        noted, _, records = self.noted_and_now(tree)
        self.append_line(tree, 'scores', fx.LAST_AT_START + 1)
        from research.science_identity import identity_of
        identity = identity_of(records, code_identity.infrastructure_fingerprint(tree))
        now = inventory.new_inventory(records, identity, code_identity.reporting_fingerprint(tree), noted.text_sorts)
        found = inventory.staleness(noted, now, records)
        self.assertEqual((found.tables, found.workbooks), (fx.LAST_AT_START + 1, fx.LAST_AT_START + 1))

    def test_a_line_changed_or_removed_before_the_end_makes_everything_stale(self):
        tree = self.tree()
        fx.run_job(tree)
        noted, _, records = self.noted_and_now(tree)
        from research import variant_lists
        from research.science_identity import identity_of
        forecasts, _ = variant_lists.variant_list_paths(tree, fx.GAME, 'E_901', 'TOY_A_V1')
        data = bytearray(forecasts.read_bytes())
        place = data.index(b'"variant_fingerprint":"') + len(b'"variant_fingerprint":"')
        data[place] = ord('0') if data[place] != ord('0') else ord('1')     # one byte of an earlier line, same length
        forecasts.write_bytes(bytes(data))
        identity = identity_of(records, code_identity.infrastructure_fingerprint(tree))
        now = inventory.new_inventory(records, identity, code_identity.reporting_fingerprint(tree), noted.text_sorts)
        found = inventory.staleness(noted, now, records)
        self.assertEqual((found.tables, found.text, found.workbooks), (inventory.EVERYTHING,) * 3)
        self.assertIn('E_901/TOY_A_V1: its forecasts list changed before its end', found.reasons)
        data = forecasts.read_bytes()
        forecasts.write_bytes(data[:data.rindex(b'\r\n', 0, len(data) - 2) + 2])     # its last line removed
        identity = identity_of(records, code_identity.infrastructure_fingerprint(tree))
        now = inventory.new_inventory(records, identity, code_identity.reporting_fingerprint(tree), noted.text_sorts)
        self.assertEqual(inventory.staleness(noted, now, records).workbooks, inventory.EVERYTHING)

    def test_an_earlier_draw_of_the_results_changed_makes_everything_stale_and_a_new_draw_nothing(self):
        tree = self.tree()
        fx.run_job(tree)
        noted, now, records = self.noted_and_now(tree)
        self.assertEqual(inventory.staleness(noted, now, records).reasons, ())
        records.results = type(records.results)(**dict(vars(records.results), raw=records.results.raw + b'1161,x\r\n'))
        self.assertEqual(inventory.staleness(noted, now, records).reasons, (), 'a new draw makes nothing stale')
        raw = bytearray(records.results.raw)
        raw[200] = ord('9') if raw[200] != ord('9') else ord('8')
        records.results = type(records.results)(**dict(vars(records.results), raw=bytes(raw)))
        found = inventory.staleness(noted, now, records)
        self.assertEqual(found.tables, inventory.EVERYTHING)
        self.assertIn('an earlier draw of the accepted results changed', found.reasons)

    def test_a_change_of_text_sorts_makes_the_text_stale_and_nothing_else(self):
        tree = self.tree()
        fx.run_job(tree)
        noted, now, records = self.noted_and_now(tree)
        now.text_sorts = 'another choice of sorts'
        found = inventory.staleness(noted, now, records)
        self.assertEqual((found.tables, found.text, found.workbooks), (None, inventory.EVERYTHING, None))


if __name__ == '__main__':
    unittest.main()
