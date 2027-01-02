"""Tests of the work of one draw of PCF (DB/PCF/pcf_draw.py): nothing of the draw or after it reaches its forecast; the same rows alone,
beside others and with circles added later; the tickets, the controls and the bins by hand; and the saved tickets that guard RULES."""
import functools
import hashlib
import unittest
from unittest import mock

import pcf_fixtures
import pcf_draw
import pcf_path
import pcf_rules as rules
from pcf_draw import COMBINATION, CONTROLS, FREQUENCY, LAST, PER_DRAW, PER_TARGET, Recipe, Shared
from pcf_fixtures import needs_flight
from research import work_pool

FIRST = {rules.POWERBALL: 1144, rules.OZLOTTO: 1474}
WAYS = rules.ways(rules.STARTING_NUMBERS_TYPES, rules.PRIOR_HISTORY_LENGTHS, rules.INITIAL_VECTOR_TYPES)
FIELDS = rules.fields(rules.CIRCLES, (20, 60, 100))
# The SHA-256 of TICKETS_OF below for each version of the rules. A change that alters a forecast must raise RULES, and then has a line of
# its own here; the old one stays.
TICKETS = {'PCF-1': '5edee67990dc54e31867ad9b1813e5b39b6704367f26fd08cdcda8648b9490ed'}


def recipes_of(ways, fields, seeds) -> dict:
    """{its ID: Recipe}: every combination, and the two controls."""
    found = [Recipe(COMBINATION, way, field, seed) for way in ways for field in fields for seed in seeds]
    return {one.id: one for one in (*found, Recipe(LAST), Recipe(FREQUENCY))}


def worked(game: str, history: dict, target: int, recipes: dict, fresh: bool = True, paths=(), sets=(), missing=None) -> dict:
    """What work() answers for one draw. history: as Source has it; it may go on past the target."""
    shared = Shared(game, FIRST[game], history, recipes, {seed: pulse for seed, (_, pulse) in rules.SEEDS.items()})
    with mock.patch.dict(work_pool._SHARED, {pcf_draw.shared_name(game): shared}):
        return pcf_draw.work(game, target, missing or list(recipes), fresh, dict(paths), dict(sets))


@functools.cache
def a_draw(game: str, target: int) -> dict:
    """The rows of some recipes at one draw."""
    return worked(game, pcf_fixtures.draws(game, 6310), target, SOME)


SOME = recipes_of(WAYS[::4], FIELDS[1::5], (1, 4))


def tickets(rows: dict) -> dict:
    """{(recipe, end): (numbers, Powerball)}."""
    return {(prediction % PER_TARGET, end): (seven, ball) for prediction, end, seven, ball in rows['ticket']}


@needs_flight
class TheDrawItself(unittest.TestCase):

    def test_changing_the_target_and_everything_after_it_changes_nothing_of_its_forecast(self):
        for game, target in ((rules.POWERBALL, 1500), (rules.OZLOTTO, 1620)):
            history, at = pcf_fixtures.draws(game, 6310), target - FIRST[game]
            other = pcf_fixtures.draws(game, 6311)
            for cut, same in ((at, True), (at - 1, False)):                 # planted: one draw earlier, and it is noticed
                changed = {name: draws[:cut] + other[name][cut:] for name, draws in history.items()}
                self.assertNotEqual(changed, history)
                self.assertEqual(worked(game, changed, target, SOME) == a_draw(game, target), same, (game, cut))
            self.assertEqual(worked(game, {name: draws[:at] for name, draws in history.items()}, target, SOME), a_draw(game, target))

    def test_the_powerballs_flight_changes_nothing_of_the_main_numbers_and_theirs_nothing_of_it(self):
        history, other, target = pcf_fixtures.draws(rules.POWERBALL, 6310), pcf_fixtures.draws(rules.POWERBALL, 6312), 1500
        for name, board in ((rules.POWERBALL_BARREL, 1), (rules.MAIN, 2)):
            its, kept = worked(rules.POWERBALL, history | {name: other[name]}, target, SOME), a_draw(rules.POWERBALL, target)
            # everything on the board that kept its history is as it was; the other board's flights are not
            self.assertEqual([one[2:] for one in its['flight'] if one[1] == board], [one[2:] for one in kept['flight'] if one[1] == board])
            self.assertEqual([one[2:8] for one in its['start'] if one[1] == board], [one[2:8] for one in kept['start'] if one[1] == board])
            self.assertNotEqual([one for one in its['flight'] if one[1] != board], [one for one in kept['flight'] if one[1] != board])

    def test_a_corrected_powerball_changes_the_draws_after_it_and_not_its_own(self):
        history = pcf_fixtures.draws(rules.POWERBALL, 6310)
        at, balls = 1500 - FIRST[rules.POWERBALL], [list(one) for one in history[rules.POWERBALL_BARREL]]
        balls[at] = [(balls[at][0] + 7) % 20]
        changed = history | {rules.POWERBALL_BARREL: balls}
        self.assertEqual(worked(rules.POWERBALL, changed, 1500, SOME), a_draw(rules.POWERBALL, 1500))
        self.assertNotEqual(worked(rules.POWERBALL, changed, 1501, SOME), a_draw(rules.POWERBALL, 1501))


@needs_flight
class TheRows(unittest.TestCase):

    def test_a_recipe_gives_the_same_alone_and_beside_any_others(self):
        one_id = list(SOME)[4]
        alone = {one_id: SOME[one_id]}
        its, kept = worked(rules.POWERBALL, pcf_fixtures.draws(rules.POWERBALL, 6310), 1500, alone), a_draw(rules.POWERBALL, 1500)
        self.assertEqual(tickets(its), {name: one for name, one in tickets(kept).items() if name[0] == one_id})
        self.assertEqual(its['flight'], [one for one in kept['flight'] if one[0] % PER_TARGET == one_id])

    def test_circles_added_to_an_old_draw_leave_what_is_there_and_bring_only_what_is_new(self):
        game, target = rules.OZLOTTO, 1620
        recipes, history = recipes_of(WAYS[::5], FIELDS[:3], (2, 3)), pcf_fixtures.draws(game, 6310)
        whole = worked(game, history, target, recipes)
        narrow = [number for number, one in recipes.items() if one.kind != COMBINATION or one.field != FIELDS[2]]
        first = worked(game, history, target, recipes, missing=narrow)
        headings, sets = {one[0]: rules.Heading(*one[4:]) for one in first['path']}, {}
        for launches, board, *_, path in sorted(first['start']):
            sets.setdefault(launches, {}).setdefault(board, []).append(headings[path])
        later = worked(game, history, target, recipes, False, {one[2:]: one[0] for one in first['path']}, sets,
                       [number for number in recipes if number not in narrow])
        for name in ('target', 'number_before', 'launch_set', 'start', 'path'):
            self.assertEqual((later[name], first[name]), ([], whole[name]), name)
        for name in ('prediction', 'flight', 'ticket'):
            self.assertEqual(sorted(map(repr, first[name] + later[name])), sorted(map(repr, whole[name])), name)
        # the wider circles bring boxes of their own to the same paths; together they are the boxes of the whole
        self.assertEqual(set(first['path_box']) | set(later['path_box']), set(whole['path_box']))
        self.assertTrue(set(later['path_box']) - set(first['path_box']))

    def test_top_is_what_was_caught_first_and_worst_what_was_left(self):
        for game, target, mains in ((rules.POWERBALL, 1500, 35), (rules.OZLOTTO, 1620, 47)):
            rows = a_draw(game, target)
            for recipe in list(SOME)[:12:5]:
                caught = [one[7] for one in rows['flight'] if one[:2] == (target * PER_TARGET + recipe, 1)]
                balls = [one[7] for one in rows['flight'] if one[:2] == (target * PER_TARGET + recipe, 2)]
                self.assertEqual((len(caught), len(balls)), (mains - 7, 19 if game == rules.POWERBALL else 0))
                top, worst = (tickets(rows)[recipe, end] for end in ('TOP', 'WORST'))
                self.assertEqual(top, (' '.join(map(str, sorted(caught[:7]))), balls[0] if balls else None))
                self.assertEqual(worst, (' '.join(str(one) for one in range(1, mains + 1) if one not in caught),
                                         next(one for one in range(1, 21) if one not in balls) if balls else None))

    def test_the_controls_are_the_last_draw_again_and_the_most_and_least_drawn_so_far(self):
        draws = [[1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13, 14], [1, 2, 3, 15, 16, 17, 18], [30, 1, 19, 20, 21, 2, 22]]
        history = {rules.MAIN: [[one - 1 for one in draw] for draw in draws], rules.POWERBALL_BARREL: [[4], [8], [4], [11]]}
        its = worked(rules.POWERBALL, history, FIRST[rules.POWERBALL] + 4, {one.id: one for one in (Recipe(LAST), Recipe(FREQUENCY))})
        ranks = rules.tie_ranks(rules.POWERBALL, rules.BOARDS[rules.POWERBALL][0], FIRST[rules.POWERBALL] + 4)
        balls = rules.tie_ranks(rules.POWERBALL, rules.BOARDS[rules.POWERBALL][1], FIRST[rules.POWERBALL] + 4)
        once = sorted((one for one in range(4, 23)), key=lambda one: ranks[one - 1])
        once = sorted(once + [30], key=lambda one: ranks[one - 1])
        never = sorted((one for one in range(23, 36) if one != 30), key=lambda one: ranks[one - 1])
        last_ball = max((one for one in range(1, 21) if one not in (5, 9, 12)), key=lambda one: balls[one - 1])
        self.assertEqual(tickets(its), {
            (90000001, 'TOP'): ('1 2 19 20 21 22 30', 12),
            (90000002, 'TOP'): (' '.join(map(str, sorted([1, 2, 3] + once[:4]))), 5),
            (90000002, 'WORST'): (' '.join(map(str, sorted(never[-7:]))), last_ball)})
        self.assertEqual([one[3] for one in its['prediction']], [None, None])
        self.assertEqual((its['flight'], its['launch_set'], len(its['number_before'])), ([], [], 55))

    def test_the_boxes_kept_are_those_that_some_flight_met_up_to_its_end(self):
        rows, target = a_draw(rules.POWERBALL, 1500), 1500
        known = pcf_fixtures.before(rules.BOARDS[rules.POWERBALL][0], rules.POWERBALL,
                                    pcf_fixtures.draws(rules.POWERBALL, 6310)[rules.MAIN][:target - FIRST[rules.POWERBALL]], target)
        path_of = {one[:3]: one[8] for one in rows['start']}
        boxes, met = {}, set()
        for box in rows['path_box']:
            boxes.setdefault(box[0], []).append(box)
        for prediction, board, order, launch, millionths, row, col, number in rows['flight']:
            if board == 1:
                recipe = SOME[prediction % PER_TARGET]
                path, radii = path_of[target * PER_DRAW + pcf_draw.launch_name(recipe), 1, (order - 1) % 7 + 1], known.radii(recipe.field)
                its = [box for box in sorted(boxes[path], key=lambda box: box[1:6]) if pcf_path.meets(box[7], radii[box[6] - 1])]
                end = [box[1:3] + box[4:7] for box in its].index((launch, millionths, row, col, number))     # it is there, and is met
                met.update(its[:end + 1])
        mains = {one[0] for one in rows['path'] if one[2] == 1}
        self.assertEqual(met, {box for box in rows['path_box'] if box[0] in mains})                          # and nothing else is kept

    def test_a_particle_never_caught_is_named_with_its_recipe_and_draw(self):
        with mock.patch.object(pcf_path, 'LAUNCHES', 1), mock.patch.object(pcf_path, 'LIMIT', 5), \
                mock.patch.object(pcf_path, 'PIECES', 1), \
                self.assertRaisesRegex(rules.Stopped, r"^OZLOTTO 1620, Way\(start='LAST_DRAW'.*seed 1: Particle \d, from number"):
            worked(rules.OZLOTTO, pcf_fixtures.draws(rules.OZLOTTO, 6310), 1620, SOME)


@needs_flight
class TheVersionOfTheRules(unittest.TestCase):

    def test_the_tickets_of_an_invented_history_are_those_of_this_version(self):
        said = hashlib.sha256()
        for game, target in ((rules.POWERBALL, 1160), (rules.POWERBALL, 1598), (rules.OZLOTTO, 1515), (rules.OZLOTTO, 1715)):
            recipes = recipes_of(WAYS, FIELDS, (1, 5))
            rows = worked(game, pcf_fixtures.draws(game, 6313), target, recipes)
            # the fingerprint was taken when recipes were numbered from 1 in the order of the loops, and the controls 9001 and 9002
            number = {its_id: place for place, its_id in enumerate(recipes, 1)} | dict(zip(CONTROLS.values(), (9001, 9002)))
            its = sorted(((number[its_id], end), ticket) for (its_id, end), ticket in tickets(rows).items())
            said.update(repr((game, target, its)).encode('ascii'))
        self.assertEqual(said.hexdigest(), TICKETS.get(rules.RULES),
                         'the forecasts are not those of this version of the rules: if that is meant, raise RULES and add its line')


if __name__ == '__main__':
    unittest.main()
