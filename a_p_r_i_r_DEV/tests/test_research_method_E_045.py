"""Tests of E_45, the Delay-Embedded Nearest-Analogue Forecast: the template's generic cases with this family's
invented draws, the specification's known answers, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E45_Method_Specification_v0_2.md, RAT-113, sections 6 and 8; made from
tests/test_research_method_template.py, as the method template's README says.)

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_045.core_v1                          the family's calculation, for its own known answers

What uses it
    The project's test suite.
"""
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
# The template's folder and deploy/ are put on the path, as diagnose.py puts them, to import the cases from.
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnostic_cases as dc                               # noqa: E402  (after the path lines above)
from E_045 import core_v1                                   # noqa: E402

FAMILY, VARIANTS = 'E_045', ('ANALOG_E2_K3_V1', 'ANALOG_E3_K4_V1')
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'

# The invented draws of the generic cases (specification section 6, answer E): main numbers in five blocks of
# seven, A = 1..7, B = 8..14, C = 15..21, D = 22..28, E = 29..35, drawn in turn A, B, C, D, E, A, ...; the Powerball
# 1, 2, 3, 4, 1, ... in turn. Oz Lotto has the same main numbers (all legal there) and the supplementaries 40, 41,
# 42, which a method never sees. 54 draws: offsets 0 to 53.
BLOCKS = tuple(tuple(range(1 + 7 * b, 8 + 7 * b)) for b in range(5))
DRAWS = 54
MAIN = tuple(BLOCKS[offset % 5] for offset in range(DRAWS))
POWERBALLS = tuple((offset % 4 + 1,) for offset in range(DRAWS))
SUPPLEMENTARIES = tuple((40, 41, 42) for _ in range(DRAWS))
E2, E3 = VARIANTS
C_BLOCK, D_BLOCK = range(15, 22), range(22, 29)
CHANGED_DRAW_7 = (15, 16, 17, 18, 19, 20, 22)
KNOWN = dc.KnownAnswers(
    rows={'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))},
    # Worked by hand from section 3. Target offset 52: the present situation is B (draw 52) after A; the past
    # situations ending in B are followed by C. E = 2: positions 2, 7, ..., 47 (ten), likeness 14, weight 1 each;
    # E = 3 has no position 2 (no third draw behind it): nine. Powerball: the present is 4 after 3; positions 4, 8,
    # ..., 48 (twelve) are followed by 1. Target offset 53: the present ends in C; ten positions 3, 8, ..., 48 are
    # followed by D in both variants; the Powerball present ends in 1, twelve positions are followed by 2.
    scores={(E2, 52): {'MAIN': {n: 10 for n in C_BLOCK}, 'POWERBALL': {1: 12}},
            (E3, 52): {'MAIN': {n: 9 for n in C_BLOCK}, 'POWERBALL': {1: 12}},
            (E2, 53): {'MAIN': {n: 10 for n in D_BLOCK}, 'POWERBALL': {2: 12}},
            (E3, 53): {'MAIN': {n: 10 for n in D_BLOCK}, 'POWERBALL': {2: 12}}},
    score_types={E2: int, E3: int},
    short_history={E2: (1, 51), E3: (1, 51)},
    later_target=52,
    later_rows={'POWERBALL': {52: ((29, 30, 31, 32, 33, 34, 35), (9,)), 53: ((1, 8, 15, 22, 29, 30, 31), (10,))},
                'OZLOTTO': {52: ((29, 30, 31, 32, 33, 34, 35), (43, 44, 45)),
                            53: ((1, 8, 15, 22, 29, 30, 31), (43, 44, 45))}},
    # Draw offset 7, a C draw that follows a matching situation in both variants, becomes 15..20 and 22: that
    # successor now gives 21 nothing and 22 its weight; no likeness changes (no block shares a number with it but C
    # and D, and it stands only beside B and D draws). The Powerball of that draw (4) is left as it was.
    earlier_change=(7, {'POWERBALL': (CHANGED_DRAW_7, (4,)), 'OZLOTTO': (CHANGED_DRAW_7, (40, 41, 42))}),
    earlier_answers={(E2, 52): {'MAIN': {15: 10, 21: 9, 22: 1}, 'POWERBALL': {1: 12}},
                     (E3, 52): {'MAIN': {15: 9, 21: 8, 22: 1}, 'POWERBALL': {1: 12}}},
    supplementary_change=(2, (43, 44, 45)))

# The specification's known answers A to D on the calculation itself (section 6), worked by hand: a toy barrel of
# the numbers 1 to 8, each answer a (draws, E, k, the score of every number).
TOY = {'A': (((1, 2), (3, 4), (1, 2), (3, 5), (1, 6), (3, 4), (1, 2)), 2, 3,
             {1: 3, 2: 2, 3: 20, 4: 4, 5: 16, 6: 1, 7: 0, 8: 0}),
       'B': (((1, 2), (3, 4), (1, 2), (3, 7), (1, 6), (3, 4), (1, 2)), 2, 3,
             {1: 3, 2: 2, 3: 20, 4: 4, 5: 0, 6: 1, 7: 16, 8: 0}),
       'C': (((3,), (5,), (3,), (7,), (3,), (5,)), 2, 3, {1: 0, 2: 0, 3: 6, 4: 0, 5: 1, 6: 0, 7: 1, 8: 0}),
       'D': (((1, 2), (3, 4), (5, 6), (1, 2), (3, 4), (5, 7), (1, 2), (3, 4)), 3, 4,
             {1: 2, 2: 2, 3: 2, 4: 2, 5: 32, 6: 0, 7: 32, 8: 0})}


class Case(unittest.TestCase):
    """Runs one shared case in a temporary folder and fails the test with the case's own message."""

    def run_case(self, case, subject=SUBJECT, known=KNOWN):
        """Run a case of diagnostic_cases on a subject; returns the Report of what it observed."""
        report = dc.Report()
        with tempfile.TemporaryDirectory() as folder:
            case(report, subject, known, Path(folder))
        return report


class TheGenericCases(Case):
    """The template's cases every method keeps, on this family's invented draws."""

    def test_each_variant_loads_from_its_copy_with_its_family_and_helpers(self):
        self.run_case(dc.case_methods_load_from_the_copy)

    def test_a_task_for_another_variant_method_or_view_is_refused(self):
        self.run_case(dc.case_tasks_for_another_variant_method_or_view_are_refused)

    def test_the_engine_calls_compute_readout_verify_with_the_earlier_draws_only(self):
        self.run_case(dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only)

    def test_every_score_is_the_hand_worked_one(self):
        self.run_case(dc.case_the_known_answers_come_out)

    def test_one_ranking_gives_top_and_worst_and_the_same_target_repeats_exactly(self):
        self.run_case(dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly)

    def test_too_little_history_is_no_forecast_insufficient_history(self):
        self.run_case(dc.case_too_little_history_is_typed)

    def test_later_draws_change_nothing_and_an_earlier_draw_changes_the_scores_as_worked(self):
        self.run_case(dc.case_later_draws_change_nothing_and_an_earlier_one_does)

    def test_verify_refuses_an_altered_score(self):
        self.run_case(dc.case_verify_refuses_an_altered_result)

    def test_a_whole_job_forecasts_and_scores_both_games_as_expected(self):
        self.run_case(dc.case_a_whole_job_forecasts_and_scores_as_expected)


class TheNamedInterfaceCheck(unittest.TestCase):
    """Both variants pass the template's named interface check (README: `diagnose.py E_045/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


def toy_answers(scores_of):
    """Each toy answer as a scoring function gives it.

    scores_of: analogue_scores or verify_scores (of the family's core or of a planted copy).
    Returns {name: {number: score}}, or {name: 'raised <ErrorType>'} where the function raised.
    """
    found = {}
    for name, (draws, situation, nearest, _) in TOY.items():
        try:
            found[name] = scores_of([list(draw) for draw in draws], 1, 8, situation, nearest)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    return found


HAND = {name: answer for name, (_, _, _, answer) in TOY.items()}


class TheCalculation(unittest.TestCase):
    """The specification's known answers A to D and H, and the relabelling property, by both routes."""

    def test_both_routes_give_the_hand_worked_answers_a_to_d(self):
        self.assertEqual(toy_answers(core_v1.analogue_scores), HAND)
        self.assertEqual(toy_answers(core_v1.verify_scores), HAND)

    def test_a_change_to_one_earlier_draw_moves_the_weight_of_its_successor_only(self):
        a, b = HAND['A'], HAND['B']
        self.assertEqual({n for n in a if a[n] != b[n]}, {5, 7})
        self.assertEqual((a[5], a[7], b[5], b[7]), (16, 0, 0, 16))

    def test_the_scores_add_up_to_the_draw_size_times_the_nearest_weights(self):
        # Answer H: in A the nearest weights are 1, 16, 1, 4, 1 (23) and each successor holds two numbers.
        self.assertEqual(sum(core_v1.analogue_scores([list(d) for d in TOY['A'][0]], 1, 8, 2, 3).values()), 46)

    def test_every_score_is_a_whole_number_and_every_number_has_one(self):
        for name, (draws, situation, nearest, _) in TOY.items():
            scores = core_v1.analogue_scores([list(d) for d in draws], 1, 8, situation, nearest)
            self.assertEqual(sorted(scores), list(range(1, 9)), name)
            self.assertTrue(all(type(score) is int for score in scores.values()), name)

    def test_renaming_the_numbers_renames_the_scores(self):
        self.assertTrue(relabelling_respected(core_v1.analogue_scores))
        self.assertTrue(relabelling_respected(core_v1.verify_scores))


RENAME = {1: 6, 2: 3, 3: 8, 4: 1, 5: 7, 6: 2, 7: 5, 8: 4}


def relabelling_respected(scores_of):
    """True if renaming every number of answers A to D by RENAME (in every draw) renames the scores and changes
    nothing else (specification section 4). scores_of: a scoring function, as for toy_answers."""
    for draws, situation, nearest, _ in TOY.values():
        plain = scores_of([list(d) for d in draws], 1, 8, situation, nearest)
        renamed = scores_of([[RENAME[n] for n in d] for d in draws], 1, 8, situation, nearest)
        if {RENAME[n]: s for n, s in plain.items()} != renamed:
            return False
    return True


class TheOzLottoFixtureThroughTheEngine(Case):
    """Answer F (the reviewer's fixture): Oz Lotto main numbers in six blocks A = 1..7 to F = 36..42, drawn in turn;
    43 to 47 legal but never drawn. At the 53rd draw the present ends in D; the eight positions 4, 10, ..., 46
    match exactly and are followed by E: 29 to 35 score 8 in both variants, every other number 0."""

    def test_both_variants_give_answer_f_through_the_real_engine(self):
        blocks = tuple(tuple(range(1 + 7 * b, 8 + 7 * b)) for b in range(6))
        rows = tuple((blocks[offset % 6], (43, 44, 45)) for offset in range(53))
        wanted = [8 if 29 <= number <= 35 else 0 for number in range(1, 48)]
        with tempfile.TemporaryDirectory() as folder:
            tree = dc.make_fixture_tree(Path(folder), 'answer_f', SUBJECT, {'OZLOTTO': rows})
            for variant in VARIANTS:
                observation = dc.observe(tree, SUBJECT, variant, 'OZLOTTO', dc.target_of('OZLOTTO', 52))
                self.assertEqual(observation.content['status'], 'FORECAST', variant)
                self.assertEqual(observation.content['barrels']['MAIN']['scores'], wanted, variant)
                self.assertEqual(sorted(observation.content['barrels']), ['MAIN'], variant)


def planted_core(old: str, new: str, more=()):
    """The family's core with one fault planted: `old` replaced by `new` (once each), and each (old, new) of `more`.
    Returns the planted module, loaded from the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in ((old, new),) + tuple(more):
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_045_planted_core')
    exec(compile(text, 'E_045_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3, broken in a copy of the core, is caught by the known answers A to D (or, for the
    relabelling rule, by the relabelling test). Where a fault is planted in both routes they agree on the wrong
    answer, so only the known answers can catch it."""

    def caught(self, old, new, more=(), route='analogue_scores'):
        """Plant a fault and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(toy_answers(getattr(planted_core(old, new, more), route)), HAND)

    def test_lags_crossed_are_caught(self):
        self.caught('draws[newest - lag] & draws[position - lag]',
                    'draws[newest - lag] & draws[position - situation_draws + 1 + lag]')

    def test_comparing_the_newest_draw_only_is_caught_in_both_routes(self):
        self.caught('& draws[position - lag]) for lag in range(situation_draws))',
                    '& draws[position - lag]) for lag in range(1))')
        self.caught('        for lag in range(situation_draws):\r\n            shared +=',
                    '        for lag in range(1):\r\n            shared +=', route='verify_scores')

    def test_a_library_starting_one_position_early_is_caught(self):
        self.caught('for position in range(situation_draws - 1, newest):',
                    'for position in range(situation_draws - 2, newest):')

    def test_a_library_running_to_the_newest_draw_is_caught(self):
        self.caught('for position in range(situation_draws - 1, newest):',
                    'for position in range(situation_draws - 1, newest + 1):')

    def test_the_positions_own_draw_voting_is_caught(self):
        self.caught('for number in draws[position + 1]:', 'for number in draws[position]:')

    def test_a_nearest_set_cut_at_exactly_k_is_caught(self):
        self.caught('        if shared >= theta:', '        if position in chosen:',
                    more=(('    scores = {number: 0 for number in range(low, high + 1)}\r\n',
                           '    scores = {number: 0 for number in range(low, high + 1)}\r\n'
                           '    chosen = sorted(likeness, key=lambda p: -likeness[p])[:nearest_wanted]\r\n'),))

    def test_equal_weights_are_caught(self):
        self.caught('scores[number] += 2 ** (shared - theta)', 'scores[number] += 1')

    def test_a_weight_of_the_likeness_itself_is_caught(self):
        self.caught('scores[number] += 2 ** (shared - theta)', 'scores[number] += shared')

    def test_numbers_with_no_vote_left_out_are_caught(self):
        self.caught('    scores = {number: 0 for number in range(low, high + 1)}\r\n', '    scores = {}\r\n',
                    more=(('scores[number] += 2 ** (shared - theta)',
                           'scores[number] = scores.get(number, 0) + 2 ** (shared - theta)'),))

    def test_wrong_weights_that_both_routes_agree_on_are_caught(self):
        both = (('scores[number] += 2 ** (shared - theta)', 'scores[number] += 1'),
                ('sum(1 << (shared - theta) for shared', 'sum(1 for shared'))
        self.caught(*both[0], more=both[1:])
        self.caught(*both[0], more=both[1:], route='verify_scores')

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core('scores[number] += 2 ** (shared - theta)',
                               'scores[number] += 2 ** (shared - theta) + (number % 2)')
        self.assertFalse(relabelling_respected(planted.analogue_scores))


def planted_family(old: str, new: str, name: str = 'core_v1.py'):
    """A copy of the living family with one fault planted in one file. Returns (the temporary folder to remove,
    the Subject of the planted copy)."""
    folder = Path(tempfile.mkdtemp())
    shutil.copytree(dc.LIVING_METHODS / FAMILY, folder / FAMILY, ignore=shutil.ignore_patterns('__pycache__'))
    path = folder / FAMILY / name
    text = path.read_bytes().decode('ascii')
    assert text.count(old) == 1, (name, old)
    path.write_bytes(text.replace(old, new).encode('ascii'))
    return folder, dc.living_subject(FAMILY, VARIANTS, folder)


class PlantedFaultsAtTheInterfaceAreCaught(Case):
    """Faults that only the engine shows: each planted in a copy of the family is caught by the generic case that
    claims to catch it."""

    def caught(self, case, old, new, name='core_v1.py'):
        """Plant a fault and require the case to fail."""
        folder, subject = planted_family(old, new, name)
        try:
            with self.assertRaises(dc.CaseFailed):
                self.run_case(case, subject)
        finally:
            shutil.rmtree(folder)

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_second_route_that_disagrees_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, 'sum(1 << (shared - theta) for shared',
                    'sum(1 << (shared - theta + 1) for shared')

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "VariantSettings(situation_draws=2, nearest_wanted=3, minimum_earlier_draws=52)",
                    "VariantSettings(situation_draws=2, nearest_wanted=3, minimum_earlier_draws=51)", 'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
