"""Tests of E_22, the Lagged Event-Trigger Matrices: the template's generic cases with this family's invented draws,
the specification's known answers by both routes, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E22_Method_Specification_v0_2.md, RAT-121, sections 3, 6 and 8; made from
tests/test_research_method_template.py, as the method template's README says.)

The answers below were worked by hand from the specification's section 3 where the comments show the working, and
the rest (the four-lag variant at target offset 53 and after the earlier change) by this file's own plain reading
of section 3, by_definition(), which is not the method's code; the class TheDefinition checks that it reproduces
every hand-worked answer, and the method's two routes must give them all.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_022.core_v1                          the family's calculation (both routes), for the known answers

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
from E_022 import core_v1                                   # noqa: E402

FAMILY = 'E_022'
LAG1, LAGS4 = 'TRIGGER_LAG1_C52_V1', 'TRIGGER_LAGS4_C52_V1'
VARIANTS = (LAG1, LAGS4)
LAGS = {LAG1: 1, LAGS4: 4}
PRIOR = 52
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.trigger_scores, core_v1.trigger_scores_by_masks)
F = Fraction

# The invented draws of the generic cases (specification section 6, as E_45's): main numbers in five blocks of seven,
# A = 1..7, B = 8..14, C = 15..21, D = 22..28, E = 29..35, drawn in turn A, B, C, D, E, A, ...; the Powerball 1, 2,
# 3, 4, 1, ... in turn. Oz Lotto has the same main numbers (all legal there; 36 to 47 are never drawn and score 0)
# and the supplementaries 40, 41, 42, which a method never sees. 54 draws: offsets 0 to 53.
BLOCKS = tuple(tuple(range(1 + 7 * b, 8 + 7 * b)) for b in range(5))
A, B, C, D, E = BLOCKS
DRAWS = 54
MAIN = tuple(BLOCKS[offset % 5] for offset in range(DRAWS))
POWERBALLS = tuple((offset % 4 + 1,) for offset in range(DRAWS))
SUPPLEMENTARIES = tuple((40, 41, 42) for _ in range(DRAWS))


def by_block(**scores):
    """{number: score} from block letters, for example by_block(C=F(1, 2)) gives {15: 1/2, ..., 21: 1/2}."""
    return {number: score for letter, score in scores.items() for number in dict(zip('ABCDE', BLOCKS))[letter]}


# Target offset 52 (specification section 6, worked by hand there). Lag 1: the triggers are B (offset 51); each has
# 10 occasions (offsets 1, 6, ..., 46), C follows every time; the successor positions are offsets 1 to 51, so
# T - l = 51, and B_1 is 10 for A, C, D, E and 11 for B. C: 7 * (10*51 - 10*10) / (51*62); A, D, E: 7 * -100 /
# 3162; B: 6 * -110 / 3162 (not itself). Powerball: the trigger is 4 (12 occasions, offsets 3, ..., 47, followed by
# 1); B_1 = 12 for 1 and 13 for 2 and 3.
AT_52 = {LAG1: {'MAIN': by_block(A=F(-350, 1581), B=F(-110, 527), C=F(1435, 1581), D=F(-350, 1581),
                                 E=F(-350, 1581)),
                'POWERBALL': {1: F(39, 272), 2: F(-13, 272), 3: F(-13, 272)}},
         LAGS4: {'MAIN': by_block(A=F(-4541251, 5400696), B=F(-1549049, 1800232), C=F(37730449, 10801392),
                                  D=F(-4449859, 5400696), E=F(-31869949, 37804872)),
                 'POWERBALL': {1: F(142431, 333200), 2: F(-3799, 27200), 3: F(-7495, 53312), 4: F(-11397, 78400)}}}
# Target offset 53, lag 1, by hand: the triggers are C (offset 52); 10 occasions (offsets 2, 7, ..., 47; 52 has no
# successor yet), D follows every time; T - l = 52; B_1 is 10 for A, D, E and 11 for B and C. D: 7 * (10*52 - 100)
# / (52*62) = 735/806; A, E: 7 * -100 / 3224 = -175/806; B: 7 * -110 / 3224 = -385/1612; C: 6 * -110 / 3224 =
# -165/806. Powerball: the trigger is 1 (offset 52); 13 occasions (offsets 0, 4, ..., 48), followed by 2; B_1 = 13 for
# 2, 3 and 4: 2 scores (13*52 - 169) / (52*65) = 3/20, 3 and 4 score -169/3380 = -1/20. The four-lag variant at 53
# is by_definition()'s.
AT_53 = {LAG1: {'MAIN': by_block(A=F(-175, 806), B=F(-385, 1612), C=F(-165, 806), D=F(735, 806), E=F(-175, 806)),
                'POWERBALL': {2: F(3, 20), 3: F(-1, 20), 4: F(-1, 20)}},
         LAGS4: {'MAIN': by_block(A=F(-14793427, 17552262), B=F(-10123751, 11701508), C=F(-15530429, 17552262),
                                  D=F(62589281, 17552262), E=F(-103817863, 122865834)),
                 'POWERBALL': {1: F(-97487, 666400), 2: F(741, 1700), 3: F(-9577, 66640), 4: F(-5671, 39200)}}}
# The earlier change: draw offset 7 (a C draw that follows a B occasion) becomes 15..20 and 22; its Powerball (4) is
# left as it was. Lag 1 at target 52 by hand: for each B trigger 21 now follows 9 times and 22 once; B_1(21) = 9 and
# B_1(22) = 11. 21: 7 * (9*51 - 10*9) / 3162 = 861/1054; 22: 7 * (1*51 - 10*11) / 3162 = -413/3162. Every other score
# is as before. The four-lag variant's are by_definition()'s.
CHANGED_DRAW_7 = (15, 16, 17, 18, 19, 20, 22)
AFTER_CHANGE = {LAG1: {'MAIN': {21: F(861, 1054), 22: F(-413, 3162), 15: F(1435, 1581)}, 'POWERBALL': {1: F(39, 272)}},
                LAGS4: {'MAIN': {21: F(10533722, 3375435), 22: F(-6335813, 13501740), 23: F(-2231891, 2700348),
                                 15: F(37676899, 10801392), 1: F(-48997, 58072)},
                        'POWERBALL': {1: F(142431, 333200)}}}


def as_floats(by_barrel):
    """The same answers with every Fraction correctly rounded to a float, as the engine stores them."""
    return {barrel: {number: float(score) for number, score in scores.items()} for barrel, scores in by_barrel.items()}


KNOWN = dc.KnownAnswers(
    rows={'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))},
    scores={(variant, offset): as_floats(answers[variant]) for variant in VARIANTS
            for offset, answers in ((52, AT_52), (53, AT_53))},
    score_types={LAG1: float, LAGS4: float},
    short_history={LAG1: (1, 51), LAGS4: (1, 51)},
    later_target=52,
    later_rows={'POWERBALL': {52: ((29, 30, 31, 32, 33, 34, 35), (9,)), 53: ((1, 8, 15, 22, 29, 30, 31), (10,))},
                'OZLOTTO': {52: ((29, 30, 31, 32, 33, 34, 35), (43, 44, 45)),
                            53: ((1, 8, 15, 22, 29, 30, 31), (43, 44, 45))}},
    earlier_change=(7, {'POWERBALL': (CHANGED_DRAW_7, (4,)), 'OZLOTTO': (CHANGED_DRAW_7, (40, 41, 42))}),
    earlier_answers={(variant, 52): as_floats(AFTER_CHANGE[variant]) for variant in VARIANTS},
    supplementary_change=(2, (43, 44, 45)))


def by_definition(draws, low, high, lags, prior):
    """This file's own plain reading of section 3 (not the method's code): positions numbered from 1, as there.

    draws: D_1 .. D_T, oldest first.  Returns {number: Fraction} for every number of low..high.
    """
    total = len(draws)
    draw = {position: set(draws[position - 1]) for position in range(1, total + 1)}
    score = {j: F(0) for j in range(low, high + 1)}
    for lag in range(1, lags + 1):
        if total - lag < 1:
            continue
        for i in draw[total + 1 - lag]:
            occasions = [s for s in range(1, total - lag + 1) if i in draw[s]]
            n = len(occasions)
            for j in score:
                if j == i:
                    continue
                follows = sum(1 for s in occasions if j in draw[s + lag])
                base = sum(1 for t in range(lag + 1, total + 1) if j in draw[t])
                score[j] += F(follows * (total - lag) - n * base, (total - lag) * (n + prior))
    return score


def full(listed, low, high):
    """Every number of low..high with its score: those listed, the rest 0."""
    return {number: F(listed.get(number, 0)) for number in range(low, high + 1)}


def fixture(offset, changed=False):
    """The generic fixture's draws before a target offset: (main draws, Powerball draws)."""
    main = [list(CHANGED_DRAW_7) if changed and position == 7 else list(MAIN[position]) for position in range(offset)]
    return main, [list(POWERBALLS[position]) for position in range(offset)]


# Every known answer on the calculation itself: name -> (draws, low, high, lags, prior, {number: score}, complete),
# where complete says whether every number is listed (the rest 0) or only some are checked.
KNOWN_ANSWERS = {}
for _variant in VARIANTS:
    for _offset, _answers in ((52, AT_52), (53, AT_53)):
        _main, _balls = fixture(_offset)
        for _high in (35, 47):
            KNOWN_ANSWERS[f'{_variant} {_offset} main 1..{_high}'] = (_main, 1, _high, LAGS[_variant], PRIOR,
                                                                     _answers[_variant]['MAIN'], True)
        KNOWN_ANSWERS[f'{_variant} {_offset} Powerball'] = (_balls, 1, 20, LAGS[_variant], PRIOR,
                                                            _answers[_variant]['POWERBALL'], True)
    _main, _balls = fixture(52, changed=True)
    KNOWN_ANSWERS[f'{_variant} 52 changed main'] = (_main, 1, 35, LAGS[_variant], PRIOR,
                                                    AFTER_CHANGE[_variant]['MAIN'], False)
# A trigger never seen before with a successor (n = 0) adds 0: here every score is 0.
KNOWN_ANSWERS['n = 0'] = ([[1], [2], [1], [3]], 1, 5, 1, PRIOR, {}, True)
# A history that is not periodic, lags 1 and 2, prior 1 (a toy, D_1 .. D_6 = 1, 2, 1, 3, 2, 1), by hand. Lag 1:
# successors D_2 .. D_6 = 2, 1, 3, 2, 1, so B = 2, 2, 1 for 1, 2, 3; the trigger 1 (D_6) has occasions 1 and 3
# (n = 2), followed by 2 and 3: 2 gets (5 - 2*2) / (5*3) = 1/15, 3 gets (5 - 2*1) / 15 = 1/5, 4 gets 0. Lag 2:
# successors D_3 .. D_6 = 1, 3, 2, 1, so B = 2, 1, 1 for 1, 2, 3; the trigger 2 (D_5) has the occasion 2 (n = 1),
# followed at D_4 by 3: 1 gets (0 - 2) / (4*2) = -1/4, 3 gets (4 - 1) / 8 = 3/8, 4 gets 0. Totals: 1 -1/4, 2 1/15,
# 3 23/40, 4 0.
KNOWN_ANSWERS['not periodic, lags 1 and 2'] = ([[1], [2], [1], [3], [2], [1]], 1, 4, 2, 1,
                                               {1: F(-1, 4), 2: F(1, 15), 3: F(23, 40)}, True)


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}} for the numbers checked, or 'raised ...'.

    route: trigger_scores or trigger_scores_by_masks (of the core, or of a planted copy), or by_definition.
    """
    found = {}
    for name, (draws, low, high, lags, prior, listed, complete) in KNOWN_ANSWERS.items():
        try:
            scores = route([list(d) for d in draws], low, high, lags, prior)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
            continue
        found[name] = scores if complete else {number: scores[number] for number in listed}
    return found


HAND = {name: (full(listed, low, high) if complete else dict(listed))
        for name, (_, low, high, _, _, listed, complete) in KNOWN_ANSWERS.items()}


def random_histories():
    """Invented random histories (a fixed seed): (draws, low, high), 7 from 35, 7 from 47 and 1 from 20, of 52,
    97 and 160 draws."""
    chooser = random.Random(2222)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 97, 160), ((1, 35, 7), (1, 47, 7), (1, 20, 1)))]


RENAME_SEED = 22


def relabelling_respected(route):
    """True if renaming every number of the random histories (in every draw) renames the scores (specification
    section 4). route: a scoring route, as for answers_by."""
    chooser = random.Random(RENAME_SEED)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for lags in (1, 4):
            plain = route(draws, low, high, lags, PRIOR)
            renamed = route([[rename[n] for n in d] for d in draws], low, high, lags, PRIOR)
            if {rename[n]: s for n, s in plain.items()} != renamed:
                return False
    return True


class Case(unittest.TestCase):
    """Runs one shared case in a temporary folder and fails the test with the case's own message."""

    def run_case(self, case, subject=SUBJECT):
        """Run a case of diagnostic_cases on the family (or a planted copy); returns the Report of what it observed."""
        report = dc.Report()
        with tempfile.TemporaryDirectory() as folder:
            case(report, subject, KNOWN, Path(folder))
        return report


GENERIC = (dc.case_methods_load_from_the_copy, dc.case_tasks_for_another_variant_method_or_view_are_refused,
           dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only, dc.case_the_known_answers_come_out,
           dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly, dc.case_too_little_history_is_typed,
           dc.case_later_draws_change_nothing_and_an_earlier_one_does, dc.case_verify_refuses_an_altered_result,
           dc.case_a_whole_job_forecasts_and_scores_as_expected)


class TheGenericCases(Case):
    """The template's cases every method keeps, on this family's invented draws, both variants."""

    def test_every_generic_case_passes(self):
        for case in GENERIC:
            with self.subTest(case=case.__name__):
                self.run_case(case)


class TheNamedInterfaceCheck(unittest.TestCase):
    """Both variants pass the template's named interface check (README: `diagnose.py E_022/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheDefinition(unittest.TestCase):
    """This file's own reading of section 3 gives every hand-worked answer (so the answers it alone gives, listed
    above, come from the same reading)."""

    def test_the_plain_reading_gives_every_known_answer(self):
        self.assertEqual(answers_by(by_definition), HAND)


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 3 and 4."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_agree_with_the_plain_reading_on_random_histories(self):
        for draws, low, high in random_histories():
            for lags in (1, 2, 4):
                wanted = by_definition(draws, low, high, lags, PRIOR)
                for route in ROUTES:
                    self.assertEqual(route(draws, low, high, lags, PRIOR), wanted, (route.__name__, high, lags))

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_a_number_never_drawn_scores_zero_and_every_number_has_a_score(self):
        main, _ = fixture(52)
        for route in ROUTES:
            scores = route(main, 1, 47, 4, PRIOR)
            self.assertEqual(sorted(scores), list(range(1, 48)))
            self.assertTrue(all(scores[n] == 0 for n in range(36, 48)))

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, lags, prior in (([[1, 2, 36]], 1, 35, 1, 52), ([[1, 1]], 1, 35, 1, 52),
                                                  ([[1]], 1, 35, 0, 52), ([[1]], 1, 35, 1, 0), ([[1]], 5, 4, 1, 52)):
                with self.assertRaises(ValueError):
                    route(draws, low, high, lags, prior)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_022_planted_core')
    exec(compile(text, 'E_022_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3, broken in a copy of the core, is caught by the known answers (or, for the relabelling
    rule, by the relabelling test)."""

    def caught(self, *changes, route='trigger_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_a_trigger_counted_as_its_own_target_is_caught_in_both_routes(self):
        self.caught(('                if number != trigger:', '                if True:'))
        self.caught(('                if other != bit:', '                if True:'), route='trigger_scores_by_masks')

    def test_the_base_rate_over_all_draws_is_caught(self):
        self.caught(('        for draw in sets[lag:]:', '        for draw in sets:'))

    def test_the_newest_draw_counted_as_an_occasion_is_caught(self):
        self.caught(('occasions = [s for s in range(positions) if trigger in sets[s]]',
                     'occasions = [s for s in range(positions + 1) if trigger in sets[s]]'),
                    ('                for number in sets[s + lag]:',
                     '                for number in (sets[s + lag] if s + lag < count else ()):'))

    def test_a_lag_off_by_one_is_caught(self):
        self.caught(('                for number in sets[s + lag]:',
                     '                for number in sets[s + lag - 1]:'))

    def test_the_shrinkage_left_out_is_caught(self):
        self.caught(('positions * (seen + prior))', 'positions * max(seen, 1))'))

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core(('    return scores\r\n', '    return {n: s + n % 2 for n, s in scores.items()}\r\n'))
        self.assertFalse(relabelling_respected(planted.trigger_scores))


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

    def test_the_lags_of_the_secondary_variant_cut_to_one_are_caught(self):
        self.caught(dc.case_the_known_answers_come_out,
                    "'TRIGGER_LAGS4_C52_V1': VariantSettings(lags=4, prior=52, minimum_earlier_draws=52)",
                    "'TRIGGER_LAGS4_C52_V1': VariantSettings(lags=1, prior=52, minimum_earlier_draws=52)",
                    'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "'TRIGGER_LAG1_C52_V1': VariantSettings(lags=1, prior=52, minimum_earlier_draws=52)",
                    "'TRIGGER_LAG1_C52_V1': VariantSettings(lags=1, prior=52, minimum_earlier_draws=51)",
                    'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
