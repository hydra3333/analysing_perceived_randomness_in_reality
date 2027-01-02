"""Tests of the command of PCF's A (DB/PCF/pcf_run.py) and of where its draws come from (pcf_source.py): whole starts in an invented tree,
with one worker and with two, on invented draws; the lists; and every refusal with what it says."""
import contextlib
import re
import shutil
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import pcf_fixtures
import av_games
import pcf_database
import pcf_flight
import pcf_memory
import pcf_report
import pcf_rules as rules
import pcf_run
import pcf_source
from db_fixtures import DatabaseCase, small_database
from infrastructure.shared.settings import pc_name
from pcf_fixtures import needs_flight
from research.reader import ResultsOnFile, header_for
from research.work_pool import usable_processors
from test_pcf_database import FEW, changed, through, told

PB, OZ = rules.POWERBALL, rules.OZLOTTO


class TreeCase(unittest.TestCase):
    """A test with an invented tree and experiments' folder, short lists and three test draws."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / 'a folder with spaces'
        self.tree, self.experiments = self.root / 'my_DEV', self.root / 'experiments'
        self.tree.mkdir(parents=True)
        self.settings()
        self.lists = self.root / 'PCF_LISTS.ini'
        self.ask(FEW)
        self.said = []
        for patch in (mock.patch.object(pcf_run, 'LISTS', self.lists),
                      mock.patch.dict(pcf_source.MARKED, {PB: (1595, 1597), OZ: (1712, 1714)})):
            patch.start()
            self.addCleanup(patch.stop)

    def settings(self, workers: int = 1, experiments: bool = True) -> None:
        """Write the tree's settings file."""
        lines = ['[environment]', 'role = DEV', f'pc = {pc_name()}', f'backup_root = {self.root / "backups"}', f'workers = {workers}',
                 'spread = off'] + [f'experiment_db_root = {self.experiments}'] * experiments
        (self.tree / 'ENVIRONMENT.ini').write_text('\n'.join(lines) + '\n')

    def ask(self, lists: dict, games=(PB, OZ)) -> None:
        """Write the lists' file."""
        text = pcf_run.LISTS.read_text('ascii') if not self.lists.is_file() else self.lists.read_text('ascii')
        for name, values in {'GAME': games, **lists}.items():
            text, many = re.subn(rf'(?m)^{name} = .*$', f'{name} = {", ".join(map(str, values))}', text)
            assert many == 1
        self.lists.write_text(text)

    def start(self, *words) -> tuple:
        """One start of the command: (its exit code, all it said)."""
        said = []
        code = pcf_run.main(list(words), self.tree, said.append)
        return code, '\n'.join(said)

    def files(self, *folders) -> list:
        """The names of the files of A, or in a folder of it."""
        folder = self.experiments / 'R_062_PCF' / 'R062A' / Path(*folders)
        return sorted(path.name for path in folder.iterdir() if path.is_file()) if folder.is_dir() else []

    def in_the_report(self, ending: str, *folders) -> str:
        """A file of the newest ZIP."""
        folder = self.experiments / 'R_062_PCF' / 'R062A' / Path(*folders) / 'REPORTS'
        with zipfile.ZipFile(max(folder.glob('*.zip'), key=lambda path: path.stem.split('_')[-2:])) as its:
            return its.read(next(name for name in its.namelist() if name.endswith(ending))).decode('ascii')

    def told(self, game: str, *folders) -> dict:
        """What the newest file of a game says, without times and numbers."""
        folder = self.experiments / 'R_062_PCF' / 'R062A' / Path(*folders)
        book = pcf_database.Book(folder / [name for name in self.files(*folders) if game in name][-1], game, 'INVENTED', False)
        try:
            return told(book)
        finally:
            book.close()


@needs_flight
class TheCommand(TreeCase):

    def test_the_first_start_makes_everything_and_the_next_has_nothing_to_do(self):
        code, said = self.start('INVENTED', '6320')
        self.assertEqual(code, 0, said)
        self.assertEqual([re.sub(r'\d{8}_\d{9}', '<stamp>', name) for name in self.files('INVENTED')],
                         ['R062A_SINGLE_INVENTED_6320_OZLOTTO_<stamp>.sqlite', 'R062A_SINGLE_INVENTED_6320_POWERBALL_<stamp>.sqlite'])
        for words in ('PCF_A - START - ', f'The DEV tree at {self.tree}. Nothing is written in it.', 'INVENTED: pure chance.',
                      'draws to forecast: 6, with 348 predictions', 'Completed=12/12 (100.00%)', 'POWERBALL: every check is sound.',
                      'OZLOTTO: every check is sound.', 'PCF_A - END'):
            self.assertIn(words, said)
        self.assertEqual(len(re.findall(r'(?m)^Completed=\d+/12 \([\d.]+%\) Elapsed=\d\d:\d\d:\d\d Remaining=\d\d:\d\d:\d\d '
                                        r'ETA=\d\d:\d\d:\d\d Game=\w+ Draw=\d+ Predictions=58 File=\d+MB$', said)), 12)
        self.assertEqual(sorted(path.name for path in self.tree.iterdir()), ['ENVIRONMENT.ini'])
        before, (report,) = self.files('INVENTED'), self.files('INVENTED', 'REPORTS')
        self.assertRegex(report, r'^\d{8}-R062A_SINGLE_INVENTED_6320_d1599_d1716_\d{8}_\d{9}\.zip$')
        self.assertIn(f'{report}, ', re.search(r'(?m)^REPORT: (.*)$', said)[1])
        screen = self.in_the_report('screen.txt', 'INVENTED').replace('\r\n', '\n')
        ends = ('  A high figure alone is no fault; one that goes on growing from draw to draw may be. Tell Claude.\n'
                f'{pcf_report.SCREEN_ENDS}\n')
        self.assertTrue(screen.startswith('PCF_A - START - ') and screen.endswith(ends), screen)
        self.assertIn(screen.removesuffix(f'{pcf_report.SCREEN_ENDS}\n'), said)
        code, said = self.start('invented', '6320')
        self.assertEqual((code, self.files('INVENTED'), self.files('INVENTED', 'REPORTS')), (0, before, [report]))
        self.assertIn('Nothing new: every prediction that the lists ask for is there', said)
        self.assertNotIn('Completed=', said)

    @unittest.skipIf(usable_processors() < 2, 'this PC lets Python use one processor alone')
    def test_two_workers_make_the_same_as_one(self):
        self.assertEqual(self.start('INVENTED', '6320')[0], 0)
        its = [self.told(game, 'INVENTED') for game in (PB, OZ)]
        shutil.rmtree(self.experiments)
        self.settings(workers=2)
        code, said = self.start('INVENTED', '6320')
        self.assertEqual((code, [self.told(game, 'INVENTED') for game in (PB, OZ)]), (0, its), said)
        self.assertIn('WORKERS: 2', said)
        looks = re.findall(r'(?m)^  (this program|a worker), process (\d+): ([\d,]+) at first, ([\d,]+) at the last, ([\d,]+) at the most; '
                           r'(\d+) looks\.$', said)
        self.assertEqual([who for who, *_ in looks], ['this program', 'a worker', 'a worker'])      # each worker by its own number
        self.assertEqual(len({process for _, process, *_ in looks}), 3)
        self.assertEqual((int(looks[0][-1]), sum(int(one[-1]) for one in looks[1:])), (1 + 12 + 2, 12))

    def test_the_memory_is_looked_at_only_if_he_wants_it_and_changes_nothing_that_is_made(self):
        code, said = self.start('INVENTED', '6320')
        self.assertRegex(said, r'  this program, process \d+: \d+ at first, \d+ at the last, \d+ at the most; 27 looks\.')  # all in one
        its = [self.told(game, 'INVENTED') for game in (PB, OZ)]
        text = self.in_the_report('report.txt', 'INVENTED')
        shutil.rmtree(self.experiments)
        self.lists.write_text(self.lists.read_text().replace('CHECK_MEMORY = TRUE', 'CHECK_MEMORY = false'))
        with mock.patch.object(pcf_memory, 'own_memory', side_effect=AssertionError):
            code, said = self.start('INVENTED', '6320')
        self.assertEqual((code, [self.told(game, 'INVENTED') for game in (PB, OZ)], self.in_the_report('report.txt', 'INVENTED')),
                         (0, its, text), said)
        self.assertNotIn('Memory', said)

    def test_stopped_with_ctrl_c_it_goes_on_from_the_last_whole_draw(self):
        self.assertEqual(self.start('INVENTED', '6320')[0], 0)
        its = self.told(PB, 'INVENTED')
        shutil.rmtree(self.experiments)
        write, written = pcf_database.Book.write, []

        def stopped_at_the_third(book, run, draw, rows):
            if len(written) == 2:
                raise KeyboardInterrupt
            written.append(draw)
            write(book, run, draw, rows)
        with mock.patch.object(pcf_database.Book, 'write', stopped_at_the_third):
            code, said = self.start('INVENTED', '6320')
        self.assertEqual((code, written), (2, [1595, 1596]))
        self.assertIn('STOPPED with Ctrl+C. Every draw that was finished stays.', said)
        code, said = self.start('INVENTED', '6320')
        self.assertEqual((code, self.told(PB, 'INVENTED')), (0, its), said)
        self.assertIn('an earlier run was not finished; draws to forecast: 4', said)
        self.assertEqual(len(self.files('INVENTED')), 2)

    def test_a_fault_found_by_a_check_is_told_and_the_run_is_not_finished(self):
        with mock.patch.object(pcf_database.Book, 'faults', lambda book, lists: [(1, 'sevens', 'every ticket has seven numbers', [(7,)])]):
            code, said = self.start('INVENTED', '6320')
        self.assertEqual(code, 2)
        self.assertIn('POWERBALL: CHECK sevens, run 1: NOT SO: every ticket has seven numbers. At fault, the first of them: [(7,)]', said)
        self.assertIn('The run is not finished, and no page is made', ' '.join(said.split()))
        self.assertIn('an earlier run was not finished', self.start('INVENTED', '6320')[1])

    def test_real_draws_are_gone_on_with_and_a_draw_put_right_begins_a_file_beside_the_old(self):
        source = {game: pcf_source.invented(game, 6321) for game in (PB, OZ)}
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            self.assertEqual(self.start('REAL')[0], 0)
            first = self.files()
            self.assertEqual([re.sub(r'\d{8}_\d{9}', '<stamp>', name) for name in first],
                             ['R062A_SINGLE_OZLOTTO_<stamp>.sqlite', 'R062A_SINGLE_POWERBALL_<stamp>.sqlite'])
            source[PB] = changed(source[PB], 1400)
            code, said = self.start('REAL')
            self.assertEqual((code, len(self.files())), (0, 3), said)
            self.assertIn('is left as it is: draw 1400 has been put right since, and it shapes the forecasts after it. A new database is '
                          'begun beside it.', said)
            self.assertIn('OZLOTTO: nothing new.', said)
            self.assertIn('Nothing new', self.start('REAL')[1])

    def test_fresh_makes_a_file_with_a_seed_of_its_own_at_each_start(self):
        source = {game: pcf_source.invented(game, 6321) for game in (PB, OZ)}
        self.ask({}, [OZ])
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            self.assertEqual([self.start('FRESH')[0] for _ in range(2)], [0, 0])
        names = self.files()
        self.assertEqual([re.sub(r'\d{8}_\d{9}', '<stamp>', name) for name in names], ['R062A_SINGLE_FRESH_OZLOTTO_<stamp>.sqlite'] * 2)
        pulses = set()
        for name in names:
            with contextlib.closing(sqlite3.connect(self.experiments / 'R_062_PCF' / 'R062A' / name)) as base:
                (number, _, pulse), = base.execute('SELECT * FROM seed').fetchall()
                self.assertEqual((number, base.execute('SELECT exp_seeds FROM experiment').fetchone()), (rules.FRESH_SEED, ('FRESH',)))
                self.assertRegex(pulse, r'^[0-9A-F]{128}$')
                pulses.add(pulse)
        self.assertEqual(len(pulses), 2)
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            with mock.patch.object(pcf_database.Book, 'finish', side_effect=KeyboardInterrupt):
                self.assertEqual(self.start('FRESH')[0], 2)
            code, said = self.start('FRESH')
            self.assertEqual((code, len(self.files())), (0, 3))                             # no fourth: the third is finished
            self.assertIn('OZLOTTO: the last fresh start was not finished. It is gone on with, with the seed it has.', said)

    def test_a_report_that_cannot_be_written_leaves_the_run_open_and_the_next_start_makes_it(self):
        with mock.patch.object(zipfile.ZipFile, 'writestr', side_effect=OSError('the disk is full')):
            code, said = self.start('INVENTED', '6320')
        self.assertEqual((code, self.files('INVENTED', 'REPORTS')), (2, []))
        self.assertIn('NOT DONE: the disk is full.', said)
        code, said = self.start('INVENTED', '6320')
        self.assertEqual((code, len(self.files('INVENTED', 'REPORTS'))), (0, 1), said)
        self.assertIn('POWERBALL: an earlier run was not finished.', said)
        self.assertNotIn('Completed=', said)                                                # nothing is forecast again
        self.assertIn('Nothing new', self.start('INVENTED', '6320')[1])

    def test_a_new_draw_in_one_game_alone_still_gives_a_report_of_both(self):
        source = {game: pcf_source.invented(game, 6321) for game in (PB, OZ)}
        whole, source[PB] = source[PB], through(source[PB], source[PB].last - 1)
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            self.assertEqual(self.start('REAL')[0], 0)
            source[PB] = whole
            code, said = self.start('REAL')
        self.assertEqual(code, 0)
        self.assertIn('OZLOTTO: nothing new.', said)
        text = self.in_the_report('report.txt')
        self.assertIn('POWERBALL: the 3 test draws', text)
        self.assertIn('OZLOTTO: the 3 test draws'.replace('OZLOTTO', 'OZ LOTTO'), text)
        self.assertRegex(self.files('REPORTS')[-1], '_d1599_d1716_')

    def test_report_makes_it_again_and_needs_neither_the_results_nor_the_c_file(self):
        source = {game: pcf_source.invented(game, 6321) for game in (PB, OZ)}
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            self.assertEqual(self.start('REAL')[0], 0)
        folder, files = self.experiments / 'R_062_PCF' / 'R062A', self.files()
        kept, first = [(folder / name).read_bytes() for name in files], self.in_the_report('report.txt')
        for name in files:                                                                  # as real ones, which these stand for
            with contextlib.closing(sqlite3.connect(folder / name)) as base:
                base.execute("UPDATE experiment SET exp_kind = 'REAL'")
                base.commit()
        real = [(folder / name).read_bytes() for name in files]
        self.ask({}, [OZ, PB])
        with mock.patch.object(pcf_flight, 'FILE', self.root / 'no.dll'), mock.patch.object(pcf_source, 'real', None):
            code, said = self.start('REPORT')
            self.assertEqual((code, len(self.files('REPORTS'))), (0, 2), said)
            self.assertIn('OZLOTTO: ', said)
            again = self.in_the_report('report.txt')
            self.assertNotIn('INVENTED', again)
            lines = [sorted(line for line in text.split('\r\n') if line and 'INVENTED' not in line) for text in (first, again)]
            self.assertEqual(*lines)
            for file in (files[0], str(folder / files[0])):
                code, said = self.start('report', file)
                self.assertEqual(code, 0, said)
                self.assertIn(f'{folder / files[0]}, REAL draws, the five seeds.', said)
                self.assertNotIn('POWERBALL: the 3', self.in_the_report('report.txt'))
        self.assertEqual([(folder / name).read_bytes() for name in files], real)            # it reads and no more
        self.assertNotEqual(real, kept)

    def test_report_refuses_what_is_not_there_not_finished_or_not_what_its_name_says(self):
        code, said = self.start('REPORT')
        self.assertEqual(code, 2)
        self.assertIn('There is no real database of POWERBALL', said)
        self.assertIn('There is no file nowhere.sqlite', self.start('REPORT', 'nowhere.sqlite')[1])
        source = {game: pcf_source.invented(game, 6321) for game in (PB, OZ)}
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]), \
                mock.patch.object(pcf_database.Book, 'finish', side_effect=KeyboardInterrupt):
            self.assertEqual(self.start('REAL')[0], 2)
        file, = [name for name in self.files() if PB in name]
        said = ' '.join(self.start('REPORT')[1].split())
        self.assertIn('is a database of R062A, POWERBALL, INVENTED, FIVE, and by its name it would be of R062A, POWERBALL, REAL', said)
        said = ' '.join(self.start('REPORT', file)[1].split())
        self.assertIn('has a run that was not finished, so there is nothing sound to report yet.', said)
        self.assertEqual(len(self.files('REPORTS')), 1)

    def test_a_file_under_another_ones_name_is_refused_before_anything_is_written_in_it(self):
        source = {game: pcf_source.invented(game, 6321) for game in (PB, OZ)}
        self.ask({}, [OZ])
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            self.assertEqual(self.start('FRESH')[0], 0)
            folder = self.experiments / 'R_062_PCF' / 'R062A'
            file, = folder.glob('*.sqlite')
            for name, words in ((file.name.replace('FRESH_', ''), 'FRESH, and by its name it would be of R062A, OZLOTTO, INVENTED, FIVE'),
                                (file.name.replace('OZLOTTO', PB), 'R062A, OZLOTTO, INVENTED, FRESH, and by its name it would be of')):
                file = file.rename(folder / name)
                kept = file.read_bytes()
                self.ask({}, [PB if PB in name else OZ])
                code, said = self.start('FRESH' if 'FRESH' in name else 'REAL')
                self.assertEqual((code, self.files(), file.read_bytes()), (2, [name], kept), said)
                self.assertIn(words, ' '.join(said.split()))
                file = file.rename(folder / f'R062A_SINGLE_FRESH_OZLOTTO_{name[-23:]}')

    def test_scores_made_again_are_counted_in_what_it_says(self):
        source = {OZ: pcf_source.invented(OZ, 6321)}
        self.ask({}, [OZ])
        with mock.patch.object(pcf_source, 'real', lambda game, tree: source[game]):
            self.assertEqual(self.start('REAL')[0], 0)
            free = [one for one in range(1, 48) if one - 1 not in source[OZ].history[rules.MAIN][1713 - source[OZ].first]]
            source[OZ] = changed(source[OZ], 1713, extra=free[:3])
            code, said = self.start('REAL')
        self.assertEqual(code, 0)
        self.assertIn('OZLOTTO: 115 tickets scored, 115 of them again. Now its work is checked.', said)     # 58 recipes, LAST without WORST


class Refusals(TreeCase):

    def refused(self, words: str, *command) -> None:
        """Hold that a start ends with 2 and these words, and that no database is there."""
        code, said = self.start(*command or ('INVENTED', '6320'))
        self.assertEqual(code, 2)
        self.assertIn(words, ' '.join(said.split()))
        self.assertEqual(self.files() + self.files('INVENTED'), [])

    def test_words_that_are_no_command_are_refused_with_the_usage(self):
        for command in ((), ('',), ('BOTH',), ('REAL', '1'), ('REPORT', 'a', 'b'), ('INVENTED',), ('INVENTED', '0'),
                        ('INVENTED', 'x'), ('INVENTED', '1', '2')):
            self.refused('is not a command. Usage: PCF_A.bat REAL | REPORT [a database] | INVENTED a number from 1, for '
                         'example INVENTED 6202 | FRESH',
                         *command or ('',))

    def test_a_list_says_what_it_may_hold(self):
        kept = self.lists.read_text()
        for name, value, words in (
                ('CIRCLE', 'small_radius', '[A_SINGLE_PREDICTION] CIRCLE: "small_radius" is not a value it can have. It can have: '
                                           'small_radius_unweighted, '),
                ('RADIUS_SHARE', '20, 101', '[A_SINGLE_PREDICTION] RADIUS_SHARE: "101" is not a value it can have. It can have: whole '
                                            'numbers from 1 to 100'),
                ('RADIUS_SHARE', '0', '"0" is not a value'),
                ('SEED', '1, 2, 6', '[A_SINGLE_PREDICTION] SEED: "6" is not a value it can have. It can have: 1, 2, 3, 4, 5.'),
                ('SEED', '1, 2, 1', '[A_SINGLE_PREDICTION] SEED: "1" stands there twice. Take one out.'),
                ('GAME', '', '[A_SINGLE_PREDICTION] GAME: "" is not a value'),
                ('BEST_ENTRIES', 'ten', '[REPORT] BEST_ENTRIES: "ten" is not a whole number from 1.'),
                ('CHECK_MEMORY', 'maybe', '[DIAGNOSTICS] CHECK_MEMORY: "MAYBE" is not a value it can have. It can have: TRUE, FALSE.')):
            self.lists.write_text(re.sub(rf'(?m)^{name} = .*$', f'{name} = {value}', kept))
            self.refused(words)
        self.lists.write_text(re.sub(r'(?m)^CIRCLE = .*$', '', kept))
        self.refused('[A_SINGLE_PREDICTION] CIRCLE: this line is missing.')
        self.lists.write_text(kept.replace('[REPORT]', 'COLOUR = blue\n[REPORT]'))
        self.refused('[A_SINGLE_PREDICTION] COLOUR: PCF knows no such name.')
        self.lists.write_text(kept + '\n[AA]\nCIRCLE = small_radius_weighted\n')
        self.refused('[AA]: PCF knows no such part. Its parts are [A_SINGLE_PREDICTION], [REPORT], [DIAGNOSTICS]. Put its name right, or '
                     'take it out with its lines.')
        self.lists.write_text(kept.split('[DIAGNOSTICS]')[0])
        self.refused('[DIAGNOSTICS] CHECK_MEMORY: this line is missing.')
        self.lists.write_text(kept.replace('[REPORT]', '[REPORT'))
        self.refused('cannot be read')

    def test_every_value_with_three_shares_is_the_whole_grid_and_the_trees_own_lists_can_be_read(self):
        every = {loop: list(pcf_run.WORDS[loop]) for loop in rules.LOOPS}
        self.assertEqual(len(pcf_database.asked_for({**every, rules.SHARE: [20, 60, 100]})), 1380 + 2)
        games, lists, *_ = pcf_run.read_lists(pcf_fixtures.REPOSITORY_ROOT / 'DB' / 'PCF' / 'PCF_LISTS.ini')     # he may have changed them
        self.assertTrue(games and set(lists) == set(rules.LOOPS) and len(pcf_database.asked_for(lists)) > 2)

    def test_without_an_experiments_folder_it_says_what_to_write(self):
        self.settings(experiments=False)
        self.refused('experiment_db_root: this setting is missing')

    def test_another_pcs_random_numbers_or_c_file_stop_it_before_anything_is_written(self):
        with mock.patch.object(rules, 'EXAMPLE_TIE_ORDER', (1, 2, 3)):
            self.refused('The order that settles ties begins here with')
        with mock.patch.object(pcf_flight, 'FILE', self.root / 'pcf_flight.dll'):
            self.refused('pcf_flight.dll, and it is not there')


class RealDraws(DatabaseCase):
    """The reading of a results database, on an invented one in an invented tree."""

    def filled(self, game: str, last: int, more: dict = None) -> Path:
        """An invented results database through a draw. more: {draw: its main numbers, if they are to be others}."""
        path, source = small_database(self.db, game, last), pcf_source.invented(game, 6322)
        with contextlib.closing(sqlite3.connect(path)) as base:
            for at, draw in enumerate(range(source.first, last + 1)):
                mains = (more or {}).get(draw) or [one + 1 for one in source.history[rules.MAIN][at]]
                rows = [('MAIN', order, 0, 0, 'MAIN', one) for order, one in enumerate(mains, 1)]
                rows += [('SUPPLEMENTARY', order, 1, 0, 'MAIN', one) for order, one in enumerate(source.extra[at], 1)]
                if game == PB:
                    rows.append(('POWERBALL', 1, 0, 1, 'POWERBALL', source.history['POWERBALL'][at][0] + 1))
                base.executemany('INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, '
                                 'dnm_is_powerball, dnm_bar_id, dnm_number) VALUES (?,?,?,?,?,?,?)',
                                 [(draw, *row) for row in rows])
            base.commit()
        return path

    def read(self, game: str, last: int, digest: str = 'a' * 64, mains: dict = None) -> pcf_source.Source:
        """What real() gives when the tree's accepted results, the same invented ones, end at a draw and have a SHA-256.
        mains: {draw: main numbers} that the results have otherwise."""
        source, lines = pcf_source.invented(game, 6322), [','.join(header_for(game))]
        for at, draw in enumerate(range(source.first, min(last, source.last) + 1)):
            more = [one + 1 for one in source.history['POWERBALL'][at]] if game == PB else source.extra[at]
            seven = (mains or {}).get(draw) or [one + 1 for one in source.history[rules.MAIN][at]]
            lines.append(','.join(map(str, (draw, 'an invented day', *seven, *more))))
        accepted = ResultsOnFile(game, '\n'.join(lines).encode('ascii'), digest, source.first, last, 2)
        with mock.patch.object(pcf_source, 'results_on_file', return_value=accepted):
            return pcf_source.real(game, self.made)

    def test_every_draw_is_read_in_the_order_it_came_out_and_the_file_is_not_changed(self):
        for game in (PB, OZ):
            last = pcf_source.MARKED[game][1] + 2
            path, wanted = self.filled(game, last), pcf_source.invented(game, 6322)
            kept, its = path.read_bytes(), self.read(game, last)
            self.assertEqual((its.history, its.extra, its.first, its.last, its.kind),
                             (wanted.history, wanted.extra, wanted.first, last, 'REAL'))
            self.assertEqual((its.words, path.read_bytes()), (f'{path.name} (accepted results, version 2)', kept))
            self.assertEqual(its.sha256, wanted.sha256)

    def test_a_database_that_is_behind_or_built_from_other_results_is_refused_and_db_build_is_named(self):
        last = pcf_source.MARKED[OZ][1] + 1
        self.filled(OZ, last)
        with self.assertRaisesRegex(rules.Stopped, rf'results go to draw {last + 1}, .* only to {last}. Run DB_BUILD.bat OZLOTTO'):
            self.read(OZ, last + 1)
        with self.assertRaisesRegex(rules.Stopped, 'was built from other results than this tree accepts now'):
            self.read(OZ, last, 'b' * 64)

    def test_a_draw_that_is_missing_or_was_changed_after_the_build_is_refused_by_its_number_with_what_each_has(self):
        main = 'dnm_drw_number = 1550 AND dnm_role = \'MAIN\''
        for game, change, words in (
                (PB, 'DELETE FROM drawn_number WHERE dnm_drw_number = 1550', r'It has: nothing. The results: MAIN [\d ]+, POWERBALL \d+'),
                (PB, "UPDATE drawn_number SET dnm_number = dnm_number % 20 + 1 WHERE dnm_drw_number = 1550 AND dnm_role = 'POWERBALL'",
                 r'POWERBALL \d+\. The results: '),
                (PB, f'CREATE TEMP TABLE two AS SELECT * FROM drawn_number WHERE {main} AND dnm_drawn_order < 3; '             # two places
                     f'DELETE FROM drawn_number WHERE {main} AND dnm_drawn_order < 3; UPDATE two SET dnm_drawn_order = 3 - '     # changed
                     'dnm_drawn_order; INSERT INTO drawn_number SELECT * FROM two', 'MAIN'),                                     # about
                (PB, f"DELETE FROM drawn_number WHERE {main} AND dnm_drawn_order = 7", 'MAIN'),
                (OZ, "UPDATE drawn_number SET dnm_number = (SELECT MIN(value) FROM json_each('[1,2,3,4,5,6,7,8,9,10,11]') WHERE value NOT "
                     "IN (SELECT dnm_number FROM drawn_number WHERE dnm_drw_number = 1550)) WHERE dnm_drw_number = 1550 AND dnm_role = "
                     "'SUPPLEMENTARY' AND dnm_drawn_order = 1", 'SUPPLEMENTARY')):
            last = pcf_source.MARKED[game][1]
            path = self.filled(game, last)
            self.read(game, last)
            with contextlib.closing(sqlite3.connect(path)) as base:
                base.execute('CREATE TABLE my_own_research (anything)')                     # his own table is no matter
                base.commit()
                self.read(game, last)
                base.executescript(change)
            kept = path.read_bytes()
            with self.assertRaisesRegex(rules.Stopped, rf'draw 1550 of {game} is not there as this tree\'s accepted results have it.*'
                                                       rf'{words}.*Run DB_BUILD.bat {game}'):
                self.read(game, last)
            self.assertEqual(path.read_bytes(), kept)
            path.unlink()

    def test_a_draw_that_cannot_be_is_refused_also_where_the_results_themselves_have_it(self):
        last = pcf_source.MARKED[PB][1]
        seven = {1500: [1, 2, 3, 4, 5, 6, 36]}                                              # there is no 36
        self.filled(PB, last, more=seven)
        with self.assertRaisesRegex(rules.Stopped, 'draw 1500 of POWERBALL cannot be: it has the numbers'):
            self.read(PB, last, mains=seven)
        twice = [(draw, 'MAIN', one) for draw in (1144, 1145) for one in (1, 2, 3, 4, 5, 6, 6)]
        with self.assertRaisesRegex(rules.Stopped, 'draw 1144 of POWERBALL cannot be'):
            pcf_source.from_rows(PB, 'some words', 1144, 1145, twice)

    def test_without_the_200_test_draws_or_without_any_database_it_says_what_to_do(self):
        last = pcf_source.MARKED[PB][1] - 1
        path = self.filled(PB, last)
        with self.assertRaisesRegex(rules.Stopped, f'its last draw is {last}, and the 200 test draws of POWERBALL end at {last + 1}'):
            self.read(PB, last)
        path.unlink()
        self.path.unlink()
        with self.assertRaisesRegex(rules.Stopped, 'there is no database of POWERBALL .* DB_BUILD.bat POWERBALL builds one'):
            self.read(PB, last)

    def test_the_fingerprint_changes_with_every_part_of_a_draw(self):
        source, free = pcf_source.invented(OZ, 6322), pcf_source.invented(PB, 6322)
        others = {changed(source, 1600).sha256, changed(source, 1600, extra=[1, 2, 3]).sha256, source.sha256, free.sha256,
                  changed(free, 1500, rules.POWERBALL_BARREL).sha256, changed(free, 1500).sha256}
        self.assertEqual(len(others), 6)
        self.assertEqual(source.lines[0].split(':')[0], str(av_games.GAMES[OZ].first))


if __name__ == '__main__':
    unittest.main()
