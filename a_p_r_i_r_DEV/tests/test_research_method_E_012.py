"""Tests of E_12, Hidden Markov Propensity Regimes in its spectral form (regime-inspired; no fitted model): the
template's generic cases with this family's invented draws, the specification's known answers by both routes and by
a third route written here, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md, RAT-132, sections 1, 2.3 to 2.7; made from
tests/test_research_method_template.py, as the method template's README says.)

The known answers A12, B12 and C12 are the specification's section 2.6, worked by hand there (and confirmed by the
reviewer's own calculation, turn 82). The rest (the generic fixture's answers) come from this file's own plain
reading of section 2.3, by_definition(): the link matrix built entry by entry from its definition in fractions and
applied three times, which is not the method's code (the third route of section 2.7); the class TheDefinition checks
that it reproduces every hand answer.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_012.core_v1                          the family's calculation (both routes), for the known answers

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
from E_012 import core_v1                                   # noqa: E402

FAMILY = 'E_012'
W1, W8 = 'REGIME_W1_P3_V1', 'REGIME_W8_P3_V1'
VARIANTS = (W1, W8)
WINDOW = {W1: 1, W8: 8}
POWER = 3
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.regime_scores, core_v1.regime_scores_by_matrix)
F = Fraction


def by_definition(draws, low, high, window, power):
    """This file's own plain reading of section 2.3 (not the method's code; the third route of 2.7): departures
    y_s(i) = [i in D_s] - f_i as fractions; the link matrix C(i, j) = (1/N) x the sum over the library s = W + 1 ..
    T - W of g_s(i) y_s(j) + y_s(i) g_s(j), entry by entry; then C applied `power` times to g_(T+1).
    Returns {number: Fraction} for every number of low..high."""
    numbers = list(range(low, high + 1))
    total = len(draws)
    library = range(window + 1, total - window + 1)               # positions numbered from 1, as in 2.3
    if not library:
        return {i: F(0) for i in numbers}
    rate = {i: F(sum(1 for d in draws if i in d), total) for i in numbers}
    y = {s: {i: (1 if i in draws[s - 1] else 0) - rate[i] for i in numbers} for s in range(1, total + 1)}
    g = {s: {i: sum((y[s - l][i] for l in range(1, window + 1)), F(0)) for i in numbers}
         for s in range(window + 1, total + 2)}
    link = {(i, j): sum((g[s][i] * y[s][j] + y[s][i] * g[s][j] for s in library), F(0)) / len(library)
            for i in numbers for j in numbers}
    vector = g[total + 1]
    for _ in range(power):
        vector = {i: sum((link[(i, j)] * vector[j] for j in numbers), F(0)) for i in numbers}
    return vector


# The specification's section 2.6. A12 and B12: a toy barrel 1..4, two drawn, eight draws.
TOY = [[1, 2], [2, 4], [1, 3], [2, 4], [1, 2], [1, 3], [3, 4], [3, 4]]
# C12: seven of 35, 60 draws, P = 1..7 five times, then Q = 8..14 five times, and so on; the one-number barrel the
# same pattern on 3 and 5.
P_SET, Q_SET = list(range(1, 8)), list(range(8, 15))
C12_MAIN = [P_SET if s % 10 < 5 else Q_SET for s in range(60)]
C12_BALL = [[3] if s % 10 < 5 else [5] for s in range(60)]


def sides(p_score, q_score, low=1, high=35, p=P_SET, q=Q_SET):
    """{number: score}: p_score on P, q_score on Q, 0 elsewhere."""
    return {n: (F(p_score) if n in p else F(q_score) if n in q else F(0)) for n in range(low, high + 1)}


# name -> (draws, low, high, W, P, {number: score})
KNOWN_ANSWERS = {
    'A12 W1 P3': (TOY, 1, 4, 1, 3, {1: F(7, 54), 2: F(-1, 18), 3: F(1, 18), 4: F(-7, 54)}),
    'A12 W1 P1': (TOY, 1, 4, 1, 1, {1: F(1, 6), 2: F(-1, 6), 3: F(1, 6), 4: F(-1, 6)}),
    'B12 W2 P3': (TOY, 1, 4, 2, 3, {1: F(-3, 8), 2: F(7, 8), 3: F(-7, 8), 4: F(3, 8)}),
    'C12 main W1': (C12_MAIN, 1, 35, 1, 3, sides(F(-1000188, 24389), F(1000188, 24389))),
    'C12 main W8': (C12_MAIN, 1, 35, 8, 3, sides(F(14706125, 10648), F(-14706125, 10648))),
    'C12 ball W1': (C12_BALL, 1, 20, 1, 3, sides(F(-2916, 24389), F(2916, 24389), 1, 20, [3], [5])),
}
HAND = {name: answer for name, (_, _, _, _, _, answer) in KNOWN_ANSWERS.items()}


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}}, or 'raised ...' for a route that fails."""
    found = {}
    for name, (draws, low, high, window, power, _) in KNOWN_ANSWERS.items():
        try:
            found[name] = route([list(d) for d in draws], low, high, window, power)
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


ROWS = {'POWERBALL': invented('POWERBALL', 1212), 'OZLOTTO': invented('OZLOTTO', 2121)}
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
    window = WINDOW[variant]
    found = {'MAIN': {n: float(s) for n, s in by_definition(main, 1, MAIN_HIGH[game_id], window, POWER).items()}}
    if game_id == 'POWERBALL':
        found['POWERBALL'] = {n: float(s) for n, s in by_definition(balls, 1, 20, window, POWER).items()}
    return found


def known_for(game_id):
    """The KnownAnswers for one game."""
    rows = {name: ROWS[name] for name in MAIN_HIGH}
    main_2, others_2 = ROWS['OZLOTTO'][2]
    supplementary = tuple(n for n in range(1, 48) if n not in main_2 and n not in others_2)[:3]
    return dc.KnownAnswers(
        rows=rows,
        scores={(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS for offset in (52, 53)},
        score_types={W1: float, W8: float},
        short_history={W1: (1, 51), W8: (1, 51)},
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
    chooser = random.Random(1212)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 61, 70, 40), ((1, 35, 7), (1, 47, 7), (1, 20, 1), (1, 9, 3)))]


def relabelling_respected(route):
    """True if renaming every number of the random histories renames the scores (specification section 1.2)."""
    chooser = random.Random(12)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for window in (1, 8):
            plain = route(draws, low, high, window, POWER)
            renamed = route([[rename[n] for n in d] for d in draws], low, high, window, POWER)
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
    """Both variants pass the template's named interface check (README: `diagnose.py E_012/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheDefinition(unittest.TestCase):
    """This file's own reading of section 2.3 gives every hand answer."""

    def test_the_plain_reading_gives_every_known_answer(self):
        self.assertEqual(answers_by(by_definition), HAND)


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 1.2 and 2.3."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_agree_with_the_plain_reading_on_random_histories(self):
        for draws, low, high in random_histories():
            for window in (1, 2, 8):
                for power in (1, 3):
                    wanted = by_definition(draws, low, high, window, power)
                    for route in ROUTES:
                        self.assertEqual(route(draws, low, high, window, power), wanted,
                                         (route.__name__, high, window, power))

    def test_the_scores_add_up_to_nought(self):
        for draws, low, high in random_histories():
            for window in (1, 8):
                for route in ROUTES:
                    self.assertEqual(sum(route(draws, low, high, window, POWER).values()), 0)

    def test_a_number_never_drawn_scores_nought(self):
        for route in ROUTES:
            scores = route([list(d) for d in C12_MAIN], 1, 35, 1, POWER)
            self.assertTrue(all(scores[n] == 0 for n in range(15, 36)))
        chooser = random.Random(47)
        missing = [chooser.sample(range(1, 47), 7) for _ in range(60)]          # 47 never drawn
        for route in ROUTES:
            for window in (1, 8):
                self.assertEqual(route(missing, 1, 47, window, POWER)[47], 0)

    def test_too_short_a_history_gives_noughts(self):
        for route in ROUTES:
            self.assertEqual(route([[1], [2]], 1, 3, 1, POWER), {1: 0, 2: 0, 3: 0}, route.__name__)
            self.assertEqual(route([[1]] * 16, 1, 3, 8, POWER), {1: 0, 2: 0, 3: 0}, route.__name__)

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, window, power in (([[1, 2, 36]], 1, 35, 1, 3), ([[1, 1]], 1, 35, 1, 3),
                                                    ([[1]], 1, 35, 0, 3), ([[1]], 1, 35, 1, 0),
                                                    ([[1]], 5, 4, 1, 3), ([[1], [1, 2]], 1, 35, 1, 3)):
                with self.assertRaises(ValueError):
                    route(draws, low, high, window, power)


# The first route's last lines, which also appear (but not followed by the second route) in the second route.
FIRST_SCALE = ('    scale = count ** (2 * power + 1) * positions ** power\r\n'
               '    return {low + index: Fraction(vector[index], scale) for index in range(width)}\r\n\r\n\r\n'
               'def regime_scores_by_matrix')


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_012_planted_core')
    exec(compile(text, 'E_012_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 2.3, broken in a copy of the core, is caught by the known answers (or, for the
    relabelling rule, by the relabelling test). Each fault changes a quantity the calculation uses."""

    def caught(self, *changes, route='regime_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_the_last_window_kept_in_the_library_is_caught_in_both_routes(self):
        self.caught(('        for d in range(window, count - window):        # library',
                     '        for d in range(window, count):        # library'),
                    ('    positions = count - 2 * window                    # N',
                     '    positions = count - window                    # N'))
        self.caught(('    for d in range(window, count - window):\r\n        g, y = evidence(d), departures[d]',
                     '    for d in range(window, count):\r\n        g, y = evidence(d), departures[d]'),
                    route='regime_scores_by_matrix')

    def test_rates_over_other_draws_than_the_earlier_ones_are_caught(self):
        self.caught(('    for draw in members:\r\n        for index in draw:\r\n            often[index] += 1',
                     '    for draw in members[:-1]:\r\n        for index in draw:\r\n            often[index] += 1'))

    def test_a_window_holding_the_positions_own_draw_is_caught(self):
        self.caught(('            held = windows[d]\r\n', '            held = windows[d + 1]\r\n'))

    def test_one_direction_only_is_caught_in_both_routes(self):
        self.caught(('                sparse[index] += beta\r\n', '                pass\r\n'),
                    ('            constant += window * alpha + beta', '            constant += window * alpha'))
        self.caught(('    matrix = [[product[row][column] + product[column][row]',
                     '    matrix = [[2 * product[row][column]'), route='regime_scores_by_matrix')

    def test_one_application_instead_of_three_is_caught(self):
        self.caught(('    for _ in range(power):\r\n        counted', '    for _ in range(1):\r\n        counted'),
                    (FIRST_SCALE, FIRST_SCALE.replace('count ** (2 * power + 1) * positions ** power',
                                                      'count ** 3 * positions')))

    def test_the_present_evidence_taken_one_draw_early_is_caught(self):
        self.caught(('    present = windows[count]', '    present = windows[count - 1]'))

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core((FIRST_SCALE, FIRST_SCALE.replace('Fraction(vector[index], scale)',
                                                                 'Fraction(vector[index], scale) + (low + index) % 2')))
        self.assertFalse(relabelling_respected(planted.regime_scores))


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

    def test_the_second_variants_window_cut_to_four_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "VariantSettings(window=8, power=3,",
                    "VariantSettings(window=4, power=3,", 'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "'REGIME_W1_P3_V1': VariantSettings(window=1, power=3, minimum_earlier_draws=52)",
                    "'REGIME_W1_P3_V1': VariantSettings(window=1, power=3, minimum_earlier_draws=51)",
                    'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
