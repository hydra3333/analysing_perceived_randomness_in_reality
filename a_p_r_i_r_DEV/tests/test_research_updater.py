"""Tests of the results updater and of the research job's use of it. No test reaches a website: every update here
reads invented pages, and the class that starts a real browser is replaced by one that refuses.

Each test is named for the rule it proves and plants the fault that rule must catch.
(The simple scheme v0.2 sections 8 and 5 step 3; the owner's four points of decision log entry 356; and RAT-157,
doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md, sections 2 and 6: the state of
a game, the catch-up, the first fill, the three checks of coverage, the ledger check, the interruptions.)
"""
import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]

import research_command
import research_fixtures as fx
import updater_fixtures as ufx
from infrastructure.shared import tree_lock
from research import code_identity, research_job, science_identity
from research.reader import ResultsRefused, results_on_file

# The updater under test, loaded from its file with its real fetcher replaced by one that refuses.
updater = ufx.load(ufx.NEW_FILE, 'updater_under_test')
TODAY, HELD = ufx.TODAY, ufx.HELD
# The last draw dated on or before TODAY in each game, by the weekly rule: what an update on TODAY brings a tree to
# (Powerball 1600, Oz Lotto 1718).
LATEST = {game: max(n for n in range(era.first_draw, era.first_draw + 600) if updater.derived_date(game, n) <= TODAY)
          for game, era in updater.ERAS.items()}


def update(tree: Path, games=('POWERBALL', 'OZLOTTO'), months_back: int = 5, plant=None, pause: float = 2.0):
    """Run the updater's update in a tree on invented pages. Returns the exit code; a refusal is raised."""
    with contextlib.redirect_stdout(io.StringIO()):
        return updater.cmd_update(tree, list(games), months_back, 'chrome', pause,
                                  fetcher_factory=lambda: ufx.InventedPages(updater, plant), today=TODAY)


def watched_update(tree: Path, games=('POWERBALL', 'OZLOTTO'), plant=None, plant_games=None, today=TODAY,
                   months_back: int = 5) -> tuple:
    """Run the updater's update in a tree on invented pages, keeping what it printed and what it asked for.

    plant, plant_games: what is wrong with the pages, and for which games (ufx.InventedPages).
    Returns (how it ended, the lines it printed, the searches it asked for): how it ended is 0, or the refusal
    it raised (an updater.Refused, Stop or VerifyFail, or the planted fault of a test); the searches are
    (game, first date, last date)."""
    pages, printed = ufx.InventedPages(updater, plant, plant_games), io.StringIO()
    with contextlib.redirect_stdout(printed), mock.patch.object(updater, 'utc_stamp', a_new_stamp):
        try:
            ended = updater.cmd_update(tree, list(games), months_back, 'chrome', 2.0,
                                       fetcher_factory=lambda: pages, today=today)
        except (updater.Refused, updater.Stop, updater.VerifyFail, OSError) as refusal:
            ended = refusal
    return ended, printed.getvalue().splitlines(), pages.asked


# The time stamps of the grabs and backups the watched updates make: one a second from this moment, so that two
# updates of one tree made within the same second of a test never ask for the same file name (the owner's own
# runs are minutes apart).
STAMPS_SO_FAR = []


def a_new_stamp() -> str:
    """A time stamp no earlier watched update was given, in the form of the updater's own, for example
    '20270120_000007Z'."""
    STAMPS_SO_FAR.append(len(STAMPS_SO_FAR))
    return f'{TODAY:%Y%m%d}_{STAMPS_SO_FAR[-1]:06d}Z'


def everything_in(tree: Path) -> dict:
    """Every file and folder under a tree: {path from the tree: the file's bytes, or None for a folder}."""
    return {path.relative_to(tree).as_posix(): (path.read_bytes() if path.is_file() else None)
            for path in sorted(tree.rglob('*'))}


def expected_bytes(game: str, last: int) -> bytes:
    """The bytes a results file must have when it holds the invented draws of a game through `last`."""
    return updater.to_csv_bytes(game, ufx.invented_draws(updater, game, last))


class WithATree(unittest.TestCase):
    """A temporary tree that holds nothing but invented results: no owner record, no seal, nothing of Mode H."""

    def setUp(self):
        """Make the tree: both games' results files and ledgers, written by the updater's own functions."""
        self._temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self._temporary.cleanup)
        self.tree = ufx.make_tree(updater, Path(self._temporary.name).resolve(), HELD, frozen=False)

    def held(self, game: str) -> tuple:
        """(the results file's bytes, the ledger's lines) of a game in the tree."""
        store = updater.Store(self.tree, game)
        return store.master.read_bytes(), ufx.ledger_lines(store.ledger)


class TheRules(unittest.TestCase):
    """The pure rules: windows, dates, a draw's validity, the one official host."""

    def test_the_window_runs_from_the_first_of_an_earlier_month_to_today_and_is_searched_in_overlapping_parts(self):
        self.assertEqual(updater.month_window(date(2027, 3, 15), 5), (date(2026, 10, 1), date(2027, 3, 15)))
        self.assertEqual(updater.month_window(date(2027, 3, 15), 0), (date(2027, 3, 1), date(2027, 3, 15)))
        for bad in (-1, 61):
            with self.assertRaises(updater.Refused):
                updater.month_window(date(2027, 3, 15), bad)
        windows = updater.split_windows(date(2022, 1, 1), date(2027, 1, 10))
        self.assertTrue(windows[0][0] < date(2022, 1, 1) and windows[-1][1] == date(2027, 1, 10))
        self.assertTrue(all(later[0] < earlier[1] for earlier, later in zip(windows, windows[1:])), 'they overlap')
        for game in updater.ERAS:
            for a, b in windows:
                self.assertLess(len([n for n in range(updater.ERAS[game].first_draw, 3000)
                                     if a < updater.derived_date(game, n) < b]), 100, 'under the page\'s limit')

    def test_a_draw_is_checked_for_its_weekday_its_numbers_and_its_game(self):
        good = updater.Draw('POWERBALL', 1600, '2027-01-14', (1, 2, 3, 4, 5, 6, 7), (9,))
        self.assertEqual(updater.validate_draw(good), [])
        for bad in (updater.Draw('POWERBALL', 1600, '2027-01-15', good.main, good.secondary),       # a Friday
                    updater.Draw('POWERBALL', 1600, '2027-01-14', (1, 2, 3, 4, 5, 6, 6), good.secondary),
                    updater.Draw('POWERBALL', 1600, '2027-01-14', (1, 2, 3, 4, 5, 6, 36), good.secondary),
                    updater.Draw('POWERBALL', 1600, '2027-01-14', good.main, (21,)),
                    updater.Draw('POWERBALL', 1100, '2027-01-14', good.main, good.secondary),       # before the game's first
                    updater.Draw('OZLOTTO', 1717, '2027-01-12', (1, 2, 3, 4, 5, 6, 7), (7, 8, 9))):     # a supplementary repeats a main
            with self.assertRaises(updater.VerifyFail, msg=bad):
                updater.validate_draw(bad)
        self.assertEqual(len(updater.validate_draw(updater.Draw('POWERBALL', 1600, '2027-01-21', good.main, (9,)))), 1,
                         'a date off the weekly rule is a warning')

    def test_a_draw_of_any_date_is_an_ordinary_draw_there_is_no_quarantine(self):
        for game, number in (('POWERBALL', 1577), ('OZLOTTO', 1694), ('POWERBALL', 1700)):
            main, secondary = ufx.invented_draw(game, number)
            draw = updater.Draw(game, number, updater.derived_date(game, number).isoformat(), tuple(main), tuple(secondary))
            self.assertEqual(updater.validate_draw(draw), [], (game, number))
        source = ufx.NEW_FILE.read_text(encoding='ascii')
        code = source[source.index('from __future__'):]
        for word in ('quarantine', 'holdout', 'MODE_H', 'freeze', 'ACTIVE_SESSION', 'results/real', '"results"'):
            self.assertNotIn(word.lower(), code.lower(), f'the updater\'s code still names {word}')

    def test_only_https_on_exactly_the_official_host_passes_and_there_is_no_fallback(self):
        updater.check_final_url('https://www.lotterywest.wa.gov.au/results/powerball?fromDate=x')
        updater.check_final_url('HTTPS://WWW.LOTTERYWEST.WA.GOV.AU/results')
        for bad in ('http://www.lotterywest.wa.gov.au/results', 'https://oz.lotterywest.com/results',
                    'https://lotterywest.wa.gov.au/results', 'https://www.lotterywest.wa.gov.au.example.net/x',
                    'https://www.thelott.com/powerball/results', 'https://user@evil.example/www.lotterywest.wa.gov.au',
                    '', 'about:blank', 'data:text/html,x'):
            with self.assertRaises(updater.Refused, msg=bad):
                updater.check_final_url(bad)
        with self.assertRaisesRegex(updater.Refused, r'oz\.lotterywest\.com.*no fallback'):
            updater.check_final_url('https://oz.lotterywest.com/results')
        for game in updater.ERAS:
            updater.check_final_url(updater.gov_url(game, date(2026, 1, 1), date(2026, 1, 31)))

    def test_no_test_can_start_a_real_browser(self):
        with self.assertRaisesRegex(RuntimeError, 'never starts a browser'):
            updater.BrowserFetcher('chrome', 2.0)

    @unittest.skipUnless(importlib.util.find_spec('selenium'), 'selenium is not in this environment')
    def test_a_page_that_is_somewhere_else_once_it_has_loaded_is_refused_before_anything_is_parsed(self):
        # The real fetcher's own fetch, driven by a stand-in for the browser: its __init__, which starts the
        # browser, is never run, so nothing is started and nothing is requested.
        spec = importlib.util.spec_from_file_location('updater_with_its_fetcher', ufx.NEW_FILE)
        real = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = real
        spec.loader.exec_module(real)
        a, b = date(2026, 12, 1), date(2027, 1, 20)

        class Body:
            """The page's body: the text of an invented results page."""
            text = ufx.page_text(real, 'POWERBALL', a, b)

        class Browser:
            """A stand-in for the browser: it loads nothing, and says where it is each time it is asked."""
            title = 'Results'

            def __init__(self, places):
                """places: what current_url gives, one for each time it is read."""
                self.places, self.loaded = list(places), []

            def get(self, url):
                """Note the address asked for."""
                self.loaded.append(url)

            @property
            def current_url(self):
                """Where the browser is now."""
                return self.places.pop(0)

            def find_element(self, by, value):
                """The page's body."""
                return Body

        official = real.gov_url('POWERBALL', a, b)
        for places, refused in (((official, official), False), ((official, 'https://www.example.net/results'), True),
                                (('https://www.example.net/results', official), True)):
            fetcher = object.__new__(real.BrowserFetcher)
            fetcher.driver, fetcher.pause, fetcher.last, fetcher.log = Browser(places), 2.0, 0.0, []
            with mock.patch.object(real, 'parse_gov', wraps=real.parse_gov) as parsed:
                if refused:
                    with self.assertRaisesRegex(real.Refused, 'www.example.net.*no fallback source'):
                        fetcher.fetch('POWERBALL', a, b)
                    self.assertFalse(parsed.called, 'nothing is parsed from a page that is not the official one')
                else:
                    draws = fetcher.fetch('POWERBALL', a, b)
                    self.assertEqual([draw.number for draw in draws], list(range(1594, 1601)))
            self.assertEqual(fetcher.driver.loaded, [official])


class AnUpdate(WithATree):
    """What an update writes, and what each fault leaves unchanged."""

    def test_new_draws_are_added_the_old_file_is_kept_and_one_ledger_line_says_what_was_done(self):
        self.assertEqual(update(self.tree), 0)
        for game in updater.ERAS:
            store = updater.Store(self.tree, game)
            draws, data, last = store.load_verified_master()
            self.assertEqual((draws[-1].number, last['action'], int(last['added_first']), int(last['added_last'])),
                             (LATEST[game], 'UPDATE', HELD[game] + 1, LATEST[game]), game)
            self.assertEqual((last['version'], last['tool_version'], last['tool_sha256']),
                             ('2', '0.4', updater.sha(ufx.NEW_FILE.read_bytes())))
            self.assertEqual(data, expected_bytes(game, LATEST[game]), 'the bytes follow from the draws alone')
            self.assertEqual((last['first_draw'], last['draw_count'], last['added_count'], last['master_sha256']),
                             (str(draws[0].number), str(len(draws)), str(LATEST[game] - HELD[game]),
                              updater.sha(data)))
            self.assertEqual(data.count(b'\r\n'), data.count(b'\n'), 'the results file is CRLF')
            backups = [path for path in store.backups.iterdir() if path.name.startswith(game + '_')]
            grabs = [path for path in store.grabs.iterdir() if path.name.startswith(game + '_')]
            self.assertEqual((len(backups), len(grabs)), (1, 1))
            self.assertEqual(updater.from_csv_bytes(game, backups[0].read_bytes())[-1].number, HELD[game])
            self.assertEqual(updater.sha(backups[0].read_bytes()), last['backup_sha256'])
            self.assertEqual(updater.sha(grabs[0].read_bytes()), last['grab_sha256'])
        self.assertFalse((self.tree / 'source_data' / '.results_master.lock').exists())
        self.assertEqual(sorted(path.name for path in self.tree.iterdir()), ['source_data'],
                         'the updater writes in its own tree\'s source_data and nowhere else')

    def test_with_nothing_new_the_results_file_is_untouched_and_the_ledger_says_no_change(self):
        ufx.make_tree(updater, self.tree / 'current', LATEST, frozen=False)
        before = updater.Store(self.tree / 'current', 'POWERBALL').master.read_bytes()
        self.assertEqual(update(self.tree / 'current', games=('POWERBALL',)), 0)
        store = updater.Store(self.tree / 'current', 'POWERBALL')
        self.assertEqual(store.master.read_bytes(), before)
        self.assertEqual([row['action'] for row in ufx.ledger_lines(store.ledger)], ['INIT', 'NO_CHANGE'])
        self.assertFalse(store.backups.exists())

    def test_each_fault_changes_neither_the_results_file_nor_the_ledger_and_says_why(self):
        for plant, games, refusal, said in (
                (('differs', 1585), ('POWERBALL',), updater.VerifyFail,
                 '1 held draw.s. disagree with the official history fetched now: draw 1585: held 1585,.*; fetched '
                 '1585,.*This is not proof that the official results changed. Nothing was replaced; the download is '
                 'kept as POWERBALL_grab_draws_.*Your choices'),
                (('skipped', 1595), ('POWERBALL',), updater.Stop, 'the grab has a gap in draw numbers; nothing written'),
                (('skipped', 1591), ('POWERBALL',), updater.Stop, 'the grab has a gap'),
                (('repeated', 1593), ('POWERBALL',), updater.Stop, 'draw 1593: main numbers invalid'),
                (('label', 1702), ('OZLOTTO',), updater.Stop, "draw 1702: 'Supplementary' not where expected"),
                (('label', 1592), ('POWERBALL',), updater.Stop, "draw 1592: 'Powerball:' not where expected"),
                # RAT-157 2.3: the anchor, the accepted draws in range, the top. Each of these pages passes the
                # gap check (what it shows runs upward by one) and every older check.
                (('skipped', range(1577, 1591)), ('POWERBALL',), updater.Stop,
                 'did not return draw 1590 .2026-11-05., the last accepted draw'),
                (('skipped', 1577), ('POWERBALL',), updater.Stop,
                 'did not return 1 accepted draw.s. dated in that range .draws 1577.'),
                (('skipped', (1577, 1578, 1579)), ('POWERBALL',), updater.Stop,
                 'did not return 3 accepted draw.s. dated in that range .draws 1577, 1578, 1579.'),
                (('skipped', 1600), ('POWERBALL',), updater.Stop,
                 'did not return draw.s. 1600, which the weekly rule dates before 2027-01-20'),
                (('skipped', (1717, 1718)), ('OZLOTTO',), updater.Stop,
                 'did not return draw.s. 1717, 1718, which the weekly rule dates before 2027-01-20')):
            game = games[0]
            before = self.held(game)
            with self.assertRaisesRegex(refusal, said, msg=plant):
                update(self.tree, games=games, plant=plant)
            self.assertEqual(self.held(game), before, plant)
            self.assertFalse(updater.Store(self.tree, game).backups.exists(), plant)
            self.assertFalse((self.tree / 'source_data' / '.results_master.lock').exists(), plant)

    def test_a_tree_far_behind_is_caught_up_in_one_run_however_far_back_its_last_draw_lies(self):
        # Powerball's draw 1200 is 92 months before TODAY: beyond the 60 that --months-back may ask for.
        behind = ufx.make_tree(updater, self.tree / 'behind', {'POWERBALL': 1200, 'OZLOTTO': 1650}, frozen=False)
        ended, printed, asked = watched_update(behind, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        last_day = updater.derived_date('POWERBALL', 1200)
        searches = updater.split_windows(last_day, TODAY)
        self.assertGreater(len(searches), 5)
        self.assertEqual(asked, [('POWERBALL', a, b) for a, b in searches], 'from the last accepted draw\'s date')
        self.assertIn(f'[MASTER] POWERBALL: CATCH-UP: the last accepted draw, 1200 ({last_day}), is before the usual '
                      f'window; fetching from it in {len(searches)} searches', printed)
        self.assertIn(f'[MASTER] POWERBALL: search 3 of {len(searches)}: {searches[2][0]} to {searches[2][1]}', printed)
        store = updater.Store(behind, 'POWERBALL')
        draws, data, last = store.load_verified_master()
        self.assertEqual(data, expected_bytes('POWERBALL', LATEST['POWERBALL']))
        self.assertEqual([row['action'] for row in ufx.ledger_lines(store.ledger)], ['INIT', 'UPDATE'])
        self.assertEqual((last['added_first'], last['added_last'], last['note']),
                         ('1201', str(LATEST['POWERBALL']), '1 overlapping draws matched; 0 date warnings'))
        # A fault in a later search, at a seam between two searches, or at the top changes nothing accepted.
        at_a_seam = next(number for number in range(1201, LATEST['POWERBALL'])
                         if any(later[0] <= updater.derived_date('POWERBALL', number) <= earlier[1]
                                for earlier, later in zip(searches, searches[1:])))
        for game, plant, said in (('POWERBALL', ('skipped', 1400), 'the grab has a gap in draw numbers'),
                                  ('POWERBALL', ('skipped', at_a_seam), 'the grab has a gap in draw numbers'),
                                  ('OZLOTTO', ('skipped', LATEST['OZLOTTO']), 'which the weekly rule dates before')):
            again = ufx.make_tree(updater, self.tree / f'again_{plant[1]}', {'POWERBALL': 1200, 'OZLOTTO': 1500},
                                  frozen=False)
            before = everything_in(again / 'source_data')
            ended, printed, asked = watched_update(again, games=(game,), plant=plant)
            self.assertIsInstance(ended, updater.Stop, plant)
            self.assertRegex(str(ended), said)
            after = everything_in(again / 'source_data')
            self.assertEqual({name: data for name, data in after.items() if not name.startswith('grabs')}, before,
                             'only a grab may have been added')

    def test_the_usual_update_asks_for_the_usual_window_in_one_search_and_says_so(self):
        ended, printed, asked = watched_update(self.tree)
        self.assertEqual(ended, 0, ended)
        self.assertEqual(asked, [('POWERBALL', date(2026, 7, 31), TODAY), ('OZLOTTO', date(2026, 7, 31), TODAY)])
        self.assertEqual(printed[:2], ['[MASTER] POWERBALL: UPDATE: fetching from 2026-08-01 in 1 search',
                                       '[MASTER] POWERBALL: search 1 of 1: 2026-07-31 to 2027-01-20'])
        self.assertEqual(printed[2], '[MASTER] POWERBALL: checked 14 overlapping draws (all matched), added 10 '
                                     '(1591..1600), warnings 0')
        self.assertLess(printed.index(printed[2]), printed.index('[MASTER] OZLOTTO: UPDATE: fetching from 2026-08-01 '
                                                                 'in 1 search'),
                        'each game\'s result is printed when that game is done, before the next game starts')
        # --months-back asks for more overlap; it is checked the same way.
        ended, printed, asked = watched_update(self.tree, games=('OZLOTTO',), months_back=30)
        self.assertEqual(ended, 0, ended)
        self.assertEqual(len(asked), 3)
        self.assertIn('[MASTER] OZLOTTO: UPDATE: fetching from 2024-07-01 in 3 searches', printed)

    def test_a_stop_in_the_second_game_leaves_the_first_games_update_standing_and_reported(self):
        before = self.held('OZLOTTO')
        ended, printed, asked = watched_update(self.tree, plant=('skipped', LATEST['OZLOTTO']), plant_games=('OZLOTTO',))
        self.assertIsInstance(ended, updater.Stop)
        self.assertIn('OZLOTTO', str(ended))
        self.assertIn('[MASTER] POWERBALL: checked 14 overlapping draws (all matched), added 10 (1591..1600), '
                      'warnings 0', printed, 'the first game\'s result was printed before the second failed')
        self.assertEqual(updater.Store(self.tree, 'POWERBALL').load_verified_master()[2]['action'], 'UPDATE')
        self.assertEqual(self.held('OZLOTTO'), before, 'only the failing game is unchanged')
        self.assertNotIn('rolled back', ' '.join(printed) + str(ended))

    def test_every_accepted_draw_in_the_dates_asked_for_must_come_back_by_its_recorded_date(self):
        # Draw 1576 is dated 2026-07-30 by the weekly rule, a day before the usual window opens. Recorded a week
        # late (a date off the weekly rule: a warning, by design) it lies inside the window and must be fetched
        # where the source shows it.
        tree = ufx.make_tree(updater, self.tree / 'late', {'POWERBALL': 1590}, frozen=False, a_week_late=1576)
        before = everything_in(tree / 'source_data')
        ended, printed, asked = watched_update(tree, games=('POWERBALL',))          # the pages show it on 30 July
        self.assertIsInstance(ended, updater.Stop)
        self.assertRegex(str(ended), 'did not return 1 accepted draw.s. dated in that range .draws 1576.')
        self.assertEqual({name: data for name, data in everything_in(tree / 'source_data').items()
                          if not name.startswith('grabs')}, before)
        ended, printed, asked = watched_update(tree, games=('POWERBALL',), plant=('redated', 1576))
        self.assertEqual(ended, 0, ended)
        self.assertIn('[MASTER] POWERBALL: checked 15 overlapping draws (all matched), added 10 (1591..1600), '
                      'warnings 0', printed)

    @unittest.skipUnless(importlib.util.find_spec('selenium'), 'selenium is not in this environment')
    def test_a_page_that_repeats_a_heading_cannot_hide_a_missing_accepted_draw(self):
        # The real fetcher waits until the page shows as many headings as draws are expected: a count. A page
        # that leaves out the earliest accepted draws and shows another draw twice passes that count. The check
        # by draw number does not let it pass. (The fetcher's own fetch is driven by a stand-in for the browser,
        # as in TheRules; nothing is started and nothing is requested.)
        spec = importlib.util.spec_from_file_location('updater_with_its_fetcher_again', ufx.NEW_FILE)
        real = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = real
        spec.loader.exec_module(real)

        class Browser:
            """A stand-in for the browser: wherever it is asked to go, it is at the official address and shows
            the invented page for the dates asked for, without draws 1577 and 1578 and with draw 1580 twice."""
            title, current_url = 'Results', None

            def get(self, url):
                """Note the address asked for."""
                self.current_url = url

            def find_element(self, by, value):
                """The page's body."""
                a, b = date(2026, 7, 31), TODAY
                text = ufx.page_text(real, 'POWERBALL', a, b, ('skipped', (1577, 1578)))
                twice = ufx.page_text(real, 'POWERBALL', real.derived_date('POWERBALL', 1580),
                                      real.derived_date('POWERBALL', 1580))
                return type('Body', (), {'text': text + '\n' + twice + '\n' + twice})

        fetcher = object.__new__(real.BrowserFetcher)
        fetcher.driver, fetcher.pause, fetcher.last, fetcher.log = Browser(), 2.0, 0.0, []
        fetcher.close = lambda: None
        store = real.Store(self.tree, 'POWERBALL')
        before = (store.master.read_bytes(), store.ledger.read_bytes())
        with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(real.time, 'sleep'):
            with self.assertRaisesRegex(real.Stop, 'did not return 2 accepted draw.s. dated in that range '
                                                   '.draws 1577, 1578.'):
                real.cmd_update(self.tree, ['POWERBALL'], 5, 'chrome', 2.0, fetcher_factory=lambda: fetcher,
                                today=TODAY)
        self.assertEqual((store.master.read_bytes(), store.ledger.read_bytes()), before)

    def test_a_draw_dated_today_is_never_required_and_a_last_draw_dated_after_today_is_refused(self):
        thursday = date(2027, 1, 21)                    # Powerball's draw 1601 is dated this day
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',), plant=('skipped', 1601),
                                               today=thursday)
        self.assertEqual(ended, 0, 'today\'s draw, not yet shown, is no fault')
        self.assertEqual(updater.Store(self.tree, 'POWERBALL').load_verified_master()[0][-1].number, 1600)
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',), today=thursday)
        self.assertEqual(ended, 0)
        self.assertEqual(updater.Store(self.tree, 'POWERBALL').load_verified_master()[0][-1].number, 1601)
        before = everything_in(self.tree)
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',), today=date(2027, 1, 14))
        self.assertIsInstance(ended, updater.Refused)
        self.assertRegex(str(ended), 'the last accepted draw, 1601, is dated 2027-01-21, which is after this PC\'s '
                                     'date, 2027-01-14')
        self.assertEqual((asked, everything_in(self.tree)), ([], before), 'nothing was fetched or changed')

    def test_a_repair_with_nothing_held_compares_with_the_newest_credible_earlier_accepted_file(self):
        # S2 v0.5 section 5, row 4: the warning names the newest credible earlier accepted results file kept,
        # which draws differ (none here), and which could not be compared; never a download.
        self.assertEqual(watched_update(self.tree, games=('POWERBALL',))[0], 0, 'an update keeps the held file')
        store = updater.Store(self.tree, 'POWERBALL')
        store.master.unlink()
        store.ledger.unlink()
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        warning = next(line for line in printed if 'RESULTS REPAIRED (W1)' in line)
        self.assertIn(f'POWERBALL_master_draws_1144-{HELD["POWERBALL"]}', warning)
        self.assertIn('none of the compared draws differs', warning)
        self.assertIn(f'draws {HELD["POWERBALL"] + 1}..{LATEST["POWERBALL"]} could not be compared', warning)
        self.assertIn(f'[MASTER] said again: WARNING: {warning.split("WARNING: ", 1)[1]}', printed)

    def test_five_earlier_accepted_files_and_the_newest_download_are_kept(self):
        # S2 v0.5 section 6 (REQ-07, RAT-162): the newest five earlier accepted results files of a game, and its
        # newest download; the older ones are removed once a line of the game is accepted, and said.
        store = updater.Store(self.tree, 'POWERBALL')
        store.backups.mkdir(parents=True, exist_ok=True)
        store.grabs.mkdir(parents=True, exist_ok=True)
        for day in range(1, 8):
            (store.backups / f'POWERBALL_master_draws_1144-1500_as_at_202601{day:02d}_000000Z.csv').write_bytes(b'x')
            (store.grabs / f'POWERBALL_grab_draws_1490-1500_as_at_202601{day:02d}_000000Z.csv').write_bytes(b'x')
        other_game = store.backups / 'OZLOTTO_master_draws_1474-1500_as_at_20260101_000000Z.csv'
        other_game.write_bytes(b'x')
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        kept = sorted(path.name for path in store.earlier_accepted_files())
        self.assertEqual(len(kept), updater.EARLIER_KEPT)
        self.assertNotIn('POWERBALL_master_draws_1144-1500_as_at_20260101_000000Z.csv', kept)
        self.assertEqual(len(store.downloads()), 1, 'the newest download alone')
        self.assertTrue(other_game.exists(), 'another game\'s files are never touched')
        self.assertTrue(any(line.startswith('[MASTER] removed an older download') for line in printed), printed)

    def test_only_the_updaters_own_files_by_their_whole_names_are_tidied_and_a_tidy_never_fails_an_update(self):
        # The reviewer's B1-B05: a name that only begins like one of the updater's, or that is not an ordinary
        # file, is left alone; a file that cannot be removed is said and left, and the update stands; a ledger
        # left half-written is tidied as a results file is.
        store = updater.Store(self.tree, 'POWERBALL')
        store.backups.mkdir(parents=True, exist_ok=True)
        store.grabs.mkdir(parents=True, exist_ok=True)
        not_ours = [store.dir / f'{store.master.name}.part-notes', store.grabs / 'POWERBALL_grab_draws_my_notes.csv',
                    store.backups / 'POWERBALL_master_draws_notes.csv']
        for path in not_ours:
            path.write_bytes(b'the owner\'s own\r\n')
        (store.backups / 'POWERBALL_master_draws_1144-1400_as_at_20250101_000000Z.csv').mkdir()
        ledger_leftover = store.dir / f'{store.ledger.name}.part-77'
        ledger_leftover.write_bytes(b'half\r\n')
        stuck = store.dir / f'{store.master.name}.part-78'
        stuck.write_bytes(b'half\r\n')
        real_unlink = Path.unlink

        def unlink(path, *arguments, **keywords):
            """The real unlink, except for one leftover, which another program holds open."""
            if path == stuck:
                raise PermissionError(13, 'held open by another program', str(path))
            return real_unlink(path, *arguments, **keywords)

        with mock.patch.object(Path, 'unlink', unlink):
            ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        self.assertEqual(ufx.ledger_lines(store.ledger)[-1]['action'], 'UPDATE', 'the update stands')
        for path in not_ours:
            self.assertEqual(path.read_bytes(), b'the owner\'s own\r\n', path.name)
        self.assertTrue((store.backups / 'POWERBALL_master_draws_1144-1400_as_at_20250101_000000Z.csv').is_dir())
        self.assertFalse(ledger_leftover.exists())
        self.assertTrue(stuck.exists())
        self.assertTrue(any('could not be removed' in line and stuck.name in line for line in printed), printed)

    def test_a_results_file_edited_outside_the_updater_is_compared_with_the_official_history(self):
        # Changed by the integrated design (S2 v0.5 row 3, RAT-163): the pair is not accepted, so the whole history
        # is fetched; the edited (still credible) file is compared draw by draw, and its difference STOPS.
        store = updater.Store(self.tree, 'OZLOTTO')
        draws = updater.from_csv_bytes('OZLOTTO', store.master.read_bytes())
        last = draws[-1]
        spare = [n for n in range(1, 48) if n not in last.main and n not in last.secondary]
        draws[-1] = updater.Draw(last.game, last.number, last.day, tuple(sorted(last.main[:6] + (spare[0],))),
                                 last.secondary)
        store.master.write_bytes(updater.to_csv_bytes('OZLOTTO', draws))
        edited = store.master.read_bytes()
        with self.assertRaisesRegex(updater.VerifyFail, f'disagree with the official history fetched now: draw '
                                                        f'{last.number}'):
            update(self.tree, games=('OZLOTTO',))
        self.assertEqual(store.master.read_bytes(), edited, 'nothing was replaced')
        self.assertEqual(len(store.downloads()), 1, 'the download is kept as evidence')

    def test_with_a_pair_the_folders_the_updater_names_are_still_checked_before_anything_is_fetched(self):
        # The build review's R157-C01. A tree that holds a results file and its ledger: the folders the updater
        # names (source_data, its backups and grabs, and the folders down to the game's research) must still be
        # real folders that can be listed, found out before the fetch and not when a write fails after it.
        research = self.tree / 'results' / 'research' / 'POWERBALL'
        (research / 'variants' / 'E_002' / 'A_V1').mkdir(parents=True)
        for folder in ('backups', 'grabs'):
            (self.tree / 'source_data' / folder).mkdir()
        before = everything_in(self.tree)
        real_lstat, real_listdir = os.lstat, os.listdir

        def refusing(real, unreadable):
            """The system's own function, but refusing one path as a drive or a permission would."""
            def asked(path, *others, **more):
                if Path(path) == unreadable:
                    raise PermissionError(13, 'Access is denied', str(path))
                return real(path, *others, **more)
            return asked

        for function, real, unreadable, said in (
                ('listdir', real_listdir, self.tree / 'source_data', 'cannot be listed .PermissionError'),
                ('listdir', real_listdir, self.tree / 'source_data' / 'backups', 'cannot be listed .PermissionError'),
                ('listdir', real_listdir, self.tree / 'source_data' / 'grabs', 'cannot be listed .PermissionError'),
                ('listdir', real_listdir, self.tree / 'results', 'cannot be listed .PermissionError'),
                ('listdir', real_listdir, self.tree / 'results' / 'research', 'cannot be listed .PermissionError'),
                ('listdir', real_listdir, research, 'cannot be listed .PermissionError'),
                ('lstat', real_lstat, self.tree / 'source_data' / 'grabs', 'cannot be examined .PermissionError'),
                ('lstat', real_lstat, research, 'cannot be examined .PermissionError')):
            with mock.patch.object(updater.os, function, refusing(real, unreadable)):
                ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, (function, unreadable))
            self.assertRegex(str(ended), said)
            self.assertIn(str(unreadable), str(ended))
            self.assertEqual((asked, everything_in(self.tree)), ([], before), 'nothing was fetched or written')
        # A file, or a name that stands for another place, where one of those folders must be. (That other
        # place is a temporary folder of its own: this class's tree is itself the temporary folder, so nothing
        # may be made beside it.)
        other_place = tempfile.TemporaryDirectory()
        self.addCleanup(other_place.cleanup)
        elsewhere = Path(other_place.name).resolve()
        for position, (name, link) in enumerate((('results/research/OZLOTTO', False), ('source_data/grabs', False),
                                                 ('results/research/OZLOTTO', True), ('source_data/grabs', True))):
            tree = ufx.make_tree(updater, self.tree / f'case_{position}', HELD, frozen=False)
            path = tree / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if not link:
                path.write_bytes(b'x')
            elif fx.make_folder_link(path, elsewhere) is None:
                continue                    # this machine allows no such link to be made; the plain cases stand
            kept = everything_in(tree)
            ended, printed, asked = watched_update(tree, games=('OZLOTTO',))
            self.assertIsInstance(ended, updater.VerifyFail, name)
            self.assertIn('symbolic link or a junction' if link else 'is a file where a folder', str(ended))
            self.assertIn(str(path), str(ended))
            self.assertEqual((asked, everything_in(tree)), ([], kept), name)
        # With a pair, nothing below the game's research folder is looked at: its science is not searched.
        with mock.patch.object(updater.os, 'listdir', refusing(real_listdir, research / 'variants')):
            self.assertEqual(watched_update(self.tree, games=('POWERBALL',))[0], 0)

    def test_a_grab_or_a_backup_is_never_written_over_and_the_updater_has_no_lock_of_its_own(self):
        self.assertFalse(hasattr(updater, 'Lock'), 'the tree\'s one lock, held by whoever starts an update, stands in '
                                                   'its place')
        path = self.tree / 'x.csv'
        updater.write_new(path, b'a')
        with self.assertRaises(FileExistsError):
            updater.write_new(path, b'b')

    def test_the_pause_between_pages_may_be_lengthened_but_never_shortened(self):
        with self.assertRaisesRegex(updater.Refused, '--pause must be at least 2.0'):
            update(self.tree, pause=1.9)


class AFirstFill(unittest.TestCase):
    """RAT-157 sections 2.1 and 2.4: a tree with no results and no sign of an earlier history is filled from the
    game's first draw; anything else is reported and nothing is rebuilt."""

    def setUp(self):
        """A temporary folder; each test makes its own tree in it (an empty folder is a tree with nothing)."""
        self._temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self._temporary.cleanup)
        self.tree = Path(self._temporary.name).resolve() / 'tree'
        self.tree.mkdir()

    def test_a_tree_with_no_results_is_filled_from_each_games_first_draw_as_version_1(self):
        ended, printed, asked = watched_update(self.tree)
        self.assertEqual(ended, 0, ended)
        for game, era in updater.ERAS.items():
            searches = updater.split_windows(era.first_date, TODAY)
            self.assertEqual([each for each in asked if each[0] == game], [(game, a, b) for a, b in searches])
            self.assertIn(f'[MASTER] {game}: FIRST FILL: this tree holds no results; fetching from draw '
                          f'{era.first_draw} ({era.first_date}) in {len(searches)} searches', printed)
            store = updater.Store(self.tree, game)
            draws, data, last = store.load_verified_master()
            self.assertEqual(data, expected_bytes(game, LATEST[game]))
            rows = ufx.ledger_lines(store.ledger)
            self.assertEqual(len(rows), 1)
            count = LATEST[game] - era.first_draw + 1
            self.assertEqual({key: rows[0][key] for key in ('version', 'action', 'master_sha256', 'first_draw',
                                                            'last_draw', 'draw_count', 'added_count', 'added_first',
                                                            'added_last', 'backup_file', 'backup_sha256',
                                                            'tool_version', 'tool_sha256')},
                             {'version': '1', 'action': 'INIT', 'master_sha256': updater.sha(data),
                              'first_draw': str(era.first_draw), 'last_draw': str(LATEST[game]),
                              'draw_count': str(count), 'added_count': str(count),
                              'added_first': str(era.first_draw), 'added_last': str(LATEST[game]),
                              'backup_file': '', 'backup_sha256': '', 'tool_version': '0.4',
                              'tool_sha256': updater.sha(ufx.NEW_FILE.read_bytes())}, 'no backup is invented')
            self.assertRegex(rows[0]['utc'], r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d')
            self.assertIn('first fill from the official source; no earlier results to compare', rows[0]['note'])
            grabs = [path for path in store.grabs.iterdir() if path.name.startswith(game + '_')]
            self.assertEqual([(path.name, updater.sha(path.read_bytes())) for path in grabs],
                             [(rows[0]['grab_file'], rows[0]['grab_sha256'])], 'exactly one grab')
            self.assertFalse(store.backups.exists())
            self.assertIn(f'[MASTER] {game}: FIRST FILL done: draws {era.first_draw}..{LATEST[game]} ({count} draws), '
                          f'no earlier results to compare, warnings 0', printed)
            self.assertIn(f'[MASTER]   results file SHA-256: {updater.sha(data)}', printed)
            self.assertEqual(store.ledger.read_bytes().count(b'\r\n'), 2, 'the header and one line, CRLF')
            on_file = results_on_file(self.tree, game)
            self.assertEqual((on_file.last_draw, on_file.version), (LATEST[game], 1), 'the engine\'s reader accepts it')
        self.assertEqual(sorted(path.name for path in self.tree.iterdir()), ['source_data'])
        # Run again: nothing new, and the ledger says so (an ordinary update of a filled tree).
        ended, printed, asked = watched_update(self.tree)
        self.assertEqual(ended, 0, ended)
        for game in updater.ERAS:
            self.assertEqual([row['action'] for row in ufx.ledger_lines(updater.Store(self.tree, game).ledger)],
                             ['INIT', 'NO_CHANGE'])

    def test_one_game_is_filled_while_the_other_is_updated(self):
        ufx.make_tree(updater, self.tree, {'OZLOTTO': HELD['OZLOTTO']}, frozen=False)
        ended, printed, asked = watched_update(self.tree)
        self.assertEqual(ended, 0, ended)
        self.assertEqual([ufx.ledger_lines(updater.Store(self.tree, game).ledger)[-1]['action'] for game in updater.ERAS],
                         ['INIT', 'UPDATE'])
        self.assertTrue(any(line.startswith('[MASTER] OZLOTTO: UPDATE: fetching from 2026-08-01') for line in printed))

    def test_empty_folders_and_a_grab_left_by_a_failed_fill_do_not_stand_in_the_way(self):
        for folder in ('results/research/POWERBALL/variants/E_002', 'results/research/POWERBALL/ov1',
                       'results/research/OZLOTTO/variants/E_002/A_V1', 'source_data/backups', 'source_data/grabs'):
            (self.tree / folder).mkdir(parents=True)
        (self.tree / 'results' / 'research' / 'INFRASTRUCTURE').write_bytes(b'the engine\'s fingerprint\r\n')
        (self.tree / 'source_data' / 'grabs' / 'POWERBALL_grab_draws_none_as_at_x.csv').write_bytes(b'kept\r\n')
        (self.tree / 'source_data' / 'backups' / 'OZLOTTO_master_draws_1474-1700_as_at_x.csv').write_bytes(b'x\r\n')
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, 'another game\'s backup, another game\'s method folder, the engine\'s fingerprint '
                                   'above the games and empty folders are no sign for this game')
        self.assertEqual(ufx.ledger_lines(updater.Store(self.tree, 'POWERBALL').ledger)[0]['action'], 'INIT')

    def test_each_trace_of_an_earlier_history_makes_a_repair_and_a_half_written_file_is_no_trace(self):
        # Changed by the integrated design (S2 v0.5 section 2, RAT-163): a trace of an earlier history no longer
        # refuses; the whole history is fetched again and accepted as a REPAIR, said as warning W1. A half-written
        # results file is no trace: an interrupted first fill is a first fill again, and the file is removed.
        for sign, is_folder in (('source_data/backups/POWERBALL_master_draws_1144-1590_as_at_x.csv', False),
                                ('results/research/POWERBALL/SCIENCE_IDENTITY.json', False),
                                ('results/research/POWERBALL/reports/next/next_draw_POWERBALL_d01591.txt', False),
                                ('results/research/POWERBALL/ov1/prevailing.jsonl', False),
                                ('results/research/POWERBALL/variants/E_002/RECUR_MEAN_ALL_V1', True)):
            tree = self.tree / f'tree_{sign.count("/")}_{len(sign)}'
            path = tree / sign
            path.parent.mkdir(parents=True)
            path.mkdir() if is_folder else path.write_bytes(b'left from before\r\n')
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertEqual(ended, 0, (sign, ended))
            store = updater.Store(tree, 'POWERBALL')
            self.assertEqual([row['action'] for row in ufx.ledger_lines(store.ledger)], ['REPAIR'], sign)
            warning = next(line for line in printed if 'RESULTS REPAIRED (W1)' in line)
            self.assertIn(str(path.relative_to(tree)), warning, 'the warning names what it found')
            self.assertIn('no earlier accepted results file', warning, 'a file that is not credible is never compared')
            self.assertEqual(store.master.read_bytes(), expected_bytes('POWERBALL', LATEST['POWERBALL']))
            self.assertTrue(path.exists(), 'the updater touches no research or report file')
        tree = self.tree / 'half_written'
        leftover = tree / 'source_data' / 'POWERBALL_results_master.csv.part-4242'
        leftover.parent.mkdir(parents=True)
        leftover.write_bytes(b'left from before\r\n')
        other_game = tree / 'source_data' / 'OZLOTTO_results_master.csv.part-4242'
        other_game.write_bytes(b'left from before\r\n')
        ended, printed, asked = watched_update(tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        self.assertEqual([row['action'] for row in ufx.ledger_lines(updater.Store(tree, 'POWERBALL').ledger)], ['INIT'])
        self.assertFalse(leftover.exists(), 'removed once a line of the game is accepted, and said')
        self.assertTrue(any('removed a file left half-written by an interrupted update' in line
                            for line in printed), printed)
        self.assertEqual(other_game.read_bytes(), b'left from before\r\n', 'another game\'s file is never touched')
        self.assertFalse(updater.Store(tree, 'OZLOTTO').master.exists(), 'nor is another game filled')

    def test_a_results_file_without_its_ledger_or_a_ledger_without_its_file_is_repaired(self):
        # Changed by the integrated design (S2 v0.5 rows 3 and 4, RAT-163): no longer reported and left alone.
        for kept, removed in (('master', 'ledger'), ('ledger', 'master')):
            tree = ufx.make_tree(updater, self.tree / kept, HELD, frozen=False)
            store = updater.Store(tree, 'POWERBALL')
            versions = [row['version'] for row in ufx.ledger_lines(store.ledger)]
            getattr(store, removed).unlink()
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertEqual(ended, 0, (kept, ended))
            self.assertTrue(asked, 'the whole history was fetched')
            self.assertLessEqual(asked[0][1], updater.ERAS['POWERBALL'].first_date, 'from the game\'s first draw')
            rows = ufx.ledger_lines(store.ledger)
            self.assertEqual(rows[-1]['action'], 'REPAIR')
            self.assertEqual(store.master.read_bytes(), expected_bytes('POWERBALL', LATEST['POWERBALL']))
            self.assertEqual(results_on_file(tree, 'POWERBALL').last_draw, LATEST['POWERBALL'])
            warning = next(line for line in printed if 'RESULTS REPAIRED (W1)' in line)
            if kept == 'master':
                self.assertEqual(rows[-1]['version'], '1', 'a missing ledger is created at version 1')
                self.assertIn(f'all {HELD["POWERBALL"] - 1143} of its draws agreed', warning)
                self.assertEqual(len(store.earlier_accepted_files()), 1, 'the held file is kept before it is replaced')
            else:
                self.assertEqual(rows[-1]['version'], str(int(versions[-1]) + 1), 'a sound ledger is continued')
                self.assertIn('no earlier accepted results file', warning)

    def test_a_ledger_that_cannot_be_read_stops_before_anything_is_fetched_or_written(self):
        # The reviewer's B1-B04: the files that are there are read before anything is decided; a ledger that
        # cannot be read (mocked permission fault), beside a missing results file, is a stop before the fetch.
        tree = ufx.make_tree(updater, self.tree / 'unreadable', HELD, frozen=False)
        store = updater.Store(tree, 'POWERBALL')
        store.master.unlink()
        ledger = store.ledger.read_bytes()
        real_read = Path.read_bytes

        def read_bytes(path):
            """The real read, except for the ledger, which cannot be reached."""
            if path == store.ledger:
                raise PermissionError(13, 'Permission denied', str(path))
            return real_read(path)

        with mock.patch.object(Path, 'read_bytes', read_bytes):
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
        self.assertIsInstance(ended, updater.VerifyFail)
        self.assertIn('cannot be read (PermissionError', str(ended))
        self.assertEqual(asked, [], 'nothing was fetched')
        self.assertFalse(store.master.exists(), 'nothing was written')
        self.assertEqual(store.ledger.read_bytes(), ledger)

    def test_a_held_file_that_agrees_but_is_not_in_the_standard_form_is_written_again_in_it(self):
        # The reviewer's B1-B04 and B1-B06: a held file whose draws all agree, one written with a leading zero
        # (credible to this program, not to the engine's reader), is kept as an earlier accepted file with its
        # digest in the ledger, and the standard bytes are put in place, so that the pair is accepted by both.
        tree = ufx.make_tree(updater, self.tree / 'zero', LATEST, frozen=False)
        store = updater.Store(tree, 'POWERBALL')
        store.ledger.unlink()
        odd = store.master.read_bytes().replace(b'\r\n1500,', b'\r\n01500,', 1)
        self.assertNotEqual(odd, store.master.read_bytes())
        store.master.write_bytes(odd)
        ended, printed, asked = watched_update(tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        self.assertEqual(store.master.read_bytes(), expected_bytes('POWERBALL', LATEST['POWERBALL']))
        last = ufx.ledger_lines(store.ledger)[-1]
        self.assertEqual(last['action'], 'REPAIR')
        backup = store.backups / last['backup_file']
        self.assertEqual(backup.read_bytes(), odd)
        self.assertEqual(last['backup_sha256'], updater.sha(odd))
        self.assertIn('written again in the standard form', last['note'])
        self.assertEqual(results_on_file(tree, 'POWERBALL').last_draw, LATEST['POWERBALL'])

    def test_a_repair_whose_trace_has_a_name_beyond_ascii_keeps_the_ledger_ascii(self):
        # The reviewer's B1-B06: what a repair found goes into the ledger's note as ASCII (a character beyond it
        # escaped), and is named from the tree, so that a folder's name never stops the ledger being written.
        tree = self.tree / 'tr\u00e9e'
        sign = tree / 'results' / 'research' / 'POWERBALL' / 'notes_\u00e9t\u00e9.txt'
        sign.parent.mkdir(parents=True)
        sign.write_bytes(b'left from before\r\n')
        ended, printed, asked = watched_update(tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        ledger = updater.Store(tree, 'POWERBALL').ledger.read_bytes()
        self.assertTrue(ledger.isascii(), ledger)
        self.assertIn(b'notes_\\xe9t\\xe9.txt', ledger)
        self.assertNotIn(str(tree).encode('ascii', 'backslashreplace'), ledger, 'named from the tree')
        self.assertIn('ledger was missing: it starts again at version 1, and its earlier lines are not available',
                      ufx.ledger_lines(updater.Store(tree, 'POWERBALL').ledger)[-1]['note'])
        self.assertTrue(sign.exists())

    def test_a_held_draw_that_differs_from_the_official_history_stops_the_repair(self):
        # S2 v0.5 section 4 step 2: a credible held file is compared draw by draw; a difference STOPS and nothing
        # is replaced (the conflict, section 5).
        tree = ufx.make_tree(updater, self.tree / 'edited', HELD, frozen=False)
        store = updater.Store(tree, 'POWERBALL')
        draws = updater.from_csv_bytes('POWERBALL', store.master.read_bytes())
        last = draws[-1]
        other = tuple(sorted(set(range(1, 36)) - set(last.main)))[:7]
        draws[-1] = updater.Draw(last.game, last.number, last.day, other, last.secondary)
        store.master.write_bytes(updater.to_csv_bytes('POWERBALL', draws))
        before = (store.master.read_bytes(), store.ledger.read_bytes())
        ended, printed, asked = watched_update(tree, games=('POWERBALL',))
        self.assertIsInstance(ended, updater.VerifyFail)
        self.assertIn(f'1 held draw(s) disagree with the official history fetched now: draw {last.number}', str(ended))
        self.assertIn('This is not proof that the official results changed', str(ended))
        self.assertEqual((store.master.read_bytes(), store.ledger.read_bytes()), before, 'nothing replaced')

    def test_a_link_a_second_name_or_a_folder_where_a_file_must_be_is_never_taken_as_absent(self):
        elsewhere = self.tree.parent / 'elsewhere'
        (elsewhere / 'folder').mkdir(parents=True)
        (elsewhere / 'file.csv').write_bytes(b'x\r\n')
        cases = []          # (the path in the tree, how the wrong thing is put there, what the message must say)
        for name, target in (('source_data/POWERBALL_results_master.csv', elsewhere / 'file.csv'),
                             ('source_data/POWERBALL_results_master.csv', elsewhere / 'nothing_there.csv'),
                             ('source_data/POWERBALL_results_master_ledger.csv', elsewhere / 'file.csv')):
            cases.append((name, lambda path, target=target: os.symlink(target, path), 'symbolic link or a junction'))
        for name in ('source_data', 'source_data/backups', 'source_data/grabs', 'results', 'results/research',
                     'results/research/POWERBALL', 'results/research/POWERBALL/variants'):
            cases.append((name, lambda path: fx.make_folder_link(path, elsewhere / 'folder'),
                          'symbolic link or a junction'))
        cases.append(('source_data/POWERBALL_results_master.csv', lambda path: path.mkdir(), 'is a folder where a file'))
        cases.append(('source_data/backups', lambda path: path.write_bytes(b'x'), 'is a file where a folder'))
        cases.append(('results/research/POWERBALL', lambda path: path.write_bytes(b'x'), 'is a file where a folder'))
        checked = 0
        for position, (name, put, said) in enumerate(cases):
            tree = self.tree / f'case_{position}'
            path = tree / name
            path.parent.mkdir(parents=True, exist_ok=True)
            try:
                made = put(path)
            except (OSError, NotImplementedError):
                made = None
            if not os.path.lexists(path) or (made is None and 'link' in said and not os.path.islink(path)):
                continue                    # this machine does not allow that link to be made; the others are tried
            checked += 1
            before = everything_in(tree)
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, name)
            self.assertIn(said, str(ended), name)
            self.assertIn(str(path), str(ended), name)
            self.assertEqual((asked, everything_in(tree)), ([], before), name)
        self.assertGreaterEqual(checked, 3, 'at least the cases that need no link were made')
        # A second name for the results file or its ledger (a hard link), in a tree that has both.
        for which in ('master', 'ledger'):
            tree = ufx.make_tree(updater, self.tree / f'second_name_{which}', HELD, frozen=False)
            store = updater.Store(tree, 'POWERBALL')
            try:
                os.link(getattr(store, which), elsewhere / f'second_name_of_the_{which}')
            except (OSError, NotImplementedError):
                self.skipTest('this machine does not allow a hard link to be made')
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, which)
            self.assertIn(f'{getattr(store, which)} has a second name (a hard link)', str(ended))
            self.assertEqual(asked, [])

    def test_what_is_named_as_a_backup_of_the_results_file_must_be_an_ordinary_file_to_count_as_a_sign(self):
        # The build review's R157-C01: with no results file and no ledger, a file named as the updater's backup
        # is a sign of an earlier history (REFUSED). Something of that name that is not an ordinary file is not
        # evidence of anything: it is a named VERIFY FAIL, and nothing is fetched.
        elsewhere = self.tree.parent / 'elsewhere'
        elsewhere.mkdir()
        (elsewhere / 'file.csv').write_bytes(b'x\r\n')
        name = 'POWERBALL_master_draws_1144-1590_as_at_x.csv'
        made = 0
        for position, (put, said) in enumerate((
                (lambda path: path.mkdir(), 'is a folder where only the updater\'s backup of a results file could be'),
                (lambda path: os.symlink(elsewhere / 'file.csv', path), 'symbolic link or a junction'),
                (lambda path: os.symlink(elsewhere / 'nothing_there.csv', path), 'symbolic link or a junction'))):
            tree = self.tree / f'backup_{position}'
            path = tree / 'source_data' / 'backups' / name
            path.parent.mkdir(parents=True)
            try:
                put(path)
            except (OSError, NotImplementedError):
                continue                    # this machine does not allow that link to be made
            made += 1
            before = everything_in(tree)
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, said)
            self.assertIn(said, str(ended))
            self.assertIn(str(path), str(ended))
            self.assertEqual((asked, everything_in(tree)), ([], before), said)
            # Another game's backups are not this game's evidence: the other game is filled.
            self.assertEqual(watched_update(tree, games=('OZLOTTO',))[0], 0, said)
        self.assertGreaterEqual(made, 1, 'at least the case that needs no link was made')

    def test_a_path_that_cannot_be_examined_or_a_folder_that_cannot_be_listed_is_never_taken_as_absent(self):
        research = self.tree / 'results' / 'research' / 'POWERBALL'
        (research / 'variants').mkdir(parents=True)
        real_lstat, real_listdir = os.lstat, os.listdir

        def refusing(real, unreadable):
            """The system's own function, but refusing one path as a drive or a permission would."""
            def asked(path, *others, **more):
                if Path(path) == unreadable:
                    raise PermissionError(13, 'Access is denied', str(path))
                return real(path, *others, **more)
            return asked

        for function, real, unreadable, said in (
                ('lstat', real_lstat, self.tree / 'source_data', 'cannot be examined .PermissionError'),
                ('lstat', real_lstat, self.tree / 'results', 'cannot be examined .PermissionError'),
                ('lstat', real_lstat, research / 'variants', 'cannot be examined .PermissionError'),
                ('listdir', real_listdir, research, 'cannot be listed .PermissionError'),
                ('listdir', real_listdir, research / 'variants', 'cannot be listed .PermissionError')):
            with mock.patch.object(updater.os, function, refusing(real, unreadable)):
                ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, (function, unreadable))
            self.assertRegex(str(ended), said)
            self.assertIn(str(unreadable), str(ended))
            self.assertEqual(asked, [], 'nothing was fetched')
            self.assertFalse((self.tree / 'source_data').exists(), 'nothing was written')
        self.assertEqual(watched_update(self.tree, games=('POWERBALL',))[0], 0, 'readable again, it is an empty tree')

    def test_a_first_fill_must_begin_at_the_games_first_draw_and_reach_the_newest_draw_due(self):
        for plant, said in ((('nothing_before', date(2020, 1, 1)),
                             'a first fill must begin at draw 1144 .2018-04-19., but the searches from that date '
                             'returned draw 1233 first. The official source may no longer show the whole history'),
                            (('nothing_before', date(2030, 1, 1)), 'returned no draw'),
                            (('skipped', LATEST['POWERBALL']), 'did not return draw.s. 1600, which the weekly rule'),
                            (('skipped', 1300), 'the grab has a gap in draw numbers')):
            ended, printed, asked = watched_update(self.tree, games=('POWERBALL',), plant=plant)
            self.assertIsInstance(ended, updater.Stop, plant)
            self.assertRegex(str(ended), said)
            store = updater.Store(self.tree, 'POWERBALL')
            self.assertFalse(store.master.exists() or store.ledger.exists(), 'nothing was accepted')
        self.assertEqual(len(list((self.tree / 'source_data' / 'grabs').iterdir())), 1,
                         'only the newest download is kept (RAT-162; S2 v0.5 section 6)')
        self.assertEqual(watched_update(self.tree, games=('POWERBALL',))[0], 0, 'and running again is allowed')


class AnInterruption(WithATree):
    """RAT-157 section 2.4 as changed by the integrated design (S2 v0.5, RAT-163): what an interrupted update or
    first fill leaves, and what the next run does. Each interruption is a planted failure of one write. Nothing is
    rolled back; the next run repairs what can be repaired, and removes a half-written file once a line is
    accepted."""

    def test_an_update_stopped_before_its_rename_leaves_the_pair_whole_and_the_next_run_warns_and_goes_on(self):
        before = self.held('POWERBALL')
        with mock.patch.object(updater.os, 'replace', side_effect=OSError('the PC stopped here')):
            ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertIsInstance(ended, OSError)
        self.assertEqual(self.held('POWERBALL'), before, 'the accepted files are byte for byte as they were')
        store = updater.Store(self.tree, 'POWERBALL')
        leftover = store.dir / f'{store.master.name}.part-{os.getpid()}'
        self.assertTrue(leftover.is_file())
        # The same process number again (as this test's is): the name is taken, and nothing is written over.
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertIsInstance(ended, updater.VerifyFail)
        self.assertRegex(str(ended), 'is already there: an earlier update that was interrupted left it')
        self.assertEqual(self.held('POWERBALL'), before)
        # Any other process: the pair verifies, the update goes on, and once its line is accepted the leftover
        # is removed and said (changed by the integrated design, S2 v0.5 section 6, RAT-163).
        kept = leftover.with_name(f'{store.master.name}.part-1')
        leftover.rename(kept)
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        self.assertEqual(store.load_verified_master()[0][-1].number, LATEST['POWERBALL'])
        self.assertFalse(kept.exists())
        self.assertIn(f'[MASTER] removed a file left half-written by an interrupted update: {kept.name}', printed)
        linked = store.dir / f'{store.master.name}.part-2'
        linked.mkdir()
        self.assertEqual(watched_update(self.tree, games=('POWERBALL',))[0], 0, 'a folder of that name is not ours')
        self.assertTrue(linked.is_dir(), 'and is left alone')

    def test_an_update_stopped_between_the_new_file_and_its_ledger_line_is_repaired_by_the_next_run(self):
        # Changed by the integrated design (S2 v0.5 row 3, RAT-163): the new file is credible, its ledger names the
        # old one; the next run fetches the whole history, finds every held draw agrees, and adds a REPAIR line.
        store = updater.Store(self.tree, 'POWERBALL')
        version = ufx.ledger_lines(store.ledger)[-1]['version']
        old_file, old_ledger = store.master.read_bytes(), store.ledger.read_bytes()
        with mock.patch.object(updater.Store, 'append_ledger', side_effect=OSError('the PC stopped here')):
            ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertIsInstance(ended, OSError)
        new_file = store.master.read_bytes()
        self.assertEqual(new_file, expected_bytes('POWERBALL', LATEST['POWERBALL']), 'the new file was put in place')
        self.assertEqual(store.ledger.read_bytes(), old_ledger, 'the old ledger is unchanged')
        self.assertEqual([path.read_bytes() for path in store.earlier_accepted_files()], [old_file],
                         'the old accepted file was kept first')
        ended, printed, asked = watched_update(self.tree, games=('POWERBALL',))
        self.assertEqual(ended, 0, ended)
        self.assertEqual(store.master.read_bytes(), new_file, 'a held file with nothing new is left as it is')
        last = ufx.ledger_lines(store.ledger)[-1]
        self.assertEqual((last['action'], last['version']), ('REPAIR', str(int(version) + 1)))
        self.assertEqual(results_on_file(self.tree, 'POWERBALL').last_draw, LATEST['POWERBALL'])

    def test_a_first_fill_stopped_at_each_of_its_writes_is_put_right_by_the_next_run(self):
        # Changed by the integrated design (S2 v0.5 rows 3 and 4, RAT-163): what an interrupted first fill leaves
        # is a trace, and the next run repairs: the whole history is fetched again and accepted at version 1.
        real_write_new = updater.write_new

        def failing_at(name_end: str, keep: int | None):
            """write_new, but for the file whose name ends so: only `keep` bytes are written (None: none, and
            the file is not made), and then the write fails as an interrupted one would."""
            def write(path, data):
                if not path.name.endswith(name_end):
                    return real_write_new(path, data)
                if keep is not None:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data[:keep])
                raise OSError('the PC stopped here')
            return write

        for position, (name_end, keep) in enumerate((('_results_master.csv', 300),
                                                     ('_results_master_ledger.csv', None),
                                                     ('_results_master_ledger.csv', 200))):
            tree = self.tree / f'fill_{position}'
            with mock.patch.object(updater, 'write_new', failing_at(name_end, keep)):
                ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertIsInstance(ended, OSError, position)
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertEqual(ended, 0, (position, ended))
            rows = ufx.ledger_lines(updater.Store(tree, 'POWERBALL').ledger)
            self.assertEqual([(row['action'], row['version']) for row in rows], [('REPAIR', '1')], position)
            self.assertEqual(results_on_file(tree, 'POWERBALL').last_draw, LATEST['POWERBALL'])

    def test_a_results_file_or_a_ledger_that_appears_during_a_first_fill_is_never_written_over_or_added_to(self):
        real_write_new = updater.write_new
        for position, appears in enumerate(('master', 'ledger')):
            tree = self.tree / f'appears_{position}'
            store = updater.Store(tree, 'POWERBALL')

            def write(path, data, store=store, appears=appears):
                """write_new; but just before the first fill writes the file named, another hand has put one there."""
                if path == getattr(store, appears):
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(b'put here by something else\r\n')
                return real_write_new(path, data)

            with mock.patch.object(updater, 'write_new', write):
                ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, appears)
            self.assertRegex(str(ended), 'appeared while the first fill was being made')
            self.assertEqual(getattr(store, appears).read_bytes(), b'put here by something else\r\n')


def first_six_fields_only(real_ledger_line):
    """In place of the updater's ledger_line: the line an update leaves if the PC stops while it is being
    written, with only its first six fields on the disk (the version, the time, the action, the results file's
    SHA-256, the first draw and the last draw: all that the engine's reader used to look at) and no line
    ending. A ledger's first line, written with its header, is left whole."""
    def cut(row, with_header=False):
        whole = real_ledger_line(row, with_header)
        return whole if with_header else b','.join(whole.split(b',')[:6])
    return cut


class TheLedgerCheck(WithATree):
    """RAT-157 section 2.3: the ledger's first line, its last line and its end are read strictly; a fault is named,
    never a fault of reading. The build review's R157-B01: the check is one function, the engine's reader's, and
    the reader refuses every ledger the shared check refuses, for the same reason. Changed by the integrated
    design (S2 v0.5, RAT-163): where the updater met such a fault it now repairs, as section 4 says."""

    def test_a_ledger_whose_last_line_is_not_whole_and_valid_is_refused_by_the_reader_and_repaired_by_the_updater(self):
        # The reader's half is unchanged (R157-B01: what the shared check refuses, the engine's reader refuses).
        # The updater's half is changed by the integrated design (S2 v0.5 section 4, RAT-163): the results file is
        # credible, so the whole history is fetched and compared; the ledger is continued with a REPAIR line if
        # its last line is sound (sound_last_line), and otherwise written afresh at version 1.
        good = updater.Store(self.tree, 'POWERBALL').ledger.read_bytes()
        header, line = good.decode('ascii').split('\r\n')[:2]
        fields = line.split(',')

        def with_field(column: str, value: str) -> bytes:
            """The ledger with one field of its last line changed."""
            changed = list(fields)
            changed[updater.LEDGER_COLUMNS.index(column)] = value
            return (header + '\r\n' + ','.join(changed) + '\r\n').encode('ascii')

        six = (header + '\r\n' + ','.join(fields[:6])).encode('ascii')
        for position, (bad, said, sound) in enumerate((
                (good[:-2], 'does not end with a complete line', False),
                (good[:-40], 'does not end with a complete line', False),
                (good[:-2] + b'\n', 'does not end with a complete line', False),
                (six, 'does not end with a complete line', False),
                (six + b'\r\n', 'its last line has 6 fields, not 17', False),
                (good[:-2] + b'\x00\r\n', 'holds a byte that is not ASCII text', False),
                (with_field('version', '+1'), 'does not hold whole numbers', False),
                (with_field('version', ' 1'), 'does not hold whole numbers', False),
                (with_field('last_draw', '01590'), 'does not hold whole numbers', False),
                (good[:-2] + b',extra\r\n', 'its last line has 18 fields, not 17', False),
                ((header + '\r\n' + ','.join(fields[:-1]) + '\r\n').encode('ascii'),
                 'its last line has 16 fields, not 17', False),
                (good.replace(b'INIT', b'IN\xc3\x89T'), 'holds a byte that is not ASCII', False),
                (good.replace(b'INIT', b'"INIT'), 'cannot be read as the ledger', False),
                (good.replace(b'version,', b'Version,'), 'unexpected columns', False),
                ((header + '\r\n').encode('ascii'), 'it is empty: it holds no line after its first', False),
                (with_field('version', '0'), 'a version of at least 1', False),
                (with_field('version', 'one'), 'does not hold whole numbers', False),
                (with_field('draw_count', ''), 'does not hold whole numbers', False),
                (with_field('master_sha256', fields[3].upper()), 'a SHA-256 of 64 hexadecimal characters', False),
                (with_field('master_sha256', fields[3][:-1]), 'a SHA-256 of 64 hexadecimal characters', False),
                (with_field('master_sha256', 'f' * 64), 'does not match the last ledger entry', True),
                (with_field('first_draw', '1145'), 'disagrees with its ledger counts', True),
                (with_field('last_draw', '1589'), 'disagrees with its ledger counts', True),
                (with_field('draw_count', '1'), 'disagrees with its ledger counts', True))):
            tree = ufx.make_tree(updater, self.tree / f'case_{position}', HELD, frozen=False)
            store = updater.Store(tree, 'POWERBALL')
            store.ledger.write_bytes(bad)
            before = everything_in(tree)
            with self.assertRaises(ResultsRefused, msg=said) as refused:
                results_on_file(tree, 'POWERBALL')
            self.assertIn(said, str(refused.exception))
            self.assertEqual(everything_in(tree), before, 'the reader repairs nothing')
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertEqual(ended, 0, (said, ended))
            last = ufx.ledger_lines(store.ledger)[-1]
            self.assertEqual((last['action'], last['version']), ('REPAIR', '2' if sound else '1'), said)
            if not sound:
                self.assertTrue(any('its earlier lines are not kept' in text for text in printed), said)
            self.assertEqual(results_on_file(tree, 'POWERBALL').last_draw, LATEST['POWERBALL'], said)

    def test_an_update_cut_off_while_writing_its_ledger_line_is_accepted_by_neither_until_the_next_run_repairs_it(self):
        # The build review's R157-B01, unchanged: a ledger line cut off while it is written is accepted neither by
        # the updater (found in the same run, by the reading back) nor by the engine's reader. Changed by the
        # integrated design (S2 v0.5 section 4, RAT-163): the next run repairs it, the ledger written afresh.
        current = ufx.make_tree(updater, self.tree / 'current', LATEST, frozen=False)
        for tree, action, last in ((self.tree, 'UPDATE', LATEST['POWERBALL']), (current, 'NO_CHANGE', LATEST['POWERBALL'])):
            store = updater.Store(tree, 'POWERBALL')
            with mock.patch.object(updater, 'ledger_line', first_six_fields_only(updater.ledger_line)):
                ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertIsInstance(ended, updater.VerifyFail, f'{action}: found in the same run, by the reading back')
            self.assertIn('does not end with a complete line', str(ended))
            self.assertIn('This run has just written to these files and is reading them back', str(ended))
            self.assertNotIn('Nothing was fetched or changed', str(ended), 'that would not be true here')
            torn = store.ledger.read_bytes().split(b'\r\n')[-1].decode('ascii').split(',')
            self.assertEqual(torn[2:], [action, updater.sha(store.master.read_bytes()), '1144', str(last)],
                             'the cut line names the file that is on the disk: its SHA-256 and its last draw')
            self.assertEqual(store.master.read_bytes(), expected_bytes('POWERBALL', last),
                             'the new file is in place: the reader refuses it for the cut ledger line alone')
            with self.assertRaisesRegex(ResultsRefused, 'does not end with a complete line'):
                results_on_file(tree, 'POWERBALL')
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
            self.assertEqual(ended, 0, (action, ended))
            self.assertEqual([(row['action'], row['version']) for row in ufx.ledger_lines(store.ledger)],
                             [('REPAIR', '1')], 'the torn ledger cannot be continued: written afresh')
            self.assertEqual(store.master.read_bytes(), expected_bytes('POWERBALL', last))
            self.assertEqual(results_on_file(tree, 'POWERBALL').last_draw, last)

    def test_the_pair_is_read_back_after_every_line_added_a_no_change_line_included(self):
        current = ufx.make_tree(updater, self.tree / 'current', LATEST, frozen=False)
        real_ledger_line = updater.ledger_line

        def cut_short(row, with_header=False):
            """A ledger line that lost its end while it was being written."""
            return real_ledger_line(row, with_header)[:-20]

        with mock.patch.object(updater, 'ledger_line', cut_short):
            ended, printed, asked = watched_update(current, games=('POWERBALL',))
        self.assertIsInstance(ended, updater.VerifyFail, 'found in the same run, by the reading back')
        self.assertIn('does not end with a complete line', str(ended))
        self.assertFalse(any('checked' in line and 'added 0' in line for line in printed),
                         'a run whose line did not read back is not reported as done')
        ended, printed, asked = watched_update(current, games=('POWERBALL',))
        self.assertEqual(ended, 0, 'the next run repairs it (S2 v0.5, RAT-163) and adds nothing to the torn line')
        self.assertEqual(ufx.ledger_lines(updater.Store(current, 'POWERBALL').ledger)[-1]['action'], 'REPAIR')

    def test_earlier_lines_are_not_examined_again_and_a_line_is_only_ever_added_after_a_whole_one(self):
        store = updater.Store(self.tree, 'POWERBALL')
        header, line = store.ledger.read_bytes().decode('ascii').split('\r\n')[:2]
        store.ledger.write_bytes((header + '\r\nan old line of another form\r\n' + line + '\r\n').encode('ascii'))
        self.assertEqual(watched_update(self.tree, games=('POWERBALL',))[0], 0)
        lines = store.ledger.read_bytes().split(b'\r\n')
        self.assertEqual((len(lines), lines[-1], lines[1]), (5, b'', b'an old line of another form'))
        self.assertTrue(lines[3].startswith(b'2,'), 'the new line stands by itself')
        with self.assertRaisesRegex(updater.VerifyFail, 'is not there to be added to'):
            updater.Store(self.tree / 'no_tree', 'POWERBALL').append_ledger({'version': 1})
        with self.assertRaises(FileExistsError):
            store.create_ledger({'version': 1})


class TheCommandLine(WithATree):
    """Run_Results_Updater.bat: the options, the exit codes, and the tree's lock."""

    def run_main(self, *arguments) -> tuple:
        """(exit code, what was printed) of the updater's main for some arguments in the tree."""
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed), contextlib.redirect_stderr(printed):
            try:
                code = updater.main(list(arguments), self.tree)
            except SystemExit as stopped:
                code = f'argparse stopped with {stopped.code}'
        return code, printed.getvalue()

    def test_a_refusal_is_exit_code_3_and_names_the_reason(self):
        code, printed = self.run_main('--games', 'POWERBALL', '--pause', '1')
        self.assertEqual(code, 3)
        self.assertIn('[MASTER] REFUSED: --pause must be at least 2.0', printed)
        code, printed = self.run_main('--games', 'LOTTO')
        self.assertEqual((code, 'games must be POWERBALL and/or OZLOTTO' in printed), (3, True))

    def test_a_check_that_fails_is_exit_code_1_and_a_stop_is_exit_code_2(self):
        with mock.patch.object(updater, 'cmd_update', side_effect=updater.VerifyFail('the files disagree')):
            self.assertEqual(self.run_main()[0], 1)
        with mock.patch.object(updater, 'cmd_update', side_effect=updater.Stop('a block page')):
            code, printed = self.run_main()
        self.assertEqual((code, '[MASTER] STOP: a block page' in printed), (2, True))
        with mock.patch.object(updater, 'cmd_update', return_value=0) as called:
            self.assertEqual(self.run_main('--months-back', '11', '--games', 'ozlotto')[0], 0)
        self.assertEqual(called.call_args.args, (self.tree, ['OZLOTTO'], 11, 'chrome', 2.0))

    def test_the_one_off_init_command_and_the_old_self_test_are_gone(self):
        for arguments in (('init',), ('update',), ('--self-test',)):
            self.assertEqual(self.run_main(*arguments)[0], 'argparse stopped with 2', arguments)
        for name in ('cmd_init', 'self_test', 'holdout_opened', 'freeze_state'):
            self.assertFalse(hasattr(updater, name), name)

    def test_started_by_itself_the_updater_holds_the_trees_lock_and_refuses_while_a_job_holds_it(self):
        tree = fx.make_tree(self.tree / 'whole_tree')
        lock = tree / tree_lock.RECORDS_FOLDER / tree_lock.LOCK_NAME
        seen = []

        def stand_in(arguments, root):
            """In place of the updater's main: note what it was given and whether the tree's lock is held."""
            seen.append((arguments, root, lock.exists()))
            return 0

        path_before, printed = list(sys.path), io.StringIO()
        try:
            with mock.patch.object(research_command, 'TREE_ROOT', tree), \
                    mock.patch.object(research_command, 'IMPORT_FOLDERS', (TREE_OF_THIS_FILE / 'src', TREE_OF_THIS_FILE)), \
                    mock.patch.object(sys, 'prefix', str(tree / '.venv')), \
                    mock.patch('updater.results_updater.main', stand_in), contextlib.redirect_stdout(printed):
                self.assertEqual(research_command.run_command(['update', '--months-back', '11']), 0)
                self.assertEqual(seen, [(['--months-back', '11'], tree, True)])
                self.assertFalse(lock.exists(), 'released when the updater ends')
                lock.parent.mkdir(exist_ok=True)
                lock.write_text('research job; started earlier\n', encoding='ascii')
                self.assertEqual(research_command.run_command(['update']), research_command.EXIT_BAD_COMMAND)
        finally:
            sys.path[:] = path_before
        self.assertEqual(len(seen), 1, 'the updater was not started while a job held the tree')
        self.assertIn('REFUSED: a process of this tree is running', printed.getvalue())

    def test_started_by_itself_an_updater_that_does_not_finish_never_says_the_results_file_is_as_it_was(self):
        tree = fx.make_tree(self.tree / 'whole_tree')
        path_before = list(sys.path)
        try:
            for code, expected in ((0, 'done.'),
                                   (1, 'it did not finish (exit code 1); see above. Do not '
                                       'assume the results files are unchanged: the next run checks each against '
                                       'its ledger before anything else and says what it finds.')):
                printed = io.StringIO()
                with mock.patch.object(research_command, 'TREE_ROOT', tree), \
                        mock.patch.object(research_command, 'IMPORT_FOLDERS', (TREE_OF_THIS_FILE / 'src', TREE_OF_THIS_FILE)), \
                        mock.patch.object(sys, 'prefix', str(tree / '.venv')), \
                        mock.patch('updater.results_updater.main', lambda arguments, root, code=code: code), \
                        contextlib.redirect_stdout(printed):
                    self.assertEqual(research_command.run_command(['update']), code)
                said = [line for line in printed.getvalue().splitlines() if not line.startswith(research_command.W6)]
                self.assertRegex(said[-1], r'^RESULTS UPDATER - END - \d{4}-\d\d-\d\d \d\d:\d\d - ')
                self.assertTrue(said[-1].endswith(' - ' + expected), said[-1])    # the END line has a time (S8)
                self.assertNotIn('as it was', printed.getvalue())
        finally:
            sys.path[:] = path_before

    def test_the_launcher_names_its_command_and_runs_python_isolated_without_a_cache(self):
        # S1 section 1 (RAT-167): the BAT starts the command's program itself, with its word.
        text = (TREE_OF_THIS_FILE / 'Run_Results_Updater.bat').read_bytes().decode('ascii')
        self.assertIn('set "TOOL=%ROOT%src\\research_command.py"\r\n', text)
        self.assertIn('"%PY%" -I -B -u "%TOOL%" update %*\r\n', text)
        self.assertFalse((TREE_OF_THIS_FILE / 'Run_Results_Updater.py').exists())
        self.assertEqual(text.count('\r\n'), text.count('\n'), 'CRLF line endings throughout')


class TheJobFetchesFirst(fx.JobCase):
    """Scheme section 5 step 3, as the owner settled it (entry 356)."""

    def tree_of_both(self) -> Path:
        """A tree whose source_data is the updater's own (results through draw 1590 of Powerball) and which
        holds one toy method that begins late, so that a job has little to fill."""
        tree = self.tree(variants=())
        shutil.rmtree(tree / 'source_data')
        ufx.make_tree(updater, tree, HELD, frozen=False)
        self.add_variant(tree, 'TOY_A_V1', minimum=440)
        return tree

    @staticmethod
    def stand_in(plant=None):
        """In place of the real updater: the updater's own update, reading invented pages."""
        def fetch(tree_root, game_id):
            """Update one game from invented pages."""
            update(Path(tree_root), games=(game_id,), plant=plant)
        return fetch

    def test_new_results_are_fetched_under_the_jobs_lock_and_worked_in_the_same_job(self):
        tree = self.tree_of_both()
        lock, held = tree / tree_lock.RECORDS_FOLDER / tree_lock.LOCK_NAME, []
        fetch = self.stand_in()

        def watched(tree_root, game_id):
            """Note whether the job's lock is held while the updater runs."""
            held.append(lock.exists())
            fetch(tree_root, game_id)

        code, said = fx.run_job(tree, no_update=False, update=watched)
        self.assertEqual(code, 0, said)
        self.assertEqual(held, [True])
        self.assertTrue(any('fetching new official results with the results updater' in line for line in said), said)
        self.assertTrue(any(f'results on file through draw {LATEST["POWERBALL"]}' in line for line in said), said)
        targets = [line['content']['target'] for line in fx.list_lines(tree, 'E_901', 'TOY_A_V1')]
        self.assertEqual(targets[-1], LATEST['POWERBALL'] + 1, 'the next draw\'s forecast is made too')
        self.assertEqual(self.status(tree, 'TOY_A_V1').eligible_from, LATEST['POWERBALL'] + 1,
                         'the establishment draw is the last draw held once the results were fetched')

    def test_if_the_updater_does_not_finish_the_job_says_so_loudly_goes_on_and_does_not_end_as_a_clean_one(self):
        tree = self.tree_of_both()
        code, said = fx.run_job(tree, no_update=False, update=self.stand_in(('skipped', 1595)))
        self.assertEqual(code, 1)
        loud = [line for line in said if 'THE RESULTS UPDATER DID NOT FINISH' in line]
        self.assertEqual(len(loud), 2, 'said when it happens and again at the end')
        self.assertIn('Stop: POWERBALL: the grab has a gap in draw numbers', loud[0])
        self.assertIn('DID NOT FINISH NORMALLY', loud[0])
        self.assertIn('The job goes on with the accepted results on file for POWERBALL', loud[0])
        self.assertNotIn('No new results were added', loud[0], 'an update can fail after it has published')
        targets = [line['content']['target'] for line in fx.list_lines(tree, 'E_901', 'TOY_A_V1')]
        self.assertEqual(targets[-1], HELD['POWERBALL'] + 1, 'the research was done on the results held')
        self.assertEqual(said[-1], 'The job finished, but not cleanly: work is owed (W5: the results updater, a method, '
                                   'the second OV-1 series or the backup did not finish). See the warnings above.')

        def broken(tree_root, game_id):
            """An updater that fails in a way of its own (no browser on this PC, say)."""
            raise OSError('chromedriver was not found')

        code, said = fx.run_job(tree, no_update=False, update=broken)
        self.assertEqual(code, 1)
        self.assertTrue(any('THE RESULTS UPDATER DID NOT FINISH NORMALLY (OSError: chromedriver was not found)' in line
                            for line in said), said)

    def tree_of_both_games(self) -> Path:
        """As tree_of_both, with a toy method that works both games."""
        tree = self.tree(variants=())
        shutil.rmtree(tree / 'source_data')
        ufx.make_tree(updater, tree, HELD, frozen=False)
        self.add_variant(tree, 'TOY_A_V1', games=('POWERBALL', 'OZLOTTO'), minimum=220)
        # These tests are of the updater and the job, not of the reports. On the updater's invented pages the toy
        # method's TOP wins Division 1 sixteen times and Division 2 twenty-nine times in 227 Powerball draws, as no
        # fair draws would; the exact MR1 walk of a total that large (about 1,200 bits) takes some five minutes.
        # The ranking reports are switched off here (RAT-74 A9); the print-outs are still made and checked.
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[formats]\r\ntext = off\r\ncsv = off\r\nworkbook = off\r\n')
        return tree

    def test_after_the_website_stops_the_updater_nothing_more_is_fetched_in_that_job_and_both_games_are_worked(self):
        tree = self.tree_of_both_games()
        asked = []

        def blocked(tree_root, game_id):
            """The website serves a block page."""
            asked.append(game_id)
            raise updater.Stop('www.lotterywest.wa.gov.au served a block/challenge page; nothing was bypassed')

        code, said = fx.run_job(tree, games=('POWERBALL', 'OZLOTTO'), no_update=False, update=blocked)
        self.assertEqual(code, 1)
        self.assertEqual(asked, ['POWERBALL'], 'the other game is not asked for once the website has stopped the updater')
        self.assertTrue(any('The website stopped it: nothing more is fetched in this job, for either game' in line
                            for line in said), said)
        self.assertTrue(any(line.startswith('OZLOTTO: nothing is fetched: the website stopped the results updater '
                                            'earlier in this job') for line in said), said)
        for game in ('POWERBALL', 'OZLOTTO'):
            self.assertTrue(any(line.startswith(f'{game}: finished') for line in said), (game, said))
            targets = [line['content']['target'] for line in fx.list_lines(tree, 'E_901', 'TOY_A_V1', game_id=game)]
            self.assertEqual(targets[-1], HELD[game] + 1, game)

    def test_a_failure_that_is_not_the_websites_stop_does_not_keep_the_other_game_from_being_fetched(self):
        tree = self.tree_of_both_games()
        asked, fetch = [], self.stand_in()

        def disagrees_for_powerball(tree_root, game_id):
            """One game's fetched draws disagree with the tree's; the other game's update is ordinary."""
            asked.append(game_id)
            if game_id == 'POWERBALL':
                raise updater.VerifyFail('POWERBALL: 1 overlapping draw(s) disagree with the master')
            fetch(tree_root, game_id)

        code, said = fx.run_job(tree, games=('POWERBALL', 'OZLOTTO'), no_update=False, update=disagrees_for_powerball)
        self.assertEqual(code, 1)
        self.assertEqual(asked, ['POWERBALL', 'OZLOTTO'])
        self.assertTrue(any(f'OZLOTTO: results on file through draw {LATEST["OZLOTTO"]}' in line for line in said), said)
        self.assertFalse(any('nothing more is fetched' in line for line in said), said)

    def counting_stand_in(self):
        """In place of the real updater, as stand_in; and the searches it asked for, kept in the list returned
        with it: (the stand-in, the searches)."""
        asked = []

        def fetch(tree_root, game_id):
            """Update one game from invented pages, noting every search; a refusal is raised as the updater's."""
            ended, printed, searches = watched_update(Path(tree_root), games=(game_id,))
            asked.extend(searches)
            if ended != 0:
                raise ended
        return fetch, asked

    def test_a_job_whose_game_lost_its_results_and_ledger_repairs_them_and_works_the_game(self):
        # Changed by the integrated design (S2 v0.5 row 4, RAT-163): the science identity left in the tree is a
        # trace of an earlier history, so the job's updater repairs (the whole history fetched again), and the
        # job then works the game from the accepted results.
        tree = self.tree_of_both()
        self.assertEqual(fx.run_job(tree)[0], 0)
        identity = science_identity.identity_path(tree, 'POWERBALL')
        store = updater.Store(tree, 'POWERBALL')
        store.master.unlink()
        store.ledger.unlink()
        for path in sorted(identity.parent.iterdir()):
            if path != identity:
                shutil.rmtree(path) if path.is_dir() else path.unlink()
        trace, stopped = identity.read_bytes(), []

        def blocked(tree_root, game_id):
            """The website serves a block page when the repair fetches."""
            stopped.append(game_id)
            raise updater.Stop('www.lotterywest.wa.gov.au served a block/challenge page; nothing was bypassed')

        code, said = fx.run_job(tree, games=('POWERBALL', 'OZLOTTO'), no_update=False, update=blocked)
        self.assertEqual(code, 1, said)
        self.assertEqual(stopped, ['POWERBALL'], 'nothing more is fetched once the website has stopped the updater')
        self.assertEqual(identity.read_bytes(), trace, 'the trace of the earlier history is kept')
        self.assertFalse(store.master.exists() or store.ledger.exists(), 'no results are made up')
        self.assertFalse(any(line.startswith('POWERBALL: finished') for line in said), said)
        fetch, asked = self.counting_stand_in()
        code, said = fx.run_job(tree, no_update=False, update=fetch)
        self.assertEqual(code, 0, said)
        self.assertTrue(asked, 'the whole history was fetched')
        self.assertEqual(ufx.ledger_lines(store.ledger)[-1]['action'], 'REPAIR')
        self.assertTrue(any(f'POWERBALL: results on file through draw {LATEST["POWERBALL"]}' in line for line in said),
                        said)

    def test_a_repair_warning_from_the_updater_is_said_again_at_the_end_of_the_job(self):
        tree = self.tree_of_both()
        code, said = fx.run_job(tree, no_update=False,
                                update=lambda tree_root, game_id: [{'repair_warning': f'{game_id}: REPAIRED (W1)'}])
        self.assertTrue(any('POWERBALL: REPAIRED (W1)' in line for line in said[-12:]), said)

    def test_a_job_takes_no_results_whose_ledger_line_was_cut_short_until_the_updater_repairs_them(self):
        # The build review's R157-B01 through the job, for a job with --no-update (unchanged): nothing is computed
        # from a results file whose ledger line was cut short, and nothing is removed or repaired. An ordinary job
        # (changed by the integrated design, S2 v0.5, RAT-163): its updater repairs the pair, and the game is worked.
        tree = self.tree_of_both()
        self.assertEqual(fx.run_job(tree)[0], 0)
        with mock.patch.object(updater, 'ledger_line', first_six_fields_only(updater.ledger_line)):
            ended, printed, asked = watched_update(tree, games=('POWERBALL',))
        self.assertIsInstance(ended, updater.VerifyFail)
        self.assertEqual(updater.Store(tree, 'POWERBALL').master.read_bytes(),
                         expected_bytes('POWERBALL', LATEST['POWERBALL']),
                         'the new file is in place: the job refuses it for the cut ledger line alone')
        after = everything_in(tree)
        research = {name: data for name, data in after.items() if name.startswith('results/research/POWERBALL/')}
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any(line.startswith('POWERBALL: STOPPED') and 'does not end with a complete line' in line
                            for line in said), said)
        now = everything_in(tree)
        self.assertEqual({name: data for name, data in now.items() if name.startswith('results/research/POWERBALL/')},
                         research, '--no-update: no forecast, score, series line or identity made, changed or removed')
        self.assertEqual({name: data for name, data in now.items() if name.startswith('source_data/')},
                         {name: data for name, data in after.items() if name.startswith('source_data/')})
        fetch, asked = self.counting_stand_in()
        code, said = fx.run_job(tree, no_update=False, update=fetch)
        self.assertEqual(code, 0, said)
        self.assertEqual(ufx.ledger_lines(updater.Store(tree, 'POWERBALL').ledger)[-1]['action'], 'REPAIR')
        self.assertEqual(results_on_file(tree, 'POWERBALL').last_draw, LATEST['POWERBALL'])

    def test_with_readable_results_the_identity_is_removed_before_the_job_changes_anything_and_written_again(self):
        tree = self.tree_of_both()
        self.assertEqual(fx.run_job(tree)[0], 0)
        identity = science_identity.identity_path(tree, 'POWERBALL')
        self.assertTrue(identity.is_file())
        seen = []
        real_settle = research_job.settle_establishment

        def watching(job, game_id, variant, last_draw):
            """The first thing the job does to a method's small files: note whether the identity is still there."""
            seen.append(identity.exists())
            return real_settle(job, game_id, variant, last_draw)

        with mock.patch.object(research_job, 'settle_establishment', watching):
            self.assertEqual(fx.run_job(tree)[0], 0)
        self.assertEqual(seen, [False], 'removed once the results were read, before anything of the game is changed')
        self.assertTrue(identity.is_file(), 'written again when all is done')

    def test_a_job_in_an_empty_tree_fills_the_game_first_and_works_it_and_run_again_adds_nothing(self):
        tree = self.tree(variants=())
        shutil.rmtree(tree / 'source_data')
        self.add_variant(tree, 'TOY_A_V1', minimum=440)
        fetch, asked = self.counting_stand_in()
        code, said = fx.run_job(tree, no_update=False, update=fetch)
        self.assertEqual(code, 0, said)
        searches = updater.split_windows(updater.ERAS['POWERBALL'].first_date, TODAY)
        self.assertEqual(asked, [('POWERBALL', a, b) for a, b in searches], 'a first fill, inside the job')
        store = updater.Store(tree, 'POWERBALL')
        self.assertEqual([row['action'] for row in ufx.ledger_lines(store.ledger)], ['INIT'])
        self.assertTrue(any(f'results on file through draw {LATEST["POWERBALL"]}' in line for line in said), said)
        forecasts = fx.list_lines(tree, 'E_901', 'TOY_A_V1')
        scores = fx.list_lines(tree, 'E_901', 'TOY_A_V1', which='scores')
        self.assertEqual(forecasts[-1]['content']['target'], LATEST['POWERBALL'] + 1)
        self.assertTrue(scores)
        self.assertTrue(science_identity.identity_path(tree, 'POWERBALL').is_file())
        series = (len(fx.ledger_lines(tree)), len(fx.ledger_lines(tree, which='exploratory')))
        # The same job again: the updater finds nothing new and says so in its ledger, as it does today; no
        # forecast, score or series line is written.
        code, said = fx.run_job(tree, no_update=False, update=fetch)
        self.assertEqual(code, 0, said)
        self.assertEqual([row['action'] for row in ufx.ledger_lines(store.ledger)], ['INIT', 'NO_CHANGE'])
        self.assertEqual((fx.list_lines(tree, 'E_901', 'TOY_A_V1'), fx.list_lines(tree, 'E_901', 'TOY_A_V1', which='scores')),
                         (forecasts, scores))
        self.assertEqual((len(fx.ledger_lines(tree)), len(fx.ledger_lines(tree, which='exploratory'))), series)

    def test_a_job_in_an_empty_tree_fills_both_games_one_after_the_other(self):
        # Working the first game writes nothing where the second game's signs are looked for.
        tree = self.tree_of_both_games()
        shutil.rmtree(tree / 'source_data')
        fetch, asked = self.counting_stand_in()
        code, said = fx.run_job(tree, games=('POWERBALL', 'OZLOTTO'), no_update=False, update=fetch)
        self.assertEqual(code, 0, said)
        for game in ('POWERBALL', 'OZLOTTO'):
            self.assertEqual([row['action'] for row in ufx.ledger_lines(updater.Store(tree, game).ledger)], ['INIT'], game)
            self.assertTrue(any(f'{game}: results on file through draw {LATEST[game]}' in line for line in said), said)
            self.assertTrue(science_identity.identity_path(tree, game).is_file(), game)
        self.assertEqual(len(asked), sum(len(updater.split_windows(era.first_date, TODAY))
                                         for era in updater.ERAS.values()))

    def test_with_no_update_the_updater_is_never_called(self):
        tree = self.tree_of_both()
        code, said = fx.run_job(tree)                       # the fixtures' stand-in raises if it is ever called
        self.assertEqual(code, 0, said)
        self.assertFalse(any('fetching' in line for line in said), said)
        self.assertIs(research_job.run.__kwdefaults__['update'], research_job.update_with_the_trees_updater)

    def test_a_change_to_the_updater_is_not_a_change_to_the_engine(self):
        tree = self.tree_of_both()
        before = code_identity.infrastructure_fingerprint(tree)
        (tree / 'src' / 'updater').mkdir()
        (tree / 'src' / 'updater' / 'results_updater.py').write_text('# the updater\n', encoding='ascii')
        self.assertEqual(code_identity.infrastructure_fingerprint(tree), before)
        self.assertNotIn('src/updater/results_updater.py', code_identity.infrastructure_files(tree))
        (tree / 'src' / 'research').mkdir()
        (tree / 'src' / 'research' / 'updater').mkdir()
        (tree / 'src' / 'research' / 'updater' / 'x.py').write_text('# engine code in a folder of that name\n',
                                                                    encoding='ascii')
        self.assertNotEqual(code_identity.infrastructure_fingerprint(tree), before, 'only src/updater is left out')


if __name__ == '__main__':
    unittest.main()
