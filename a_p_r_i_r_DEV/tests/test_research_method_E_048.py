"""Tests of E_48, the Cross-Mapping of Potentially Connected Processes in its internal form (a
cross-mapping-inspired exact pattern-conditional forecast inside one barrel): the template's generic cases with this
family's invented draws, the specification's known answers by both routes, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md, RAT-131, sections 1, 3.3 to 3.7; made from
tests/test_research_method_template.py, as the method template's README says.)

The known answers A, J and D are the specification's section 3.6, worked by hand there (and confirmed by the
reviewer's own calculation, turns 70 and 72); K is this file's three-draw fixture, its key term worked by hand
below. The rest (the generic fixture at 53 earlier draws, and after the earlier change) come from this file's own
plain reading of section 3.3, by_definition(), which is not the method's code; the class TheDefinition checks that it
reproduces every hand answer.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_048.core_v1                          the family's calculation (both routes), for the known answers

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
from E_048 import core_v1                                   # noqa: E402

FAMILY = 'E_048'
E2, E3 = 'XMAP_E2_C52_V1', 'XMAP_E3_C52_V1'
VARIANTS = (E2, E3)
PATTERN = {E2: 2, E3: 3}
PRIOR = 52
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.cross_map_scores, core_v1.cross_map_scores_by_masks)
F = Fraction


def term(draws, low, high, lags, prior, source, target):
    """One term of section 3.3 by this file's plain reading (positions numbered from 1, as there): what source j's
    present pattern adds to target i, (A N - M B) / (N (M + c)). draws: D_1 .. D_T, oldest first."""
    total = len(draws)
    draw = {position: set(draws[position - 1]) for position in range(1, total + 1)}
    library = range(lags, total)
    if not library:
        return F(0)
    count = len(library)
    present = [source in draw[total - l] for l in range(lags)]
    matching = [s for s in library if [source in draw[s - l] for l in range(lags)] == present]
    follows = sum(1 for s in matching if target in draw[s + 1])
    base = sum(1 for s in library if target in draw[s + 1])
    return F(follows * count - len(matching) * base, count * (len(matching) + prior))


def by_definition(draws, low, high, lags, prior):
    """This file's own plain reading of section 3.3 (not the method's code). Returns {number: Fraction} for every
    number of low..high: the sum of term(j -> i) over every other number j."""
    return {i: sum((term(draws, low, high, lags, prior, j, i) for j in range(low, high + 1) if j != i), F(0))
            for i in range(low, high + 1)}


# The generic fixtures (specification 3.6, answer D). Powerball: main numbers in five blocks of seven, A = 1..7 to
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
# Answer J (specification 3.6): number 6 is drawn exactly when number 1 was in one of the two draws before.
TOY_J = [[2, 3], [4, 5], [2, 3], [1, 4], [5, 6], [1, 6], [2, 6], [1, 6], [1, 6], [1, 3], [1, 4], [2, 5], [1, 6]]
# K, the three-draw fixture (specification 3.7): barrel 1..6, two numbers a draw, eleven draws. Number 1 is absent
# from D_11, from D_10 and D_11, and from D_9 to D_11. Its term on 6, by hand (prior 2):
#   E = 1: positions with 1 absent: 2, 7, 8, 9, 10 (M = 5); 6 follows at D_8 and D_9 (A = 2); 6 is in 4 of the
#          successors D_2 .. D_11 (B = 4, N = 10): 2 x 10 - 5 x 4 = 0, the term is 0.
#   E = 2: positions 8, 9, 10 (M = 3); 6 follows at D_9 (A = 1); B = 3 of D_3 .. D_11 (N = 9): 9 - 9 = 0.
#   E = 3: positions 9, 10 (M = 2); 6 follows at neither (A = 0); B = 3 of D_4 .. D_11 (N = 8):
#          (0 - 2 x 3) / (8 x 4) = -3/16.
# Only the three-draw pattern says something about 6.
TOY_K = [[1, 2], [3, 6], [1, 4], [1, 6], [1, 5], [1, 2], [3, 4], [5, 6], [2, 6], [3, 4], [2, 5]]
# Specification section 3.6: name -> (draws, low, high, E, prior, {number: score}); every unlisted number 0.
KNOWN_ANSWERS = {
    'A E2 prior 2': (TOY_A, 1, 8, 2, 2, {1: F(-31, 50), 2: F(-31, 75), 3: F(31, 50), 4: F(-1, 150), 5: F(137, 150),
                                         6: F(-34, 75)}),
    'J E1 prior 2': (TOY_J, 1, 6, 1, 2, {1: F(233, 1155), 2: F(-51, 1232), 3: F(-1, 2310), 4: F(-2941, 6160),
                                         5: F(-311, 1232), 6: F(3, 22)}),
    'J E2 prior 2': (TOY_J, 1, 6, 2, 2, {1: F(251, 1848), 2: F(-223, 3080), 3: F(-181, 1155), 4: F(-169, 660),
                                         5: F(-67, 462), 6: F(1779, 3080)}),
    'D Powerball main E2': ([list(d) for d in MAIN_POWERBALL[:52]], 1, 35, 2, PRIOR,
                            {**blocks(r1_7=F(-1401, 1271)), **blocks(r8_14=F(-316, 1271)),
                             **blocks(r15_21=F(3536, 1271)),
                             **blocks(r22_28=F(-419, 1271)), **blocks(r29_35=F(-1504, 1271))}),
    'D Powerball main E3': ([list(d) for d in MAIN_POWERBALL[:52]], 1, 35, 3, PRIOR,
                            {**blocks(r1_7=F(-290060, 212219)), **blocks(r29_35=F(-290060, 212219)),
                             **blocks(r8_14=F(-80830, 212219)), **blocks(r15_21=F(750870, 212219)),
                             **blocks(r22_28=F(-105520, 212219))}),
    'D Powerball ball E2': ([list(d) for d in POWERBALLS[:52]], 1, 20, 2, PRIOR,
                            {1: F(279, 760), 2: F(-1293, 7700), 3: F(-251953, 1170400), 4: F(-54353, 1170400)}),
    'D Powerball ball E3': ([list(d) for d in POWERBALLS[:52]], 1, 20, 3, PRIOR,
                            {1: F(333, 784), 2: F(-27, 196), 3: F(-27, 196), 4: F(-117, 784)}),
    'D Oz Lotto main E2': ([list(d) for d in MAIN_OZLOTTO[:52]], 1, 47, 2, PRIOR,
                           {**blocks(r29_35=F(13002, 5375)), **blocks(r22_28=F(-153, 2150)),
                            **blocks(r36_42=F(-1594, 16125)), **blocks(r1_7=F(-2426, 3225)),
                            **blocks(r8_14=F(-1462556, 1918875)), **blocks(r15_21=F(-29691, 36550))}),
    'D Oz Lotto main E3': ([list(d) for d in MAIN_OZLOTTO[:52]], 1, 47, 3, PRIOR,
                           {**blocks(r29_35=F(1211632, 358435)), **blocks(r22_28=F(-138, 1463)),
                            **blocks(r36_42=F(-52666, 358435)), **blocks(r1_7=F(-44908, 51205)),
                            **blocks(r8_14=F(-6752, 4389)), **blocks(r15_21=F(-3560, 4389))}),
}
HAND = {name: full(listed, low, high) for name, (_, low, high, _, _, listed) in KNOWN_ANSWERS.items()}


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}}, or 'raised ...' for a route that fails."""
    found = {}
    for name, (draws, low, high, lags, prior, _) in KNOWN_ANSWERS.items():
        try:
            found[name] = route([list(d) for d in draws], low, high, lags, prior)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    return found


def fixture(game_id, offset, changed=False):
    """The generic fixture's draws before a target offset in one game: (main draws, Powerball draws)."""
    main = [list(CHANGED_DRAW_7) if changed and position == 7 else list(MAIN[game_id][position])
            for position in range(offset)]
    return main, [list(POWERBALLS[position]) for position in range(offset)]


def answers_at(game_id, offset, variant, changed=False):
    """The plain reading's answers for the generic fixture in one game, {barrel: {number: float}}."""
    main, balls = fixture(game_id, offset, changed)
    lags = PATTERN[variant]
    return {'MAIN': {n: float(s) for n, s in by_definition(main, 1, MAIN_HIGH[game_id], lags, PRIOR).items()},
            'POWERBALL': {n: float(s) for n, s in by_definition(balls, 1, 20, lags, PRIOR).items()}}


def known_for(game_id):
    """The KnownAnswers for one game."""
    rows = {'POWERBALL': tuple(zip(MAIN_POWERBALL, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN_OZLOTTO, SUPPLEMENTARIES))}
    return dc.KnownAnswers(
        rows=rows,
        scores={(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS for offset in (52, 53)},
        score_types={E2: float, E3: float},
        short_history={E2: (1, 51), E3: (1, 51)},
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
    chooser = random.Random(4848)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 97, 160, 60), ((1, 35, 7), (1, 47, 7), (1, 20, 1), (1, 9, 3)))]


def own_terms(draws, low, high, lags, prior):
    """Each number's own term term(j -> j), left out of every score (specification 3.3)."""
    return {j: term(draws, low, high, lags, prior, j, j) for j in range(low, high + 1)}


def relabelling_respected(route):
    """True if renaming every number of the random histories renames the scores (specification section 1.2)."""
    chooser = random.Random(48)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for lags in (2, 3):
            plain = route(draws, low, high, lags, PRIOR)
            renamed = route([[rename[n] for n in d] for d in draws], low, high, lags, PRIOR)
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
    """Both variants pass the template's named interface check (README: `diagnose.py E_048/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheDefinition(unittest.TestCase):
    """This file's own reading of section 3.3 gives every hand answer, and K's hand-worked terms."""

    def test_the_plain_reading_gives_every_known_answer(self):
        self.assertEqual(answers_by(by_definition), HAND)

    def test_only_the_three_draw_pattern_moves_k(self):
        self.assertEqual([term(TOY_K, 1, 6, lags, 2, 1, 6) for lags in (1, 2, 3)], [0, 0, F(-3, 16)])
        self.assertEqual([term(TOY_J, 1, 6, lags, 2, 1, 6) for lags in (1, 2)], [0, F(3, 11)])


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 1.2 and 3.3."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_agree_with_the_plain_reading_on_random_histories_and_k(self):
        for draws, low, high in random_histories() + [(TOY_K, 1, 6)]:
            for lags in (1, 2, 3):
                wanted = by_definition(draws, low, high, lags, PRIOR)
                for route in ROUTES:
                    self.assertEqual(route(draws, low, high, lags, PRIOR), wanted, (route.__name__, high, lags))

    def test_the_scores_and_the_own_terms_add_up_to_nought(self):
        for draws, low, high in random_histories():
            for lags in (2, 3):
                for route in ROUTES:
                    total = sum(route(draws, low, high, lags, PRIOR).values())
                    self.assertEqual(total + sum(own_terms(draws, low, high, lags, PRIOR).values()), 0)

    def test_a_pattern_never_seen_adds_nought(self):
        # The present pattern of 1 (drawn twice running) never came before: M = 0, so 1 adds nothing to any number;
        # 2's present pattern (absent twice) was seen once, at position 3, followed by {1}.
        draws = [[2], [3], [1], [1]]
        for route in ROUTES:
            self.assertEqual(route(draws, 1, 3, 2, 1), by_definition(draws, 1, 3, 2, 1), route.__name__)
        self.assertEqual(term(draws, 1, 3, 2, 1, 1, 3), 0)

    def test_a_number_never_drawn_scores_nought_and_adds_nought(self):
        main, _ = fixture('OZLOTTO', 52)
        for route in ROUTES:
            scores = route(main, 1, 47, 3, PRIOR)
            self.assertEqual(sorted(scores), list(range(1, 48)))
            self.assertTrue(all(scores[n] == 0 for n in range(43, 48)))
        self.assertTrue(all(term(main, 1, 47, 2, PRIOR, 44, i) == 0 for i in range(1, 48)))

    def test_too_short_a_history_gives_noughts(self):
        for route in ROUTES:
            self.assertEqual(route([[1], [2]], 1, 3, 2, PRIOR), {1: 0, 2: 0, 3: 0}, route.__name__)

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, lags, prior in (([[1, 2, 36]], 1, 35, 2, 52), ([[1, 1]], 1, 35, 2, 52),
                                                  ([[1]], 1, 35, 0, 52), ([[1]], 1, 35, 2, 0), ([[1]], 5, 4, 2, 52)):
                with self.assertRaises(ValueError):
                    route(draws, low, high, lags, prior)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_048_planted_core')
    exec(compile(text, 'E_048_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3.3, broken in a copy of the core, is caught by the known answers (or, for the
    relabelling rule, by the relabelling test). Each fault changes a quantity the calculation uses."""

    def caught(self, *changes, route='cross_map_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_one_lag_dropped_is_caught_in_both_routes(self):
        self.caught(('        present = tuple(source in sets[count - 1 - lag] for lag in range(lags))',
                     '        present = tuple(source in sets[count - 1 - lag] for lag in range(lags - 1))'),
                    ("tuple(source in sets[s - 1 - lag] for lag in range(lags)) == present]",
                     "tuple(source in sets[s - 1 - lag] for lag in range(lags - 1)) == present]"))
        self.caught(('        for lag in range(lags):\r\n            agree &=',
                     '        for lag in range(lags - 1):\r\n            agree &='), route='cross_map_scores_by_masks')

    def test_the_present_and_past_patterns_read_in_opposite_orders_are_caught(self):
        self.caught(('        present = tuple(source in sets[count - 1 - lag] for lag in range(lags))',
                     '        present = tuple(source in sets[count - lags + lag] for lag in range(lags))'))
        self.caught(('            agree &= everything ^ (masks[s - 1 - lag] ^ present[lag])',
                     '            agree &= everything ^ (masks[s - 1 - lag] ^ present[lags - 1 - lag])'),
                    route='cross_map_scores_by_masks')

    def test_any_appearance_instead_of_the_joint_pattern_is_caught(self):
        self.caught(('        present = tuple(source in sets[count - 1 - lag] for lag in range(lags))',
                     '        present = any(source in sets[count - 1 - lag] for lag in range(lags))'),
                    ("tuple(source in sets[s - 1 - lag] for lag in range(lags)) == present]",
                     "any(source in sets[s - 1 - lag] for lag in range(lags)) == present]"))

    def test_absences_left_out_of_the_sources_is_caught(self):
        self.caught(('    for source in numbers:\r\n', '    for source in sets[count - 1]:\r\n'))

    def test_position_t_included_is_caught(self):
        self.caught(('                follows[number] += 1\r\n        for number in numbers:',
                     '                follows[number] += 1\r\n        seen += source in sets[count - 1]\r\n'
                     '        for number in numbers:'))

    def test_the_positions_own_draw_counted_as_what_followed_is_caught(self):
        self.caught(('        for s in matching:\r\n            for number in sets[s]:',
                     '        for s in matching:\r\n            for number in sets[s - 1]:'))

    def test_a_numbers_own_term_included_is_caught_in_both_routes(self):
        self.caught(('            if number != source:', '            if True:'))
        self.caught(('            if other != bit:', '            if True:'), route='cross_map_scores_by_masks')

    def test_the_base_count_over_all_draws_is_caught(self):
        self.caught(('    base = {number: sum(1 for s in library if number in sets[s]) for number in numbers}',
                     '    base = {number: sum(1 for d in sets if number in d) for number in numbers}'))

    def test_no_shrinkage_and_the_prior_added_to_n_are_caught(self):
        self.caught(('positions * (seen + prior))', 'positions * max(seen, 1))'))
        self.caught(('positions * (seen + prior))', '(positions + prior) * max(seen, 1))'))

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core(('    return scores\r\n\r\n\r\ndef _bits', '    return {n: s + n % 2 for n, s in '
                                'scores.items()}\r\n\r\n\r\ndef _bits'))
        self.assertFalse(relabelling_respected(planted.cross_map_scores))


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

    def test_the_secondary_variants_pattern_cut_to_two_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "VariantSettings(pattern_draws=3, prior=52,",
                    "VariantSettings(pattern_draws=2, prior=52,", 'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "'XMAP_E2_C52_V1': VariantSettings(pattern_draws=2, prior=52, minimum_earlier_draws=52)",
                    "'XMAP_E2_C52_V1': VariantSettings(pattern_draws=2, prior=52, minimum_earlier_draws=51)",
                    'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
