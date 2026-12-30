"""Tests of E_61, the Guided-Particle Circulation on the ring of the numbers (de Broglie-Bohm pilot-wave inspired):
the template's generic cases with this family's invented draws, the specification's known answers by both routes
(the choice of crests and signed step as well as every score), and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E61_Method_Specification_v0_2.md, RAT-123, sections 3 to 6 and 8; made from
tests/test_research_method_template.py, as the method template's README says.)

Answers Q, R, O and T are the specification's, worked by hand there (and checked by the reviewer's own exact sums,
stage 6 shared document, turn 33). The main barrels (rings of 35 and 47) have no hand-worked answers: theirs are
worked out here by this file's own plain function, by_definition(), written from section 3's formulas as direct
sums of complex products with single loops, its own list of signed steps and its own reading of the tie rule
(visiting the candidates in the rule's order and keeping only a strictly greater power); it imports nothing of
either route, and answers Q, R, O and T and the reviewer's constant-ball sums prove it.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_061.core_v1                          the family's calculation (both routes), for the known answers
    _shared.wave_fit_v1                    COSINE, the frozen table (for this file's own plain function)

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
from E_061 import core_v1                                   # noqa: E402
from _shared.wave_fit_v1 import COSINE                      # noqa: E402

FAMILY = 'E_061'
K1, K3 = 'DBB_LABEL_RING_K1_V1', 'DBB_LABEL_RING_K3_V1'
VARIANTS = (K1, K3)
CRESTS = {K1: 1, K3: 3}
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.ring_wave_scores, core_v1.ring_wave_scores_by_draws)
F = Fraction


def by_definition(draws, low, high, crests):
    """This file's plain reading of section 3 (not the method's code). Returns ((h, signed m), {number: Fraction},
    the number of distinct signed steps searched).

    Z(h, m) is the sum, over every earlier draw and every number i in it, of the complex product
    (c[h pos(i)] + i c[h pos(i) - 128]) * (c[m lag] + i c[m lag - 128]), indices mod 512, lag 1 the newest draw.
    The candidates are visited in the rule's own order (|m| upwards, then h upwards, then +m before -m) and one
    replaces the kept one only with a strictly greater power, so that every tie goes to the earlier in that order.
    """
    count, size, drawn = len(draws), high - low + 1, len(draws[0])
    lowest = -(-1024 // count)                                 # ceiling(1024 / T), two full periods in the history
    steps = []
    for magnitude in range(lowest, 257):
        steps.append(magnitude)
        if magnitude != 256:
            steps.append(-magnitude)                           # +256 and -256 are one step
    order = sorted(((abs(m), h, m < 0, m) for m in steps for h in range(1, crests + 1)))

    def pos(j):
        return (1024 * (j - low) + size) // (2 * size) % 512

    kept = None
    for _, h, _, m in order:
        real = imaginary = 0
        for s, draw in enumerate(draws):
            lag = count - s
            for i in draw:
                a, b = COSINE[h * pos(i) % 512], COSINE[(h * pos(i) - 128) % 512]
                c, d = COSINE[m * lag % 512], COSINE[(m * lag - 128) % 512]
                real += a * c - b * d
                imaginary += a * d + b * c
        power = real * real + imaginary * imaginary
        if kept is None or power > kept[0]:
            kept = (power, h, m, real, imaginary)
    _, h, m, real, imaginary = kept
    scores = {j: F(real * COSINE[h * pos(j) % 512] + imaginary * COSINE[(h * pos(j) - 128) % 512],
                   count * drawn * 10 ** 18) for j in range(low, high + 1)}
    return (h, m), scores, len(set(steps))


def cycle(balls, count=104):
    """The Powerball barrel going round `balls` in turn for `count` draws, oldest first."""
    return [[balls[t % len(balls)]] for t in range(count)]


# Section 6, worked by hand: name -> (draws, {variant: ((h, signed m), {number: score})}); every number not listed
# scores as its place says (listed: the numbers the specification names).
Q_SCORES = {1: F(1), 6: F(0), 11: F(-1), 16: F(0), 2: F(118691, 125000)}
HAND = {
    'Q (1, 6, 11, 16)': (cycle((1, 6, 11, 16)), {K1: ((1, 128), Q_SCORES), K3: ((1, 128), Q_SCORES)}),
    'R (1, 16, 11, 6)': (cycle((1, 16, 11, 6)), {K1: ((1, -128), Q_SCORES), K3: ((1, -128), Q_SCORES)}),
    'O (1, 11)': (cycle((1, 11)), {K1: ((1, 256), {1: F(1), 11: F(-1), 6: F(0), 16: F(0)}),
                                   K3: ((1, 256), {1: F(1), 11: F(-1), 6: F(0), 16: F(0)})}),
    'T (1, 6)': (cycle((1, 6)), {K1: ((1, 256), {1: F(1, 2), 16: F(1, 2), 6: F(-1, 2), 11: F(-1, 2)}),
                                 K3: ((2, 256), {1: F(1), 11: F(1), 6: F(-1), 16: F(-1)})}),
    # The reviewer's sign-tie fixture (turn 33): ball 1 for 104 draws; both variants choose (1, +12), with
    # Zc = 1632017000000 and Zs = 13232041000000, so 1 (place 0) scores Zc / (104 * 10^12) and 6 (place 128)
    # scores Zs / (104 * 10^12). At m = +12 and -12 the power is the same: the positive step wins.
    'constant ball 1': ([[1]] * 104, {K1: ((1, 12), {1: F(1632017, 104000000), 6: F(13232041, 104000000)}),
                                      K3: ((1, 12), {1: F(1632017, 104000000), 6: F(13232041, 104000000)})}),
}


def hand_answers(route):
    """Every hand answer as a route gives it: {(name, variant): (choice, {listed number: score})}, or 'raised'."""
    found = {}
    for name, (draws, by_variant) in HAND.items():
        for variant, (_, listed) in by_variant.items():
            try:
                choice, scores = route(draws, 1, 20, CRESTS[variant])[:2]
                found[name, variant] = (choice, {j: scores[j] for j in listed})
            except Exception as error:              # a planted fault may raise; that is a catch too
                found[name, variant] = f'raised {type(error).__name__}'
    return found


WANTED = {(name, variant): answer for name, (_, by_variant) in HAND.items() for variant, answer in by_variant.items()}


# The invented draws of the generic cases. Main numbers: a run of seven neighbours that moves on five numbers a
# draw round the ring of 1..35 (draw t holds 5t + 1 .. 5t + 7, wrapping past 35 to 1); Oz Lotto has the same main
# numbers (all legal there; 36 to 47 never drawn, its ring is of 47) and the supplementaries 40, 41, 42, which a
# method never sees. The Powerball alternates 1 and 6 (answer T, which tells the two variants apart). 107 draws:
# offsets 0 to 106.
DRAWS = 107
MAIN = tuple(tuple(sorted((5 * t + i) % 35 + 1 for i in range(7))) for t in range(DRAWS))
POWERBALLS = tuple(((1, 6)[t % 2],) for t in range(DRAWS))
SUPPLEMENTARIES = tuple((40, 41, 42) for _ in range(DRAWS))
MAIN_HIGH = {'POWERBALL': 35, 'OZLOTTO': 47}
# The earlier change: draw offset 100 (5 * 100 = 500 = 10 mod 35: numbers 11 to 17) becomes 11 to 16 and 30; its
# Powerball (1) is left as it was.
CHANGED_DRAW_100 = (11, 12, 13, 14, 15, 16, 30)


def fixture(offset, changed=False):
    """The generic fixture's draws before a target offset: (main draws, Powerball draws)."""
    main = [list(CHANGED_DRAW_100) if changed and t == 100 else list(MAIN[t]) for t in range(offset)]
    return main, [list(POWERBALLS[t]) for t in range(offset)]


def answers_at(game_id, offset, variant, changed=False):
    """by_definition()'s answers for the generic fixture in one game, {barrel: {number: float}} (the main ring is of
    35 numbers in Powerball and of 47 in Oz Lotto, so the scores differ; Oz Lotto has no Powerball barrel)."""
    main, balls = fixture(offset, changed)
    crests = CRESTS[variant]
    return {'MAIN': {j: float(s) for j, s in by_definition(main, 1, MAIN_HIGH[game_id], crests)[1].items()},
            'POWERBALL': {j: float(s) for j, s in by_definition(balls, 1, 20, crests)[1].items()}}


ANSWERS = {game_id: {(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS
                     for offset in (104, 106)} for game_id in MAIN_HIGH}
CHANGED = {game_id: {(variant, 104): answers_at(game_id, 104, variant, changed=True) for variant in VARIANTS}
           for game_id in MAIN_HIGH}


def known_for(game_id):
    """The KnownAnswers for one game (the main rings differ in size, so each game has its own answers)."""
    return dc.KnownAnswers(
        rows={'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))},
        scores=ANSWERS[game_id],
        score_types={K1: float, K3: float},
        short_history={K1: (1, 103), K3: (1, 103)},
        later_target=104,
        later_rows={'POWERBALL': {104: ((20, 21, 22, 23, 24, 25, 26), (9,)), 105: ((1, 2, 3, 4, 5, 6, 7), (10,))},
                    'OZLOTTO': {104: ((20, 21, 22, 23, 24, 25, 26), (43, 44, 45)),
                                105: ((1, 2, 3, 4, 5, 6, 7), (43, 44, 45))}},
        earlier_change=(100, {'POWERBALL': (CHANGED_DRAW_100, (1,)), 'OZLOTTO': (CHANGED_DRAW_100, (40, 41, 42))}),
        earlier_answers=CHANGED[game_id],
        supplementary_change=(2, (43, 44, 45)))


KNOWN = {game_id: known_for(game_id) for game_id in MAIN_HIGH}
# The two cases that compare the scores themselves need each game's own answers; they are run one game at a time.
# The other cases use the answers' targets only (the same in both games) and are run on both games together.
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
    """Invented random histories (a fixed seed): (draws, low, high), 7 from 35, 7 from 47 and 1 from 20, of 40, 45
    and 60 draws (short, for by_definition()'s single loops)."""
    chooser = random.Random(6161)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((40, 45, 60), ((1, 35, 7), (1, 47, 7), (1, 20, 1)))]


RANDOM = {(index, crests): by_definition(draws, low, high, crests)[:2]
          for index, (draws, low, high) in enumerate(random_histories()) for crests in (1, 3)}


def random_answers(route):
    """The random histories as a route gives them: {(index, crests): (choice, scores)}, or 'raised ...'."""
    found = {}
    for index, (draws, low, high) in enumerate(random_histories()):
        for crests in (1, 3):
            try:
                found[index, crests] = route(draws, low, high, crests)[:2]
            except Exception as error:              # a planted fault may raise; that is a catch too
                found[index, crests] = f'raised {type(error).__name__}'
    return found


def quarter_turn_respected(route):
    """True if adding 5 to every ball of an invented Powerball history (16 to 20 wrapping to 1 to 5), a quarter turn
    of the ring of 20, leaves the choice as it was and moves every score with its number (section 4)."""
    chooser = random.Random(61)
    draws = [[chooser.randint(1, 20)] for _ in range(150)]
    turned = [[(ball[0] + 4) % 20 + 1] for ball in draws]
    for crests in (1, 3):
        choice, scores = route(draws, 1, 20, crests)[:2]
        choice_turned, scores_turned = route(turned, 1, 20, crests)[:2]
        if choice_turned != choice or any(scores_turned[(j + 4) % 20 + 1] != scores[j] for j in scores):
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
    """Both variants pass the template's named interface check (README: `diagnose.py E_061/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheDefinition(unittest.TestCase):
    """This file's plain function gives the hand-worked answers and searches 493 distinct signed steps at T = 104
    (10 to 255 in both directions, and 256 once)."""

    def test_the_plain_function_gives_every_hand_answer(self):
        self.assertEqual(hand_answers(by_definition), WANTED)

    def test_the_plain_function_searches_493_distinct_steps(self):
        self.assertEqual(by_definition(cycle((1, 6)), 1, 20, 1)[2], 493)


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, the choice compared as well as the scores, and the rules
    of sections 3 to 5."""

    def test_both_routes_give_every_hand_answer_choice_and_scores(self):
        for route in ROUTES:
            self.assertEqual(hand_answers(route), WANTED, route.__name__)

    def test_both_routes_give_the_plain_functions_choice_and_scores_on_random_histories(self):
        for route in ROUTES:
            self.assertEqual(random_answers(route), RANDOM, route.__name__)

    def test_both_routes_examine_every_candidate_once(self):
        # 493 signed steps at T = 104, each with every h: _better() is asked once a candidate.
        for name in ('ring_wave_scores', 'ring_wave_scores_by_draws'):
            for crests in (1, 3):
                self.assertEqual(candidates_examined(planted_core(), name, crests), 493 * crests, (name, crests))

    def test_a_quarter_turn_of_the_ring_turns_the_scores(self):
        for route in ROUTES:
            self.assertTrue(quarter_turn_respected(route), route.__name__)

    def test_a_renaming_that_is_not_a_turn_changes_the_forecast(self):
        draws, low, high = random_histories()[0]
        swap = {1: 2, 2: 1}
        renamed = [[swap.get(n, n) for n in draw] for draw in draws]
        for route in ROUTES:
            _, plain = route(draws, low, high, 1)
            _, after = route(renamed, low, high, 1)
            self.assertNotEqual({swap.get(n, n): s for n, s in plain.items()}, after, route.__name__)

    def test_the_places_on_the_ring(self):
        self.assertEqual([core_v1.place(j, 1, 20) for j in (1, 2, 6, 11, 16, 20)], [0, 26, 128, 256, 384, 486])
        self.assertEqual([core_v1.place(j, 1, 35) for j in (1, 2, 35)], [0, 15, 497])

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, crests in (([[1]] * 10, 1, 20, 4), ([[1]] * 3, 1, 20, 1), ([[21]] * 10, 1, 20, 1),
                                             ([[1, 2], [1]] * 5, 1, 20, 1), ([[1, 1]] * 10, 1, 20, 1),
                                             ([[1]] * 10, 5, 4, 1)):
                with self.assertRaises(ValueError):
                    route(draws, low, high, crests)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_061_planted_core')
    exec(compile(text, 'E_061_planted_core', 'exec'), module.__dict__)
    return module


def candidates_examined(module, route, crests):
    """How many candidates (h, signed m) a route of a (planted) core puts to the tie rule on answer T at T = 104."""
    asked = []
    rule = module._better

    def counting(new, old):
        asked.append(new[1:])
        return rule(new, old)
    module._better = counting
    getattr(module, route)(cycle((1, 6)), 1, 20, crests)
    return len(asked)


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3, broken in a copy of the core, is caught by the known answers (the hand answers and
    the plain function's answers on the random histories, the choice compared as well as the scores)."""

    def caught(self, *changes, route='ring_wave_scores'):
        """Plant faults and require some known answer to differ."""
        planted = getattr(planted_core(*changes), route)
        self.assertTrue(hand_answers(planted) != WANTED or random_answers(planted) != RANDOM)

    def test_the_place_taken_from_the_number_without_the_rings_size_is_caught(self):
        self.caught(('    return (2 * STEPS * (number - low) + size) // (2 * size) % STEPS',
                     '    return (number - low) % STEPS'))

    def test_the_sine_and_cosine_of_the_place_exchanged_is_caught_in_both_routes(self):
        self.caught(('                c = COSINE[(h * places[number]) % STEPS]\r\n'
                     '                q = COSINE[(h * places[number] - QUARTER) % STEPS]',
                     '                q = COSINE[(h * places[number]) % STEPS]\r\n'
                     '                c = COSINE[(h * places[number] - QUARTER) % STEPS]'))
        self.caught(('                draw_c[lag - 1] += COSINE[turned % STEPS]\r\n'
                     '                draw_s[lag - 1] += COSINE[(turned - QUARTER) % STEPS]',
                     '                draw_s[lag - 1] += COSINE[turned % STEPS]\r\n'
                     '                draw_c[lag - 1] += COSINE[(turned - QUARTER) % STEPS]'),
                    route='ring_wave_scores_by_draws')

    def test_one_direction_left_out_is_caught_by_answer_r(self):
        planted = planted_core(('            if step != NYQUIST:\r\n'
                                '                candidates.append((-step, backward_c, backward_s))',
                                '            pass'))
        self.assertNotEqual(hand_answers(planted.ring_wave_scores)['R (1, 16, 11, 6)', K1],
                            WANTED['R (1, 16, 11, 6)', K1])

    def test_the_turns_sign_reversed_is_caught(self):
        self.caught(('        t_s = [COSINE[(signed * lag - QUARTER) % STEPS] for lag in range(1, count + 1)]',
                     '        t_s = [COSINE[(-signed * lag - QUARTER) % STEPS] for lag in range(1, count + 1)]'),
                    route='ring_wave_scores_by_draws')

    def test_the_target_counted_as_lag_1_is_caught_in_both_routes(self):
        self.caught(('            lags.setdefault(number, []).append(lag)',
                     '            lags.setdefault(number, []).append(lag - 1)'))
        self.caught(('        t_c = [COSINE[(signed * lag) % STEPS] for lag in range(1, count + 1)]',
                     '        t_c = [COSINE[(signed * lag) % STEPS] for lag in range(count)]'),
                    ('        t_s = [COSINE[(signed * lag - QUARTER) % STEPS] for lag in range(1, count + 1)]',
                     '        t_s = [COSINE[(signed * lag - QUARTER) % STEPS] for lag in range(count)]'),
                    route='ring_wave_scores_by_draws')

    def test_a_tie_sent_to_more_crests_is_caught_by_answer_o(self):
        self.caught(('    return (abs(new[1]), new[2], new[1] < 0) < (abs(old[1]), old[2], old[1] < 0)',
                     '    return (abs(new[1]), -new[2], new[1] < 0) < (abs(old[1]), -old[2], old[1] < 0)'))

    def test_a_tie_sent_to_the_larger_step_is_caught(self):
        self.caught(('    return (abs(new[1]), new[2], new[1] < 0) < (abs(old[1]), old[2], old[1] < 0)',
                     '    return (-abs(new[1]), new[2], new[1] < 0) < (-abs(old[1]), old[2], old[1] < 0)'))

    def test_a_tie_sent_to_the_negative_step_is_caught_by_the_constant_ball(self):
        planted = planted_core(('    return (abs(new[1]), new[2], new[1] < 0) < (abs(old[1]), old[2], old[1] < 0)',
                                '    return (abs(new[1]), new[2], new[1] > 0) < (abs(old[1]), old[2], old[1] > 0)'))
        for route in ('ring_wave_scores', 'ring_wave_scores_by_draws'):
            found = hand_answers(getattr(planted, route))
            self.assertEqual(found['constant ball 1', K1][0], (1, -12), route)

    def test_step_256_counted_twice_is_caught_by_the_count_of_candidates(self):
        planted = planted_core(('            if step != NYQUIST:\r\n', '            if True:\r\n'))
        self.assertEqual(candidates_examined(planted, 'ring_wave_scores', 1), 494)
        planted = planted_core(('[-m for m in range(first, NYQUIST)]', '[-m for m in range(first, NYQUIST + 1)]'))
        self.assertEqual(candidates_examined(planted, 'ring_wave_scores_by_draws', 1), 494)

    def test_the_bands_lowest_step_wrong_is_caught(self):
        # Three steps too low lets in m = 7, where the constant ball's power is greater than at 12.
        self.caught(('    for step in range(lowest_step(count), NYQUIST + 1):',
                     '    for step in range(lowest_step(count) - 3, NYQUIST + 1):'))


def planted_family(old: str, new: str, name: str = 'core_v1.py'):
    """A copy of the living family and the shared helper with one fault planted in one file of the family. Returns
    (the temporary folder to remove, the Subject of the planted copy)."""
    folder = Path(tempfile.mkdtemp())
    shutil.copytree(dc.LIVING_METHODS / FAMILY, folder / FAMILY, ignore=shutil.ignore_patterns('__pycache__'))
    helper = dc.LIVING_METHODS / '_shared' / 'wave_fit_v1.py'
    (folder / '_shared').mkdir()
    shutil.copyfile(helper, folder / '_shared' / helper.name)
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

    def test_the_secondary_variant_held_to_one_crest_is_caught_by_answer_t(self):
        self.caught(dc.case_the_known_answers_come_out, "'DBB_LABEL_RING_K3_V1': VariantSettings(crests=3,",
                    "'DBB_LABEL_RING_K3_V1': VariantSettings(crests=1,", 'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed, "'DBB_LABEL_RING_K1_V1': VariantSettings(crests=1, "
                    "minimum_earlier_draws=104)", "'DBB_LABEL_RING_K1_V1': VariantSettings(crests=1, "
                    "minimum_earlier_draws=103)", 'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
