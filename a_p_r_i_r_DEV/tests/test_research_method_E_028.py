"""Tests of E_28, Markov Transitions of Draw Summaries: the template's generic cases with this family's invented
draws, the specification's known answers by both routes and by a third route written here, the band table of the
real barrels, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md, RAT-133, sections 1, 3.3 to 3.7; made from
tests/test_research_method_template.py, as the method template's README says.)

The known answers A28, B28 and C28 are the specification's section 3.6, worked by hand there (and confirmed by the
reviewer's own calculation, turn 82); the band table of the real barrels is section 3.3's, with the counts of k-sets
the reviewer computed on its own (turn 82). The rest (the generic fixture's answers) come from this file's own plain
reading of section 3.3, by_definition(): for each number, the table of the other numbers' sets built afresh (no
number taken out of a table, no prefix or suffix), which is not the method's code (the "count of its own" of 3.6);
for small barrels it is also checked against a listing of every k-set.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_028.core_v1                          the family's calculation (both routes), for the known answers

What uses it
    The project's test suite.
"""
import random
import shutil
import sys
import tempfile
import types
import unittest
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
# The template's folder and deploy/ are put on the path, as diagnose.py puts them, to import the cases from.
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnostic_cases as dc                               # noqa: E402  (after the path lines above)
from E_028 import core_v1                                   # noqa: E402

FAMILY = 'E_028'
SUM_V, EDGE_V, ODD_V = 'SUMMARY_SUM_B3_V1', 'SUMMARY_EDGE_B3_V1', 'SUMMARY_ODD_B3_V1'
VARIANTS = (SUM_V, EDGE_V, ODD_V)
SUMMARY = {SUM_V: 'SUM', EDGE_V: 'EDGE', ODD_V: 'ODD'}
BANDS = 3
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.summary_scores, core_v1.summary_scores_by_splits)
F = Fraction


def weight(number, summary, low, high):
    """Section 3.1's weights, written here: the number, twice its distance from the middle, or 1 if odd."""
    return {'SUM': number, 'EDGE': abs(2 * number - low - high), 'ODD': number % 2}[summary]


def fair_by_listing(low, high, k, summary):
    """Every k-set listed (small barrels only): ({value: k-sets}, {number: {value: k-sets holding it}})."""
    totals, holding = {}, {n: {} for n in range(low, high + 1)}
    for chosen in combinations(range(low, high + 1), k):
        value = sum(weight(n, summary, low, high) for n in chosen)
        totals[value] = totals.get(value, 0) + 1
        for n in chosen:
            holding[n][value] = holding[n].get(value, 0) + 1
    return totals, holding


def sets_by_value(numbers, k, summary, low, high):
    """{value: how many k-sets of `numbers`} by a table built afresh over exactly those numbers."""
    table = [{0: 1}] + [{} for _ in range(k)]
    for n in numbers:
        w = weight(n, summary, low, high)
        for j in range(k, 0, -1):
            for value, ways in list(table[j - 1].items()):
                table[j][value + w] = table[j].get(value + w, 0) + ways
    return table[k]


_PLAIN = {}


def fair_by_own_count(low, high, k, summary):
    """The same as fair_by_listing for any barrel: the k-sets by a table over every number; those holding a number
    i by a table built afresh over the other numbers, for k - 1 of them. Kept for the file's run (a test aid)."""
    key = (low, high, k, summary)
    if key not in _PLAIN:
        numbers = list(range(low, high + 1))
        totals = sets_by_value(numbers, k, summary, low, high)
        holding = {}
        for n in numbers:
            others = sets_by_value([m for m in numbers if m != n], k - 1, summary, low, high)
            w = weight(n, summary, low, high)
            holding[n] = {value + w: ways for value, ways in others.items()}
        _PLAIN[key] = (totals, holding)
    return _PLAIN[key]


def plain_edges(totals):
    """Section 3.3, step 2, written here: for j = 1, 2 the value whose running count is nearest to j thirds of all
    k-sets, the lower of two equally near."""
    values = sorted(totals)
    everything = sum(totals.values())
    running = {}
    so_far = 0
    for value in values:
        so_far += totals[value]
        running[value] = so_far
    return [min(values, key=lambda v: (abs(3 * running[v] - j * everything), v)) for j in (1, 2)]


def by_definition(draws, low, high, summary, fair=fair_by_own_count):
    """This file's own plain reading of section 3.3 (not the method's code). Returns {number: Fraction}."""
    numbers = range(low, high + 1)
    k = len(draws[0])
    totals, holding = fair(low, high, k, summary)
    edges = plain_edges(totals)

    def band(value):
        return (value > edges[0]) + (value > edges[1])
    in_band = {}
    for value, ways in totals.items():
        in_band[band(value)] = in_band.get(band(value), 0) + ways
    chance = {c: {n: F(sum(w for v, w in holding[n].items() if band(v) == c), total) for n in numbers}
              for c, total in in_band.items()}
    states = [band(sum(weight(n, summary, low, high) for n in d)) for d in draws]
    library = list(range(len(draws) - 1))
    now = states[-1]
    alike = [s for s in library if states[s] == now]
    if not alike:
        return {n: F(0) for n in numbers}
    excess = {c: F(sum(1 for s in alike if states[s + 1] == c), len(alike))
              - F(sum(1 for s in library if states[s + 1] == c), len(library)) for c in chance}
    return {n: sum((excess[c] * chance[c][n] for c in chance), F(0)) for n in numbers}


# The specification's section 3.6: name -> (draws, low, high, summary, {number: score}).
TOY = [[2, 4], [1, 6], [2, 4], [2, 5], [1, 5], [2, 4], [4, 5], [4, 5]]
BALL = [[3], [15], [4], [16], [9], [2], [18], [5]]
KNOWN_ANSWERS = {
    'A28 SUM': (TOY, 1, 6, 'SUM', {1: F(-2, 7), 2: F(-1, 6), 3: F(2, 21), 4: F(-1, 21), 5: F(1, 14), 6: F(1, 3)}),
    'A28 EDGE': (TOY, 1, 6, 'EDGE', {1: F(3, 140), 2: F(-3, 140), 3: F(0), 4: F(0), 5: F(-3, 140), 6: F(3, 140)}),
    'A28 ODD': (TOY, 1, 6, 'ODD', {n: F(1, 21) if n % 2 else F(-1, 21) for n in range(1, 7)}),
    'B28 SUM': ([[1, 2], [1, 3], [1, 2], [5, 6]], 1, 6, 'SUM', {n: F(0) for n in range(1, 7)}),
    'C28 SUM': (BALL, 1, 20, 'SUM', {n: F(-3, 49) if n <= 7 else F(-1, 42) if n <= 13 else F(4, 49)
                                     for n in range(1, 21)}),
}
HAND = {name: answer for name, (_, _, _, _, answer) in KNOWN_ANSWERS.items()}
# Section 3.3's band table for the real barrels: (low, high, k, summary) -> (edges, k-sets in bands 0, 1, 2).
BAND_TABLE = {
    (1, 35, 7, 'SUM'): ([115, 136], (2258682, 2207156, 2258682)),
    (1, 35, 7, 'EDGE'): ([110, 132], (2170434, 2303463, 2250623)),
    (1, 35, 7, 'ODD'): ([3, 4], (3131060, 2080800, 1512660)),
    (1, 47, 7, 'SUM'): ([153, 182], (21113564, 20664371, 21113564)),
    (1, 47, 7, 'EDGE'): ([148, 178], (20495922, 21322082, 21073495)),
    (1, 47, 7, 'ODD'): ([3, 4], (29877529, 18818646, 14195324)),
    (1, 20, 1, 'SUM'): ([7, 13], (7, 6, 7)),
    (1, 20, 1, 'EDGE'): ([5, 13], (6, 8, 6)),
    (1, 20, 1, 'ODD'): ([0, 0], (10, 0, 10)),
}


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}}, or 'raised ...' for a route that fails."""
    found = {}
    for name, (draws, low, high, summary, _) in KNOWN_ANSWERS.items():
        try:
            found[name] = route([list(d) for d in draws], low, high, summary, BANDS)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    return found


# The generic fixtures: seeded invented draws, 54 of each game (offsets 0 to 53); Oz Lotto's three supplementaries
# (which a method never sees) chosen among the numbers not drawn as main numbers.
DRAWS = 54
MAIN_HIGH = {'POWERBALL': 35, 'OZLOTTO': 47}


def invented(game_id, seed):
    """54 invented rows (main numbers, other numbers) for one game, from a fixed seed."""
    chooser = random.Random(seed)
    rows = []
    for _ in range(DRAWS):
        main = tuple(sorted(chooser.sample(range(1, MAIN_HIGH[game_id] + 1), 7)))
        if game_id == 'POWERBALL':
            rows.append((main, (chooser.randint(1, 20),)))
        else:
            rest = [n for n in range(1, 48) if n not in main]
            rows.append((main, tuple(sorted(chooser.sample(rest, 3)))))
    return tuple(rows)


ROWS = {'POWERBALL': invented('POWERBALL', 2828), 'OZLOTTO': invented('OZLOTTO', 8282)}
# The earlier change: draw offset 7 becomes 15..20 and 22 (its other numbers chosen to stay legal).
CHANGED_DRAW_7 = (15, 16, 17, 18, 19, 20, 22)
CHANGED_OTHERS_7 = {'POWERBALL': (4,), 'OZLOTTO': (43, 44, 45)}


def fixture(game_id, offset, changed=False):
    """The generic fixture's draws before a target offset in one game: (main draws, Powerball draws)."""
    rows = list(ROWS[game_id][:offset])
    if changed:
        rows[7] = (CHANGED_DRAW_7, CHANGED_OTHERS_7[game_id])
    return [list(main) for main, _ in rows], [[others[0]] for _, others in rows]


def answers_at(game_id, offset, variant, changed=False):
    """The plain reading's answers for the generic fixture in one game, {barrel: {number: float}}."""
    main, balls = fixture(game_id, offset, changed)
    summary = SUMMARY[variant]
    found = {'MAIN': {n: float(s) for n, s in by_definition(main, 1, MAIN_HIGH[game_id], summary).items()}}
    if game_id == 'POWERBALL':
        found['POWERBALL'] = {n: float(s) for n, s in by_definition(balls, 1, 20, summary).items()}
    return found


def known_for(game_id):
    """The KnownAnswers for one game."""
    rows = {name: ROWS[name] for name in MAIN_HIGH}
    main_2, others_2 = ROWS['OZLOTTO'][2]
    supplementary = tuple(n for n in range(1, 48) if n not in main_2 and n not in others_2)[:3]
    return dc.KnownAnswers(
        rows=rows,
        scores={(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS for offset in (52, 53)},
        score_types={variant: float for variant in VARIANTS},
        short_history={variant: (1, 51) for variant in VARIANTS},
        later_target=52,
        later_rows={'POWERBALL': {52: ((29, 30, 31, 32, 33, 34, 35), (9,)), 53: ((1, 8, 15, 22, 29, 30, 31), (10,))},
                    'OZLOTTO': {52: ((29, 30, 31, 32, 33, 34, 35), (43, 44, 45)),
                                53: ((1, 8, 15, 22, 29, 30, 31), (43, 44, 45))}},
        earlier_change=(7, {name: (CHANGED_DRAW_7, CHANGED_OTHERS_7[name]) for name in MAIN_HIGH}),
        earlier_answers={(variant, 52): answers_at(game_id, 52, variant, changed=True) for variant in VARIANTS},
        supplementary_change=(2, supplementary))


KNOWN = {game_id: known_for(game_id) for game_id in MAIN_HIGH}
# The two cases that compare the scores themselves need each game's own answers; they are run one game at a time.
BY_GAME = (dc.case_the_known_answers_come_out, dc.case_later_draws_change_nothing_and_an_earlier_one_does)


def run_generic(case, subject, folder):
    """Run one generic case: a case of BY_GAME once a game, with dc.GAMES narrowed to that game while it runs (the
    case loops over that tuple); any other case once, on both games."""
    if case not in BY_GAME:
        case(dc.Report(), subject, KNOWN['POWERBALL'], folder)
        return
    games = dc.GAMES
    try:
        for game_id in games:
            dc.GAMES = (game_id,)
            (folder / game_id).mkdir()
            case(dc.Report(), subject, KNOWN[game_id], folder / game_id)
    finally:
        dc.GAMES = games


def random_histories():
    """Invented random histories (a fixed seed): (draws, low, high), 7 from 35, 7 from 47, 1 from 20 and 3 from 9."""
    chooser = random.Random(2828)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 61, 70, 40), ((1, 35, 7), (1, 47, 7), (1, 20, 1), (1, 9, 3)))]


class TheGenericCases(unittest.TestCase):
    """The template's cases every method keeps, on this family's invented draws, every variant and both games."""

    def test_every_generic_case_passes(self):
        for case in (dc.case_methods_load_from_the_copy, dc.case_tasks_for_another_variant_method_or_view_are_refused,
                     dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only,
                     dc.case_the_known_answers_come_out, dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly,
                     dc.case_too_little_history_is_typed, dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                     dc.case_verify_refuses_an_altered_result, dc.case_a_whole_job_forecasts_and_scores_as_expected):
            with self.subTest(case=case.__name__), tempfile.TemporaryDirectory() as folder:
                run_generic(case, SUBJECT, Path(folder))


class TheNamedInterfaceCheck(unittest.TestCase):
    """Every variant passes the template's named interface check (README: `diagnose.py E_028/<VARIANT>`)."""

    def test_every_variant_passes_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheDefinition(unittest.TestCase):
    """This file's own reading of section 3.3 gives every hand answer, and its count agrees with a listing."""

    def test_the_plain_reading_gives_every_known_answer(self):
        self.assertEqual({name: by_definition([list(d) for d in draws], low, high, summary)
                          for name, (draws, low, high, summary, _) in KNOWN_ANSWERS.items()}, HAND)

    def test_the_own_count_agrees_with_a_listing_of_every_k_set(self):
        for low, high, k in ((1, 6, 2), (1, 8, 3), (2, 9, 4), (1, 10, 5), (1, 9, 1)):
            for summary in core_v1.SUMMARIES:
                self.assertEqual(fair_by_own_count(low, high, k, summary), fair_by_listing(low, high, k, summary))


class TheBands(unittest.TestCase):
    """Section 3.3's band table, the decoder's identities, and the one-of-20 ODD states (C28-01)."""

    def test_both_routes_find_the_band_table_of_the_real_barrels(self):
        for (low, high, k, summary), (edges, counts) in BAND_TABLE.items():
            totals, holding = core_v1._fair_counts(low, high, k, summary)
            self.assertEqual(core_v1._edges(totals, BANDS), edges, (high, k, summary))
            found = [sum(t for v, t in totals.items() if core_v1._band(v, edges) == band) for band in range(BANDS)]
            self.assertEqual(tuple(found), counts, (high, k, summary))
            self.assertEqual(sum(found), comb(high - low + 1, k))
            self.assertEqual(plain_edges(fair_by_own_count(low, high, k, summary)[0]), edges)

    def test_each_bands_chances_add_to_k_and_mix_to_the_fair_rate(self):
        for (low, high, k, summary), (edges, counts) in BAND_TABLE.items():
            totals, holding = core_v1._fair_counts(low, high, k, summary)
            everything = sum(counts)
            for number in range(low, high + 1):
                held = [sum(t for v, t in holding[number].items() if core_v1._band(v, edges) == band)
                        for band in range(BANDS)]
                self.assertEqual(F(sum(held), everything), F(k, high - low + 1))
            for band in range(BANDS):
                if counts[band]:
                    held = sum(sum(t for v, t in holding[n].items() if core_v1._band(v, edges) == band)
                               for n in range(low, high + 1))
                    self.assertEqual(held, k * counts[band])

    def test_the_one_of_twenty_odd_states_are_bands_0_and_2(self):
        totals, _ = core_v1._fair_counts(1, 20, 1, 'ODD')
        edges = core_v1._edges(totals, BANDS)
        self.assertEqual(edges, [0, 0])
        self.assertEqual(sorted({core_v1._band(v, edges) for v in totals}), [0, 2])
        draws = [[n] for n in (1, 2, 4, 3, 6, 8, 5, 7, 9, 2)]
        for route in ROUTES:
            scores = route(draws, 1, 20, 'ODD', BANDS)
            self.assertEqual(scores, by_definition(draws, 1, 20, 'ODD'), route.__name__)
            self.assertEqual(len({scores[n] for n in range(1, 21, 2)}), 1)
            self.assertEqual(len({scores[n] for n in range(2, 21, 2)}), 1)

    def test_the_weights_are_the_specifications(self):
        for number in range(1, 48):
            for summary in core_v1.SUMMARIES:
                self.assertEqual(core_v1._weight(number, summary, 1, 47), weight(number, summary, 1, 47))


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 1.2 and 3.3."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_agree_with_the_plain_reading_on_random_histories(self):
        for draws, low, high in random_histories():
            for summary in core_v1.SUMMARIES:
                wanted = by_definition(draws, low, high, summary)
                for route in ROUTES:
                    self.assertEqual(route(draws, low, high, summary, BANDS), wanted, (route.__name__, high, summary))

    def test_the_scores_add_up_to_nought(self):
        for draws, low, high in random_histories():
            for summary in core_v1.SUMMARIES:
                for route in ROUTES:
                    self.assertEqual(sum(route(draws, low, high, summary, BANDS).values()), 0)

    def test_a_history_in_one_band_scores_nought(self):
        draws = [[1, 2, 3, 4, 5, 6, 7], [2, 3, 4, 5, 6, 7, 8]] * 30           # every total in band 0
        for route in ROUTES:
            self.assertEqual(set(route(draws, 1, 35, 'SUM', BANDS).values()), {0})

    def test_the_mirror_symmetries(self):
        for draws, low, high in random_histories()[:3]:
            mirrored = [[low + high - n for n in d] for d in draws]
            for route in ROUTES:
                edge = route(draws, low, high, 'EDGE', BANDS)
                self.assertTrue(all(edge[n] == edge[low + high - n] for n in range(low, high + 1)))
                self.assertEqual(route(mirrored, low, high, 'EDGE', BANDS), edge)
                plain = route(draws, low, high, 'SUM', BANDS)
                self.assertEqual(route(mirrored, low, high, 'SUM', BANDS),
                                 {n: plain[low + high - n] for n in range(low, high + 1)})

    def test_odd_gives_two_levels(self):
        for draws, low, high in random_histories():
            for route in ROUTES:
                scores = route(draws, low, high, 'ODD', BANDS)
                self.assertEqual(len({scores[n] for n in range(low, high + 1, 2)}), 1)
                self.assertEqual(len({scores[n] for n in range(low + 1, high + 1, 2)}), 1)

    def test_too_short_a_history_gives_noughts(self):
        for route in ROUTES:
            self.assertEqual(route([[1, 2]], 1, 6, 'SUM', BANDS), {n: 0 for n in range(1, 7)}, route.__name__)

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, summary, bands in (([[1, 2, 36]], 1, 35, 'SUM', 3), ([[1, 1]], 1, 35, 'SUM', 3),
                                                     ([[1]], 1, 35, 'RANGE', 3), ([[1]], 1, 35, 'SUM', 1),
                                                     ([[1]], 5, 4, 'SUM', 3), ([[1], [1, 2]], 1, 35, 'SUM', 3)):
                with self.assertRaises(ValueError):
                    route(draws, low, high, summary, bands)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_028_planted_core')
    exec(compile(text, 'E_028_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3.3, broken in a copy of the core, is caught by the known answers. Each fault changes a
    quantity the calculation uses (C28-01: no fault that only relabels the same partition)."""

    def caught(self, *changes, route='summary_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_edge_measured_from_the_lowest_number_is_caught(self):
        self.caught(("        return abs(2 * number - (low + high))", "        return number - low"))

    def test_odd_replaced_by_a_multiple_of_three_is_caught(self):
        planted = planted_core(("        return number % 2\r\n", "        return int(number % 3 == 0)\r\n"))
        found = planted.summary_scores([list(d) for d in TOY], 1, 6, 'ODD', BANDS)
        self.assertEqual(found, {1: F(-5, 756), 2: F(-5, 756), 3: F(5, 378), 4: F(-5, 756), 5: F(-5, 756),
                                 6: F(5, 378)})
        self.assertNotEqual(found, HAND['A28 ODD'])

    def test_the_higher_of_two_equally_near_edges_is_caught_in_both_routes(self):
        self.caught(('            if best is None or distance < best[0]:',
                     '            if best is None or distance <= best[0]:'))
        self.caught(("key=lambda t: (abs(bands * below[t] - j * everything), t))",
                     "key=lambda t: (abs(bands * below[t] - j * everything), -t))"), route='summary_scores_by_splits')

    def test_a_band_counted_at_or_below_its_edge_is_caught(self):
        self.caught(('    return sum(1 for edge in edges if value > edge)',
                     '    return sum(1 for edge in edges if value >= edge)'))

    def test_the_present_state_taken_one_draw_early_is_caught_in_both_routes(self):
        self.caught(('    now = states[-1]\r\n    seen = sum', '    now = states[-2]\r\n    seen = sum'))
        self.caught(('    now = states[-1]\r\n    seen, library', '    now = states[-2]\r\n    seen, library'),
                    route='summary_scores_by_splits')

    def test_the_excess_over_the_fair_share_is_caught(self):
        self.caught(('        excess = Fraction(after, seen) - Fraction(base, pairs)',
                     '        excess = Fraction(after, seen) - Fraction(band_total[band], sum(band_total.values()))'))

    def test_the_base_rate_of_the_state_itself_is_caught(self):
        self.caught(('        base = sum(1 for s in range(pairs) if states[s + 1] == band)',
                     '        base = sum(1 for s in range(pairs) if states[s] == band)'))

    def test_a_decoder_by_the_fair_share_of_each_number_is_caught(self):
        self.caught(('    decoder = {band: {number: Fraction(sum(times for value, times in holding[number].items()\r\n'
                     '                                           if _band(value, edges) == band), total) '
                     'for number in numbers}',
                     '    decoder = {band: {number: Fraction(size, high - low + 1) for number in numbers}'))


def planted_family(old: str, new: str, name: str = 'core_v1.py'):
    """A copy of the living family with one fault planted in one of its files. Returns (the temporary folder to
    remove, the Subject of the planted copy)."""
    folder = Path(tempfile.mkdtemp())
    shutil.copytree(dc.LIVING_METHODS / FAMILY, folder / FAMILY, ignore=shutil.ignore_patterns('__pycache__'))
    path = folder / FAMILY / name
    text = path.read_bytes().decode('ascii')
    assert text.count(old) == 1, (name, old)
    path.write_bytes(text.replace(old, new).encode('ascii'))
    return folder, dc.living_subject(FAMILY, VARIANTS, folder)


class PlantedFaultsAtTheInterfaceAreCaught(unittest.TestCase):
    """Faults that only the engine shows: each planted in a copy of the family is caught by the generic case that
    claims to catch it."""

    def caught(self, case, old, new, name='core_v1.py'):
        """Plant a fault and require the case to fail."""
        folder, subject = planted_family(old, new, name)
        try:
            with self.assertRaises(dc.CaseFailed), tempfile.TemporaryDirectory() as work:
                run_generic(case, subject, Path(work))
        finally:
            shutil.rmtree(folder)

    def test_the_edge_variant_given_the_sum_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "VariantSettings(summary='EDGE', bands=3,",
                    "VariantSettings(summary='SUM', bands=3,", 'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "'SUMMARY_SUM_B3_V1': VariantSettings(summary='SUM', bands=3, minimum_earlier_draws=52)",
                    "'SUMMARY_SUM_B3_V1': VariantSettings(summary='SUM', bands=3, minimum_earlier_draws=51)",
                    'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
