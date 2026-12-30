"""Tests of E_46, the Local S-Map Nonlinear State Forecast (a restricted likeness-coordinate S-map-inspired
regression): the template's generic cases with this family's invented draws, the specification's known answers by
both routes and by a third, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md, RAT-130, sections 1, 2.3 to 2.7; made from
tests/test_research_method_template.py, as the method template's README says.)

The known answers A, B, C, Z and D are the specification's section 2.6, worked by hand there (and confirmed by the
reviewer's own solve, turns 70 and 72). The rest (the generic fixture at 53 earlier draws, and after the earlier
change) come from this file's third route, by_regression(): each number's indicator regressed directly on
(1, u_0, .., u_(E-1)) by its own normal equations, which is not the method's code (specification 2.7); the class
TheThirdRoute checks that it reproduces every hand answer.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_046.core_v1                          the family's calculation (both routes), for the known answers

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
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
# The template's folder and deploy/ are put on the path, as diagnose.py puts them, to import the cases from.
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnostic_cases as dc                               # noqa: E402  (after the path lines above)
from E_046 import core_v1                                   # noqa: E402

FAMILY = 'E_046'
GLOBAL, LOCAL = 'SMAP_E2_GLOBAL_V1', 'SMAP_E2_LOCAL_V1'
VARIANTS = (GLOBAL, LOCAL)
BASE = {GLOBAL: (1, 1), LOCAL: (3, 2)}
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.smap_scores, core_v1.smap_scores_by_classes)
F = Fraction


def by_regression(draws, low, high, lags, base):
    """This file's third route (not the method's code): for each number, minimise sum of w (y - b - c.u)^2 plus
    v W |c|^2 by its own normal equations in (b, c), with fractions, and return the level b. Positions numbered from
    1 as in section 2.3. draws: D_1 .. D_T, oldest first. Returns {number: Fraction} for every number of low..high."""
    total_draws = len(draws)
    draw = {position: set(draws[position - 1]) for position in range(1, total_draws + 1)}
    size, width = len(draws[0]), high - low + 1
    num, den = base
    library = range(lags, total_draws)
    u = {s: [size - len(draw[total_draws - l] & draw[s - l]) for l in range(lags)] for s in library}
    w = {s: F(num, den) ** (lags * size - sum(u[s])) for s in library}
    total = sum(w.values())
    ridge = F(size * size * (width - size) ** 2, width * width * (width - 1))
    rows = {s: [1] + u[s] for s in library}
    normal = [[sum(w[s] * rows[s][p] * rows[s][q] for s in library) + (ridge * total if p == q and p > 0 else 0)
               for q in range(lags + 1)] for p in range(lags + 1)]
    scores = {}
    for number in range(low, high + 1):
        rhs = [sum(w[s] * rows[s][p] * (number in draw[s + 1]) for s in library) for p in range(lags + 1)]
        scores[number] = eliminate(normal, rhs)[0]
    return scores


def eliminate(matrix, rhs):
    """Forward elimination and back substitution on fractions (a different solver from the core's Gauss-Jordan)."""
    order = len(rhs)
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    for column in range(order):
        pivot = max(range(column, order), key=lambda r: abs(rows[r][column]))
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for r in range(column + 1, order):
            factor = rows[r][column] / rows[column][column]
            rows[r] = [a - factor * b for a, b in zip(rows[r], rows[column])]
    solution = [F(0)] * order
    for r in reversed(range(order)):
        solution[r] = (rows[r][order] - sum(rows[r][c] * solution[c] for c in range(r + 1, order))) / rows[r][r]
    return solution


# The generic fixtures (specification 2.6, answer D). Powerball: main numbers in five blocks of seven, A = 1..7 to
# E = 29..35, drawn in turn; the Powerball 1, 2, 3, 4 in turn. Oz Lotto: six blocks, A to F = 36..42, drawn in turn;
# 43 to 47 never drawn as main numbers; the supplementaries 43, 44, 45, which a method never sees (they may not
# be main numbers of the same draw). 54 draws: offsets 0 to 53.
DRAWS = 54
MAIN_POWERBALL = tuple(tuple(range(1 + 7 * (o % 5), 8 + 7 * (o % 5))) for o in range(DRAWS))
MAIN_OZLOTTO = tuple(tuple(range(1 + 7 * (o % 6), 8 + 7 * (o % 6))) for o in range(DRAWS))
POWERBALLS = tuple((o % 4 + 1,) for o in range(DRAWS))
SUPPLEMENTARIES = tuple((43, 44, 45) for _ in range(DRAWS))
MAIN = {'POWERBALL': MAIN_POWERBALL, 'OZLOTTO': MAIN_OZLOTTO}
MAIN_HIGH = {'POWERBALL': 35, 'OZLOTTO': 47}
# The earlier change: draw offset 7 becomes 15..20 and 22 in both games; its Powerball (4) is left as it was.
CHANGED_DRAW_7 = (15, 16, 17, 18, 19, 20, 22)


def blocks(**groups):
    """{number: score} from ranges, for example blocks(r15_21=x) gives 15..21 the score x (low_high keys)."""
    found = {}
    for key, score in groups.items():
        low, high = (int(part) for part in key[1:].split('_'))
        found.update({number: score for number in range(low, high + 1)})
    return found


def full(listed, low, high):
    """Every number of low..high with its score: those listed, the rest 0."""
    return {number: F(listed.get(number, 0)) for number in range(low, high + 1)}


TOY_A = [[1, 2], [3, 4], [1, 2], [3, 5], [1, 6], [3, 4], [1, 2]]
TOY_B = [[1, 2], [3, 4], [1, 2], [3, 7], [1, 6], [3, 4], [1, 2]]
TOY_C = [[3], [5], [3], [7], [3], [5]]
TOY_Z = [[1, 2], [3, 4], [5, 6], [1, 3], [2, 7], [4, 5], [1, 8], [3, 6], [2, 4], [5, 7], [1, 6], [3, 8], [1, 4]]
A_GLOBAL = {1: F(-33, 1121), 2: F(-22, 1121), 3: F(1154, 1121), 4: F(381, 1121), 5: F(773, 1121), 6: F(-11, 1121)}
A_LOCAL = {1: F(-944, 50963), 2: F(-1888, 152889), 3: F(51907, 50963), 4: F(9148, 50963), 5: F(42759, 50963),
           6: F(-944, 152889)}
# Specification section 2.6: name -> (draws, low, high, E, weight base, {number: score}); every unlisted number 0.
KNOWN_ANSWERS = {
    'A GLOBAL': (TOY_A, 1, 8, 2, (1, 1), A_GLOBAL),
    'A LOCAL': (TOY_A, 1, 8, 2, (3, 2), A_LOCAL),
    'B GLOBAL': (TOY_B, 1, 8, 2, (1, 1), {**A_GLOBAL, 5: 0, 7: F(773, 1121)}),
    'B LOCAL': (TOY_B, 1, 8, 2, (3, 2), {**A_LOCAL, 5: 0, 7: F(42759, 50963)}),
    'C GLOBAL': (TOY_C, 1, 8, 2, (1, 1), {3: F(697, 746), 5: F(49, 1492), 7: F(49, 1492)}),
    'C LOCAL': (TOY_C, 1, 8, 2, (3, 2), {3: F(4693071, 4900439), 5: F(103684, 4900439), 7: F(103684, 4900439)}),
    'Z GLOBAL': (TOY_Z, 1, 8, 2, (1, 1), {1: F(-41716, 316411), 2: F(77226, 316411), 3: F(110715, 316411),
                                          4: F(28003, 316411), 5: F(9301, 13757), 6: F(7507, 316411),
                                          7: F(170186, 316411), 8: F(66978, 316411)}),
    'Z LOCAL': (TOY_Z, 1, 8, 2, (3, 2), {1: F(-777820, 7285161), 2: F(1308956, 7285161), 3: F(1875962, 7285161),
                                         4: F(440512, 7285161), 5: F(5620013, 7285161), 6: F(30208, 2428387),
                                         7: F(1626021, 2428387), 8: F(378004, 2428387)}),
    'D Powerball main GLOBAL': ([list(d) for d in MAIN_POWERBALL[:52]], 1, 35, 2, (1, 1),
                                {**blocks(r1_35=F(1, 90)), **blocks(r15_21=F(43, 45))}),
    'D Powerball main LOCAL': ([list(d) for d in MAIN_POWERBALL[:52]], 1, 35, 2, (3, 2),
                               {**blocks(r1_35=F(15887581184, 11362554095165)),
                                **blocks(r15_21=F(11299003770429, 11362554095165))}),
    'D Powerball ball GLOBAL': ([list(d) for d in POWERBALLS[:52]], 1, 20, 2, (1, 1),
                                {1: F(198, 217), 2: F(6, 217), 3: F(13, 434), 4: F(13, 434)}),
    'D Powerball ball LOCAL': ([list(d) for d in POWERBALLS[:52]], 1, 20, 2, (3, 2),
                               {1: F(8991, 9485), 2: F(156, 9485), 3: F(169, 9485), 4: F(169, 9485)}),
    'D Oz Lotto main GLOBAL': ([list(d) for d in MAIN_OZLOTTO[:52]], 1, 47, 2, (1, 1),
                               {**blocks(r1_42=F(10000, 1129447)), **blocks(r15_28=F(11250, 1129447)),
                                **blocks(r29_35=F(1076947, 1129447))}),
    'D Oz Lotto main LOCAL': ([list(d) for d in MAIN_OZLOTTO[:52]], 1, 47, 2, (3, 2),
                              {**blocks(r1_42=F(28903424000, 27523014872757)),
                               **blocks(r15_28=F(10838784000, 9174338290919)),
                               **blocks(r29_35=F(9123757298919, 9174338290919))}),
}
HAND = {name: full(listed, low, high) for name, (_, low, high, _, _, listed) in KNOWN_ANSWERS.items()}


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}}, or 'raised ...' for a route that fails."""
    found = {}
    for name, (draws, low, high, lags, base, _) in KNOWN_ANSWERS.items():
        try:
            found[name] = route([list(d) for d in draws], low, high, lags, base)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    return found


def fixture(game_id, offset, changed=False):
    """The generic fixture's draws before a target offset in one game: (main draws, Powerball draws)."""
    main = [list(CHANGED_DRAW_7) if changed and position == 7 else list(MAIN[game_id][position])
            for position in range(offset)]
    return main, [list(POWERBALLS[position]) for position in range(offset)]


def answers_at(game_id, offset, variant, changed=False):
    """The third route's answers for the generic fixture in one game, {barrel: {number: float}}."""
    main, balls = fixture(game_id, offset, changed)
    base = BASE[variant]
    return {'MAIN': {n: float(s) for n, s in by_regression(main, 1, MAIN_HIGH[game_id], 2, base).items()},
            'POWERBALL': {n: float(s) for n, s in by_regression(balls, 1, 20, 2, base).items()}}


def known_for(game_id):
    """The KnownAnswers for one game."""
    rows = {'POWERBALL': tuple(zip(MAIN_POWERBALL, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN_OZLOTTO, SUPPLEMENTARIES))}
    return dc.KnownAnswers(
        rows=rows,
        scores={(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS for offset in (52, 53)},
        score_types={GLOBAL: float, LOCAL: float},
        short_history={GLOBAL: (1, 51), LOCAL: (1, 51)},
        later_target=52,
        later_rows={'POWERBALL': {52: ((29, 30, 31, 32, 33, 34, 35), (9,)), 53: ((1, 8, 15, 22, 29, 30, 31), (10,))},
                    'OZLOTTO': {52: ((29, 30, 31, 32, 33, 34, 35), (43, 44, 45)),
                                53: ((1, 8, 15, 22, 29, 30, 31), (43, 44, 45))}},
        earlier_change=(7, {'POWERBALL': (CHANGED_DRAW_7, (4,)), 'OZLOTTO': (CHANGED_DRAW_7, (43, 44, 45))}),
        earlier_answers={(variant, 52): answers_at(game_id, 52, variant, changed=True) for variant in VARIANTS},
        supplementary_change=(2, (45, 46, 47)))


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
    chooser = random.Random(4646)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 97, 160, 60), ((1, 35, 7), (1, 47, 7), (1, 20, 1), (1, 9, 3)))]


def relabelling_respected(route):
    """True if renaming every number of the random histories renames the scores (specification section 1.2)."""
    chooser = random.Random(46)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for base in ((1, 1), (3, 2)):
            plain = route(draws, low, high, 2, base)
            renamed = route([[rename[n] for n in d] for d in draws], low, high, 2, base)
            if {rename[n]: s for n, s in plain.items()} != renamed:
                return False
    return True


class TheGenericCases(unittest.TestCase):
    """The template's cases every method keeps, on this family's invented draws, both variants and both games."""

    def test_every_generic_case_passes(self):
        for case in (dc.case_methods_load_from_the_copy, dc.case_tasks_for_another_variant_method_or_view_are_refused,
                     dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only,
                     dc.case_the_known_answers_come_out, dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly,
                     dc.case_too_little_history_is_typed, dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                     dc.case_verify_refuses_an_altered_result, dc.case_a_whole_job_forecasts_and_scores_as_expected):
            with self.subTest(case=case.__name__), tempfile.TemporaryDirectory() as folder:
                run_generic(case, SUBJECT, Path(folder))


class TheNamedInterfaceCheck(unittest.TestCase):
    """Both variants pass the template's named interface check (README: `diagnose.py E_046/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheThirdRoute(unittest.TestCase):
    """This file's direct regression gives every hand answer (so the answers it alone gives come from the same
    mathematics), and the generic fixture's answers at 52 equal answer D."""

    def test_the_direct_regression_gives_every_known_answer(self):
        self.assertEqual(answers_by(by_regression), HAND)


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 1.2 and 2.3."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_equal_the_direct_regression_on_random_histories(self):
        for draws, low, high in random_histories():
            for lags in (1, 2, 3):
                for base in ((1, 1), (3, 2)):
                    wanted = by_regression(draws, low, high, lags, base)
                    for route in ROUTES:
                        self.assertEqual(route(draws, low, high, lags, base), wanted, (route.__name__, high, lags))

    def test_the_exact_scores_add_up_to_the_draw_size(self):
        for draws, low, high in random_histories():
            for base in ((1, 1), (3, 2)):
                for route in ROUTES:
                    self.assertEqual(sum(route(draws, low, high, 2, base).values()), len(draws[0]))

    def test_the_ranking_differs_from_votes_alone(self):
        # Answer A: E_45 gives 1 the score 3 and 7 the score 0; here 1 is below nought, so it ranks below 7.
        for name in ('A GLOBAL', 'A LOCAL'):
            scores = HAND[name]
            self.assertLess(scores[1], scores[7], name)
            self.assertLess(scores[2], scores[8], name)
            self.assertLess(scores[6], scores[7], name)

    def test_equal_coordinates_everywhere_give_the_weighted_frequencies(self):
        # The present situation shares nothing with any earlier draw: every coordinate is 2, the correction vanishes
        # and each score is the share of library successors holding the number.
        draws = [[1, 2], [3, 4], [1, 2], [3, 4], [1, 2], [5, 6], [7, 8]]
        wanted = {1: F(2, 5), 2: F(2, 5), 3: F(1, 5), 4: F(1, 5), 5: F(1, 5), 6: F(1, 5), 7: F(1, 5), 8: F(1, 5)}
        for route in ROUTES:
            for base in ((1, 1), (3, 2)):
                self.assertEqual(route(draws, 1, 8, 2, base), wanted, route.__name__)

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_a_number_never_drawn_scores_zero_and_every_number_has_a_score(self):
        main, _ = fixture('OZLOTTO', 52)
        for route in ROUTES:
            scores = route(main, 1, 47, 2, (3, 2))
            self.assertEqual(sorted(scores), list(range(1, 48)))
            self.assertTrue(all(scores[n] == 0 for n in range(43, 48)))

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, lags, base in (([[1, 2, 36]] * 3, 1, 35, 2, (1, 1)), ([[1, 1]] * 3, 1, 35, 2, (1, 1)),
                                                 ([[1, 2], [3]] * 3, 1, 35, 2, (1, 1)), ([[1]] * 3, 1, 1, 2, (1, 1)),
                                                 ([[]] * 3, 1, 5, 2, (1, 1)), ([[1]] * 3, 1, 5, 0, (1, 1)),
                                                 ([[1]] * 3, 1, 5, 2, (0, 1)), ([[1]] * 2, 1, 5, 2, (1, 1)),
                                                 ([[1]] * 3, 5, 4, 2, (1, 1))):
                with self.assertRaises(ValueError, msg=(route.__name__, draws[:1], low, high, lags, base)):
                    route(draws, low, high, lags, base)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_046_planted_core')
    exec(compile(text, 'E_046_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 2.3, broken in a copy of the core, is caught by the known answers (or, for the
    relabelling rule, by the relabelling test). Each fault changes a quantity the calculation uses."""

    def caught(self, *changes, route='smap_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_the_lags_crossed_are_caught_in_both_routes(self):
        self.caught(('[size - len(sets[count - 1 - lag] & sets[s - 1 - lag]) for lag in range(lags)]',
                     '[size - len(sets[count - lags + lag] & sets[s - 1 - lag]) for lag in range(lags)]'))
        self.caught(('key = tuple(size - (present[lag] & masks[s - 1 - lag]).bit_count() for lag in range(lags))',
                     'key = tuple(size - (present[lags - 1 - lag] & masks[s - 1 - lag]).bit_count() '
                     'for lag in range(lags))'), route='smap_scores_by_classes')

    def test_only_the_newest_draw_compared_is_caught(self):
        self.caught(('[size - len(sets[count - 1 - lag] & sets[s - 1 - lag]) for lag in range(lags)]',
                     '[size - len(sets[count - 1] & sets[s - 1]) for lag in range(lags)]'))

    def test_the_library_one_position_early_is_caught(self):
        self.caught(('    library = range(lags, count)                          # positions s = E .. T - 1, numbered '
                     'from 1', '    library = range(lags - 1, count)'))

    def test_the_positions_own_draw_voting_is_caught(self):
        self.caught(('        for number in sets[s]:                            # sets[s] is D_(s+1), the position\'s '
                     'successor', '        for number in sets[s - 1]:'))

    def test_the_fit_read_at_the_mean_is_caught_in_both_routes(self):
        self.caught(('        corrected = Fraction(weights[s], total) * (1 - sum(slopes[lag] * (coordinates[s][lag] - '
                     'means[lag])', '        corrected = Fraction(weights[s], total) * (1 - 0 * sum(slopes[lag] * '
                     '(coordinates[s][lag] - means[lag])'))
        self.caught(('        factor = weight[key] * (determinant - v_denominator * sum(',
                     '        factor = weight[key] * (determinant - 0 * sum('), route='smap_scores_by_classes')

    def test_the_correction_with_its_sign_turned_is_caught_in_both_routes(self):
        self.caught(('* (1 - sum(slopes[lag]', '* (1 + sum(slopes[lag]'))
        self.caught(('(determinant - v_denominator * sum(', '(determinant + v_denominator * sum('),
                    route='smap_scores_by_classes')

    def test_weights_of_the_distance_instead_of_the_likeness_are_caught(self):
        self.caught(('weights = {s: numerator ** (lags * size - sum(coordinates[s])) * denominator ** '
                     'sum(coordinates[s])', 'weights = {s: numerator ** sum(coordinates[s]) * denominator ** '
                     '(lags * size - sum(coordinates[s]))'))

    def test_unweighted_means_and_covariance_are_caught(self):
        self.caught(('    means = [Fraction(sum(weights[s] * coordinates[s][lag] for s in library), total) '
                     'for lag in range(lags)]', '    means = [Fraction(sum(coordinates[s][lag] for s in library), '
                     'len(library)) for lag in range(lags)]'))

    def test_no_ridge_is_caught(self):
        self.caught(('    ridge = Fraction(v_numerator, v_denominator)', '    ridge = Fraction(0)'))

    def test_a_wrong_solution_of_the_system_is_caught(self):
        self.caught(('    return [rows[r][order] for r in range(order)]',
                     '    return [rows[r][order] * Fraction(9, 10) for r in range(order)]'))

    def test_a_wrong_ridge_constant_is_caught(self):
        self.caught(('    return size * size * (width - size) ** 2, width * width * (width - 1)',
                     '    return 2304, 42875'))

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core(('    return scores\r\n\r\n\r\ndef _bits', '    return {n: s + n % 2 for n, s in '
                                'scores.items()}\r\n\r\n\r\ndef _bits'))
        self.assertFalse(relabelling_respected(planted.smap_scores))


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

    def test_the_local_base_of_e45_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "weight_base=(3, 2), minimum_earlier_draws=52)",
                    "weight_base=(2, 1), minimum_earlier_draws=52)", 'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "'SMAP_E2_GLOBAL_V1': VariantSettings(situation_draws=2, weight_base=(1, 1), "
                    "minimum_earlier_draws=52)",
                    "'SMAP_E2_GLOBAL_V1': VariantSettings(situation_draws=2, weight_base=(1, 1), "
                    "minimum_earlier_draws=51)", 'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
