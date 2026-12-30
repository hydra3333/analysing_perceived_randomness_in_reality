"""Tests of E_31, Plackett-Luce Sequential Selection in its "order carried forward" form, the first family on the
drawn-order view: the template's generic cases with this family's ordered invented draws (two of them replaced by
this file's own versions for the drawn-order view), the specification's known answers by both routes, order
sensitivity, and a planted fault for each rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md, RAT-134, sections 1, 4.3 to 4.7; made from
tests/test_research_method_template.py, as the method template's README says.)

The template's files are not changed (specification 4.7). Three of its cases are bound to the unordered view and are
replaced here: the refusal case (it offers the drawn-order view as "another view"; here the unordered one is the
other view), the case of the engine's calls (it expects the task's view to be the unordered one; here the drawn-order
one, and the view's main numbers in the order written), and the named interface check (its scope is the unordered
view, so it answers NOT CHECKED for these variants, truthfully; here it is run with its scope set to the drawn-order
view for the duration of the test, every other step of it unchanged).

The known answers A31, B31 and C31 are the specification's section 4.6, worked by hand there (and confirmed by the
reviewer's own calculation, turn 82). The rest come from this file's own plain reading of section 4.3,
by_definition(), which is not the method's code; the class TheDefinition checks that it reproduces every hand answer.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_031.core_v1                          the family's calculation (both routes), for the known answers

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
from E_031 import core_v1                                   # noqa: E402

FAMILY = 'E_031'
PREV, LAST = 'ORDER_PREV_V1', 'ORDER_LAST_V1'
VARIANTS = (PREV, LAST)
RULE = {PREV: 'PREV', LAST: 'LAST'}
VIEW = 'OPERATOR_DRAWN_ORDER'
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.order_scores, core_v1.order_scores_by_ball)
F = Fraction


def class_of(draws, ball, position, rule):
    """Section 4.1, written here: the ball's class at a position (numbered from 1): its exit position in D_position
    (PREV), or in the latest draw up to D_position that holds it (LAST); None if it has none."""
    for at in range(position, 0, -1):
        if ball in draws[at - 1]:
            return list(draws[at - 1]).index(ball) + 1
        if rule == 'PREV':
            return None
    return None


def by_definition(draws, low, high, rule):
    """This file's own plain reading of section 4.3 (not the method's code). Returns {number: Fraction}."""
    numbers = range(low, high + 1)
    total = len(draws)
    if total < 2:
        return {n: F(0) for n in numbers}
    seen, hit = {}, {}
    for position in range(1, total):
        for ball in numbers:
            c = class_of(draws, ball, position, rule)
            if c is not None:
                seen[c] = seen.get(c, 0) + 1
                hit[c] = hit.get(c, 0) + (ball in draws[position])
    pooled = F(sum(hit.values()), sum(seen.values()))
    scores = {}
    for ball in numbers:
        c = class_of(draws, ball, total, rule)
        scores[ball] = F(hit[c], seen[c]) - pooled if c is not None else F(0)
    return scores


# The specification's section 4.6. A31 and B31: a toy barrel 1..6, three drawn, six draws in the order drawn.
TOY = [[1, 2, 3], [3, 4, 1], [5, 1, 6], [1, 5, 2], [2, 3, 1], [4, 2, 5]]
TOY_B = [[1, 2, 3], [1, 4, 3], [5, 1, 6], [1, 5, 2], [2, 3, 1], [4, 2, 5]]
# C31: seven of 35, 52 draws alternating (1, 2, ..., 7) and (1, 8, ..., 13).
C31 = [[1, 2, 3, 4, 5, 6, 7] if s % 2 == 0 else [1, 8, 9, 10, 11, 12, 13] for s in range(52)]


def listed(scores, low, high):
    """Every number of low..high with its score: those given, the rest 0."""
    return {n: F(scores.get(n, 0)) for n in range(low, high + 1)}


# name -> (draws, low, high, rule, {number: score})
KNOWN_ANSWERS = {
    'A31 PREV': (TOY, 1, 6, 'PREV', listed({2: F(-1, 3), 4: F(4, 15), 5: F(1, 15)}, 1, 6)),
    'A31 LAST': (TOY, 1, 6, 'LAST', {1: F(-9, 175), 2: F(-32, 275), 3: F(-32, 275), 4: F(41, 175), 5: F(-9, 175),
                                     6: F(-9, 175)}),
    'B31 PREV': (TOY_B, 1, 6, 'PREV', listed({2: F(-1, 3), 4: F(7, 15), 5: F(-2, 15)}, 1, 6)),
    'B31 LAST': (TOY_B, 1, 6, 'LAST', {1: F(-11, 75), 2: F(-32, 275), 3: F(-32, 275), 4: F(13, 25), 5: F(-11, 75),
                                       6: F(-11, 75)}),
    'C31 PREV': (C31, 1, 35, 'PREV', listed({1: F(6, 7), **{n: F(-1, 7) for n in range(8, 14)}}, 1, 35)),
    'C31 LAST': (C31, 1, 35, 'LAST', listed({1: F(34, 73), **{n: F(-289, 7373) for n in range(2, 14)}}, 1, 35)),
}
HAND = {name: answer for name, (_, _, _, _, answer) in KNOWN_ANSWERS.items()}


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}}, or 'raised ...' for a route that fails."""
    found = {}
    for name, (draws, low, high, rule, _) in KNOWN_ANSWERS.items():
        try:
            found[name] = route([list(d) for d in draws], low, high, rule)
        except Exception as error:                  # a planted fault may raise; that is a catch too
            found[name] = f'raised {type(error).__name__}'
    return found


# The generic fixtures: seeded invented draws in the order drawn, 54 of each game (offsets 0 to 53); Oz Lotto's three
# supplementaries (which a method never sees) chosen among the numbers not drawn as main numbers.
DRAWS = 54
MAIN_HIGH = {'POWERBALL': 35, 'OZLOTTO': 47}


def invented(game_id, seed):
    """54 invented rows (main numbers in the order drawn, other numbers) for one game, from a fixed seed."""
    chooser = random.Random(seed)
    rows = []
    for _ in range(DRAWS):
        main = tuple(chooser.sample(range(1, MAIN_HIGH[game_id] + 1), 7))
        if game_id == 'POWERBALL':
            rows.append((main, (chooser.randint(1, 20),)))
        else:
            rest = [n for n in range(1, 48) if n not in main]
            rows.append((main, tuple(sorted(chooser.sample(rest, 3)))))
    return tuple(rows)


ROWS = {'POWERBALL': invented('POWERBALL', 3131), 'OZLOTTO': invented('OZLOTTO', 1313)}
# The earlier change: draw offset 7 becomes 22, 15, 20, 16, 19, 17, 18 in that order (its other numbers legal).
CHANGED_DRAW_7 = (22, 15, 20, 16, 19, 17, 18)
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
    found = {'MAIN': {n: float(s) for n, s in by_definition(main, 1, MAIN_HIGH[game_id], RULE[variant]).items()}}
    if game_id == 'POWERBALL':
        found['POWERBALL'] = {n: float(s) for n, s in by_definition(balls, 1, 20, RULE[variant]).items()}
    return found


def known_for(game_id):
    """The KnownAnswers for one game."""
    rows = {name: ROWS[name] for name in MAIN_HIGH}
    main_2, others_2 = ROWS['OZLOTTO'][2]
    supplementary = tuple(n for n in range(1, 48) if n not in main_2 and n not in others_2)[:3]
    return dc.KnownAnswers(
        rows=rows,
        scores={(variant, offset): answers_at(game_id, offset, variant) for variant in VARIANTS for offset in (52, 53)},
        score_types={PREV: float, LAST: float},
        short_history={PREV: (1, 51), LAST: (1, 51)},
        later_target=52,
        later_rows={'POWERBALL': {52: ((35, 29, 30, 31, 32, 33, 34), (9,)), 53: ((31, 1, 8, 15, 22, 29, 30), (10,))},
                    'OZLOTTO': {52: ((35, 29, 30, 31, 32, 33, 34), (43, 44, 45)),
                                53: ((31, 1, 8, 15, 22, 29, 30), (43, 44, 45))}},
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


def case_tasks_for_another_variant_method_or_view_are_refused_ordered(report, subject, known, workdir):
    """This file's version of the template's refusal case for the drawn-order view: compute() and verify() refuse a
    task for another variant, another method ID and ANOTHER VIEW, here the unordered one (the template's case offers
    the drawn-order view, which is this family's own); and a view built for another target, another game, another
    variant, or holding dates. Otherwise as the template's case."""
    game_id = dc.GAMES[0]
    tree = dc.make_fixture_tree(workdir, 'identity', subject, {name: known.rows[name] for name in dc.GAMES})
    variant = subject.variants[0]
    observation = dc.observe(tree, subject, variant, game_id, dc.target_of(game_id, len(known.rows[game_id]) - 1))
    task = observation.watched.task
    dc.expect(task is not None, 'compute() was called')
    wrong = {'variant': dict(variant_id=subject.variants[1]), 'method ID': dict(method_id=subject.family),
             'view': dict(observation_view='UNORDERED_SET')}
    rows = dc.results_on_file(tree, game_id)
    with dc.imports_from(tree, subject):
        module = dc.load_method(dc.the_variant(tree, subject, variant))
        for what, change in wrong.items():
            other_task = dc.MethodTask(**dict(task.as_dict(), **change))
            its_view = dc.permitted_view(rows, method_id=other_task.method_id, variant_id=other_task.variant_id,
                                         target=other_task.target_draw_number,
                                         observation_view=other_task.observation_view, include_dates=False)
            try:
                module.compute(other_task, its_view)
            except ValueError as refusal:
                report.note(f'a task with another {what} is refused: {str(refusal)[:100]}')
                continue
            raise dc.CaseFailed(f'{subject.identity(variant)}: compute() accepted a task with another {what}')
        target = task.target_draw_number

        def view_for(game, variant_id, at, dates=False, kind=VIEW):
            at = at if game == game_id else dc.target_of(game, len(known.rows[game]) - 1)
            return dc.permitted_view(dc.results_on_file(tree, game), method_id=task.method_id, variant_id=variant_id,
                                     target=at, observation_view=kind, include_dates=dates)
        wrong_views = {'another target': view_for(game_id, variant, target - 1),
                       'another game': view_for(dc.GAMES[1], variant, target),
                       'another variant': view_for(game_id, subject.variants[1], target),
                       'dates in it': view_for(game_id, variant, target, dates=True),
                       'the unordered kind': view_for(game_id, variant, target, kind='UNORDERED_SET')}
        record = observation.watched.record
        for what, wrong_view in wrong_views.items():
            for name, call in (('compute', lambda: module.compute(task, wrong_view)),
                               ('verify', lambda: module.verify(task, wrong_view, record, None))):
                try:
                    call()
                except ValueError:
                    continue
                raise dc.CaseFailed(f'{subject.identity(variant)}: {name}() accepted a view with {what}')
            report.note(f'a view with {what} is refused by compute() and verify()')


def case_the_engine_calls_compute_readout_verify_with_earlier_draws_only_ordered(report, subject, known, workdir):
    """This file's version of the template's case of the engine's calls for the drawn-order view: at each known
    target the engine calls compute(), then the readout, then verify(), once each; the task is the variant's own,
    with the drawn-order view; the view is of that kind, carries the reader's order status, and holds exactly the
    draws before the target with their main numbers IN THE ORDER WRITTEN, no date, no supplementary; verify() is
    given the assembled record and no diagnostic, and accepts it."""
    for game_id in dc.GAMES:
        tree = dc.make_fixture_tree(workdir, f'order_{game_id}', subject, {game_id: known.rows[game_id]})
        for (variant, offset) in sorted(known.scores):
            target = dc.target_of(game_id, offset)
            observation = dc.observe(tree, subject, variant, game_id, target)
            watched = observation.watched
            dc.expect(observation.events == ['compute', 'readout', 'verify'], f'{game_id} {variant} {target}: the '
                      f'order of calls', ['compute', 'readout', 'verify'], observation.events)
            task = watched.task
            dc.expect((task.game_id, task.method_id, task.variant_id, task.target_draw_number,
                       task.observation_view, task.include_dates)
                      == (game_id, f'E_{int(subject.family[2:])}', variant, target, VIEW, False),
                      f'{game_id} {variant} {target}: the task', None, task.as_dict())
            dc.expect(watched.view.kind == VIEW and watched.view.order_verification_status
                      == core_v1.ORDER_STATUS, f'{game_id} {variant} {target}: the drawn-order view and its status')
            rows = watched.view.simple_rows()
            wanted = [dc.target_of(game_id, n) for n in range(offset)]
            dc.expect([row['draw'] for row in rows] == wanted, f'{game_id} {variant} {target}: the view holds the '
                      f'draws before the target only', wanted, [row['draw'] for row in rows])
            for row, (main, others) in zip(rows, known.rows[game_id]):
                dc.expect(row['main'] == list(main), f'{game_id} draw {row["draw"]}: main numbers in the order '
                          f'written', list(main), row['main'])
                dc.expect('date' not in row and 'supplementary' not in row,
                          f'{game_id} draw {row["draw"]}: no date and no supplementaries in the view', None, row)
                if game_id == 'POWERBALL':
                    dc.expect(row['powerball'] == others[0], f'draw {row["draw"]}: the Powerball')
                else:
                    dc.expect('powerball' not in row, f'{game_id} draw {row["draw"]}: no Powerball')
            dc.expect(watched.diagnostic is None and watched.verify_said == 'accepted',
                      f'{game_id} {variant} {target}: verify() given no diagnostic, and accepting', 'accepted',
                      watched.verify_said)
            report.note(f'{game_id} {subject.identity(variant)} target {target}: {" -> ".join(observation.events)}; '
                        f'view draws {wanted[0]}..{wanted[-1]} in the order drawn; verify {watched.verify_said}')


def interface_check_for_the_drawn_order(identity, folder, methods_root=dc.LIVING_METHODS):
    """The template's named interface check, run with its scope (dc.CHECKED_VIEW) set to the drawn-order view for
    the duration of the call and restored after; every other step of it is unchanged."""
    scope = dc.CHECKED_VIEW
    dc.CHECKED_VIEW = VIEW
    try:
        return dc.check_named_variant(dc.Report(), identity, folder, methods_root)
    finally:
        dc.CHECKED_VIEW = scope


def random_histories():
    """Invented random histories in the order drawn (a fixed seed): (draws, low, high), 7 from 35, 7 from 47, 1 from
    20 and 3 from 9."""
    chooser = random.Random(3131)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 61, 70, 40), ((1, 35, 7), (1, 47, 7), (1, 20, 1), (1, 9, 3)))]


def relabelling_respected(route):
    """True if renaming every number of the random histories renames the scores (specification section 4.3)."""
    chooser = random.Random(31)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        for rule in core_v1.CLASS_RULES:
            plain = route(draws, low, high, rule)
            renamed = route([[rename[n] for n in d] for d in draws], low, high, rule)
            if {rename[n]: s for n, s in plain.items()} != renamed:
                return False
    return True


class TheGenericCases(unittest.TestCase):
    """The template's cases every method keeps, on this family's ordered invented draws, both variants and both
    games; the two bound to the unordered view replaced by this file's versions."""

    def test_every_generic_case_passes(self):
        for case in (dc.case_methods_load_from_the_copy,
                     case_tasks_for_another_variant_method_or_view_are_refused_ordered,
                     case_the_engine_calls_compute_readout_verify_with_earlier_draws_only_ordered,
                     dc.case_the_known_answers_come_out, dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly,
                     dc.case_too_little_history_is_typed, dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                     dc.case_verify_refuses_an_altered_result, dc.case_a_whole_job_forecasts_and_scores_as_expected):
            with self.subTest(case=case.__name__), tempfile.TemporaryDirectory() as folder:
                run_generic(case, SUBJECT, Path(folder))

    def test_the_templates_view_bound_cases_do_not_fit_this_family(self):
        """Why they are replaced: the template's refusal case and its case of the engine's calls fail for a family
        on the drawn-order view, by their design (their view is fixed to the unordered one)."""
        for case in (dc.case_tasks_for_another_variant_method_or_view_are_refused,
                     dc.case_the_engine_calls_compute_readout_verify_with_earlier_draws_only):
            with self.subTest(case=case.__name__), tempfile.TemporaryDirectory() as folder:
                with self.assertRaises(dc.CaseFailed):
                    run_generic(case, SUBJECT, Path(folder))


class TheInterfaceForTheDrawnOrder(unittest.TestCase):
    """The declarations, the template's interface check for the drawn-order view (both variants), the view digest
    bound to the order, and the engine's stored content changed by an order alone."""

    def test_both_declarations_name_the_drawn_order_view(self):
        for variant in VARIANTS:
            declaration = dc.read_variant(dc.LIVING_METHODS, FAMILY, variant).declaration
            self.assertEqual(declaration['observation_view'], VIEW, variant)

    def test_the_templates_check_says_not_checked_and_passes_for_the_drawn_order(self):
        for variant in VARIANTS:
            with tempfile.TemporaryDirectory() as folder:
                with self.assertRaises(dc.CaseFailed) as unchecked:
                    dc.check_named_variant(dc.Report(), f'{FAMILY}/{variant}', Path(folder))
            self.assertIn('NOT CHECKED', str(unchecked.exception))
            with tempfile.TemporaryDirectory() as folder:
                self.assertEqual(interface_check_for_the_drawn_order(f'{FAMILY}/{variant}', Path(folder)),
                                 'INTERFACE CHECK PASS (not a proof of the science)', variant)

    def test_an_order_alone_changes_the_view_digest_and_the_stored_forecast(self):
        game_id = 'POWERBALL'
        rows = list(KNOWN[game_id].rows[game_id])
        main, others = rows[51]
        reordered = rows[:51] + [(tuple(reversed(main)), others)] + rows[52:]
        self.assertEqual(sorted(reordered[51][0]), sorted(rows[51][0]))
        with tempfile.TemporaryDirectory() as work:
            first = dc.make_fixture_tree(Path(work), 'first', SUBJECT, {game_id: tuple(rows)})
            second = dc.make_fixture_tree(Path(work), 'second', SUBJECT, {game_id: tuple(reordered)})
            target = dc.target_of(game_id, 52)
            for variant in VARIANTS:
                one = dc.observe(first, SUBJECT, variant, game_id, target).content
                two = dc.observe(second, SUBJECT, variant, game_id, target).content
                self.assertEqual((one['status'], two['status']), ('FORECAST', 'FORECAST'))
                self.assertNotEqual(one['permitted_view_digest'], two['permitted_view_digest'], variant)
                self.assertNotEqual(one['barrels']['MAIN']['scores'], two['barrels']['MAIN']['scores'], variant)
                # The one-ball barrel: every score nought in both (its tie order follows the digest, which differs)
                self.assertEqual(set(one['barrels']['POWERBALL']['scores']), {0.0})
                self.assertEqual(one['barrels']['POWERBALL']['scores'], two['barrels']['POWERBALL']['scores'])


def views_with_status(core):
    """A real drawn-order view (the engine's reader, on this file's invented draws) for a task of the family, and
    the same view's attributes with another order status (a stand-in: the reader gives every view its one status,
    so no real view carries another). Returns (task, real view, stand-in) for core._config."""
    with tempfile.TemporaryDirectory() as work:
        tree = dc.make_fixture_tree(Path(work), 'status', SUBJECT, {'POWERBALL': KNOWN['POWERBALL'].rows['POWERBALL']})
        observation = dc.observe(tree, SUBJECT, PREV, 'POWERBALL', dc.target_of('POWERBALL', 52))
    task, view = observation.watched.task, observation.watched.view
    names = ('game_id', 'method_id', 'variant_id', 'target', 'kind', 'draw_number', 'draw_date')
    other = types.SimpleNamespace(**{name: getattr(view, name) for name in names},
                                  order_verification_status='OPERATOR_DRAWN_ORDER_VERIFIED_ELSEWHERE')
    return task, view, other


class TheOrderStatus(unittest.TestCase):
    """The family refuses a view that does not carry the reader's order status (the owner's assumption, I-09); a
    core without that check is caught."""

    def test_a_view_with_another_order_status_is_refused(self):
        task, view, other = views_with_status(core_v1)
        self.assertEqual(core_v1._config(task, view).class_rule, 'PREV')
        with self.assertRaises(ValueError):
            core_v1._config(task, other)

    def test_a_core_that_ignores_the_order_status_is_caught(self):
        planted = planted_core(('            or view.order_verification_status != ORDER_STATUS\r\n', ''))
        task, _, other = views_with_status(planted)
        self.assertEqual(planted._config(task, other).class_rule, 'PREV')         # the fault accepts it


class TheDefinition(unittest.TestCase):
    """This file's own reading of section 4.3 gives every hand answer."""

    def test_the_plain_reading_gives_every_known_answer(self):
        self.assertEqual({name: by_definition([list(d) for d in draws], low, high, rule)
                          for name, (draws, low, high, rule, _) in KNOWN_ANSWERS.items()}, HAND)


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 1.2 and 4.3."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_agree_with_the_plain_reading_on_random_histories(self):
        for draws, low, high in random_histories():
            for rule in core_v1.CLASS_RULES:
                wanted = by_definition(draws, low, high, rule)
                for route in ROUTES:
                    self.assertEqual(route(draws, low, high, rule), wanted, (route.__name__, high, rule))

    def test_order_sensitivity_exists_and_the_sets_are_untouched(self):
        chooser = random.Random(13)
        for draws, low, high in random_histories()[:2]:
            for rule in core_v1.CLASS_RULES:
                plain = core_v1.order_scores(draws, low, high, rule)
                changed = False
                for _ in range(20):
                    shuffled = [chooser.sample(d, len(d)) for d in draws]
                    self.assertEqual([sorted(d) for d in shuffled], [sorted(d) for d in draws])
                    if core_v1.order_scores(shuffled, low, high, rule) != plain:
                        changed = True
                        break
                self.assertTrue(changed, (high, rule))

    def test_reversing_every_exit_position_everywhere_only_renames_the_classes(self):
        for draws, low, high in random_histories():
            for rule in core_v1.CLASS_RULES:
                reversed_draws = [list(reversed(d)) for d in draws]
                for route in ROUTES:
                    self.assertEqual(route(reversed_draws, low, high, rule), route(draws, low, high, rule))

    def test_prev_scores_add_up_to_nought_and_only_the_last_draw_scores(self):
        for draws, low, high in random_histories():
            for route in ROUTES:
                scores = route(draws, low, high, 'PREV')
                self.assertEqual(sum(scores.values()), 0)
                self.assertTrue(all(scores[n] == 0 for n in range(low, high + 1) if n not in draws[-1]))

    def test_a_one_ball_barrel_scores_nought_everywhere(self):
        draws, low, high = random_histories()[2]
        for rule in core_v1.CLASS_RULES:
            for route in ROUTES:
                self.assertEqual(set(route(draws, low, high, rule).values()), {0})

    def test_a_ball_never_seen_scores_nought(self):
        for route in ROUTES:
            self.assertTrue(all(route([list(d) for d in C31], 1, 35, 'LAST')[n] == 0 for n in range(14, 36)))

    def test_too_short_a_history_gives_noughts(self):
        for route in ROUTES:
            self.assertEqual(route([[1, 2]], 1, 3, 'LAST'), {1: 0, 2: 0, 3: 0}, route.__name__)

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high, rule in (([[1, 2, 36]], 1, 35, 'PREV'), ([[1, 1]], 1, 35, 'PREV'),
                                           ([[1]], 1, 35, 'FIRST'), ([[1]], 5, 4, 'PREV'),
                                           ([[1], [1, 2]], 1, 35, 'LAST')):
                with self.assertRaises(ValueError):
                    route(draws, low, high, rule)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_031_planted_core')
    exec(compile(text, 'E_031_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 4.3, broken in a copy of the core, is caught by the known answers (or, for the
    relabelling rule, by the relabelling test). Each fault changes a quantity the calculation uses (C31-02: no
    fault that only renames the classes)."""

    def caught(self, *changes, route='order_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_the_draws_sorted_before_use_is_caught(self):
        self.caught(('        for position, number in enumerate(ordered[s], start=1):',
                     '        for position, number in enumerate(sorted(ordered[s]), start=1):'))

    def test_the_exit_positions_reversed_in_the_library_only_is_caught(self):
        self.caught(('            seen[position] = seen.get(position, 0) + 1\r\n'
                     '            hit[position] = hit.get(position, 0) + (number in sets[s + 1])',
                     '            seen[len(ordered[s]) + 1 - position] = '
                     'seen.get(len(ordered[s]) + 1 - position, 0) + 1\r\n'
                     '            hit[len(ordered[s]) + 1 - position] = hit.get(len(ordered[s]) + 1 - position, 0) + '
                     '(number in sets[s + 1])'))

    def test_the_exit_positions_reversed_in_the_present_only_is_caught(self):
        self.caught(('        scores[number] = Fraction(hit[position], seen[position]) - pooled',
                     '        scores[number] = Fraction(hit[len(ordered[-1]) + 1 - position], '
                     'seen[len(ordered[-1]) + 1 - position]) - pooled'))

    def test_the_first_appearance_instead_of_the_latest_is_caught(self):
        self.caught(('            place[number] = position\r\n        if s == count - 1:',
                     '            place.setdefault(number, position)\r\n        if s == count - 1:'))

    def test_a_class_kept_from_an_older_draw_under_prev_is_caught(self):
        self.caught(("        if class_rule == 'PREV':\r\n            place = {}\r\n        for position, number in "
                     "enumerate(ordered[s], start=1):",
                     "        if False:\r\n            place = {}\r\n        for position, number in "
                     "enumerate(ordered[s], start=1):"))

    def test_a_hit_in_the_same_position_only_is_caught(self):
        self.caught(('            hit[position] = hit.get(position, 0) + (number in sets[s + 1])',
                     '            hit[position] = hit.get(position, 0) + (ordered[s + 1][position - 1] == number)'))

    def test_the_present_classes_taken_one_draw_early_is_caught(self):
        self.caught(('        if s == count - 1:\r\n            break',
                     '        if s == count - 2:\r\n            break'))

    def test_the_excess_over_the_fair_rate_is_caught(self):
        self.caught(('    pooled = Fraction(sum(hit.values()), sum(seen.values()))',
                     '    pooled = Fraction(len(ordered[0]), high - low + 1)'))

    def test_a_ball_without_a_class_given_the_pooled_rate_is_caught(self):
        self.caught(('    for number, position in place.items():\r\n        scores[number] = Fraction',
                     '    scores = {number: -pooled for number in scores}\r\n'
                     '    for number, position in place.items():\r\n        scores[number] = Fraction'))

    def test_the_second_routes_closed_forms_catch_a_miscounted_hit(self):
        self.caught(('                hit[position] += (s + 1) in drawn_at',
                     '                hit[position] += (s + 2) in drawn_at'),
                    route='order_scores_by_ball')

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core(('        scores[number] = Fraction(hit[position], seen[position]) - pooled',
                                '        scores[number] = Fraction(hit[position], seen[position]) - pooled '
                                '+ number % 2'))
        self.assertFalse(relabelling_respected(planted.order_scores))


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

    def test_the_last_variant_given_the_prev_rule_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "VariantSettings(class_rule='LAST',",
                    "VariantSettings(class_rule='PREV',", 'variants.py')

    def test_a_barrel_read_in_sorted_order_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "        return [list(row['main']) for row in rows]",
                    "        return [sorted(row['main']) for row in rows]")

    def test_a_core_that_accepts_the_unordered_view_is_caught(self):
        self.caught(case_tasks_for_another_variant_method_or_view_are_refused_ordered,
                    '    if task.observation_view != OBSERVATION_VIEW or task.include_dates:',
                    '    if task.include_dates:')



    def test_a_powerball_barrel_reading_the_main_numbers_is_caught(self):
        self.caught(dc.case_the_known_answers_come_out, "return [[row['powerball']] for row in rows]",
                    "return [list(row['main']) for row in rows]")

    def test_a_verify_that_checks_no_score_is_caught(self):
        self.caught(dc.case_verify_refuses_an_altered_result, 'or found != wanted:', 'and found != wanted:')

    def test_a_minimum_unlike_the_declarations_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed,
                    "'ORDER_PREV_V1': VariantSettings(class_rule='PREV', minimum_earlier_draws=52)",
                    "'ORDER_PREV_V1': VariantSettings(class_rule='PREV', minimum_earlier_draws=51)",
                    'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(case_tasks_for_another_variant_method_or_view_are_refused_ordered,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
