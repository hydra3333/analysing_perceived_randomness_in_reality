"""Tests of E_57, the Fixed-Size Determinantal Seven-Set Model (fermion-style; de Broglie-Bohm pilot-wave inspired):
the template's generic cases with this family's invented draws, the specification's known answers by both routes,
and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E57_Method_Specification_v0_2.md, RAT-124, sections 3, 5, 6 and 8; made from
tests/test_research_method_template.py, as the method template's README says.)

Where the answers come from. Toys B and S, the laws of three and the half-rounding cases are worked by hand in the
specification's section 6. The reviewer's independent exact answers (stage 6 shared document, turn 49) give toy B's
dynamic chances, a five-number chance fixture at three leans, and an eleven-draw lopsided fixture (seven steps and
eight differ; the newest draw swapped reverses the lean). The generic fixture's answers are worked out here by this
file's own plain forms: plain_attribute() (counts by plain loops from 1-based draws, an L D L' solve in fractions,
normalised every step) and plain_chances() (the law's weights (1 + A) * product of q / (1 + a) in fractions, summed
number by number); they import nothing of either route, and every hand and reviewer answer proves them; the chances
are also checked against listing every set on small barrels.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_057.core_v1                          the family's calculation (both routes), for the known answers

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
from math import prod
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
# The template's folder and deploy/ are put on the path, as diagnose.py puts them, to import the cases from.
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnostic_cases as dc                               # noqa: E402  (after the path lines above)
from E_057 import core_v1                                   # noqa: E402

FAMILY = 'E_057'
DYNAMIC, STATIC = 'DPP_BALANCE_DYNAMIC_V1', 'DPP_RIVALS_STATIC_V1'
VARIANTS = (DYNAMIC, STATIC)
READOUT = {DYNAMIC: 'DYNAMIC', STATIC: 'STATIC'}
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
F = Fraction


def plain_attribute(draws, low, high, steps=8):
    """This file's plain reading of section 3, steps 1 to 7 (not the method's code): {number: Fraction}."""
    numbers = list(range(low, high + 1))
    total_draws = len(draws)
    held = {i: sum(1 for d in draws if i in d) for i in numbers}
    both = {(i, j): sum(1 for d in draws if i in d and j in d) for i in numbers for j in numbers}
    active = [i for i in numbers if held[i] * (total_draws - held[i]) > 0]
    result = {i: F(0) for i in numbers}
    if not active:
        return result
    cov = {(i, j): total_draws * both[i, j] - held[i] * held[j] for i in active for j in active}
    g = {i: cov[i, i] for i in active}
    opposed = {(i, j): F(cov[i, j] ** 2, g[i] * g[j]) for i in active for j in active if i < j and cov[i, j] < 0}
    if not opposed:
        return result
    strongest = max(opposed.values())
    pairs = [pair for pair, value in opposed.items() if value == strongest]
    g_sum = sum(g.values())
    u = {x: F(sum(g_sum * ((x == i) + (x == j)) - (g[i] + g[j]) for i, j in pairs)) for x in active}
    if not any(u.values()):
        return result
    # M = T G + diag(g) on the active numbers, factorised M = L D L' once, in fractions.
    size = len(active)
    matrix = [[F(total_draws * cov[i, j] + (g[i] if i == j else 0)) for j in active] for i in active]
    lower = [[F(0)] * size for _ in range(size)]
    diag = [F(0)] * size
    for j in range(size):
        diag[j] = matrix[j][j] - sum(lower[j][r] ** 2 * diag[r] for r in range(j))
        lower[j][j] = F(1)
        for i in range(j + 1, size):
            lower[i][j] = (matrix[i][j] - sum(lower[i][r] * lower[j][r] * diag[r] for r in range(j))) / diag[j]
    vector = [u[i] for i in active]
    for _ in range(steps):
        right = [g[active[x]] * vector[x] for x in range(size)]
        y = [F(0)] * size
        for i in range(size):
            y[i] = right[i] - sum(lower[i][r] * y[r] for r in range(i))
        z = [F(0)] * size
        for i in range(size - 1, -1, -1):
            z[i] = y[i] / diag[i] - sum(lower[r][i] * z[r] for r in range(i + 1, size))
        largest = max(abs(value) for value in z)
        if largest == 0:
            return result
        vector = [value / largest for value in z]
    largest = max(abs(value) for value in vector)
    return result | {active[x]: vector[x] / largest for x in range(size)}


def plain_64ths(value):
    """To the nearest 64th, halves away from nought, written another way."""
    scaled = abs(value) * 64
    whole = int(scaled) + (1 if scaled - int(scaled) >= F(1, 2) else 0)
    return whole if value >= 0 else -whole


def plain_law(sixty_fourths, lean, drawn):
    """The dynamic law's ingredients as section 2.5 writes them: a_i = m_i / (128 k), q_i = 1 - z (m_i / 64) / 2."""
    a = {i: F(m, 128 * drawn) for i, m in sixty_fourths.items()}
    q = {i: 1 - lean * F(m, 64) / 2 for i, m in sixty_fourths.items()}
    return a, q


def plain_chances(a, q, drawn):
    """Each number's chance of inclusion under weights (1 + A_S) * product over S of q / (1 + a), by summing over
    the other numbers with two coefficient lists (sets counted, and the same each times its A)."""
    numbers = sorted(a)
    weight = {i: q[i] / (1 + a[i]) for i in numbers}

    def lists(skip):
        counted = [F(1)] + [F(0)] * drawn
        summed = [F(0)] * (drawn + 1)
        for j in numbers:
            if j == skip:
                continue
            new_counted, new_summed = counted[:], summed[:]
            for r in range(1, drawn + 1):
                new_counted[r] += weight[j] * counted[r - 1]
                new_summed[r] += weight[j] * (summed[r - 1] + a[j] * counted[r - 1])
            counted, summed = new_counted, new_summed
        return counted, summed
    counted, summed = lists(None)
    total = counted[drawn] + summed[drawn]
    chances = {}
    for i in numbers:
        counted, summed = lists(i)
        chances[i] = weight[i] * ((1 + a[i]) * counted[drawn - 1] + summed[drawn - 1]) / total
    return chances


def listed_chances(a, q, drawn):
    """The same by listing every set (small barrels only)."""
    weights = {s: (1 + sum(a[i] for i in s)) * prod(q[i] / (1 + a[i]) for i in s)
               for s in combinations(sorted(a), drawn)}
    total = sum(weights.values())
    return {i: sum(w for s, w in weights.items() if i in s) / total for i in a}


def plain_scores(draws, low, high, readout):
    """Every number's score by this file's plain forms: frequency for one ball; the attribute; or the chances."""
    drawn = len(draws[0])
    if drawn == 1:
        return {i: F(sum(1 for d in draws if i in d), len(draws)) for i in range(low, high + 1)}
    u = plain_attribute(draws, low, high)
    if readout == 'STATIC':
        return u
    m = {i: plain_64ths(value) for i, value in u.items()}
    totals = [sum(m[i] for i in d) for d in draws]
    lean = (totals[-1] - F(sum(totals), len(totals))) / (128 * drawn)
    return plain_chances(*plain_law(m, lean, drawn), drawn)


def core_chances(module, route, m, lean, drawn):
    """A chance route of a core (or planted copy) given m and the lean z directly, through its own law_weights-style
    whole numbers: b_i = 128 Zd - Zn m_i, c_i = 128 k + m_i with z = Zn / Zd."""
    base = 128 * drawn
    zn, zd = lean.numerator * base, lean.denominator * base
    b = {i: 128 * zd - zn * mi for i, mi in m.items()}
    c = {i: base + mi for i, mi in m.items()}
    return getattr(module, route)(m, b, c, base, drawn)


TOY_B = [[x, y] for _ in range(2) for x in (1, 2) for y in (3, 4, 5, 6)]
TOY_S = [[x, y] for _ in range(4) for x in (1, 2) for y in (3, 4)]
ELEVEN = [[1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [2, 5], [3, 4], [3, 5], [4, 5], [1, 2], [1, 4]]
ELEVEN_SWAPPED = ELEVEN[:7] + [[1, 4], [4, 5], [1, 2], [3, 5]]          # (1, 4) and (3, 5) exchanged
D8 = F(-9373069310043928204841941844, 10102080849182250219726349903)
D35 = F(-5080793718801574395703881058, 10102080849182250219726349903)
S7_1 = F(-18249391722247167461608916, 19682999756658174395842095)
S7_35 = F(-660435993696955645617726, 1312199983777211626389473)
# Whole-history answers: name -> (draws, low, high, readout, steps, {number: score}).
HAND = {
    'toy B static': (TOY_B, 1, 6, 'STATIC', 8, {1: F(1), 2: F(1), 3: F(-2, 3), 4: F(-2, 3), 5: F(-2, 3), 6: F(-2, 3)}),
    'toy B dynamic': (TOY_B, 1, 6, 'DYNAMIC', 8, {1: F(242039, 710709), 2: F(242039, 710709),
                                                   **{j: F(234335, 710709) for j in (3, 4, 5, 6)}}),
    'toy S static': (TOY_S, 1, 4, 'STATIC', 8, {j: F(0) for j in range(1, 5)}),
    'toy S dynamic': (TOY_S, 1, 4, 'DYNAMIC', 8, {j: F(1, 2) for j in range(1, 5)}),
    'all inactive static': ([[1, 2]] * 6, 1, 4, 'STATIC', 8, {j: F(0) for j in range(1, 5)}),
    'all inactive dynamic': ([[1, 2]] * 6, 1, 4, 'DYNAMIC', 8, {j: F(1, 2) for j in range(1, 5)}),
    'eleven static, 8 steps': (ELEVEN, 1, 5, 'STATIC', 8, {1: D8, 2: F(1), 3: D35, 4: F(1), 5: D35}),
    'eleven static, 7 steps': (ELEVEN, 1, 5, 'STATIC', 7, {1: S7_1, 2: F(1), 3: S7_35, 4: F(1), 5: S7_35}),
    'eleven dynamic': (ELEVEN, 1, 5, 'DYNAMIC', 8, {
        1: F(3418375310500, 8393875103716), 2: F(3327587418511, 8393875103716), 3: F(3357100029955, 8393875103716),
        4: F(3327587418511, 8393875103716), 5: F(3357100029955, 8393875103716)}),
    'eleven swapped dynamic': (ELEVEN_SWAPPED, 1, 5, 'DYNAMIC', 8, {
        1: F(38240222178340, 103218796902244), 2: F(44816774266159, 103218796902244),
        3: F(39281911546915, 103218796902244), 4: F(44816774266159, 103218796902244),
        5: F(39281911546915, 103218796902244)}),
    'one ball by frequency': ([[3], [5], [3], [7]], 1, 8, 'DYNAMIC', 8, {3: F(1, 2), 5: F(1, 4), 7: F(1, 4)}),
}
# Chance-layer answers: name -> ({number: m}, z, k, {number: chance}). The law of three by hand (section 6: a =
# (0, 1/4, 1/4), so m = (0, 64, 64) with k = 2); the reviewer's five-number fixture at three leans (turn 49).
FIVE = {1: 64, 2: -64, 3: 32, 4: -32, 5: 0}
CHANCES = {
    'law of three': ({1: 0, 2: 64, 3: 64}, F(0), 2, {1: F(25, 37), 2: F(49, 74), 3: F(49, 74)}),
    'five, lean +1/4': (FIVE, F(1, 4), 2, {1: F(1547, 4222), 2: F(1851, 4222), 3: F(1615, 4222),
                                            4: F(1751, 4222), 5: F(1680, 4222)}),
    'five, no lean': (FIVE, F(0), 2, {1: F(3849, 9524), 2: F(3833, 9524), 3: F(3809, 9524), 4: F(3777, 9524),
                                       5: F(3780, 9524)}),
    'five, lean -1/4': (FIVE, F(-1, 4), 2, {1: F(33480, 76060), 2: F(27748, 76060), 3: F(31807, 76060),
                                             4: F(28845, 76060), 5: F(30240, 76060)}),
}
# The tilt of three by hand (section 6): no attribute (m = 0), weights q = (1, 1, 2): sets weigh 1, 2, 2. Given to
# the chance routes directly as b and c, since it is not a tilt the fitted variant can make.
TILT_OF_THREE = ({1: 0, 2: 0, 3: 0}, {1: 1, 2: 1, 3: 2}, {1: 8, 2: 8, 3: 8}, 8, 2, {1: F(3, 5), 2: F(3, 5), 3: F(4, 5)})


def run_scores(module, draws, low, high, readout, steps, second_route):
    """One whole-history score through a (planted) core, by one route, with a chosen number of steps."""
    if steps == 8:
        return module.scores(draws, low, high, readout, second_route)
    attribute = module.attribute_by_gauss_jordan if second_route else module.attribute_by_bareiss
    return attribute(draws, low, high, steps)


def hand_answers(module, second_route=False):
    """Every whole-history and chance-layer answer as a (planted) core gives it, or 'raised ...'."""
    found = {}
    for name, (draws, low, high, readout, steps, _) in HAND.items():
        try:
            found[name] = run_scores(module, draws, low, high, readout, steps, second_route)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    route = 'chances_by_leaving_out' if second_route else 'chances_by_halves'
    for name, (m, lean, drawn, _) in CHANCES.items():
        try:
            found[name] = core_chances(module, route, m, lean, drawn)
        except Exception as error:
            found[name] = f'raised {type(error).__name__}'
    m, b, c, base, drawn, _ = TILT_OF_THREE
    try:
        found['tilt of three'] = getattr(module, route)(m, b, c, base, drawn)
    except Exception as error:
        found['tilt of three'] = f'raised {type(error).__name__}'
    return found


WANTED = ({name: (answer | {j: F(0) for j in range(low, high + 1) if j not in answer})
           for name, (_, low, high, _, _, answer) in HAND.items()}
          | {name: answer for name, (_, _, _, answer) in CHANCES.items()}
          | {'tilt of three': TILT_OF_THREE[-1]})


def random_histories():
    """Invented random histories (a fixed seed) small enough for the plain forms: (draws, low, high), 3 of 10, 5 of
    16 and 7 of 20, of 30, 40 and 50 draws."""
    chooser = random.Random(5757)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((30, 40, 50), ((1, 10, 3), (1, 16, 5), (1, 20, 7)))]


RANDOM = {(index, readout): plain_scores(draws, low, high, readout)
          for index, (draws, low, high) in enumerate(random_histories()) for readout in ('STATIC', 'DYNAMIC')}


def random_answers(module, second_route=False):
    """The random histories as a (planted) core gives them, or 'raised ...'."""
    found = {}
    for index, (draws, low, high) in enumerate(random_histories()):
        for readout in ('STATIC', 'DYNAMIC'):
            try:
                found[index, readout] = module.scores(draws, low, high, readout, second_route)
            except Exception as error:              # a planted fault may raise; that is a catch too
                found[index, readout] = f'raised {type(error).__name__}'
    return found


# The invented draws of the generic cases: 107 random draws (a fixed seed) of 7 from 1..35 (Oz Lotto has the same
# main numbers, all legal there, 36 to 47 never drawn, and the supplementaries 40, 41, 42, which a method never sees)
# and a random Powerball from 1..20. Offsets 0 to 106.
_chooser = random.Random(57)
DRAWS = 107
MAIN = tuple(tuple(sorted(_chooser.sample(range(1, 36), 7))) for _ in range(DRAWS))
POWERBALLS = tuple((_chooser.randint(1, 20),) for _ in range(DRAWS))
SUPPLEMENTARIES = tuple((40, 41, 42) for _ in range(DRAWS))
MAIN_HIGH = {'POWERBALL': 35, 'OZLOTTO': 47}
CHANGED_DRAW_100 = (1, 2, 3, 4, 5, 6, 7)                    # draw offset 100 replaced; its Powerball kept


def fixture(offset, changed=False):
    """The generic fixture's draws before a target offset: (main draws, Powerball draws)."""
    main = [list(CHANGED_DRAW_100) if changed and t == 100 else list(MAIN[t]) for t in range(offset)]
    return main, [list(POWERBALLS[t]) for t in range(offset)]


def answers_at(game_id, offset, variant, changed=False):
    """The plain forms' answers for the generic fixture in one game, {barrel: {number: float}} (the dynamic chances
    differ between the rings of 35 and 47; Oz Lotto has no Powerball barrel)."""
    main, balls = fixture(offset, changed)
    readout = READOUT[variant]
    return {'MAIN': {j: float(s) for j, s in plain_scores(main, 1, MAIN_HIGH[game_id], readout).items()},
            'POWERBALL': {j: float(s) for j, s in plain_scores(balls, 1, 20, readout).items()}}


ANSWERS = {game_id: {(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS
                     for offset in (104, 106)} for game_id in MAIN_HIGH}
CHANGED = {game_id: {(variant, 104): answers_at(game_id, 104, variant, changed=True) for variant in VARIANTS}
           for game_id in MAIN_HIGH}


def known_for(game_id):
    """The KnownAnswers for one game."""
    return dc.KnownAnswers(
        rows={'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))},
        scores=ANSWERS[game_id],
        score_types={DYNAMIC: float, STATIC: float},
        short_history={DYNAMIC: (1, 103), STATIC: (1, 103)},
        later_target=104,
        later_rows={'POWERBALL': {104: ((20, 21, 22, 23, 24, 25, 26), (9,)), 105: ((1, 2, 3, 4, 5, 6, 7), (10,))},
                    'OZLOTTO': {104: ((20, 21, 22, 23, 24, 25, 26), (43, 44, 45)),
                                105: ((1, 2, 3, 4, 5, 6, 7), (43, 44, 45))}},
        earlier_change=(100, {'POWERBALL': (CHANGED_DRAW_100, POWERBALLS[100]),
                              'OZLOTTO': (CHANGED_DRAW_100, (40, 41, 42))}),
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
    """Both variants pass the template's named interface check (README: `diagnose.py E_057/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class ThePlainForms(unittest.TestCase):
    """This file's plain forms give every hand and reviewer answer, and the chances equal listing every set."""

    def test_the_plain_forms_give_every_whole_history_answer(self):
        for name, (draws, low, high, readout, steps, _) in HAND.items():
            found = (plain_attribute(draws, low, high, steps) if steps != 8
                     else plain_scores(draws, low, high, readout))
            self.assertEqual(found, WANTED[name], name)

    def test_the_plain_chances_give_every_chance_answer_and_equal_listing(self):
        for name, (m, lean, drawn, answer) in CHANCES.items():
            a, q = plain_law(m, lean, drawn)
            self.assertEqual(plain_chances(a, q, drawn), answer, name)
            self.assertEqual(listed_chances(a, q, drawn), answer, name)
        for draws, low, high in random_histories()[:2]:
            u = plain_attribute(draws, low, high)
            m = {i: plain_64ths(value) for i, value in u.items()}
            a, q = plain_law(m, F(-3, 17), len(draws[0]))
            self.assertEqual(plain_chances(a, q, len(draws[0])), listed_chances(a, q, len(draws[0])))


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 2 to 5."""

    def test_both_routes_give_every_hand_and_reviewer_answer(self):
        for second_route in (False, True):
            self.assertEqual(hand_answers(core_v1, second_route), WANTED, second_route)

    def test_both_routes_give_the_plain_forms_answers_on_random_histories(self):
        for second_route in (False, True):
            self.assertEqual(random_answers(core_v1, second_route), RANDOM, second_route)

    def test_seven_steps_and_eight_differ_on_the_lopsided_fixture(self):
        self.assertNotEqual(WANTED['eleven static, 7 steps'], WANTED['eleven static, 8 steps'])

    def test_a_reversed_lean_reverses_the_tilt_and_the_static_scores_do_not_move(self):
        self.assertEqual(core_v1.scores(ELEVEN, 1, 5, 'STATIC'), core_v1.scores(ELEVEN_SWAPPED, 1, 5, 'STATIC'))
        before, after = core_v1.scores(ELEVEN, 1, 5, 'DYNAMIC'), core_v1.scores(ELEVEN_SWAPPED, 1, 5, 'DYNAMIC')
        self.assertEqual(max(before, key=before.get), 1)
        self.assertEqual({j for j in after if after[j] == max(after.values())}, {2, 4})

    def test_no_lean_gives_the_static_law_and_the_chances_sum_to_k(self):
        for name, (m, lean, drawn, answer) in CHANCES.items():
            self.assertEqual(sum(answer.values()), drawn, name)
        for (index, readout), found in RANDOM.items():
            if readout == 'DYNAMIC':
                self.assertEqual(sum(found.values()), len(random_histories()[index][0][0]))

    def test_the_rounding_to_64ths(self):
        for value, wanted in ((F(1, 2), 32), (F(-2, 3), -43), (F(1, 128), 1), (F(-1, 128), -1), (F(3, 256), 1),
                              (F(1, 129), 0), (F(0), 0), (F(1), 64), (F(-1), -64), (F(127, 128), 64)):
            self.assertEqual(core_v1.in_64ths(value), wanted, value)
            self.assertEqual(plain_64ths(value), wanted, value)

    def test_renaming_the_numbers_renames_the_scores(self):
        chooser = random.Random(570)
        for draws, low, high in random_histories():
            order = list(range(low, high + 1))
            chooser.shuffle(order)
            rename = dict(zip(range(low, high + 1), order))
            renamed = [[rename[n] for n in d] for d in draws]
            for readout in ('STATIC', 'DYNAMIC'):
                for second_route in (False, True):
                    plain = core_v1.scores(draws, low, high, readout, second_route)
                    self.assertEqual({rename[n]: s for n, s in plain.items()},
                                     core_v1.scores(renamed, low, high, readout, second_route))

    def test_an_inactive_number_scores_0_in_the_static_variant(self):
        draws, low, high = random_histories()[0]
        found = core_v1.scores([d for d in draws if 10 not in d], low, high, 'STATIC')
        self.assertEqual(found[10], 0)

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in (core_v1.attribute_by_bareiss, core_v1.attribute_by_gauss_jordan):
            for draws, low, high in (([], 1, 5), ([[1, 2], [3]], 1, 5), ([[1, 1]], 1, 5), ([[1, 6]], 1, 5),
                                     ([[1, 2]], 5, 4)):
                with self.assertRaises(ValueError):
                    route(draws, low, high)

    def test_an_exact_division_with_a_remainder_is_refused(self):
        with self.assertRaises(ArithmeticError):
            core_v1._exact(7, 2)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_057_planted_core')
    exec(compile(text, 'E_057_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3, broken in a copy of the core, is caught by the known answers (the hand and reviewer
    answers and the plain forms' answers on the random histories)."""

    def caught(self, *changes, second_route=False):
        """Plant faults and require some known answer to differ."""
        planted = planted_core(*changes)
        self.assertTrue(hand_answers(planted, second_route) != WANTED
                        or random_answers(planted, second_route) != RANDOM)

    def test_the_covariance_without_its_centring_is_caught(self):
        self.caught(('    cov = [[count * together[i][j] - held[i] * held[j] for j in active] for i in active]',
                     '    cov = [[count * together[i][j] for j in active] for i in active]'))

    def test_the_pair_chosen_by_the_raw_covariance_is_caught(self):
        self.caught(('                strength = (cov[r][c] * cov[r][c], g[r] * g[c])',
                     '                strength = (cov[r][c] * cov[r][c], 1)'))

    def test_a_tied_pair_dropped_is_caught(self):
        self.caught(('                elif strength[0] * best[1] == best[0] * strength[1]:\r\n'
                     '                    pairs.append((r, c))',
                     '                elif False:\r\n'
                     '                    pairs.append((r, c))'))

    def test_a_start_that_is_not_g_orthogonal_is_caught(self):
        self.caught(('            u[x] += (total if x in (r, c) else 0) - (g[r] + g[c])',
                     '            u[x] += (total if x in (r, c) else 0)'))

    def test_the_ridge_left_out_or_wrongly_scaled_is_caught(self):
        self.caught(('    upper = [[count * cov[r][c] + (g[r] if r == c else 0) for c in range(m)] for r in range(m)]',
                     '    upper = [[count * cov[r][c] + (2 * g[r] if r == c else 0) for c in range(m)] '
                     'for r in range(m)]'))
        self.caught(('    work = [[count * cov[r][c] + (g[r] if r == c else 0) for c in range(m)] for r in range(m)]',
                     '    work = [[cov[r][c] + (g[r] if r == c else 0) for c in range(m)] for r in range(m)]'),
                    second_route=True)

    def test_seven_steps_for_eight_is_caught(self):
        self.caught(('STEPS = 8 ', 'STEPS = 7 '))

    def test_g_left_out_of_the_step_is_caught(self):
        self.caught(('        y = [g[x] * u[x] for x in range(m)]', '        y = [u[x] for x in range(m)]'))

    def test_the_sign_reversed_is_caught(self):
        self.caught(('    return zero | {low + active[x]: Fraction(u[x], largest) for x in range(m)}',
                     '    return zero | {low + active[x]: Fraction(-u[x], largest) for x in range(m)}'))

    def test_the_rounding_rule_is_caught(self):
        self.caught(('    whole = (2 * GRID * magnitude.numerator + magnitude.denominator) '
                     '// (2 * magnitude.denominator)',
                     '    whole = (GRID * magnitude.numerator) // magnitude.denominator'))

    def test_the_lean_from_the_wrong_draw_is_caught(self):
        self.caught(('    lean_numerator, lean_denominator = count * totals[-1] - sum(totals), base * count',
                     '    lean_numerator, lean_denominator = count * totals[-2] - sum(totals), base * count'))

    def test_the_tilts_sign_is_caught(self):
        self.caught(('    b = {number: SCALE * lean_denominator - lean_numerator * m for number, m in '
                     'sixty_fourths.items()}',
                     '    b = {number: SCALE * lean_denominator + lean_numerator * m for number, m in '
                     'sixty_fourths.items()}'))

    def test_the_one_plus_a_factor_left_out_is_caught_in_both_routes(self):
        self.caught(('        chances[number] = Fraction(b[number] * ((base + sixty_fourths[number]) * joined_counted '
                     '+ joined_carried),',
                     '        chances[number] = Fraction(b[number] * (base * joined_counted),'),
                    ('    total = base * counted[drawn] + carried[drawn]', '    total = base * counted[drawn]'))
        self.caught(('        chances[number] = d[number] * ((1 + a[number]) * e_terms[drawn - 1] '
                     '+ b_terms[drawn - 1]) / total',
                     '        chances[number] = d[number] * e_terms[drawn - 1] / total'),
                    ('    total = e_all[drawn] + b_all[drawn]', '    total = e_all[drawn]'), second_route=True)

    def test_b_and_c_exchanged_is_caught(self):
        self.caught(('    d = {number: Fraction(b[number], c[number]) for number in numbers}',
                     '    d = {number: Fraction(c[number], b[number]) for number in numbers}'), second_route=True)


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

    def test_the_dynamic_variant_given_the_static_scores_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "VariantSettings(readout='DYNAMIC',",
                    "VariantSettings(readout='STATIC',", 'variants.py')

    def test_the_one_ball_rule_applied_to_the_main_barrel_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, '    if drawn == 1:\r\n        return frequencies',
                    '    if drawn >= 1:\r\n        return frequencies')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed, "VariantSettings(readout='STATIC', minimum_earlier_draws=104)",
                    "VariantSettings(readout='STATIC', minimum_earlier_draws=103)", 'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
