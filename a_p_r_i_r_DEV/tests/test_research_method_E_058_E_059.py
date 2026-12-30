"""Tests of E_58 and E_59, the Coupled Latent-Wave Field (de Broglie-Bohm pilot-wave inspired), and of their shared
helper _shared/wave_fit_v1.py: the template's generic cases with these families' invented draws, the
specification's known answers by both routes, the frozen cosine table, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md, RAT-117, sections 3, 6 and 8; made from
tests/test_research_method_template.py, as the method template's README says.)

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    _shared.wave_fit_v1                    the families' calculation, for the known answers and the table

What uses it
    The project's test suite.
"""
import math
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
from _shared import wave_fit_v1 as WF                       # noqa: E402

ALL, W104, W52 = 'DBB_PILOT_WAVE_ALL_V1', 'DBB_PILOT_WAVE_W104_V1', 'DBB_PILOT_WAVE_W52_V1'
FAMILIES = {'E_058': (ALL,), 'E_059': (W104, W52)}
SPANS = {ALL: None, W104: 104, W52: 52}
SUBJECTS = {family: dc.living_subject(family, variants) for family, variants in FAMILIES.items()}
HELPER = dc.LIVING_METHODS / '_shared' / 'wave_fit_v1.py'
ROUTES = (WF.wave_scores, WF.wave_scores_by_elimination)
HALF = Fraction(1, 2)

# Groups of three main numbers (specification section 6): G1 = 1..3, G2 = 4..6, G3 = 7..9, G4 = 10..12 and
# H1 = 13..15, H2 = 16..18, H3 = 19..21, H4 = 22..24; the filler is the barrel's four highest numbers, drawn every
# time, so that each draw has seven numbers.
G = tuple(tuple(range(1 + 3 * i, 4 + 3 * i)) for i in range(4))
H = tuple(tuple(range(13 + 3 * i, 16 + 3 * i)) for i in range(4))


def filler(high):
    """The four highest numbers of a barrel, for example (32, 33, 34, 35) for 1..35."""
    return tuple(range(high - 3, high + 1))


def with_filler(groups, high):
    """Each group of a sequence with the filler added, as sorted lists (one draw each)."""
    return [sorted(group + filler(high)) for group in groups]


def scores_with(listed, low, high):
    """Every number of low..high with its score: those listed, the rest 0 (as Fractions)."""
    return {number: Fraction(listed.get(number, 0)) for number in range(low, high + 1)}


def group_scores(by_group):
    """{number: score} from {group: score}, for example {G[0]: 1/2} gives {1: 1/2, 2: 1/2, 3: 1/2}."""
    return {number: score for group, score in by_group.items() for number in group}


# The invented draws of the generic cases: answer P's steady wave, G1, G2, G3, G4 in turn with the filler, and the
# Powerball 1, 2, 3, 4 in turn; Oz Lotto has the same main numbers (all legal there) and the supplementaries 40, 41
# and 42, which a method never sees. 109 draws: offsets 0 to 108.
DRAWS = 109
MAIN = tuple(tuple(sorted(G[offset % 4] + filler(35))) for offset in range(DRAWS))
POWERBALLS = tuple((offset % 4 + 1,) for offset in range(DRAWS))
SUPPLEMENTARIES = tuple((40, 41, 42) for _ in range(DRAWS))
ROWS = {'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))}
# Worked by hand from section 3 (the method's code is not used for them). Over a span that is a multiple of 4 at
# step 128, C runs 0, -1, 0, +1 and S runs +1, 0, -1, 0 at lags 1, 2, 3, 4: both sum to zero and are at right
# angles, so a number's score is 2/L times (its draws at lags divisible by 4, less those at lags leaving 2). With
# 104 or 108 earlier draws the newest is G4, so G1 is due at lag 0: G1 +1/2, G3 -1/2 for every variant (the step
# is 128, as answer P). With 106 the newest is G2, so G3 is due; E_59's spans of 104 and 52 are multiples of 4:
# G3 +1/2, G1 -1/2. (E_58 at 106 fits all 106 draws, not a multiple of 4: not worked by hand, so not listed.)
DUE_G1 = {'MAIN': {n: 0.5 for n in G[0]} | {n: -0.5 for n in G[2]}, 'POWERBALL': {1: 0.5, 3: -0.5}}
DUE_G3 = {'MAIN': {n: 0.5 for n in G[2]} | {n: -0.5 for n in G[0]}, 'POWERBALL': {3: 0.5, 1: -0.5}}
LATER_ROWS = {'POWERBALL': {104: ((20, 21, 22, 23, 24, 25, 26), (9,)), 105: ((13, 14, 15, 16, 17, 18, 19), (10,))},
              'OZLOTTO': {104: ((20, 21, 22, 23, 24, 25, 26), (43, 44, 45)),
                          105: ((13, 14, 15, 16, 17, 18, 19), (43, 44, 45))}}
# Draw offset 100 (lag 4 at target offset 104; a G1 draw) becomes 1, 2, 13 and the filler: number 3 loses one draw
# at a lag divisible by 4 and 13 gains one. All 104 draws (E_58 and W104): 3 scores 2 * (26 - 1) / 104 = 25/52 and
# 13 scores 2/104 = 1/52; the latest 52 (W52): 3 scores 2 * (13 - 1) / 52 = 6/13 and 13 scores 2/52 = 1/26. The
# Powerball of that draw (1) is left as it was.
CHANGED_DRAW_100 = (1, 2, 13, 32, 33, 34, 35)
EARLIER_CHANGE = (100, {'POWERBALL': (CHANGED_DRAW_100, (1,)), 'OZLOTTO': (CHANGED_DRAW_100, (40, 41, 42))})
KNOWN = {
    'E_058': dc.KnownAnswers(
        rows=ROWS, scores={(ALL, 104): DUE_G1, (ALL, 108): DUE_G1}, score_types={ALL: float},
        short_history={ALL: (1, 103)}, later_target=104, later_rows=LATER_ROWS, earlier_change=EARLIER_CHANGE,
        earlier_answers={(ALL, 104): {'MAIN': {3: 25 / 52, 13: 1 / 52}, 'POWERBALL': {1: 0.5}}},
        supplementary_change=(2, (43, 44, 45))),
    'E_059': dc.KnownAnswers(
        rows=ROWS, scores={(W104, 104): DUE_G1, (W52, 104): DUE_G1, (W104, 106): DUE_G3, (W52, 106): DUE_G3},
        score_types={W104: float, W52: float}, short_history={W104: (1, 103), W52: (1, 103)}, later_target=104,
        later_rows=LATER_ROWS, earlier_change=EARLIER_CHANGE,
        earlier_answers={(W104, 104): {'MAIN': {3: 25 / 52, 13: 1 / 52}, 'POWERBALL': {1: 0.5}},
                         (W52, 104): {'MAIN': {3: 6 / 13, 13: 1 / 26}, 'POWERBALL': {1: 0.5}}},
        supplementary_change=(2, (43, 44, 45))),
}


class Case(unittest.TestCase):
    """Runs one shared case in a temporary folder and fails the test with the case's own message."""

    def run_case(self, case, family, subject=None):
        """Run a case of diagnostic_cases on a family (or a planted copy); returns the Report of what it observed."""
        report = dc.Report()
        with tempfile.TemporaryDirectory() as folder:
            case(report, subject or SUBJECTS[family], KNOWN[family], Path(folder))
        return report


GENERIC = (dc.case_methods_load_from_the_copy, dc.case_tasks_for_another_variant_method_or_view_are_refused,
           dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only, dc.case_the_known_answers_come_out,
           dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly, dc.case_too_little_history_is_typed,
           dc.case_later_draws_change_nothing_and_an_earlier_one_does, dc.case_verify_refuses_an_altered_result,
           dc.case_a_whole_job_forecasts_and_scores_as_expected)


class TheGenericCasesOfE58(Case):
    """The template's cases every method keeps, on these invented draws: E_58."""

    def test_every_generic_case_passes(self):
        for case in GENERIC:
            with self.subTest(case=case.__name__):
                self.run_case(case, 'E_058')


class TheGenericCasesOfE59(Case):
    """The template's cases every method keeps, on these invented draws: E_59, both variants."""

    def test_every_generic_case_passes(self):
        for case in GENERIC:
            with self.subTest(case=case.__name__):
                self.run_case(case, 'E_059')


class TheNamedInterfaceCheck(unittest.TestCase):
    """All three variants pass the template's named interface check (README: `diagnose.py E_058/<VARIANT>`)."""

    def test_all_three_variants_pass_the_interface_check(self):
        for family, variants in FAMILIES.items():
            for variant in variants:
                report = dc.Report()
                with tempfile.TemporaryDirectory() as folder:
                    result = dc.check_named_variant(report, f'{family}/{variant}', Path(folder))
                self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheFrozenCosineTable(unittest.TestCase):
    """Section 3, step 2: the table, its pin, its symmetries and the sign of the sine."""

    def test_the_table_has_its_pinned_digest(self):
        self.assertEqual(len(WF.COSINE), 512)
        self.assertEqual(WF.cosine_digest(), WF.COSINE_SHA256)
        self.assertEqual(WF.COSINE_SHA256, '8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0')

    def test_every_entry_is_the_rounded_cosine(self):
        for j, value in enumerate(WF.COSINE):
            self.assertEqual(value, round(1000000 * math.cos(math.pi * j / 256)), j)
            self.assertIs(type(value), int)

    def test_the_symmetries_and_the_quarter_points(self):
        for j in range(512):
            self.assertEqual(WF.COSINE[j], WF.COSINE[(512 - j) % 512], j)
            self.assertEqual(WF.COSINE[j], -WF.COSINE[(j + 256) % 512], j)
        self.assertEqual((WF.COSINE[0], WF.COSINE[128], WF.COSINE[256], WF.COSINE[384]), (1000000, 0, -1000000, 0))

    def test_the_sine_has_the_specified_sign(self):
        cosines, sines = WF._regressors(128, 4)
        self.assertEqual(cosines[1:], [0, -1000000, 0, 1000000])
        self.assertEqual(sines[1:], [1000000, 0, -1000000, 0])
        self.assertIsNone(WF._regressors(256, 2)[1])

    def test_the_band_starts_where_two_periods_fit(self):
        self.assertEqual([WF.lowest_step(span) for span in (52, 104, 208, 450)], [20, 10, 5, 3])


def answer_p(high):
    """Answer P: 104 draws, G1 to G4 in turn with the filler; the newest is G4."""
    return with_filler([G[t % 4] for t in range(104)], high)


def answer_s(high):
    """Answer S: 156 draws of G1 to G4 in turn, then 52 of H1 to H4 in turn, the filler throughout."""
    return with_filler([G[t % 4] for t in range(156)] + [H[t % 4] for t in range(52)], high)


def answer_d(high):
    """Answer D: 156 draws of G1 to G4 in turn, then 52 alternating H1 and H2, the filler throughout."""
    return with_filler([G[t % 4] for t in range(156)] + [H[t % 2] for t in range(52)], high)


A_SET, B_SET = tuple(range(1, 8)), tuple(range(8, 15))
ANSWER_A = [list((A_SET, B_SET)[t % 2]) for t in range(104)]
ANSWER_K = [list(A_SET)] * 104
# Section 6, worked by hand. Each entry: (draws, low, high, {variant: (step, {number: score})}).
KNOWN_ANSWERS = {}
for _high in (35, 47):
    KNOWN_ANSWERS[f'P 1..{_high}'] = (answer_p(_high), 1, _high,
                                      {v: (128, group_scores({G[0]: HALF, G[2]: -HALF})) for v in SPANS})
    KNOWN_ANSWERS[f'S 1..{_high}'] = (answer_s(_high), 1, _high, {
        ALL: (128, group_scores({G[0]: Fraction(3, 8), G[2]: Fraction(-3, 8), H[0]: Fraction(1, 8),
                                 H[2]: Fraction(-1, 8)})),
        W104: (128, group_scores({G[0]: Fraction(1, 4), G[2]: Fraction(-1, 4), H[0]: Fraction(1, 4),
                                  H[2]: Fraction(-1, 4)})),
        W52: (128, group_scores({H[0]: HALF, H[2]: -HALF}))})
    KNOWN_ANSWERS[f'D 1..{_high}'] = (answer_d(_high), 1, _high, {
        ALL: (128, group_scores({G[0]: Fraction(3, 8), G[2]: Fraction(-3, 8)})),
        W104: (128, group_scores({G[0]: Fraction(1, 4), G[2]: Fraction(-1, 4)})),
        W52: (128, {})})
KNOWN_ANSWERS['P Powerball'] = ([[1 + t % 4] for t in range(104)], 1, 20, {v: (128, {1: HALF, 3: -HALF})
                                                                             for v in SPANS})
KNOWN_ANSWERS['S Powerball'] = ([[5 + t % 4] for t in range(156)] + [[1 + t % 4] for t in range(52)], 1, 20, {
    ALL: (128, {5: Fraction(3, 8), 7: Fraction(-3, 8), 1: Fraction(1, 8), 3: Fraction(-1, 8)}),
    W104: (128, {5: Fraction(1, 4), 7: Fraction(-1, 4), 1: Fraction(1, 4), 3: Fraction(-1, 4)}),
    W52: (128, {1: HALF, 3: -HALF})})
KNOWN_ANSWERS['D Powerball'] = ([[5 + t % 4] for t in range(156)] + [[1 + t % 2] for t in range(52)], 1, 20, {
    ALL: (128, {5: Fraction(3, 8), 7: Fraction(-3, 8)}), W104: (128, {5: Fraction(1, 4), 7: Fraction(-1, 4)}),
    W52: (128, {})})
KNOWN_ANSWERS['A 1..35'] = (ANSWER_A, 1, 35, {v: (256, {n: (HALF if n in A_SET else -HALF)
                                                         for n in A_SET + B_SET}) for v in SPANS})
KNOWN_ANSWERS['A Powerball'] = ([[1 + t % 2] for t in range(104)], 1, 20, {v: (256, {1: HALF, 2: -HALF})
                                                                             for v in SPANS})
KNOWN_ANSWERS['K 1..35'] = (ANSWER_K, 1, 35, {ALL: (10, {}), W104: (10, {}), W52: (20, {})})


def answers_by(route):
    """Every known answer as one route gives it: {(answer, variant): (step, {number: score})}, or 'raised ...'.

    route: wave_scores or wave_scores_by_elimination (of the helper, or of a planted copy).
    """
    found = {}
    for name, (draws, low, high, by_variant) in KNOWN_ANSWERS.items():
        for variant in by_variant:
            try:
                found[name, variant] = route(draws, low, high, SPANS[variant])
            except Exception as error:              # a planted fault may raise; that is a catch too
                found[name, variant] = f'raised {type(error).__name__}'
    return found


HAND = {(name, variant): (step, scores_with(listed, low, high))
        for name, (_, low, high, by_variant) in KNOWN_ANSWERS.items()
        for variant, (step, listed) in by_variant.items()}


def random_histories():
    """Invented random histories (a fixed seed): (draws, low, high), 7 from 35, 7 from 47 and 1 from 20, of 150,
    187 and 224 draws."""
    chooser = random.Random(5859)
    histories = []
    for count, (low, high, drawn) in zip((150, 187, 224), ((1, 35, 7), (1, 47, 7), (1, 20, 1))):
        histories.append(([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high))
    return histories


RENAME_SEED = 58


def relabelling_respected(route):
    """True if renaming every number of the random histories (in every draw) renames the scores and leaves the
    step as it was (answer Z). route: a scoring route, as for answers_by."""
    chooser = random.Random(RENAME_SEED)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for span in SPANS.values():
            step, plain = route(draws, low, high, span)
            step_renamed, renamed = route([[rename[n] for n in d] for d in draws], low, high, span)
            if step_renamed != step or {rename[n]: s for n, s in plain.items()} != renamed:
                return False
    return True


class TheCalculation(unittest.TestCase):
    """The specification's known answers P, S, A, K, D and Z, by both routes."""

    def test_both_routes_give_every_hand_worked_step_and_score(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_answer_d_tells_the_whole_history_search_from_a_search_on_the_span(self):
        draws, low, high, _ = KNOWN_ANSWERS['D 1..35']
        step, scores = WF.wave_scores(draws[-52:], low, high)        # the 52 draws searched on their own
        self.assertEqual(step, 256)
        self.assertEqual(scores, scores_with(group_scores({H[0]: HALF, H[1]: -HALF}), low, high))

    def test_both_routes_agree_on_random_histories_and_every_barrel_sums_to_zero(self):
        for draws, low, high in random_histories():
            for span in SPANS.values():
                first = WF.wave_scores(draws, low, high, span)
                self.assertEqual(first, WF.wave_scores_by_elimination(draws, low, high, span), (high, span))
                self.assertEqual(sum(first[1].values()), 0, (high, span))

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_a_number_never_drawn_in_the_span_scores_zero_and_every_number_has_a_score(self):
        draws, low, high, _ = KNOWN_ANSWERS['S 1..47']
        _, scores = WF.wave_scores(draws, low, high, 52)
        self.assertEqual(sorted(scores), list(range(1, 48)))
        self.assertTrue(all(scores[n] == 0 for n in G[0] + G[2] + tuple(range(25, 44))))

    def test_arguments_the_fit_cannot_take_are_refused(self):
        for route in ROUTES:
            with self.assertRaises(ValueError):
                route(ANSWER_K, 1, 35, 105)                          # a span longer than the history
            with self.assertRaises(ValueError):
                route([[1, 2, 36]] * 104, 1, 35)                     # a number outside the barrel

    def test_no_admissible_step_is_raised_and_never_guessed(self):
        for route in ROUTES:
            with self.assertRaises(WF.NoAdmissibleStep):
                route([[1]], 1, 20)                                  # one draw: no fit is possible at any step


class TheFixturesThroughTheEngine(Case):
    """Answer D's Powerball game through the real engine: the step of the whole history is used by all three."""

    def test_answer_d_through_the_engine(self):
        main = answer_d(35)
        balls = [(5 + t % 4,) for t in range(156)] + [(1 + t % 2,) for t in range(52)]
        rows = tuple((tuple(m), b) for m, b in zip(main, balls)) + (((20, 21, 22, 23, 24, 25, 26), (9,)),)
        wanted = {ALL: (3 / 8, -3 / 8, 3 / 8), W104: (1 / 4, -1 / 4, 1 / 4), W52: (0.0, 0.0, 0.0)}
        with tempfile.TemporaryDirectory() as folder:
            for family, variants in FAMILIES.items():
                tree = dc.make_fixture_tree(Path(folder), f'answer_d_{family}', SUBJECTS[family],
                                            {'POWERBALL': rows})
                for variant in variants:
                    content = dc.observe(tree, SUBJECTS[family], variant, 'POWERBALL',
                                         dc.target_of('POWERBALL', 208)).content
                    self.assertEqual(content['status'], 'FORECAST', variant)
                    scores = content['barrels']['MAIN']['scores']
                    ball = content['barrels']['POWERBALL']['scores']
                    self.assertEqual((scores[0], scores[6], ball[4]), wanted[variant], variant)
                    self.assertEqual((scores[12], scores[15]), (0.0, 0.0), variant)


def planted_helper(*changes):
    """The shared helper with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (it imports nothing of the project)."""
    text = HELPER.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('wave_fit_planted')
    exec(compile(text, 'wave_fit_planted', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3, broken in a copy of the helper, is caught by the known answers (and, for the cross
    term broken in one route only, also by the two routes disagreeing on random histories)."""

    def caught_by_the_known_answers(self, *changes, route='wave_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_helper(*changes), route)), HAND)

    def test_a_wrong_sign_of_the_cross_term_in_one_route_is_caught_by_both_checks(self):
        # It bends the search at the steps where Scs is not 0, so the known answers see it; and the other route,
        # left right, disagrees on random histories.
        planted = planted_helper(('numerator += sss * u * u - 2 * scs * u * v + scc * v * v',
                                  'numerator += sss * u * u + 2 * scs * u * v + scc * v * v'))
        self.assertNotEqual(answers_by(planted.wave_scores), HAND)
        self.assertTrue(any(planted.wave_scores(d, lo, hi, s) != WF.wave_scores_by_elimination(d, lo, hi, s)
                            for d, lo, hi in random_histories() for s in SPANS.values()))

    def test_the_constant_left_in_the_score_is_caught(self):
        self.caught_by_the_known_answers(('waves[number] = Fraction(SCALE * (sss * u - scs * v), d)',
                                          'waves[number] = Fraction(SCALE * (sss * u - scs * v), d) '
                                          '+ Fraction(held, length)'))

    def test_the_frequency_judged_on_the_span_is_caught(self):
        self.caught_by_the_known_answers(('fitted = _centred_fit(whole, count, cosines, sines, False)',
                                          'fitted = _centred_fit(recent, span, cosines, sines, False)'))

    def test_the_target_counted_as_lag_1_is_caught(self):
        self.caught_by_the_known_answers(('[COSINE[(step * lag) % STEPS] for lag in range(count + 1)]',
                                          '[COSINE[(step * (lag - 1)) % STEPS] for lag in range(count + 1)]'))

    def test_a_lag_off_by_one_in_reading_the_draws_is_caught(self):
        self.caught_by_the_known_answers(('        for number in selections[count - lag]:\r\n'
                                          '            lags_all.setdefault',
                                          '        for number in selections[(count - lag + 1) % count]:\r\n'
                                          '            lags_all.setdefault'))

    def test_a_tie_sent_to_the_highest_step_is_caught_in_both_routes(self):
        self.caught_by_the_known_answers(('numerator * best[2] > best[1] * denominator',
                                          'numerator * best[2] >= best[1] * denominator'))
        self.caught_by_the_known_answers(('if most is None or solved[0] > most:',
                                          'if most is None or solved[0] >= most:'),
                                         route='wave_scores_by_elimination')

    def test_the_wrong_band_is_caught(self):
        self.caught_by_the_known_answers(('return -(-2 * STEPS // span)', 'return -(-STEPS // span)'))

    def test_the_sine_where_the_cosine_should_be_scored_is_caught(self):
        self.caught_by_the_known_answers(('waves[number] = Fraction(SCALE * (sss * u - scs * v), d)',
                                          'waves[number] = Fraction(SCALE * (scc * v - scs * u), d)'))

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_helper(('waves[number] = Fraction(SCALE * (sss * u - scs * v), d)',
                                  'waves[number] = Fraction(SCALE * (sss * u - scs * v), d) + number % 2'))
        self.assertFalse(relabelling_respected(planted.wave_scores))


def planted_family(family: str, old: str, new: str, name: str = 'core_v1.py'):
    """A copy of a living family and the shared helper with one fault planted in one file of the family. Returns
    (the temporary folder to remove, the Subject of the planted copy)."""
    folder = Path(tempfile.mkdtemp())
    shutil.copytree(dc.LIVING_METHODS / family, folder / family, ignore=shutil.ignore_patterns('__pycache__'))
    (folder / '_shared').mkdir()
    shutil.copyfile(HELPER, folder / '_shared' / HELPER.name)
    path = folder / family / name
    text = path.read_bytes().decode('ascii')
    assert text.count(old) == 1, (name, old)
    path.write_bytes(text.replace(old, new).encode('ascii'))
    return folder, dc.living_subject(family, FAMILIES[family], folder)


class PlantedFaultsAtTheInterfaceAreCaught(Case):
    """Faults that only the engine shows: each planted in a copy of a family is caught by the generic case that
    claims to catch it."""

    def caught(self, family, case, old, new, name='core_v1.py'):
        """Plant a fault and require the case to fail."""
        folder, subject = planted_family(family, old, new, name)
        try:
            with self.assertRaises(dc.CaseFailed):
                self.run_case(case, family, subject)
        finally:
            shutil.rmtree(folder)

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught('E_058', dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught('E_059', dc.case_verify_refuses_an_altered_result, 'or found != wanted:',
                    'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught('E_059', dc.case_too_little_history_is_typed,
                    "'DBB_PILOT_WAVE_W52_V1': VariantSettings(span=52, minimum_earlier_draws=104)",
                    "'DBB_PILOT_WAVE_W52_V1': VariantSettings(span=52, minimum_earlier_draws=103)", 'variants.py')

    def test_a_span_unlike_the_variant_is_caught_by_the_earlier_change(self):
        self.caught('E_059', dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                    "'DBB_PILOT_WAVE_W52_V1': VariantSettings(span=52, minimum_earlier_draws=104)",
                    "'DBB_PILOT_WAVE_W52_V1': VariantSettings(span=104, minimum_earlier_draws=104)", 'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught('E_058', dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught('E_058', dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
