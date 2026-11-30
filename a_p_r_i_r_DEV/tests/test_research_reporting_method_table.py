"""Tests of slice P2-S2 of the reporting work: the method table (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11), its CSV,
companion text, text reports and Methods sheet.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented barrels and
invented trees; no test lets the real updater run. The exact oracle is fractions and counting every case.
(doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md, RAT-92, sections 2.3 to 2.6, 3, 4 and 7, with the
reviewer's P2-D02 to P2-D05.)
"""
import csv
import io
import math
import re
import tempfile
import unittest
from dataclasses import replace
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import research_fixtures as fx
import xlsx_read
from reporting import fair_laws as fl, measures as ms, method_reports as mr, method_table as mt
from reporting import ranking_reports as rr, track_table as tt, workbook as wb
from test_research_reporting_reports import OZLOTTO, POWERBALL
from test_research_reporting_workbook import GAMES, LAST, tables_at

# An invented barrel of six numbers, two drawn, a ticket of two: small enough to count every case.
SIX = {'label_low': 1, 'label_high': 6, 'selected_count': 2, 'scores': [6, 5, 4, 3, 2, 1],
       'ranking': [1, 2, 3, 4, 5, 6], 'top': [1, 2], 'worst': [5, 6]}


def history_of(draws) -> SimpleNamespace:
    """A stand-in for a MethodHistory of one method on one barrel (SIX unless the records say otherwise):
    {barrel: running totals} after the draws, each a (record, numbers drawn, TOP's hits, WORST's hits)."""
    sums = tuple(F(0) for _ in mt.TOTALS)
    for record, drawn, top, worst in draws:
        sums = tuple(a + b for a, b in zip(sums, mt.totals_of(mt.barrel_draw(record, drawn, top, worst, 'test'))))
    record, drawn = draws[0][0], draws[0][1]
    size = record['label_high'] - record['label_low'] + 1
    return SimpleNamespace(sizes={mt.MAIN: (size, len(drawn))}, game_id='POWERBALL'), {mt.MAIN: sums}


def barrel(size: int, picked: int, scores=None) -> dict:
    """An invented stored record of a barrel of `size` numbers, tickets of `picked`, scored best first (or as
    given), ranked by its scores."""
    scores = list(range(size, 0, -1)) if scores is None else scores
    ranking = sorted(range(1, size + 1), key=lambda number: -scores[number - 1])
    return {'label_low': 1, 'label_high': size, 'selected_count': picked, 'scores': scores, 'ranking': ranking,
            'top': ranking[:picked], 'worst': ranking[size - picked:]}


def figures(draws) -> dict:
    """Every method figure of the draws given, each law answered exactly."""
    history, totals = history_of(draws)
    count = len(draws)
    first = mt.figures_of(history, count, totals, None)
    answers = fl.answer(POWERBALL, {figure.request for figure in first.values() if figure.request is not None})
    return mt.figures_of(history, count, totals, answers)


def subsets_of_places(barrel: int, drawn: int) -> list:
    """Every total of `drawn` places of 1 .. barrel, one for each way of drawing them (counted, not worked)."""
    return [sum(chosen) for chosen in combinations(range(1, barrel + 1), drawn)]


class TheExactPlacesLaw(unittest.TestCase):
    """MR5.FROZEN: the law of the frozen places' total, against every case counted (P2-D02)."""

    def test_one_draws_law_is_every_way_of_drawing_counted(self):
        for barrel, drawn in ((6, 2), (7, 3), (20, 1), (9, 4)):
            totals = subsets_of_places(barrel, drawn)
            least = drawn * (drawn + 1) // 2
            law = fl.places_one_draw(barrel, drawn)
            self.assertEqual(law, tuple(F(totals.count(total), comb(barrel, drawn))
                                        for total in range(least, max(totals) + 1)), (barrel, drawn))
            self.assertEqual(sum(law), 1)

    def test_the_tails_over_several_draws_are_the_counted_chances_the_low_end_favourable(self):
        one = subsets_of_places(6, 2)
        every = [sum(totals) for totals in product(one, repeat=3)]
        for observed in (9, 14, 21, 25, 33):
            tails = fl.answer(POWERBALL, {fl.places_request(6, 2, 3, observed)})[fl.places_request(6, 2, 3, observed)]
            up = F(sum(1 for total in every if total <= observed), len(every))
            low = F(sum(1 for total in every if total >= observed), len(every))
            self.assertAlmostEqual(math.exp(tails.log_up_low), float(up), delta=1e-12, msg=observed)
            self.assertAlmostEqual(math.exp(tails.log_lo_low), float(low), delta=1e-12, msg=observed)
            self.assertEqual(tails.kind, fl.EXACT)
        middle = fl.answer(POWERBALL, {fl.places_request(6, 2, 3, 21)})[fl.places_request(6, 2, 3, 21)]
        self.assertEqual(middle.signed_z_bounds[0], 0.0, 'luck\'s own total: neither tail below a half')

    def test_a_total_that_cannot_be_is_refused(self):
        for observed in (8, 34):
            with self.assertRaises(fl.LawFault):
                fl.answer(POWERBALL, {fl.places_request(6, 2, 3, observed)})


class TheFiguresOfOneBarrel(unittest.TestCase):
    """MR5's mid-ranks and variance, MR10's weights, MR11's sign test, each against cases counted."""

    def test_equal_scores_share_the_middle_of_their_places(self):
        self.assertEqual(mt.mid_ranks((5, 3, 5), 1), {1: F(3, 2), 3: F(3, 2), 2: F(3)})
        self.assertEqual(mt.mid_ranks((1, 1, 1, 1), 1), {number: F(5, 2) for number in range(1, 5)})

    def test_luck_and_its_spread_are_those_of_every_pair_of_numbers_drawn(self):
        for scores in ([6, 5, 4, 3, 2, 1], [3, 3, 2, 2, 2, 1]):
            record = dict(SIX, scores=scores)
            ranks = mt.mid_ranks(scores, 1)
            weights = mt.gain_weights(ranks, 6, False)
            pairs = list(combinations(range(1, 7), 2))
            item = mt.barrel_draw(record, (1, 2), 2, 0, 'test')
            sums = [ranks[a] + ranks[b] for a, b in pairs]
            mean = sum(sums, F(0)) / len(sums)
            self.assertEqual(item.rank_variance, sum(((s - mean) ** 2 for s in sums), F(0)) / len(sums), scores)
            gains = [weights[a] + weights[b] for a, b in pairs]
            gain_mean = math.fsum(gains) / len(gains)
            self.assertAlmostEqual(item.gains[False][1], gain_mean, places=12)
            self.assertAlmostEqual(item.gains[False][2], math.fsum((g - gain_mean) ** 2 for g in gains) / len(gains),
                                   places=12)
            self.assertAlmostEqual(item.gains[False][0], weights[1] + weights[2], places=12)
        bottom = mt.barrel_draw(SIX, (5, 6), 0, 2, 'test')
        self.assertAlmostEqual(bottom.gains[True][0], 1 / math.log2(2) + 1 / math.log2(3), places=12,
                               msg='MR10.BOTTOM weighs the foot as MR10 weighs the top')

    def test_a_ranking_that_is_not_its_own_scores_tickets_or_barrel_is_refused(self):
        for planted in (dict(SIX, top=[1, 3]), dict(SIX, worst=[4, 6]), dict(SIX, ranking=[1, 2, 3, 4, 5, 5]),
                        dict(SIX, scores=[6, 5, 4, 3, 2]), dict(SIX, ranking=[2, 1, 3, 4, 5, 6]),
                        dict(SIX, ranking=[1, 2, 4, 3, 5, 6])):
            with self.assertRaises(mt.MethodFault):
                mt.barrel_draw(planted, (1, 2), 2, 0, 'test')
        with self.assertRaises(mt.MethodFault):
            mt.barrel_draw(SIX, (1, 7), 1, 0, 'test')

    def test_mr5_is_the_total_above_luck_over_its_fair_spread_and_says_it_is_approximate(self):
        found = figures([(SIX, (1, 2), 2, 0)] * 3)['MR5.MAIN']
        # Each draw: luck's total 2 x 3.5 = 7, the drawn 1 + 2 = 3; its variance 2 x 35/12 x 4/5 = 14/3.
        self.assertEqual((found.observed, found.expected, found.excess), (F(3, 2), F(7, 2), F(12)))
        self.assertAlmostEqual(found.z, 12 / math.sqrt(14), places=12)
        self.assertEqual((found.kind, found.tails), (mt.APPROXIMATE_WORDS, None))

    def test_a_ranking_with_every_number_scored_equally_has_no_mr5_or_mr10_z_and_says_why(self):
        flat = dict(SIX, scores=[1] * 6)
        found = figures([(flat, (1, 2), 1, 1)] * 2)
        for name in ('MR5.MAIN', 'MR10.MAIN', 'MR10.BOTTOM.MAIN'):
            self.assertIsNone(found[name].z, name)
            self.assertEqual(found[name].undefined, mt.NO_VARIANCE, name)
        self.assertIsNotNone(found['MR5.FROZEN.MAIN'].z, 'the frozen order has places even where scores are equal')

    def test_a_flat_ranking_of_each_real_barrel_gives_mr10_no_excess_and_no_spread_exactly(self):
        # The reviewer's P2-S2-C02: rounding left a spread of about 4e-33 and a false Z of -3.33 (Powerball) and
        # +3.24 (Oz Lotto) for one flat draw.
        for size, picked, drawn in ((35, 7, (3, 9, 11, 20, 25, 30, 33)), (47, 7, (1, 5, 9, 17, 26, 40, 47)),
                                    (20, 1, (13,))):
            flat = barrel(size, picked, [1.0] * size)
            item = mt.barrel_draw(flat, drawn, 1, 0, 'test')
            for bottom in (False, True):
                gain, mean, spread = item.gains[bottom]
                self.assertEqual((gain - mean, spread), (0.0, 0.0), (size, bottom))
            found = figures([(flat, drawn, 1, 0)])
            for name in ('MR10.MAIN', 'MR10.BOTTOM.MAIN'):
                self.assertEqual((found[name].z, found[name].undefined, found[name].excess), (None, mt.NO_VARIANCE, 0.0))

    def test_a_flat_draw_in_a_mixed_history_adds_nothing_to_mr10s_excess_or_spread(self):
        scored, drawn = barrel(35, 7), (1, 4, 8, 15, 22, 29, 35)
        alone = figures([(scored, drawn, 2, 1)] * 3)
        mixed = figures([(scored, drawn, 2, 1)] * 3 + [(barrel(35, 7, [2.0] * 35), drawn, 2, 1)])
        for name in ('MR10.MAIN', 'MR10.BOTTOM.MAIN'):
            self.assertEqual(mixed[name].excess, alone[name].excess, name)
            self.assertEqual(mixed[name].z, alone[name].z, name)

    def test_mr5_frozen_is_the_exact_chance_of_so_low_a_total(self):
        found = figures([(SIX, (1, 2), 2, 0)] * 3)['MR5.FROZEN.MAIN']
        self.assertEqual(found.kind, mt.EXACT_WORDS)
        self.assertAlmostEqual(math.exp(found.tails.log_up_low), (1 / 15) ** 3, delta=1e-15,
                               msg='places 1 and 2 at each of three draws: the least total, one way in 15 a draw')
        self.assertGreater(found.z, 0)

    def test_mr11_is_an_exact_sign_test_of_top_against_worst_with_ties_left_out(self):
        found = figures([(SIX, (1, 2), 2, 0)] * 3 + [(SIX, (3, 4), 0, 0)])['MR11.MAIN']
        self.assertEqual(found.extra, {'top_wins': 3, 'worst_wins': 0, 'ties': 1})
        self.assertAlmostEqual(math.exp(found.tails.log_up_low), 1 / 8, places=12)
        self.assertEqual((found.observed, found.excess), (F(6, 4), 3))
        inverse = figures([(SIX, (5, 6), 0, 2)] * 3)['MR11.MAIN']
        self.assertAlmostEqual(inverse.z, -found.z, places=12, msg='WORST winning is a negative Z, the same size')

    def test_mr11_with_every_draw_tied_is_nought_not_undefined(self):
        found = figures([(SIX, (1, 5), 1, 1)] * 4)['MR11.MAIN']
        self.assertEqual((found.z, found.request), (0.0, None))
        self.assertEqual(found.extra, {'top_wins': 0, 'worst_wins': 0, 'ties': 4})

    def test_top_against_worst_chances_are_every_draw_counted(self):
        for size, picked in ((6, 2), (8, 3), (20, 1)):
            top, worst = set(range(1, picked + 1)), set(range(size - picked + 1, size + 1))
            cases = list(combinations(range(1, size + 1), picked))
            differences = [len(top & set(c)) - len(worst & set(c)) for c in cases]
            expected = tuple(F(sum(1 for d in differences if test(d)), len(cases))
                             for test in (lambda d: d > 0, lambda d: d < 0, lambda d: d == 0))
            self.assertEqual(mt.top_against_worst_chances(size, picked), expected, (size, picked))


def a_method(identity: str, z, excess=0.0, tails=None) -> mt.MethodRow:
    """An invented method with only an MR5.FROZEN.MAIN figure (or none when z is the word 'none')."""
    top = SimpleNamespace(identity=identity)
    if z == 'none':
        return mt.MethodRow(top=top, worst_main_hits=0, figures={})
    figure = mt.MethodFigure('MR5.FROZEN.MAIN', mt.EXACT_WORDS, F(0), F(0), excess, z, tails)
    return mt.MethodRow(top=top, worst_main_hits=0, figures={'MR5.FROZEN.MAIN': figure})


class TheFarTails(unittest.TestCase):
    """The reviewer's P2-S2-C01: an exact law's tail below the reporting limit is a bound, kept, shown, placed and
    worded as the track table's are; one above the limit is exact. Through the actual law-to-report path."""

    def frozen(self, draws: int, top: bool) -> mt.MethodFigure:
        """MR5.FROZEN of the main barrel of Powerball over `draws` draws at which the seven numbers drawn were
        the method's first seven (top) or its last seven."""
        record = barrel(35, 7)
        drawn = tuple(record['ranking'][:7] if top else record['ranking'][28:])
        return figures([(record, drawn, 7 if top else 0, 0 if top else 7)] * draws)['MR5.FROZEN.MAIN']

    def test_a_tail_above_the_reporting_limit_is_the_exact_known_answer(self):
        found = self.frozen(10, True)
        self.assertEqual(found.tails.kind, fl.EXACT)
        expected = -10 * math.log(comb(35, 7))             # the least total, one way in 6,724,520 a draw
        self.assertAlmostEqual(found.tails.log_up_low, expected, delta=1e-9 * abs(expected))
        self.assertEqual(found.z, found.tails.signed_z_bounds[0])
        cells = mr.figure_cells(found, False)
        self.assertEqual(cells[3], fl.EXACT)
        self.assertAlmostEqual(cells[6], expected, delta=1e-9 * abs(expected))
        self.assertEqual(cells[12], cells[13])

    def test_a_tail_below_the_reporting_limit_is_a_bound_at_both_ends(self):
        # (1/6724520)^50 is positive but below 1e-290: only its bound is known.
        for top in (True, False):
            found = self.frozen(50, top)
            tails = found.tails
            self.assertEqual(tails.kind, fl.BOUND)
            low, high = tails.signed_z_bounds
            self.assertEqual(found.z, tails.provisional_z)
            self.assertTrue(math.isfinite(found.z), 'a bound is placed by its finite end, never by an infinity')
            self.assertEqual(found.z > 0, top)
            cells = dict(zip([part for part, _, _ in mr.FIGURE_PARTS], mr.figure_cells(found, False)))
            near = 'P_up' if top else 'P_lo'
            self.assertIsNone(cells[f'{near}_low'], 'the unknown lower end of a bound is undefined, never nought')
            self.assertGreater(cells[f'{near}_high'], 0.0, 'the conservative upper bound is kept')
            self.assertAlmostEqual(cells[f'log_{near}_high'], fl.LOG_REPORTING_BOUND, places=9)
            self.assertEqual((cells['Z_low'], cells['Z_high']), (low, high))
            text = mr.figure_text(found)
            self.assertEqual(text[2 if top else 3], rr.BELOW_LIMIT)
            self.assertEqual(text[4], rr.z_text(low, high))
            self.assertTrue(text[4].startswith('>= +' if top else '<= -'), text[4])

    def test_a_bound_is_placed_by_its_provisional_key_tagged_and_worded_and_two_bounds_are_unresolved(self):
        high_a, high_b, low_one = self.frozen(50, True), self.frozen(60, True), self.frozen(50, False)
        exact = self.frozen(10, True)
        methods = [mt.MethodRow(top=SimpleNamespace(identity=f'E_1/{name}', scored_count=n), worst_main_hits=0,
                                figures={'MR5.FROZEN.MAIN': figure})
                   for name, n, figure in (('A', 50, high_a), ('B', 60, high_b), ('C', 50, low_one), ('D', 10, exact))]
        sort = next(s for s in ms.method_sorts_of(POWERBALL) if s.identity == 'MR5.FROZEN.MAIN.Z')
        placings = {p.row_index: p for p in mt.rank(sort, methods)}
        self.assertEqual(sorted(p.rank for p in placings.values()), [1, 2, 3, 4])
        self.assertEqual(placings[2].rank, 4, 'the bound at the foot is ranked last, not left out')
        self.assertIn(ms.PROVISIONAL_KEY, placings[0].tags)
        self.assertIn(ms.ORDER_NOT_RESOLVED, placings[0].tags, 'two bounds at the top overlap')
        self.assertIn(ms.ORDER_NOT_RESOLVED, placings[1].tags)
        self.assertNotIn(ms.PROVISIONAL_KEY, placings[3].tags, 'an exact figure is placed by itself')
        # Two bounds with the same provisional key and total above luck share a rank only if they are the same
        # request (the same law and observed total): a true tie, as the track table has it (A5.3).
        same = [mt.MethodRow(top=SimpleNamespace(identity=f'E_1/{name}'), worst_main_hits=0,
                             figures={'MR5.FROZEN.MAIN': figure})
                for name, figure in (('A', high_a), ('B', replace(high_a, request=('PLACES', 35, 7, 51, 1428))),
                                     ('C', high_a))]
        self.assertEqual([(p.row_index, p.rank) for p in mt.rank(sort, same)], [(0, 1), (2, 1), (1, 3)])
        table = SimpleNamespace(methods=methods)
        for index in (0, 2):
            words = ' '.join(mr.worked_example(table, sort, [placings[index]]))
            self.assertIn('fewer than 1 method in', words)
            self.assertIn(rr.BELOW_LIMIT, words)
            self.assertIn('a bound of an exact law', words)


class TheRanks(unittest.TestCase):
    """RAT-92 2.6: competition ranks, shared only by equal keys; undefined last; a bound's key provisional."""

    def sort(self):
        return next(sort for sort in ms.method_sorts_of(POWERBALL) if sort.identity == 'MR5.FROZEN.MAIN.Z')

    def test_equal_keys_share_a_rank_and_the_total_above_luck_breaks_a_tie_on_z(self):
        exact = fl.exact_tails(-1.0, -0.5)
        methods = [a_method('E_1/A', 1.0, 2.0, exact), a_method('E_1/B', 1.0, 5.0, exact),
                   a_method('E_1/C', 'none'), a_method('E_1/D', 1.0, 5.0, exact), a_method('E_1/E', None)]
        placings = mt.rank(self.sort(), methods)
        self.assertEqual([(p.row_index, p.rank) for p in placings], [(1, 1), (3, 1), (0, 3), (2, None), (4, None)])

    def test_a_figure_that_is_a_bound_is_placed_by_its_provisional_key_and_tagged(self):
        bound = fl.Tails(-math.inf, -700.0, 0.0, 0.0, fl.BOUND)
        methods = [a_method('E_1/A', 1.0, 2.0, fl.exact_tails(-1.0, -0.5)), a_method('E_1/B', 37.0, 9.0, bound)]
        placings = mt.rank(self.sort(), methods)
        self.assertEqual([(p.row_index, p.rank, p.tags) for p in placings],
                         [(1, 1, (ms.PROVISIONAL_KEY,)), (0, 2, ())])

    def test_every_method_sort_of_each_game_is_ranked_seventeen_and_nine(self):
        self.assertEqual(len(ms.method_sorts_of(POWERBALL)), 17)
        self.assertEqual(len(ms.method_sorts_of(OZLOTTO)), 9)
        self.assertEqual((ms.distinct_method_tests(POWERBALL), ms.distinct_method_tests(OZLOTTO)), (10, 5))
        self.assertFalse(any(m.identity.endswith('.PB') for m in ms.method_measures_of(OZLOTTO)))


class OnAnInventedTree(unittest.TestCase):
    """The method table made from the stored lists of two toy methods, the second the first's order reversed."""

    @classmethod
    def setUpClass(cls):
        cls._temporary = tempfile.TemporaryDirectory()
        tree = fx.make_tree(Path(cls._temporary.name).resolve() / 'both')
        for game_id in GAMES:
            fx.write_results(tree, game_id, LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', behaviour={'reverse': True})
        code, said = fx.run_job(tree, games=GAMES)
        assert code == 0, said
        cls.tree = tree
        cls.tables = {game_id: tables_at(tree, LAST[game_id], game_id) for game_id in GAMES}

    @classmethod
    def tearDownClass(cls):
        cls._temporary.cleanup()

    def by_line(self, game_id: str) -> dict:
        return {method.top.identity: method for method in self.tables[game_id][1].methods}

    def test_the_reversed_order_mirrors_mr5_and_swaps_mr10s_two_ends(self):
        for game_id in GAMES:
            first, second = self.by_line(game_id)['E_901/TOY_A_V1'], self.by_line(game_id)['E_901/TOY_B_V1']
            self.assertGreater(first.top.scored_count, 0)
            a, b = first.figures, second.figures
            self.assertEqual(a['MR5.MAIN'].excess, -b['MR5.MAIN'].excess, game_id)
            self.assertAlmostEqual(a['MR5.MAIN'].z, -b['MR5.MAIN'].z, places=12)
            self.assertAlmostEqual(a['MR10.MAIN'].observed, b['MR10.BOTTOM.MAIN'].observed, places=12)
            self.assertAlmostEqual(a['MR10.MAIN'].expected, b['MR10.BOTTOM.MAIN'].expected, places=12)

    def test_every_figure_rests_on_the_methods_own_scored_draws_and_each_test_counts_once_in_the_game(self):
        for game_id in GAMES:
            table, methods = self.tables[game_id]
            self.assertEqual(table.methods_with_scores, methods.methods_with_scores)
            self.assertEqual(table.tests_in_scope, methods.tests_in_scope)
            self.assertEqual(table.tests_in_scope, ms.distinct_tests(table.laws) * table.tracks_with_scores
                             + ms.distinct_method_tests(table.laws) * methods.methods_with_scores)
            for method in methods.methods:
                self.assertEqual(sorted(method.figures), sorted(m.identity for m in ms.method_measures_of(table.laws)))
                mr11 = method.figures['MR11.MAIN'].extra
                self.assertEqual(sum(mr11.values()), method.top.scored_count)

    def test_a_forecast_line_read_again_that_is_not_the_recorded_one_is_refused(self):
        records = self.tables[fx.GAME][0].records
        real = mt.lists.read_list

        def altered(path, kind):
            listed = real(path, kind)
            lines = list(listed.lines)
            lines[0] = dict(lines[0], content_digest='0' * 64)
            return SimpleNamespace(lines=lines)

        with mock.patch.object(mt.lists, 'read_list', altered), self.assertRaises(mt.MethodFault) as caught:
            mt.MethodHistory(records)
        self.assertIn('not the one the records hold', str(caught.exception))

    def test_a_count_of_scored_draws_that_is_not_the_tracks_is_refused(self):
        table, _ = self.tables[fx.GAME]
        history = mt.MethodHistory(table.records)
        top = next(item.row for item in table.measured if item.row.readout == tt.TOP and item.row.scored_count)
        planted = SimpleNamespace(identity=top.identity, endpoint_draw=top.endpoint_draw,
                                  retired_from_draw=top.retired_from_draw, scored_count=top.scored_count + 1)
        self.assertEqual(mt.method_count(history, top), top.scored_count)
        with self.assertRaises(mt.MethodFault):
            mt.method_count(history, planted)

    def test_the_csv_holds_one_row_a_method_under_the_shared_columns_each_named_once_in_its_companion(self):
        for game_id in GAMES:
            _, methods = self.tables[game_id]
            names = [column.name for column in mr.columns(methods.laws)]
            self.assertEqual(len(names), len(set(names)))
            rows = list(csv.reader(io.StringIO(mr.csv_report(methods))))
            self.assertEqual(rows[0], names)
            self.assertEqual(len(rows) - 1, len(methods.methods))
            self.assertTrue(all(len(row) == len(names) for row in rows))
            text = mr.columns_text(methods.laws)
            positions = [text.index(f'\n  {name}: ') for name in names]
            self.assertEqual(positions, sorted(positions), 'every column, in the file\'s order')
            self.assertEqual(any('.PB.' in name for name in names), game_id == 'POWERBALL')

    def test_the_methods_sheet_holds_the_csvs_values_numbers_as_numbers(self):
        table, methods = self.tables['POWERBALL']
        sheet = xlsx_read.Book(wb.workbook_bytes(table, methods)).sheet(wb.METHODS_SHEET)
        rows = list(csv.DictReader(io.StringIO(mr.csv_report(methods))))
        header = sheet.row(1)
        self.assertEqual(header[0], 'line')
        kinds = {column.name: column.kind for column in mr.columns(methods.laws)}
        for number, row in enumerate(rows, start=2):
            for column, name in enumerate(header, start=1):
                value = sheet.value(number, column)
                if kinds[name] != rr.WORDS and row[name] not in ('-', 'inf', '-inf'):
                    self.assertIsInstance(value, float, f'{name}: a number is written as a number')
                if isinstance(value, float):
                    self.assertTrue(math.isclose(value, float(row[name]), rel_tol=1e-15), (name, value, row[name]))
                else:
                    self.assertEqual(value, row[name], name)

    def test_a_text_report_counts_its_methods_and_an_approximate_figure_says_so_an_exact_one_does_not(self):
        _, methods = self.tables['POWERBALL']
        sorts = {sort.identity: sort for sort in ms.method_sorts_of(methods.laws)}
        on = [sort for sort in ms.method_sorts_of(methods.laws) if sort.default_on]
        for identity, approximate in (('MR5.MAIN.Z', True), ('MR10.BOTTOM.MAIN.Z', True),
                                      ('MR5.FROZEN.MAIN.Z', False), ('MR11.MAIN.Z', False)):
            text = mr.text_report(methods, sorts[identity], on)
            flat = ' '.join(text.split())
            yardsticks = flat[flat.index('Yardsticks'):flat.index('# line')]
            lines = ms.yardsticks(2, methods.tests_in_scope)
            self.assertIn(f'METHOD RANKING - POWERBALL - through draw {methods.draw} - {identity}', text)
            self.assertIn('methods ranked in this list: 2', yardsticks)
            self.assertIn(f'0.05 shared over its 2 methods at one end is {lines["list_one_end"]:+.2f}', yardsticks)
            self.assertIn(f'the tracks\' and the methods\' ({methods.tests_in_scope} tests), at both ends: '
                          f'{lines["game_both_ends"]:+.2f}', yardsticks)
            self.assertEqual(mr.APPROXIMATE_NOTE in yardsticks, approximate, identity)
            self.assertEqual(mr.APPROXIMATE_NOTE in flat, approximate, identity)
            self.assertIn('order not resolved: the method\'s figure is a bound', flat)
            self.assertIn(f'Of these tests, {6 * methods.methods_with_scores} have approximate figures', yardsticks)
            self.assertIn('Worked example: E_901/TOY_', flat)
        self.assertIn('This list is a description, not an additional test',
                      ' '.join(mr.text_report(methods, sorts['MR10.MAIN.RATE'], on).split()))

    def test_the_mr11_report_shows_top_wins_worst_wins_and_ties_as_columns_of_its_criterion(self):
        _, methods = self.tables['POWERBALL']
        sort = next(s for s in ms.method_sorts_of(methods.laws) if s.identity == 'MR11.MAIN.Z')
        text = mr.text_report(methods, sort, [sort])
        heading = next(line for line in text.split('\n') if line.startswith('#  line'))
        self.assertLess(heading.index('TOP wins'), heading.index('WORST wins'))
        self.assertLess(heading.index('ties'), heading.index('P_up'))
        names = re.split(r'\s{2,}', heading.strip())
        for method in methods.methods:
            extra = method.figures['MR11.MAIN'].extra
            row = next(line for line in text.split('\n') if f' {method.top.identity} ' in line)
            cells = dict(zip(names, re.split(r'\s{2,}', row.strip())))
            self.assertEqual((cells['TOP wins'], cells['WORST wins'], cells['ties']),
                             (str(extra['top_wins']), str(extra['worst_wins']), str(extra['ties'])))
        other = next(s for s in ms.method_sorts_of(methods.laws) if s.identity == 'MR5.FROZEN.MAIN.Z')
        self.assertNotIn('TOP wins', mr.text_report(methods, other, [other]))

    def test_every_report_says_how_many_tests_are_approximate(self):
        # The reviewer's P2-S2-C03 (RAT-92 section 7): the actual count, 6 a Powerball method and 3 an Oz Lotto one.
        self.assertEqual((ms.approximate_method_tests(POWERBALL), ms.approximate_method_tests(OZLOTTO)), (6, 3))
        self.assertIn('Of these tests, 240 have approximate figures (MR5, MR10 and MR10.BOTTOM of 40 methods)',
                      rr.approximate_words(POWERBALL, 40))
        for game_id, each in (('POWERBALL', 6), ('OZLOTTO', 3)):
            table, methods = self.tables[game_id]
            count = each * methods.methods_with_scores
            row = next(csv.DictReader(io.StringIO(mr.csv_report(methods))))
            self.assertEqual(int(row['approximate_tests']), count)
            sort = next(s for s in ms.sorts_of(table.laws) if s.identity == 'MR7.MAIN.Z')
            self.assertIn(f'Of these tests, {count} have approximate figures',
                          ' '.join(rr.text_report(table, sort, [sort]).split()))
            sheet = xlsx_read.Book(wb.workbook_bytes(table, methods)).sheet(wb.FAIR_SHEET)
            found = {sheet.value(r, 1): sheet.value(r, 2) for r in range(1, sheet.height + 1)}
            self.assertEqual(found['Tests with approximate figures'], count)
            self.assertIn(f'Of these tests, {count} have approximate figures', found['What they are'])

    def test_the_fair_reference_gives_luck_of_mr5_and_mr11(self):
        table, methods = self.tables['POWERBALL']
        sheet = xlsx_read.Book(wb.workbook_bytes(table, methods)).sheet(wb.FAIR_SHEET)
        found = {sheet.value(row, 1): sheet.value(row, 2) for row in range(1, sheet.height + 1)}
        self.assertEqual(found['MR5.MAIN: mean rank of the drawn numbers'], 18.0)
        self.assertEqual(found['MR5.FROZEN.PB: mean place of the drawn numbers, frozen order, the Powerball'], 10.5)
        self.assertAlmostEqual(found['MR11.PB: the chance a draw of a tie'], 0.9, places=12)
        self.assertEqual(found['Distinct tests a method'], 10)

    def test_a_method_table_of_another_draw_is_refused_by_the_workbook(self):
        table, methods = self.tables['POWERBALL']
        _, other = self.tables['OZLOTTO']
        with self.assertRaises(wb.WorkbookFault):
            wb.workbook_bytes(table, other)


if __name__ == '__main__':
    unittest.main()
