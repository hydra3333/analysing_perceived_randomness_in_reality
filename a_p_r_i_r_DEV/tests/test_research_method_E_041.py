"""Tests of E_41, the Context-Tree and Compression Prediction: the template's generic cases with this family's
invented draws, the specification's known answers by both routes, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E41_Method_Specification_v0_2.md, RAT-122, sections 3, 5, 6 and 8; made from
tests/test_research_method_template.py, as the method template's README says.)

The answers through the engine are worked out here by this file's own plain function from the definition,
by_definition() (products of the estimators, a fresh weighted probability with and without the added 1, no
shortcuts): it builds its own contexts and counts and imports nothing of either route. The hand-worked toys of the
specification's section 6 prove it, and the reviewer's independent orientation values (stage 6 shared document,
turn 31) are checked against it to eight decimals.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_041.core_v1                          the family's calculation (both routes), for the known answers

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
from E_041 import core_v1                                   # noqa: E402

FAMILY = 'E_041'
D8, D12 = 'CTW_D8_V1', 'CTW_D12_V1'
VARIANTS = (D8, D12)
DEPTH = {D8: 8, D12: 12}
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.context_tree_scores, core_v1.context_tree_scores_by_definition)
F = Fraction


def estimator(zeros, ones):
    """P_e(a, b) of section 2, as the product it is: [1/2 * 3/2 * ... * (a - 1/2)] * [1/2 * ... * (b - 1/2)] /
    (a + b)!, for example P_e(0, 2) = 3/8."""
    value = F(1)
    for i in range(zeros):
        value *= F(2 * i + 1, 2)
    for i in range(ones):
        value *= F(2 * i + 1, 2)
    for i in range(1, zeros + ones + 1):
        value /= i
    return value


def weighted(counts, depth):
    """P_w of the root of a tree given as {context string (most recent symbol first): [zeros, ones]} (section 2):
    a leaf has P_e, an inner node 1/2 P_e + 1/2 P_w(child 0) P_w(child 1), a node never visited 1."""
    def p_w(node):
        if node not in counts:
            return F(1)
        own = estimator(*counts[node])
        if len(node) == depth:
            return own
        return own / 2 + p_w(node + '0') * p_w(node + '1') / 2
    return p_w('')


def by_definition(selections, low, high, depth):
    """This file's plain reading of the definition (not the method's code): each number's chance of a 1 next is
    P_w with a 1 added in its present context over P_w without it.

    selections: the draws, oldest first.  Returns {number: Fraction} for every number of low..high.
    """
    history = {j: ''.join('1' if j in draw else '0' for draw in selections) for j in range(low, high + 1)}
    counts = {}
    for symbols in history.values():
        for t in range(depth, len(symbols)):
            context = symbols[t - depth:t][::-1]
            for length in range(depth + 1):
                counts.setdefault(context[:length], [0, 0])[int(symbols[t])] += 1
    before = weighted(counts, depth)
    scores, by_present = {}, {}
    for j, symbols in history.items():
        present = symbols[len(symbols) - depth:][::-1] if len(symbols) >= depth else None
        if present is None or not counts:
            scores[j] = F(1, 2)
            continue
        if present not in by_present:                 # numbers in one present context have one chance
            added = {node: list(pair) for node, pair in counts.items()}
            for length in range(depth + 1):
                added.setdefault(present[:length], [0, 0])[1] += 1
            by_present[present] = weighted(added, depth) / before
        scores[j] = by_present[present]
    return scores


# The invented draws of the generic cases (specification section 6, as E_45's and E_22's): main numbers in five blocks
# of seven, A = 1..7, B = 8..14, C = 15..21, D = 22..28, E = 29..35, drawn in turn A, B, C, D, E, A, ...; the
# Powerball 1, 2, 3, 4, 1, ... in turn. Oz Lotto has the same main numbers (all legal there; 36 to 47 are never drawn)
# and the supplementaries 40, 41, 42, which a method never sees. 54 draws: offsets 0 to 53.
BLOCKS = tuple(tuple(range(1 + 7 * b, 8 + 7 * b)) for b in range(5))
DRAWS = 54
MAIN = tuple(BLOCKS[offset % 5] for offset in range(DRAWS))
POWERBALLS = tuple((offset % 4 + 1,) for offset in range(DRAWS))
SUPPLEMENTARIES = tuple((40, 41, 42) for _ in range(DRAWS))
# The earlier change: draw offset 7 (a C draw) becomes 15..20 and 22; its Powerball (4) is left as it was.
CHANGED_DRAW_7 = (15, 16, 17, 18, 19, 20, 22)


def fixture(offset, changed=False):
    """The generic fixture's draws before a target offset: (main draws, Powerball draws)."""
    main = [list(CHANGED_DRAW_7) if changed and position == 7 else list(MAIN[position]) for position in range(offset)]
    return main, [list(POWERBALLS[position]) for position in range(offset)]


MAIN_HIGH = {'POWERBALL': 35, 'OZLOTTO': 47}


def answers_at(game_id, offset, variant, changed=False):
    """by_definition()'s answers for the generic fixture in one game, {barrel: {number: float}}. The main barrel is
    1..35 in Powerball and 1..47 in Oz Lotto, and the tree is pooled over the barrel's numbers, so even 1..35 score
    differently in the two games; Oz Lotto has no Powerball barrel (the case ignores it there)."""
    main, balls = fixture(offset, changed)
    depth = DEPTH[variant]
    return {'MAIN': {n: float(s) for n, s in by_definition(main, 1, MAIN_HIGH[game_id], depth).items()},
            'POWERBALL': {n: float(s) for n, s in by_definition(balls, 1, 20, depth).items()}}


ANSWERS = {game_id: {(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS
                     for offset in (52, 53)} for game_id in MAIN_HIGH}
CHANGED = {game_id: {(variant, 52): answers_at(game_id, 52, variant, changed=True) for variant in VARIANTS}
           for game_id in MAIN_HIGH}


def known_for(game_id):
    """The KnownAnswers for one game (the main barrels differ in size, so each game has its own)."""
    rows = {'POWERBALL': tuple(zip(MAIN, POWERBALLS)), 'OZLOTTO': tuple(zip(MAIN, SUPPLEMENTARIES))}
    return dc.KnownAnswers(
        rows=rows,
        scores=ANSWERS[game_id],
        score_types={D8: float, D12: float},
        short_history={D8: (1, 51), D12: (1, 51)},
        later_target=52,
        later_rows={'POWERBALL': {52: ((29, 30, 31, 32, 33, 34, 35), (9,)),
                                  53: ((1, 8, 15, 22, 29, 30, 31), (10,))},
                    'OZLOTTO': {52: ((29, 30, 31, 32, 33, 34, 35), (43, 44, 45)),
                                53: ((1, 8, 15, 22, 29, 30, 31), (43, 44, 45))}},
        earlier_change=(7, {'POWERBALL': (CHANGED_DRAW_7, (4,)), 'OZLOTTO': (CHANGED_DRAW_7, (40, 41, 42))}),
        earlier_answers=CHANGED[game_id],
        supplementary_change=(2, (43, 44, 45)))


KNOWN = {game_id: known_for(game_id) for game_id in ('POWERBALL', 'OZLOTTO')}


# The two cases that compare the scores themselves need each game's own answers (the pooled tree of Oz Lotto's main
# barrel holds 36 to 47 too, so even 1 to 35 score differently there); they are run one game at a time. The other
# cases use the answers' targets only (the same in both games) and are run on both games together, as written.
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


# The hand-worked toys of section 6 (D = 1, one sequence, the barrel of the one number 1), and one more: a present
# context never seen. Toy C, the sequence 0, 0, 0, 1: the symbols with a context are 0, 0, 1, all after a 0, so the
# root counts (2, 1), node "0" (2, 1), node "1" never seen; the present context is "1": p = 1/2 there; at the root
# kt = 3/8 and ratio = C(3,3) * C(2,2) * C(1,1) / (C(4,4) * C(2,2)) = 1, so p = (3/8 + 1/2) / 2 = 7/16.
TOYS = {'A': ([[], [1], [1]], F(4, 5)), 'B': ([[1], [], [1], [], [1]], F(3, 14)), 'C': ([[], [], [], [1]], F(7, 16))}
# The reviewer's orientation values (turn 31) at target offset 52, eight decimals: {variant: {barrel: {number: value}}};
# 15 is in block C (due next), 1 in block A, 40 never drawn (Oz Lotto); balls 1 (due next), 2, and 9 never drawn.
ORIENTATION = {D8: {'MAIN': {15: 0.99838188, 1: 0.00161812, 8: 0.00161812, 40: 0.00094518},
                    'POWERBALL': {1: 0.98888889, 2: 0.01111111, 9: 0.00070922}},
               D12: {'MAIN': {15: 0.99822064, 1: 0.00177936, 29: 0.00177936, 40: 0.00103950},
                     'POWERBALL': {1: 0.98780488, 3: 0.01219512, 9: 0.00078003}}}


def random_histories():
    """Invented random histories (a fixed seed) small enough for by_definition(): (draws, low, high), 7 from 20,
    3 from 12 and 1 from 6, of 40, 46 and 52 draws."""
    chooser = random.Random(4141)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((40, 46, 52), ((1, 20, 7), (1, 12, 3), (1, 6, 1)))]


def toy_answers(route):
    """Each toy as a route gives it ({name: Fraction}, or 'raised ...')."""
    found = {}
    for name, (draws, _) in TOYS.items():
        try:
            found[name] = route(draws, 1, 1, 1)[1]
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    return found


HAND = {name: answer for name, (_, answer) in TOYS.items()}


def fixture_answers(route):
    """The generic fixture at target offsets 52 and 53 as a route gives it, both depths: {(offset, depth, barrel):
    {number: Fraction}}, or 'raised ...'."""
    found = {}
    for offset in (52, 53):
        main, balls = fixture(offset)
        for depth in (8, 12):
            for barrel, draws, high in (('MAIN', main, 47), ('POWERBALL', balls, 20)):
                try:
                    found[offset, depth, barrel] = route(draws, 1, high, depth)
                except Exception as error:          # a planted fault may raise; that is a catch too
                    found[offset, depth, barrel] = f'raised {type(error).__name__}'
    return found


def exact_fixture():
    """by_definition()'s exact answers on the generic fixture, keyed as fixture_answers()."""
    return fixture_answers(by_definition)


EXACT = exact_fixture()


def relabelling_respected(route):
    """True if renaming every number of the random histories (in every draw) renames the scores (specification
    section 4). route: a scoring route."""
    chooser = random.Random(41)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for depth in (2, 8):
            plain = route(draws, low, high, depth)
            renamed = route([[rename[n] for n in d] for d in draws], low, high, depth)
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
    """Both variants pass the template's named interface check (README: `diagnose.py E_041/<VARIANT>`)."""

    def test_both_variants_pass_the_interface_check(self):
        for variant in VARIANTS:
            report = dc.Report()
            with tempfile.TemporaryDirectory() as folder:
                result = dc.check_named_variant(report, f'{FAMILY}/{variant}', Path(folder))
            self.assertEqual(result, 'INTERFACE CHECK PASS (not a proof of the science)', variant)


class TheDefinition(unittest.TestCase):
    """This file's plain function gives the hand-worked toys and the reviewer's independent orientation values."""

    def test_the_plain_function_gives_the_toys(self):
        self.assertEqual(toy_answers(by_definition), HAND)

    def test_the_toys_are_the_definition_worked_by_hand(self):
        # Toy B checked from the definition (section 6): P_w = 21/256 before and 9/512 with the 1 added.
        self.assertEqual(weighted({'': [2, 2], '0': [0, 2], '1': [2, 0]}, 1), F(21, 256))
        self.assertEqual(weighted({'': [2, 3], '0': [0, 2], '1': [2, 1]}, 1), F(9, 512))

    def test_the_plain_function_gives_the_reviewers_orientation_values(self):
        for variant, by_barrel in ORIENTATION.items():
            for barrel, values in by_barrel.items():
                for number, value in values.items():
                    self.assertAlmostEqual(ANSWERS['OZLOTTO'][variant, 52][barrel][number], value, places=8,
                                           msg=(variant, barrel, number))


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 2 to 5."""

    def test_both_routes_give_the_toys(self):
        for route in ROUTES:
            self.assertEqual(toy_answers(route), HAND, route.__name__)

    def test_both_routes_give_the_plain_functions_exact_answers_on_the_fixture(self):
        for route in ROUTES:
            self.assertEqual(fixture_answers(route), EXACT, route.__name__)

    def test_both_routes_and_the_plain_function_agree_on_random_histories(self):
        for draws, low, high in random_histories():
            for depth in (1, 2, 8, 12):
                wanted = by_definition(draws, low, high, depth)
                for route in ROUTES:
                    self.assertEqual(route(draws, low, high, depth), wanted, (route.__name__, high, depth))

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_a_score_depends_on_the_numbers_own_last_symbols_and_the_pooled_counts_only(self):
        # Numbers with the same last D symbols have the same score (true ties), so there are no more scores than
        # present contexts (two contexts may still happen to give the same chance).
        for draws, low, high in random_histories():
            for depth in (2, 8):
                scores = core_v1.context_tree_scores(draws, low, high, depth)
                present = {j: tuple(int(j in draw) for draw in draws[-depth:]) for j in range(low, high + 1)}
                for j in scores:
                    for k in scores:
                        if present[j] == present[k]:
                            self.assertEqual(scores[j], scores[k])
                self.assertLessEqual(len(set(scores.values())), len(set(present.values())))

    def test_a_context_is_read_most_recent_first(self):
        # Depth 2, one sequence 1, 0, 0, 1, 0, 0, 1, 0: the present context (0, 1) (last symbol 0, then 1) and its
        # mirror image (1, 0) give different chances; the plain function decides which is right.
        draws = [[1] if s else [] for s in (1, 0, 0, 1, 0, 0, 1, 0)]
        mirrored = [[1] if s else [] for s in (1, 0, 0, 1, 0, 0, 0, 1)]
        for route in ROUTES:
            self.assertEqual(route(draws, 1, 1, 2), by_definition(draws, 1, 1, 2))
            self.assertNotEqual(route(draws, 1, 1, 2), route(mirrored, 1, 1, 2))

    def test_numbers_in_one_present_context_tie_and_the_engine_orders_them(self):
        main, _ = fixture(52)
        scores = core_v1.context_tree_scores(main, 1, 35, 8)
        for block in BLOCKS:
            self.assertEqual(len({scores[n] for n in block}), 1)
        self.assertEqual(max(scores.values()), scores[15])

    def test_with_no_full_context_every_score_is_one_half(self):
        for route in ROUTES:
            self.assertEqual(set(route([[1, 2]] * 8, 1, 5, 8).values()), {F(1, 2)})

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, depth in (([[1, 2, 36]], 1, 35, 8), ([[1, 1]], 1, 35, 8), ([[1]], 1, 35, 0),
                                            ([[1]], 5, 4, 8)):
                with self.assertRaises(ValueError):
                    route(draws, low, high, depth)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_041_planted_core')
    exec(compile(text, 'E_041_planted_core', 'exec'), module.__dict__)
    return module


def random_answers(route):
    """The random histories at depths 2 and 8 as a route gives them ({(index, depth): scores}, or 'raised ...')."""
    found = {}
    for index, (draws, low, high) in enumerate(random_histories()):
        for depth in (2, 8):
            try:
                found[index, depth] = route(draws, low, high, depth)
            except Exception as error:              # a planted fault may raise; that is a catch too
                found[index, depth] = f'raised {type(error).__name__}'
    return found


RANDOM = random_answers(by_definition)


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 3, broken in a copy of the core, is caught by the known answers (the toys, the
    fixture's exact answers and the plain function's answers on the random histories), or for the relabelling rule
    by the relabelling test."""

    def caught(self, *changes, route='context_tree_scores'):
        """Plant faults and require some known answer to differ from the plain function's."""
        planted = getattr(planted_core(*changes), route)
        self.assertTrue(toy_answers(planted) != HAND or fixture_answers(planted) != EXACT
                        or random_answers(planted) != RANDOM)

    def test_the_context_read_oldest_first_is_caught_in_both_routes(self):
        self.caught(('context = tuple(history[t - 1 - d] for d in range(depth))',
                     'context = tuple(history[t - depth + d] for d in range(depth))'),
                    ('present = tuple(history[len(history) - 1 - d] for d in range(depth))',
                     'present = tuple(history[len(history) - depth + d] for d in range(depth))'))
        self.caught(('                bits |= history[t - 1 - d] << d',
                     '                bits |= history[t - depth + d] << d'),
                    ('                present |= history[len(history) - 1 - d] << d',
                     '                present |= history[len(history) - depth + d] << d'),
                    route='context_tree_scores_by_definition')

    def test_the_present_context_taken_one_draw_late_is_caught(self):
        self.caught(('present = tuple(history[len(history) - 1 - d] for d in range(depth))',
                     'present = tuple(history[len(history) - 2 - d] for d in range(depth))'))

    def test_the_targets_own_symbol_counted_in_its_context_is_caught(self):
        self.caught(('context = tuple(history[t - 1 - d] for d in range(depth))',
                     'context = tuple(history[t - d] for d in range(depth))'))

    def test_a_childs_q_left_out_is_caught(self):
        self.caught(('* q.get(child_0, 1) * q.get(child_1, 1))', '* q.get(child_0, 1))'))

    def test_the_estimators_half_left_out_is_caught_in_both_routes(self):
        self.caught(('kt = Fraction(2 * b + 1, 2 * (a + b + 1))', 'kt = Fraction(b + 1, a + b + 2)'))
        self.caught(('estimator_gain = Fraction(binomial(2 * b + 2, b + 1) * binomial(a + b, a),',
                     'estimator_gain = Fraction(binomial(2 * b + 2, b + 2) * binomial(a + b, a),'),
                    route='context_tree_scores_by_definition')

    def test_the_weightings_half_changed_is_caught_in_both_routes(self):
        self.caught(('        q[node] = (1 + r[node]) / 2', '        q[node] = (1 + 2 * r[node]) / 3'))
        self.caught(('* q.get(zero, 1) * q.get(one, 1)) / 2', '* q.get(zero, 1) * q.get(one, 1)) / 3'),
                    route='context_tree_scores_by_definition')

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core(('    return scores\r\n\r\n\r\ndef context_tree_scores_by_definition',
                                '    return {n: s + n % 2 for n, s in scores.items()}\r\n\r\n\r\n'
                                'def context_tree_scores_by_definition'))
        self.assertFalse(relabelling_respected(planted.context_tree_scores))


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

    def test_the_depth_of_the_secondary_variant_cut_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "'CTW_D12_V1': VariantSettings(depth=12,",
                    "'CTW_D12_V1': VariantSettings(depth=8,", 'variants.py')

    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed, "'CTW_D8_V1': VariantSettings(depth=8, "
                    "minimum_earlier_draws=52)", "'CTW_D8_V1': VariantSettings(depth=8, minimum_earlier_draws=51)",
                    'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(dc.case_tasks_for_another_variant_method_or_view_are_refused,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
