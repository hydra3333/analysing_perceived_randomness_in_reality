"""Tests of E_30, Draw-Order Transition Signatures in its cross-number exit link form, on the drawn-order view: the
template's generic cases with this family's ordered invented draws (two of them replaced by this file's own versions
for the drawn-order view, as E_031's tests replace them), the specification's known answers by both routes, the fair
reference by enumeration, the separation example, the build-time tests of section 7, and a planted fault for each
rule.

Each test is named for the rule it proves; the planted faults show that the tests catch what they claim to.
All on invented draws (formulas, never results of either game), in temporary trees; no test lets the real updater
run. (doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md, RAT-191, sections 2, 2.2, 3.1, 4A and 7;
made from tests/test_research_method_template.py and tests/test_research_method_E_031.py, as the method template's
README says.)

The template's files are not changed. Three of its cases are bound to the unordered view and are replaced or
narrowed here exactly as in E_031's tests: the refusal case, the case of the engine's calls, and the named interface
check (run with its scope set to the drawn-order view for the duration of the test).

The known answers are the specification's section 7 (its scores and links, worked by hand there and checked by the
reviewer, b5cc8ea8) and the two histories of its section 4A, worked by hand in separation_answer(). The rest come
from this file's own plain reading of section 2.2, by_definition(), which is not the method's code (it takes each
slope as the textbook covariance over variance of mean-centred values); the class TheDefinition checks that it
reproduces every hand answer.

Which of the project's own modules it uses
    diagnostic_cases (method_template/)   the shared cases, Subject, KnownAnswers, observe, the interface check
    E_030.core_v1                          the family's calculation (both routes), for the known answers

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
from itertools import permutations, product
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
# The template's folder and deploy/ are put on the path, as diagnose.py puts them, to import the cases from.
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnostic_cases as dc                               # noqa: E402  (after the path lines above)
from E_030 import core_v1                                   # noqa: E402

FAMILY = 'E_030'
LINK = 'EXIT_LINK_V1'
VARIANTS = (LINK,)
VIEW = 'OPERATOR_DRAWN_ORDER'
SUBJECT = dc.living_subject(FAMILY, VARIANTS)
CORE = dc.LIVING_METHODS / FAMILY / 'core_v1.py'
ROUTES = (core_v1.exit_link_scores, core_v1.exit_link_scores_by_occasion)
LINK_ROUTES = (core_v1.exit_links, core_v1.exit_links_by_occasion)
F = Fraction


def weight_of(draw, ball):
    """Section 2.2, written here: the ball's weight 2p - (k + 1) at its exit position p (from 1) in the draw."""
    return 2 * (list(draw).index(ball) + 1) - (len(draw) + 1)


def link_by_definition(draws, trigger, follower):
    """This file's own plain reading of section 2.2's link (not the method's code): over the library positions
    1 .. T - 1 that hold the trigger, the covariance of its weight x with y = [follower in the next draw], over the
    variance of x, both about their means; nought when x does not vary. Returns a Fraction."""
    xs, ys = [], []
    for position in range(len(draws) - 1):
        if trigger in draws[position]:
            xs.append(F(weight_of(draws[position], trigger)))
            ys.append(F(follower in draws[position + 1]))
    if not xs:
        return F(0)
    mean_x, mean_y = sum(xs) / len(xs), sum(ys) / len(ys)
    variance = sum((x - mean_x) ** 2 for x in xs)
    if variance == 0:
        return F(0)
    return sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / variance


def by_definition(draws, low, high):
    """This file's own plain reading of section 2.2's score: for each ball j, the sum over the balls i of the last
    draw other than j of i's weight there times the link from i to j. Returns {number: Fraction}."""
    if not draws:
        return {n: F(0) for n in range(low, high + 1)}
    last = draws[-1]
    return {j: sum((weight_of(last, i) * link_by_definition(draws, i, j) for i in last if i != j), F(0))
            for j in range(low, high + 1)}


# The specification's section 7: barrel 1..5, three drawn, six draws in the order drawn; and its links.
TOY = [[3, 1, 4], [1, 5, 2], [2, 3, 5], [4, 1, 3], [5, 2, 1], [1, 4, 2]]
TOY_LINKS = {(i, j): F(0) for i in range(1, 6) for j in range(1, 6) if i != j}
TOY_LINKS.update({(1, 3): F(-1, 4), (1, 4): F(1, 4), (1, 5): F(-1, 4), (2, 1): F(-1, 4), (2, 4): F(-1, 4),
                  (2, 5): F(1, 4), (5, 2): F(-1, 4), (5, 3): F(1, 4)})
A, B, C = list(range(1, 8)), list(range(8, 15)), list(range(15, 22))


def swapped(draw):
    """The draw with its places 2 and 6 exchanged."""
    changed = list(draw)
    changed[1], changed[5] = changed[5], changed[1]
    return changed


def separation_history(final_swapped):
    """The specification's section 4A, E_30's example: B, A, C, A thirteen times; the A before each B in natural
    order, the A before each C with its places 2 and 6 swapped; the last (52nd) draw, an A, natural or swapped."""
    history = []
    for cycle in range(13):
        history += [list(B), swapped(A), list(C)]
        history.append(swapped(A) if (cycle == 12 and final_swapped) else list(A))
    return history


def separation_answer(final_swapped, high):
    """Section 4A worked by hand. Only balls 2 and 6 (A's places 2 and 6) change place; every other trigger always
    leaves at the same place, so its links are nought. Ball 2 has weight -4 before each B (natural) and +4 before
    each C (swapped); with two values the least-squares slope is the difference of the two means over the difference
    of the weights: (0 - 1)/8 = -1/8 for a B label and +1/8 for a C label, nought for an A label (A never follows A).
    Ball 6 is the mirror (+4 before B, -4 before C): +1/8 for a B label, -1/8 for a C label. In the natural last draw
    ball 2 has weight -4 and ball 6 +4: a B label scores (-4)(-1/8) + (4)(1/8) = 1, a C label -1; swapped, the signs
    reverse. Every other ball scores nought."""
    sign = -1 if final_swapped else 1
    answer = {n: F(0) for n in range(1, high + 1)}
    for n in B:
        answer[n] = F(sign)
    for n in C:
        answer[n] = F(-sign)
    return answer


# name -> (draws, low, high, {number: score})
KNOWN_ANSWERS = {
    'section 7': (TOY, 1, 5, {1: F(-1, 2), 2: F(0), 3: F(1, 2), 4: F(-1), 5: F(1)}),
    'section 4A, natural last draw': (separation_history(False), 1, 35, separation_answer(False, 35)),
    'section 4A, swapped last draw': (separation_history(True), 1, 47, separation_answer(True, 47)),
}
HAND = {name: answer for name, (_, _, _, answer) in KNOWN_ANSWERS.items()}


def answers_by(route):
    """Every known answer as one route gives it: {name: {number: score}}, or 'raised ...' for a route that fails."""
    found = {}
    for name, (draws, low, high, _) in KNOWN_ANSWERS.items():
        try:
            found[name] = route([list(d) for d in draws], low, high)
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


ROWS = {'POWERBALL': invented('POWERBALL', 3030), 'OZLOTTO': invented('OZLOTTO', 303)}
# The earlier change: draw offset 7 becomes 22, 15, 20, 16, 19, 17, 18 in that order (its other numbers legal).
CHANGED_DRAW_7 = (22, 15, 20, 16, 19, 17, 18)
CHANGED_OTHERS_7 = {'POWERBALL': (4,), 'OZLOTTO': (43, 44, 45)}


def fixture(game_id, offset, changed=False):
    """The generic fixture's draws before a target offset in one game: (main draws, Powerball draws)."""
    rows = list(ROWS[game_id][:offset])
    if changed:
        rows[7] = (CHANGED_DRAW_7, CHANGED_OTHERS_7[game_id])
    return [list(main) for main, _ in rows], [[others[0]] for _, others in rows]


def answers_at(game_id, offset, changed=False):
    """The plain reading's answers for the generic fixture in one game, {barrel: {number: float}}."""
    main, balls = fixture(game_id, offset, changed)
    found = {'MAIN': {n: float(s) for n, s in by_definition(main, 1, MAIN_HIGH[game_id]).items()}}
    if game_id == 'POWERBALL':
        found['POWERBALL'] = {n: float(s) for n, s in by_definition(balls, 1, 20).items()}
    return found


def known_for(game_id):
    """The KnownAnswers for one game."""
    rows = {name: ROWS[name] for name in MAIN_HIGH}
    main_2, others_2 = ROWS['OZLOTTO'][2]
    supplementary = tuple(n for n in range(1, 48) if n not in main_2 and n not in others_2)[:3]
    return dc.KnownAnswers(
        rows=rows,
        scores={(LINK, offset): answers_at(game_id, offset) for offset in (52, 53)},
        score_types={LINK: float},
        short_history={LINK: (1, 51)},
        later_target=52,
        later_rows={'POWERBALL': {52: ((35, 29, 30, 31, 32, 33, 34), (9,)), 53: ((31, 1, 8, 15, 22, 29, 30), (10,))},
                    'OZLOTTO': {52: ((35, 29, 30, 31, 32, 33, 34), (43, 44, 45)),
                                53: ((31, 1, 8, 15, 22, 29, 30), (43, 44, 45))}},
        earlier_change=(7, {name: (CHANGED_DRAW_7, CHANGED_OTHERS_7[name]) for name in MAIN_HIGH}),
        earlier_answers={(LINK, 52): answers_at(game_id, 52, changed=True)},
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
    """This file's version of the template's refusal case for the drawn-order view (as E_031's tests have it, for a
    family of one variant): compute() and verify() refuse a task for another variant, another method ID and ANOTHER
    VIEW, here the unordered one; and a view built for another target, another game, another variant, holding dates,
    or of the unordered kind."""
    game_id = dc.GAMES[0]
    tree = dc.make_fixture_tree(workdir, 'identity', subject, {name: known.rows[name] for name in dc.GAMES})
    variant = subject.variants[0]
    other = 'NOT_THIS_V1'
    observation = dc.observe(tree, subject, variant, game_id, dc.target_of(game_id, len(known.rows[game_id]) - 1))
    task = observation.watched.task
    dc.expect(task is not None, 'compute() was called')
    wrong = {'variant': dict(variant_id=other), 'method ID': dict(method_id=subject.family),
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
                       'another variant': view_for(game_id, other, target),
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
    """This file's version of the template's case of the engine's calls for the drawn-order view (as E_031's tests
    have it): at each known target the engine calls compute(), then the readout, then verify(), once each; the task
    is the variant's own, with the drawn-order view; the view is of that kind, carries the reader's order status, and
    holds exactly the draws before the target with their main numbers IN THE ORDER WRITTEN, no date, no
    supplementary; verify() is given the assembled record and no diagnostic, and accepts it."""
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
    chooser = random.Random(3030)
    return [([chooser.sample(range(low, high + 1), drawn) for _ in range(count)], low, high)
            for count, (low, high, drawn) in zip((52, 61, 70, 40), ((1, 35, 7), (1, 47, 7), (1, 20, 1), (1, 9, 3)))]


def relabelling_respected(route):
    """True if renaming every number of the random histories renames the scores (specification section 7)."""
    chooser = random.Random(30)
    for draws, low, high in random_histories():
        order = list(range(low, high + 1))
        chooser.shuffle(order)
        rename = dict(zip(range(low, high + 1), order))
        plain = route(draws, low, high)
        renamed = route([[rename[n] for n in d] for d in draws], low, high)
        if {rename[n]: s for n, s in plain.items()} != renamed:
            return False
    return True


class TheGenericCases(unittest.TestCase):
    """The template's cases every method keeps, on this family's ordered invented draws, both games; the two bound
    to the unordered view replaced by this file's versions."""

    def test_every_generic_case_passes(self):
        for case in (dc.case_methods_load_from_the_copy,
                     case_tasks_for_another_variant_method_or_view_are_refused_ordered,
                     case_the_engine_calls_compute_readout_verify_with_earlier_draws_only_ordered,
                     dc.case_the_known_answers_come_out, dc.case_one_ranking_gives_top_and_worst_and_repeats_exactly,
                     dc.case_too_little_history_is_typed, dc.case_later_draws_change_nothing_and_an_earlier_one_does,
                     dc.case_verify_refuses_an_altered_result, dc.case_a_whole_job_forecasts_and_scores_as_expected):
            with self.subTest(case=case.__name__), tempfile.TemporaryDirectory() as folder:
                run_generic(case, SUBJECT, Path(folder))


class TheInterfaceForTheDrawnOrder(unittest.TestCase):
    """The declaration, the template's interface check for the drawn-order view, and the engine's stored content
    changed by an order alone."""

    def test_the_declaration_names_the_drawn_order_view(self):
        declaration = dc.read_variant(dc.LIVING_METHODS, FAMILY, LINK).declaration
        self.assertEqual(declaration['observation_view'], VIEW)

    def test_the_templates_check_passes_for_the_drawn_order(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(interface_check_for_the_drawn_order(f'{FAMILY}/{LINK}', Path(folder)),
                             'INTERFACE CHECK PASS (not a proof of the science)')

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
            one = dc.observe(first, SUBJECT, LINK, game_id, target).content
            two = dc.observe(second, SUBJECT, LINK, game_id, target).content
            self.assertEqual((one['status'], two['status']), ('FORECAST', 'FORECAST'))
            self.assertNotEqual(one['permitted_view_digest'], two['permitted_view_digest'])
            self.assertNotEqual(one['barrels']['MAIN']['scores'], two['barrels']['MAIN']['scores'])
            # The one-ball barrel: every score nought in both (its tie order follows the digest, which differs)
            self.assertEqual(set(one['barrels']['POWERBALL']['scores']), {0.0})
            self.assertEqual(one['barrels']['POWERBALL']['scores'], two['barrels']['POWERBALL']['scores'])


def views_with_status(core):
    """A real drawn-order view (the engine's reader, on this file's invented draws) for a task of the family, and
    the same view's attributes with another order status (a stand-in: the reader gives every view its one status,
    so no real view carries another). Returns (task, real view, stand-in) for core._config."""
    with tempfile.TemporaryDirectory() as work:
        tree = dc.make_fixture_tree(Path(work), 'status', SUBJECT, {'POWERBALL': KNOWN['POWERBALL'].rows['POWERBALL']})
        observation = dc.observe(tree, SUBJECT, LINK, 'POWERBALL', dc.target_of('POWERBALL', 52))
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
        self.assertEqual(core_v1._config(task, view).minimum_earlier_draws, 52)
        with self.assertRaises(ValueError):
            core_v1._config(task, other)

    def test_a_core_that_ignores_the_order_status_is_caught(self):
        planted = planted_core(('            or view.order_verification_status != ORDER_STATUS\r\n', ''))
        task, _, other = views_with_status(planted)
        self.assertEqual(planted._config(task, other).minimum_earlier_draws, 52)     # the fault accepts it


class TheDefinition(unittest.TestCase):
    """This file's own reading of section 2.2 gives every hand answer, scores and links."""

    def test_the_plain_reading_gives_every_known_answer(self):
        self.assertEqual({name: by_definition([list(d) for d in draws], low, high)
                          for name, (draws, low, high, _) in KNOWN_ANSWERS.items()}, HAND)

    def test_the_plain_reading_gives_the_links_of_section_7(self):
        self.assertEqual({pair: link_by_definition(TOY, *pair) for pair in TOY_LINKS}, TOY_LINKS)


def last_orders_mean(draws, low, high):
    """The mean score of every ball over the k! orders of the last draw, the earlier draws' orders fixed."""
    total = {n: F(0) for n in range(low, high + 1)}
    orders = list(permutations(draws[-1]))
    for order in orders:
        for n, score in core_v1.exit_link_scores(draws[:-1] + [list(order)], low, high).items():
            total[n] += score
    return {n: value / len(orders) for n, value in total.items()}


class TheCalculation(unittest.TestCase):
    """The specification's known answers by both routes, and the rules of sections 2.2, 3.1, 4A and 7."""

    def test_both_routes_give_every_known_answer(self):
        for route in ROUTES:
            self.assertEqual(answers_by(route), HAND, route.__name__)

    def test_both_routes_give_the_links_of_section_7(self):
        for route in LINK_ROUTES:
            self.assertEqual(route([list(d) for d in TOY], 1, 5), TOY_LINKS, route.__name__)

    def test_both_routes_agree_with_the_plain_reading_on_random_histories(self):
        for draws, low, high in random_histories():
            wanted = by_definition(draws, low, high)
            for route in ROUTES:
                self.assertEqual(route(draws, low, high), wanted, (route.__name__, high))
            links = LINK_ROUTES[0](draws, low, high)
            self.assertEqual(LINK_ROUTES[1](draws, low, high), links, high)
            for pair in list(links)[:60]:
                self.assertEqual(links[pair], link_by_definition(draws, *pair), (high, pair))

    def test_the_fair_reference_every_mean_is_nought_over_all_independent_orders(self):
        """Section 3.1: the sets fixed, each draw's order uniform and independent of the others: every ball's mean
        score is exactly nought (all (3!)^5 = 7776 orderings of a five-draw history of 3 from 6, a strong
        "2 follows 1" set pattern among them)."""
        sets = [[1, 3, 4], [1, 2, 5], [2, 3, 6], [1, 4, 5], [2, 3, 6]]
        total = {n: F(0) for n in range(1, 7)}
        count = 0
        for orders in product(*(list(permutations(s)) for s in sets)):
            for n, score in core_v1.exit_link_scores([list(o) for o in orders], 1, 6).items():
                total[n] += score
            count += 1
        self.assertEqual(count, 7776)
        self.assertEqual(set(total.values()), {0})

    def test_the_fair_reference_holds_with_the_earlier_orders_fixed(self):
        """Section 3.1, the stronger statement: with every order through D_(T-1) fixed (so the links fixed), the mean
        over the last draw's orders is nought for every ball."""
        for draws, low, high in random_histories()[3:]:
            for cut in (12, 25, 40):
                self.assertEqual(set(last_orders_mean(draws[:cut], low, high).values()), {0}, cut)

    def test_the_diagonal_is_left_out_so_the_scores_add_up_to_minus_the_own_links(self):
        """Section 7: a ball's link to its own return is left out. Because a successor always holds k balls, the
        links from one trigger to every ball, its own included, add up to nought; so the scores add up to minus the
        sum, over the last draw's balls, of their weight times their own link (nonzero on these histories)."""
        for draws, low, high in random_histories()[:2] + random_histories()[3:]:
            own = sum(weight_of(draws[-1], i) * link_by_definition(draws, i, i) for i in draws[-1])
            self.assertNotEqual(own, 0)
            for route in ROUTES:
                self.assertEqual(sum(route(draws, low, high).values()), -own, (route.__name__, high))

    def test_the_separation_example_exchanges_top_and_worst_with_the_same_sets(self):
        """Section 4A: two 52-draw histories with the same sets, differing only in the last draw's order; TOP and
        WORST exchange B and C, on either main barrel."""
        natural, swapped_last = separation_history(False), separation_history(True)
        self.assertEqual([sorted(d) for d in natural], [sorted(d) for d in swapped_last])
        for high in (35, 47):
            for route in ROUTES:
                for draws, wanted in ((natural, (B, C)), (swapped_last, (C, B))):
                    scores = route(draws, 1, high)
                    above = sorted(n for n, score in scores.items() if score > 0)
                    below = sorted(n for n, score in scores.items() if score < 0)
                    self.assertEqual((above, below), wanted, (route.__name__, high))

    def test_a_trigger_always_at_the_same_place_or_seen_once_has_nought_links(self):
        """Section 7, build-time: V = 0 with repeated identical positions, and a trigger seen once."""
        draws = [[1, 2, 3], [4, 5, 2], [1, 3, 5], [2, 4, 3], [1, 5, 4], [3, 2, 1]]
        for route in LINK_ROUTES:
            links = route(draws, 1, 5)
            self.assertTrue(all(links[1, j] == 0 for j in range(2, 6)), route.__name__)
        once = [[1, 2, 3], [4, 5, 2], [2, 3, 4], [3, 4, 5]]
        for route in LINK_ROUTES:
            self.assertTrue(all(route(once, 1, 5)[1, j] == 0 for j in range(2, 6)), route.__name__)

    def test_a_trigger_at_two_places_has_the_hand_worked_slope(self):
        """Section 7, build-time: two distinct positions. Ball 1 leaves first twice and third once (weights -2, -2,
        +2) in the library, and ball 2 is in the next draw after the two first exits only: x mean -2/3, y mean 2/3,
        covariance sum -8/3, variance sum 32/3, slope -1/4."""
        draws = [[1, 3, 4], [2, 4, 5], [1, 4, 5], [2, 3, 4], [3, 4, 1], [3, 4, 5], [4, 5, 3]]
        for route in LINK_ROUTES:
            self.assertEqual(route(draws, 1, 5)[1, 2], F(-1, 4), route.__name__)
        self.assertEqual(link_by_definition(draws, 1, 2), F(-1, 4))

    def test_the_last_draw_is_a_set_in_the_library_and_weights_in_the_score(self):
        """Section 7, build-time: the final successor boundary. Reordering the last draw leaves every link as it
        was; changing its set changes a link (section 7's g(1, 4) = +1/4 comes from D_6 holding 4)."""
        toy = [list(d) for d in TOY]
        for route in LINK_ROUTES:
            self.assertEqual(route(toy[:-1] + [[2, 4, 1]], 1, 5), route(toy, 1, 5), route.__name__)
            self.assertEqual(route(toy[:-1] + [[1, 3, 2]], 1, 5)[1, 4], 0, route.__name__)

    def test_a_one_ball_barrel_scores_nought_everywhere(self):
        draws, low, high = random_histories()[2]
        for route in ROUTES:
            self.assertEqual(set(route(draws, low, high).values()), {0})

    def test_order_sensitivity_exists_and_the_sets_are_untouched(self):
        chooser = random.Random(3)
        for draws, low, high in random_histories()[:2]:
            plain = core_v1.exit_link_scores(draws, low, high)
            changed = False
            for _ in range(20):
                shuffled = [chooser.sample(d, len(d)) for d in draws]
                self.assertEqual([sorted(d) for d in shuffled], [sorted(d) for d in draws])
                if core_v1.exit_link_scores(shuffled, low, high) != plain:
                    changed = True
                    break
            self.assertTrue(changed, high)

    def test_reversing_every_order_leaves_every_score_unchanged(self):
        for draws, low, high in random_histories():
            for route in ROUTES:
                self.assertEqual(route([list(reversed(d)) for d in draws], low, high), route(draws, low, high))

    def test_no_draws_or_one_draw_gives_noughts(self):
        for route in ROUTES:
            self.assertEqual(route([], 1, 3), {1: 0, 2: 0, 3: 0}, route.__name__)
            self.assertEqual(route([[2, 1]], 1, 3), {1: 0, 2: 0, 3: 0}, route.__name__)

    def test_renaming_the_numbers_renames_the_scores(self):
        for route in ROUTES:
            self.assertTrue(relabelling_respected(route), route.__name__)

    def test_arguments_the_calculation_cannot_take_are_refused(self):
        for route in ROUTES:
            for draws, low, high in (([[1, 2, 36]], 1, 35), ([[1, 1]], 1, 35), ([[1]], 5, 4), ([[1], [1, 2]], 1, 35),
                                     ([[]], 1, 35)):
                with self.assertRaises(ValueError):
                    route(draws, low, high)


def planted_core(*changes):
    """The family's core with faults planted: each (old, new) replaced once. Returns the planted module, loaded from
    the changed text (its imports are DEV's own)."""
    text = CORE.read_bytes().decode('ascii')
    for before, after in changes:
        assert text.count(before) == 1, before
        text = text.replace(before, after)
    module = types.ModuleType('E_030_planted_core')
    exec(compile(text, 'E_030_planted_core', 'exec'), module.__dict__)
    return module


class PlantedFaultsInTheCalculationAreCaught(unittest.TestCase):
    """Each rule of section 2.2, broken in a copy of the core, is caught by the known answers (or, for the
    relabelling rule, by the relabelling test; for the second route's closed forms, by its refusal)."""

    def caught(self, *changes, route='exit_link_scores'):
        """Plant faults and require the known answers to differ from the hand-worked ones."""
        self.assertNotEqual(answers_by(getattr(planted_core(*changes), route)), HAND)

    def test_the_weights_read_from_sorted_draws_are_caught(self):
        self.caught(('for position, number in enumerate(draw, start=1)}',
                     'for position, number in enumerate(sorted(draw), start=1)}'))

    def test_links_not_centred_within_the_ball_are_caught(self):
        self.caught(("            numerator = (m * weighted.get((trigger, follower), 0)\r\n"
                     "                         - total[trigger] * plain.get((trigger, follower), 0))",
                     "            numerator = m * weighted.get((trigger, follower), 0)"))

    def test_a_spread_without_its_count_is_caught(self):
        self.caught(("        spread = m * (m * squares.get(trigger, 0) - total.get(trigger, 0) ** 2)",
                     "        spread = (m * squares.get(trigger, 0) - total.get(trigger, 0) ** 2)"))

    def test_the_diagonal_taken_in_is_caught(self):
        self.caught(("            if follower == trigger:\r\n                continue\r\n            if spread == 0:",
                     "            if spread == 0:"),
                    ("            if follower != trigger:\r\n                scores[follower] +=",
                     "            if True:\r\n                scores[follower] +="))

    def test_the_weights_of_the_draw_before_the_last_are_caught(self):
        self.caught(('    for trigger, weight in exit_weights(ordered[-1]).items():',
                     '    for trigger, weight in exit_weights(ordered[-2]).items():'))

    def test_a_successor_two_draws_on_is_caught(self):
        self.caught(('        successor = ordered[s + 1]', '        successor = ordered[min(s + 2, len(ordered) - 1)]'))

    def test_the_second_routes_closed_form_catches_uncentred_weights(self):
        self.caught(('        centred = [m * weight - sum(weights) for weight in weights]',
                     '        centred = [m * weight - sum(weights) + 1 for weight in weights]'),
                    route='exit_link_scores_by_occasion')

    def test_a_rule_that_uses_a_numbers_value_is_caught_by_the_relabelling_test(self):
        planted = planted_core(('                scores[follower] += weight * links[trigger, follower]',
                                '                scores[follower] += weight * links[trigger, follower] + follower % 2'))
        self.assertFalse(relabelling_respected(planted.exit_link_scores))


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

    def test_a_minimum_unlike_the_declaration_is_caught_by_the_short_history_case(self):
        self.caught(dc.case_too_little_history_is_typed, "'EXIT_LINK_V1': VariantSettings(minimum_earlier_draws=52)",
                    "'EXIT_LINK_V1': VariantSettings(minimum_earlier_draws=51)", 'variants.py')

    def test_a_verify_that_accepts_a_forecast_with_too_little_history_is_caught(self):
        self.caught(dc.case_too_little_history_is_typed, "if forecast.get('record_status') != "
                    "'INSUFFICIENT_HISTORY' or forecast.get('barrels'):", 'if False:')

    def test_a_core_that_takes_another_methods_task_is_caught(self):
        self.caught(case_tasks_for_another_variant_method_or_view_are_refused_ordered,
                    '    if task.method_id != METHOD_ID:', '    if False:')


if __name__ == '__main__':
    unittest.main()
