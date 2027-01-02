"""Tests of the database of PCF (DB/PCF/pcf_database.py): made in pieces and at once the same; stopped and gone on with; every check
with faults planted; what is scored again, what begins a new file, and what is refused. On invented draws alone, a few test draws."""
import contextlib
import math
import hashlib
import sqlite3
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

import pcf_fixtures
import pcf_database
import pcf_draw
import pcf_rules as rules
import pcf_source
from pcf_database import Book
from pcf_fixtures import needs_flight
from research import work_pool
from test_pcf_flight import fly_plainly, numbers_of
from test_pcf_path import launch_at_once

PB, OZ = rules.POWERBALL, rules.OZLOTTO
# A few values of each loop, so that a draw takes a fraction of a second; and the same lists made longer.
FEW = {rules.START: ['LAST_DRAW', 'LEAST_DRAWN'], rules.LENGTH: ['RECENT', 'ALL'], rules.VECTOR: ['EXIT_PLACE_AVERAGE', 'ANY'],
       rules.CIRCLE: ['small_radius_weighted', 'large_radius_unweighted'], rules.SHARE: [20, 60], rules.SEED: [1, 2]}
MORE = FEW | {rules.VECTOR: ['EXIT_PLACE_AVERAGE', 'SAME_NUMBER_AVERAGE', 'ANY'], rules.SHARE: [20, 60, 100], rules.SEED: [1, 2, 3]}


def through(source: pcf_source.Source, last: int) -> pcf_source.Source:
    """A source as it was when its last draw was another."""
    many = last - source.first + 1
    return replace(source, history={name: draws[:many] for name, draws in source.history.items()}, extra=source.extra[:many])


def changed(source: pcf_source.Source, draw: int, barrel: str = None, extra: list = None) -> pcf_source.Source:
    """A source with one draw put right: two main numbers changed about in the order they came, or another Powerball, or other
    supplementaries."""
    at, extras = draw - source.first, list(source.extra)
    history = {name: [list(one) for one in its] for name, its in source.history.items()}
    if extra:
        extras[at] = extra
    elif barrel == rules.POWERBALL_BARREL:
        history[barrel][at] = [(history[barrel][at][0] + 1) % 20]
    else:
        history[rules.MAIN][at][:2] = history[rules.MAIN][at][1::-1]
    return replace(source, history=history, extra=extras)


def do(book: Book, lists: dict, source: pcf_source.Source, finish: bool = True, stop_after: int = None) -> list:
    """One run as the command makes it, in this process. stop_after: how many draws to make before it is stopped.
    Returns what the checks find; a run without faults is finished if asked."""
    missing = book.missing(lists, source.last)
    run, _ = book.begin_run(lists, source, 'tests', 'tests', 1)
    with mock.patch.dict(work_pool._SHARED, {pcf_draw.shared_name(source.game): book.shared(source)}):
        for done, (draw, recipes) in enumerate(missing.items()):
            if done == stop_after:
                return []
            book.write(run, draw, pcf_draw.work(*book.task(source.game, draw, recipes)))
    with book.whole():
        book.write_scores(run, source)
    found = book.faults(lists)
    if not found and finish:
        book.finish()
    return found


def told(book: Book) -> dict:
    """{what: the fingerprint of its rows}, by what the rows say: without times and runs, and without the numbers of recipes and paths,
    which come in the order in which they were made."""
    names, found = 'starting_numbers, history, vector, circle, share, seed', {}
    by = 'JOIN prediction ON prd_id = {} JOIN v_recipe ON v_recipe.recipe = prd_rcp_id'
    for name, sql in {
            'ticket': f'SELECT {names}, kind, target, "end", numbers, powerball, hits, extra, points FROM v_ticket',
            'start': f'SELECT prd_tgt_number, {names}, barrel, particle, start_number, place_used, borrowed, no_direction, down, across, '
                     f'heading_down, heading_across FROM v_start {by.format("prediction")}',
            'flight': f'SELECT prd_tgt_number, {names}, flt_brl_id, flt_order, flt_launch, flt_millionths, flt_row, flt_col, flt_number '
                      f'FROM flight {by.format("flt_prd_id")}',
            'box': 'SELECT pth_tgt_number, pth_brl_id, pth_number, pth_down, pth_across, pbx_launch, pbx_millionths, pbx_tie_rank, '
                   'pbx_row, pbx_col, pbx_number, pbx_near FROM path_box JOIN path ON pth_id = pbx_pth_id',
            'bin': 'SELECT bin_tgt_number, way_starting_numbers_type, way_prior_history_length_considered, way_initial_vector_type, '
                   'fld_circle, fld_share, bin_brl_id, bin_end, bin_tenth, bin_asked, bin_caught, ROUND(bin_expected, 6), bin_taken '
                   'FROM chance_bin JOIN way ON way_id = bin_way_id JOIN field ON fld_id = bin_fld_id',
            'number': 'SELECT * FROM number_before'}.items():
        rows = sorted(map(repr, book.base.execute(sql)))
        found[name] = len(rows), hashlib.sha256('\n'.join(rows).encode('ascii')).hexdigest()
    return found


class BookCase(unittest.TestCase):
    """A test with a folder, in which a game's test draws are its last three but two."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        marked = mock.patch.dict(pcf_source.MARKED, {PB: (1595, 1597), OZ: (1712, 1714)})
        marked.start()
        self.addCleanup(marked.stop)
        self.whole = {game: pcf_source.invented(game, 6320) for game in rules.BOARDS}

    def begun(self, game: str, name: str = 'one', seeds=None) -> Book:
        """A new database, open."""
        path = self.folder / f'{name}_{game}.sqlite'
        pcf_database.begin(path, self.whole[game], rules.SEEDS if seeds is None else seeds, False)
        return self.opened(path, game)

    def opened(self, path: Path, game: str) -> Book:
        book = Book(path, game, 'INVENTED', False)
        self.addCleanup(book.close)
        return book


@needs_flight
class InPieces(BookCase):

    def test_made_in_runs_with_longer_lists_and_later_draws_it_is_the_same_as_made_at_once(self):
        for game, source in self.whole.items():
            at_once, pieces = self.begun(game, 'at_once'), self.begun(game, 'pieces')
            self.assertEqual(do(at_once, MORE, source), [])
            self.assertEqual(do(pieces, FEW, through(source, source.last - 1)), [])         # the next draw is forecast already
            self.assertEqual(do(pieces, FEW | {rules.SHARE: [60, 20], rules.SEED: [2]}, source), [])   # shorter, in another order
            self.assertEqual(do(pieces, MORE, source), [])                                  # and caught up
            self.assertEqual(told(pieces), told(at_once), game)
            self.assertEqual(pieces.news(MORE, source), [])

    def test_lists_in_another_order_that_begin_with_seed_5_alone_give_the_same_by_the_names_of_the_loops(self):
        source, whole = self.whole[OZ], FEW | {rules.SEED: [1, 5]}
        one, two = self.begun(OZ, 'one'), self.begun(OZ, 'two')
        do(one, whole, source)
        do(two, {loop: values[::-1] for loop, values in (whole | {rules.SEED: [5]}).items()}, source)
        self.assertEqual(do(two, {loop: values[::-1] for loop, values in whole.items()}, source), [])
        self.assertEqual(told(two), told(one))
        self.assertEqual(one.recipes, two.recipes)                                          # the IDs too: they do not go by the order

    def test_a_value_taken_off_a_list_leaves_everything_there_and_a_saved_ticket_is_still_scored(self):
        source = self.whole[PB]
        book = self.begun(PB)
        do(book, FEW, through(source, source.last - 1))
        waiting = book.base.execute('SELECT prediction, numbers FROM v_ticket WHERE part = ? AND share = 60', ('NEXT',)).fetchall()
        do(book, FEW | {rules.SHARE: [20]}, source)
        its = book.base.execute('SELECT prediction, numbers, hits IS NOT NULL, result_then FROM v_ticket WHERE target = ? AND share = 60',
                                (source.last,)).fetchall()
        self.assertEqual((len(waiting), [one[:2] for one in its]), (len(its), waiting))
        self.assertEqual({one[2:] for one in its}, {(1, 'NOT THERE YET')})
        self.assertEqual(book.one('SELECT COUNT(*) FROM v_ticket WHERE target = ? AND share = 60', source.last + 1), 0)

    def test_a_ticket_says_whether_the_result_was_there_when_it_was_made(self):
        source = self.whole[OZ]
        book = self.begun(OZ)
        do(book, FEW | {rules.SEED: [1]}, through(source, source.last - 1))
        do(book, FEW, source)
        said = set(book.base.execute('SELECT target, seed, result_then FROM v_ticket WHERE target >= ? AND seed IS NOT NULL',
                                     (source.last,)))
        self.assertEqual(said, {(source.last, 1, 'NOT THERE YET'), (source.last, 2, 'ALREADY THERE'),
                                (source.last + 1, 1, 'NOT THERE YET'), (source.last + 1, 2, 'NOT THERE YET')})


@needs_flight
class Stopped(BookCase):

    def test_stopped_while_a_draw_is_written_it_is_not_there_at_all_and_the_next_start_makes_it(self):
        source, at_once = self.whole[PB], self.begun(PB, 'at_once')
        do(at_once, FEW, source)
        book, work = self.begun(PB), pcf_draw.work
        with mock.patch.object(pcf_draw, 'work', lambda *its: {name: rows for name, rows in work(*its).items() if name != 'chance_bin'}), \
                self.assertRaisesRegex(KeyError, 'chance_bin'):
            do(book, FEW, source)                                                           # all but the last table were written
        self.assertEqual([book.one(f'SELECT COUNT(*) FROM {name}') for name in ('target', 'made', 'flight', 'ticket')], [0] * 4)
        do(book, FEW, source, stop_after=2)
        self.assertEqual((book.one('SELECT COUNT(*) FROM target'), len(book.unfinished())), (2, 2))
        self.assertIn('an earlier run was not finished', book.news(FEW, source))
        self.assertEqual(do(book, FEW, source), [])
        self.assertEqual((told(book), book.unfinished(), book.news(FEW, source)), (told(at_once), [], []))

    def test_a_run_stopped_before_its_checks_with_a_fault_in_it_is_found_by_the_next_start(self):
        source, book = self.whole[PB], self.begun(PB)
        do(book, FEW, source, finish=False)
        seven = book.one("SELECT tkt_numbers FROM ticket WHERE tkt_end = 'WORST' ORDER BY tkt_prd_id LIMIT 1")
        wrong = "UPDATE ticket SET tkt_numbers = ? WHERE tkt_end = 'WORST' AND tkt_prd_id = (SELECT MIN(tkt_prd_id) FROM ticket)"
        book.base.execute(wrong, ('29 30 31 32 33 34 35',))
        self.assertEqual(book.news(FEW, source), ['an earlier run was not finished'])       # not "nothing new"
        found = do(book, FEW, source)
        self.assertEqual({(run, name) for run, name, *_ in found}, {(1, 'tickets'), (1, 'scores')})
        self.assertEqual(book.unfinished(), [1, 2])
        book.base.execute(wrong, (seven,))
        self.assertEqual(do(book, FEW, source), [])
        self.assertEqual(book.unfinished(), [])

    def test_a_stopped_run_and_then_a_shorter_list_asks_only_for_what_the_lists_in_force_ask(self):
        source, book = self.whole[OZ], self.begun(OZ)
        do(book, MORE, source, stop_after=1)
        self.assertEqual(do(book, FEW, source), [])                                         # the old request is not gone on with
        self.assertEqual((book.unfinished(), book.news(FEW, source)), ([], []))
        self.assertTrue(book.missing(MORE, source.last))

    def test_stopped_then_shorter_lists_with_a_new_draw_then_the_old_lists_again_is_the_same_as_made_at_once(self):
        for game, source in self.whole.items():
            at_once, pieces = self.begun(game, 'at_once'), self.begun(game, 'pieces')
            do(at_once, MORE, source)
            do(pieces, MORE, through(source, source.last - 1), stop_after=1)
            self.assertEqual(do(pieces, FEW, source), [])
            self.assertEqual(do(pieces, MORE, source), [])
            self.assertEqual(told(pieces), told(at_once), game)                             # the bins, which are added to, with them

    def test_an_old_draw_gone_on_with_by_a_computer_with_another_last_digit_keeps_its_paths(self):
        source, book, heading_of = self.whole[PB], self.begun(PB), rules.heading_of
        do(book, FEW, source)
        paths, starts = (set(book.base.execute(f'SELECT * FROM {name}')) for name in ('path', 'start'))

        def another(down, across):
            (one, two), none = heading_of(down, across)
            return rules.Heading(math.nextafter(one, 2), two), none
        with mock.patch.object(rules, 'heading_of', another):
            self.assertEqual(do(book, FEW | {rules.SHARE: [20, 60, 100]}, source), [])      # wider circles for the same launches
        self.assertEqual([set(book.base.execute(f'SELECT * FROM {name}')) for name in ('path', 'start')], [paths, starts])


@needs_flight
class PutRight(BookCase):

    def test_an_earlier_draw_put_right_begins_another_database_and_a_supplementary_only_scores_again(self):
        source, book = self.whole[PB], self.begun(PB)
        do(book, FEW, source)
        self.assertIsNone(book.why_another(source, rules.SEEDS))
        for other in (changed(source, 1200), changed(source, source.last), changed(source, 1596, rules.POWERBALL_BARREL)):
            self.assertRegex(book.why_another(other, rules.SEEDS), r'^draw \d+ has been put right since')
        source, book = self.whole[OZ], self.begun(OZ)
        do(book, FEW, source)
        before, free = told(book), [one for one in range(1, 48) if one - 1 not in source.history[rules.MAIN][1713 - source.first]]
        other = changed(source, 1713, extra=free[:3])
        self.assertIsNone(book.why_another(other, rules.SEEDS))
        self.assertEqual(book.news(FEW, other), ['supplementaries were put right: scores to make again'])
        self.assertEqual(do(book, FEW, other), [])
        after = told(book)
        self.assertEqual([name for name in before if before[name] != after[name]], ['ticket'])
        its = dict(book.base.execute('SELECT prd_tgt_number, MAX(scr_run_id) FROM score JOIN prediction ON prd_id = scr_prd_id GROUP BY 1'))
        self.assertEqual(its, {1712: 1, 1713: 2, 1714: 1, 1715: 1, 1716: 1})                # the scores say which run made them
        self.assertEqual(book.news(FEW, other), [])
        do(book, FEW, source)
        self.assertEqual(told(book), before)                                                # and back

    def test_another_scoring_scores_every_saved_ticket_again_and_says_so(self):
        source, book = self.whole[PB], self.begun(PB)
        do(book, FEW, source)
        with mock.patch.object(pcf_database, 'SCORING', 'PCF-S2'):
            self.assertEqual(book.news(FEW, source), ['the scoring has changed: every score to make again'])
            self.assertEqual(do(book, FEW, source), [])
            self.assertEqual(book.one('SELECT MIN(scr_run_id) FROM score'), 2)
            self.assertEqual(book.news(FEW, source), [])
        book.base.execute('UPDATE prize SET prz_points = prz_points + 1 WHERE prz_division = 9')        # the table held to the rules
        with mock.patch.object(pcf_database, 'SCORING', 'PCF-S2'):
            self.assertEqual(book.news(FEW, source), ['the scoring has changed: every score to make again'])

    def test_other_rules_or_seeds_begin_another_database(self):
        source, book = self.whole[PB], self.begun(PB)
        with mock.patch.object(rules, 'RULES', 'PCF-2'):
            self.assertEqual(book.why_another(source, rules.SEEDS), 'it was made by the rules PCF-1, and these are PCF-2')
        self.assertEqual(book.why_another(source, rules.SEEDS | {4: ('another time', 'AB')}), 'its seed 4 is another')


class Refused(BookCase):

    def test_a_file_that_is_not_pcfs_or_of_the_other_experiment_or_in_use_is_refused_and_not_touched(self):
        other = self.folder / 'other.sqlite'
        with contextlib.closing(sqlite3.connect(other)) as base:
            base.execute('CREATE TABLE a (b)')
        with self.assertRaisesRegex(rules.Stopped, 'is no database of PCF'):
            self.opened(other, PB)
        book = self.begun(PB)
        with self.assertRaisesRegex(rules.Stopped, 'cannot be worked in: SQLite says "database is locked"'):
            self.opened(book.path, PB)                                                      # a second start
        book.base.execute("UPDATE experiment SET exp_id = 'R062B', exp_repeats = 10000, exp_keeps_flights = 0")
        book.close()
        kept = book.path.read_bytes()
        with self.assertRaisesRegex(rules.Stopped, 'is a database of R062B, POWERBALL, INVENTED, FIVE, and by its name it would be of '
                                                   'R062A, POWERBALL, INVENTED, FIVE. It was not touched'):
            self.opened(book.path, PB)
        self.assertEqual(book.path.read_bytes(), kept)
        (self.folder / 'text.sqlite').write_text('not a database at all, but some words that are long enough to be read' * 20)
        with self.assertRaisesRegex(rules.Stopped, 'file is not a database'):
            self.opened(self.folder / 'text.sqlite', PB)

    def test_a_database_that_knows_later_draws_than_the_results_is_refused(self):
        source, book = self.whole[PB], self.begun(PB)
        with book.whole():
            book.take_in(source)
        with self.assertRaisesRegex(rules.Stopped, f'knows the draws of POWERBALL to {source.last}, but .* goes only to {source.last - 1}'):
            book.why_another(through(source, source.last - 1), rules.SEEDS)

    def test_the_newest_file_of_a_kind_is_taken_by_the_stamp_in_its_name(self):
        for name in ('R062A_SINGLE_POWERBALL_20270101_000000000.sqlite', 'R062A_SINGLE_POWERBALL_20270103_000000000.sqlite',
                     'R062A_SINGLE_FRESH_POWERBALL_20270104_000000000.sqlite', 'R062A_SINGLE_OZLOTTO_20270105_000000000.sqlite',
                     'R062A_SINGLE_POWERBALL_20270106_000000000.sqlite.being_begun', 'my R062A_SINGLE_POWERBALL_20270107_000000000.sqlite'):
            (self.folder / name).touch()
        self.assertEqual(pcf_database.newest(self.folder, '', PB).name, 'R062A_SINGLE_POWERBALL_20270103_000000000.sqlite')
        self.assertEqual(pcf_database.newest(self.folder, 'FRESH_', PB).name, 'R062A_SINGLE_FRESH_POWERBALL_20270104_000000000.sqlite')
        self.assertIsNone(pcf_database.newest(self.folder, 'INVENTED_1_', PB))

    def test_a_beginning_that_was_cut_off_leaves_no_database(self):
        with mock.patch.object(pcf_database, 'prizes', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.begun(PB)
        self.assertEqual([path.name for path in self.folder.iterdir()], [f'one_{PB}.sqlite.being_begun'])
        self.begun(PB)
        self.assertEqual([path.name for path in self.folder.iterdir()], [f'one_{PB}.sqlite'])


# One of the bins with the most to lose, whichever it is.
LAST_BIN = ('(bin_tgt_number, bin_way_id, bin_fld_id, bin_seed, bin_brl_id, bin_end, bin_tenth) = (SELECT bin_tgt_number, bin_way_id, '
            'bin_fld_id, bin_seed, bin_brl_id, bin_end, bin_tenth FROM chance_bin WHERE bin_asked > bin_caught '
            'ORDER BY bin_tgt_number DESC LIMIT 1)')
# Faults to plant, one at a time: (what it is, the check that must notice it, or 'the table' where the table itself must refuse it): SQL.
# {A}: the last prediction that has flights and a score. {NEXT}: the last one of the draw that is not known yet.
FAULTS = {
    ('launches of another way', 'belongs'):
        'UPDATE prediction SET prd_lcs_id = (SELECT MAX(lcs_id) FROM launch_set WHERE lcs_tgt_number = prd_tgt_number) '
        'WHERE prd_id = (SELECT MIN(prd_id) FROM prediction WHERE prd_lcs_id IS NOT NULL)',
    ("ANY's launches without their seed", 'belongs'):
        'UPDATE launch_set SET lcs_id = lcs_id - lcs_sed_id, lcs_sed_id = NULL WHERE lcs_id = (SELECT MAX(lcs_id) FROM launch_set '
        'WHERE lcs_sed_id IS NOT NULL)',
    ("a particle's start is missing", 'starts'):
        'DELETE FROM start WHERE (stt_lcs_id, stt_brl_id, stt_particle) = (SELECT prd_lcs_id, 1, 3 FROM prediction WHERE prd_id = {NEXT})',
    ('the lists kept have lost their seeds', 'asked'): "DELETE FROM asked WHERE ask_loop = 'SEED'",
    ('nearer to a centre than it can be', 'the table'): 'UPDATE path_box SET pbx_near = -1e-12 WHERE pbx_near < 0.1',
    ('a box met where it set out', 'the table'): 'UPDATE path_box SET pbx_millionths = 0 WHERE pbx_near < 0.1',
    ('a flight longer than one can be', 'the table'): 'UPDATE flight SET flt_millionths = 1000000001 WHERE flt_prd_id = {A}',
    ('a flight is missing', 'flights'): 'DELETE FROM flight WHERE (flt_prd_id, flt_brl_id, flt_order) = ({A}, 1, 3)',
    ('a flight ended elsewhere', 'endings'):
        'UPDATE flight SET flt_col = flt_col + 1 WHERE (flt_prd_id, flt_brl_id, flt_order) = ({A}, 1, 2)',
    ('an ending that only touches its circle', 'endings'):
        'UPDATE path_box SET pbx_near = (SELECT radius - 0.9e-9 FROM v_circle JOIN recipe ON rcp_fld_id = field JOIN prediction ON '
        'prd_rcp_id = rcp_id WHERE prd_id = {A} AND target = prd_tgt_number AND barrel_id = 1 AND number = pbx_number) '
        'WHERE (pbx_pth_id, pbx_launch, pbx_millionths, pbx_row, pbx_col) = (SELECT stt_pth_id, flt_launch, flt_millionths, flt_row, '
        'flt_col FROM flight JOIN prediction ON prd_id = flt_prd_id JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = 1 '
        'AND stt_particle = 2 WHERE flt_prd_id = {A} AND flt_brl_id = 1 AND flt_order = 2)',
    ('TOP is not what was caught', 'tickets'): "UPDATE ticket SET tkt_numbers = '1 2 3 4 5 6 7' WHERE tkt_end = 'TOP' AND tkt_prd_id = {A}",
    ('a number twice in a ticket', 'sevens'): "UPDATE ticket SET tkt_numbers = '1 1 3 4 5 6 7' WHERE tkt_end = 'TOP' AND tkt_prd_id = {A}",
    ('a number of WORST is not whole', 'sevens'):
        "UPDATE ticket SET tkt_numbers = '1.5 ' || SUBSTR(tkt_numbers, INSTR(tkt_numbers, ' ') + 1) "
        "WHERE tkt_end = 'WORST' AND tkt_prd_id = {NEXT}",
    ('WORST of a ticket not scored yet is missing', 'sevens'): "DELETE FROM ticket WHERE tkt_end = 'WORST' AND tkt_prd_id = {NEXT}",
    ('a tie place twice', 'ties'):
        'UPDATE number_before SET nbf_tie_rank = 1 WHERE nbf_tgt_number = {A} / 100000000 AND nbf_brl_id = 1 AND nbf_tie_rank = 2',
    ('a catch too many in the bins', 'bins'): f'UPDATE chance_bin SET bin_caught = bin_caught + 1 WHERE {LAST_BIN}',
    ('all bins of one board and end are missing', 'bins'):
        "DELETE FROM chance_bin WHERE bin_tgt_number = {A} / 100000000 AND bin_brl_id = 1 AND bin_end = 'TOP'",
    ('more catches than tries in a bin', 'the table'): f'UPDATE chance_bin SET bin_caught = bin_asked + 1 WHERE {LAST_BIN}',
    ('hits counted wrongly', 'scores'): "UPDATE score SET scr_hits = scr_hits + 1 WHERE (scr_prd_id, scr_end) = ({A}, 'TOP')",
    ('how many of the last draw came again is wrong', 'scores'):
        'UPDATE score SET scr_hits_from_last = scr_hits_from_last - 1 WHERE (scr_prd_id, scr_end) = (SELECT scr_prd_id, scr_end FROM score '
        'WHERE scr_hits_from_last > 0 LIMIT 1)',
    ('a score at a draw that is not known', 'scores'): "INSERT INTO score SELECT tkt_prd_id, tkt_end, 1, 0, 0, 0, 0 FROM ticket WHERE "
                                                       "tkt_prd_id = {NEXT} AND tkt_end = 'TOP'",
    ('a score is missing', 'missing'): "DELETE FROM score WHERE (scr_prd_id, scr_end) = ({A}, 'TOP')",
    ('a whole prediction not scored yet is missing', 'complete'): 'DELETE FROM flight WHERE flt_prd_id = {NEXT}; '
                                                                  'DELETE FROM ticket WHERE tkt_prd_id = {NEXT}; '
                                                                  'DELETE FROM prediction WHERE prd_id = {NEXT}',
    ('a recipe that was asked for is missing', 'complete'): 'DELETE FROM recipe WHERE rcp_id = (SELECT MIN(rcp_id) FROM recipe)',
    ('a control is missing at the next draw', 'complete'): "DELETE FROM prediction WHERE prd_id = (SELECT MAX(prd_id) FROM prediction JOIN "
                                                           "recipe ON rcp_id = prd_rcp_id WHERE rcp_kind = 'LAST')",
    ("a prediction tied to another draw's work", 'the table'): 'UPDATE prediction SET prd_mad_id = (SELECT MIN(mad_id) FROM made) WHERE '
                                                               'prd_id = {NEXT}',
    ('a path that is not there', 'keys'): 'DELETE FROM path WHERE pth_id = (SELECT MAX(pth_id) FROM path)',
}


@needs_flight
class TheChecks(BookCase):

    def test_each_notices_the_fault_that_is_meant_for_it_and_finds_none_in_sound_work(self):
        source, book = self.whole[PB], self.begun(PB)
        self.assertEqual(do(book, FEW, source, finish=False), [])
        scored = book.one('SELECT MAX(flt_prd_id) FROM flight JOIN score ON scr_prd_id = flt_prd_id')
        waiting = book.one('SELECT MAX(flt_prd_id) FROM flight')
        book.base.execute('PRAGMA foreign_keys = OFF')
        for (what, meant), sql in FAULTS.items():
            book.base.execute('BEGIN')
            try:
                for one in sql.replace('{A}', str(scored)).replace('{NEXT}', str(waiting)).split(';'):
                    self.assertGreater(book.base.execute(one).rowcount, 0, what)
                found = {name for _, name, *_ in book.faults(FEW)}
            except sqlite3.IntegrityError:
                found = {'the table'}
            finally:
                book.base.execute('ROLLBACK')
            self.assertIn(meant, found, what)
        self.assertEqual(book.faults(FEW), [])

    def test_every_flight_told_by_sql_is_what_the_plain_python_reference_met_in_the_same_order(self):
        for game, source in self.whole.items():
            book = self.begun(game)
            do(book, FEW, through(source, source.last - 1))
            do(book, MORE, source)                                                          # wider circles came later to the same paths
            target, compared = source.last, 0
            for board in rules.BOARDS[game]:
                earlier = source.history[board.name][:target - source.first]
                known = pcf_fixtures.before(board, game, earlier, target)
                for number in list(book.recipes)[::17]:
                    recipe = book.recipes[number]
                    if recipe.kind != pcf_draw.COMBINATION:
                        continue
                    pulse, radius = rules.SEEDS[recipe.seed][1], known.radii(recipe.field)
                    name = rules.run_name(rules.ANY, game, board.name, target, pulse)
                    turned = rules.turns(rules.random_block(name, 0, 1)[0, :board.particles])
                    starts = known.starts(recipe.way, turned.tolist())
                    launches = [lambda launch, one=one: launch_at_once(board, known.ranks, one.number, one.heading, launch, max(radius))
                                for one in starts]
                    met = []
                    fly_plainly(launches, radius, numbers_of(rules.run_name(rules.CATCH, game, board.name, target, pulse)), board.numbers,
                                board.numbers - board.particles, met=met)
                    its = book.base.execute(
                        'SELECT order_of_capture, number, chance, outcome FROM v_met WHERE prediction = ? AND barrel = ? ORDER BY '
                        'order_of_capture, launch, millionths, tie_rank, box_row, box_col',
                        (target * pcf_draw.PER_TARGET + number, board.name)).fetchall()
                    self.assertTrue(alike(its, met), (game, board.name, recipe))
                    at = next((i for i, (a, b) in enumerate(zip(met, met[1:])) if a[0] == b[0] and a[1] != b[1]), None)
                    if at is not None:                                                      # planted: two circles the wrong way round
                        self.assertFalse(alike(its, met[:at] + [met[at + 1], met[at]] + met[at + 2:]))
                    compared += len(met)
            self.assertGreater(compared, 500, game)

    def test_v_met_ranks_by_the_true_counts_so_that_never_drawn_comes_after_drawn_once(self):
        book = self.begun(OZ)
        do(book, FEW, self.whole[OZ])
        prediction, target = book.base.execute(
            'SELECT MAX(prd_id), prd_tgt_number FROM prediction JOIN recipe ON rcp_id = prd_rcp_id JOIN field ON fld_id = rcp_fld_id '
            'WHERE fld_weighted = 0').fetchone()
        asked = 'SELECT DISTINCT number, drawn_rank FROM v_met WHERE prediction = ?'
        once, never = [number for number, _ in book.base.execute(asked, (prediction,))][:2]
        book.base.executemany('UPDATE number_before SET nbf_times = ? WHERE nbf_tgt_number = ? AND nbf_number = ?',
                              [(1, target, once), (0, target, never)])
        ranks, times = dict(book.base.execute(asked, (prediction,))), dict(book.base.execute(
            'SELECT nbf_number, nbf_times FROM number_before WHERE nbf_tgt_number = ?', (target,)))
        self.assertEqual(ranks, {number: 1 + sum(one > times[number] for one in times.values()) for number in ranks})
        self.assertEqual((ranks[once], ranks[never]), (46, 47))
        weights = dict(book.base.execute('SELECT number, weight_rank FROM v_number WHERE target = ?', (target,)))
        self.assertEqual((weights[once], weights[never]), (46, 46))                         # as weights they are alike

    def test_v_met_tells_a_circle_only_where_it_was_met_and_not_where_it_was_touched(self):
        book = self.begun(OZ)
        do(book, FEW, self.whole[OZ])
        *met, radius = book.base.execute(
            "SELECT prediction, order_of_capture, launch, millionths, box_row, box_col, radius FROM v_met WHERE prediction = "
            "(SELECT MAX(flt_prd_id) FROM flight) AND outcome = 'MISSED' LIMIT 1").fetchone()
        for under, told_by_it in ((1.1e-9, 1), (0.9e-9, 0), (0.0, 0)):
            self.assertEqual(book.base.execute(
                'UPDATE path_box SET pbx_near = ? WHERE pbx_pth_id = (SELECT stt_pth_id FROM prediction JOIN start ON stt_lcs_id = '
                'prd_lcs_id AND stt_particle = (? - 1) % 7 + 1 WHERE prd_id = ?) AND (pbx_launch, pbx_millionths, pbx_row, pbx_col) '
                '= (?, ?, ?, ?)', (radius - under, met[1], met[0], *met[2:])).rowcount, 1)
            self.assertEqual(book.one(
                'SELECT COUNT(*) FROM v_met WHERE (prediction, order_of_capture, launch, millionths, box_row, box_col) = (?,?,?,?,?,?)',
                *met), told_by_it, under)


def alike(its: list, met: list) -> bool:
    """Whether circles met are the same, one by one in order, the chances to the 12th decimal place."""
    return [(*one[:2], one[3]) for one in its] == [(*one[:2], one[3]) for one in met] and all(
        abs(a[2] - b[2]) < 1e-12 for a, b in zip(its, met))


if __name__ == '__main__':
    unittest.main()
