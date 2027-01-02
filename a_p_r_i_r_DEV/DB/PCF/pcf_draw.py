"""All the work of A (R-062A, the single prediction) on one draw: from the draws before it to the rows to be written.

What this file is for
    work() is one worker's task. It is told which draw is to be forecast and which recipes are missing there, flies them
    all, and answers with the rows for the database, ready to write. It opens no file and keeps nothing: the main
    program alone writes. What does not change from draw to draw (the history, the recipes, the seeds) is shared with
    each worker once; what an old draw has already (its paths and its sets of launches) comes with the task.
    The history is cut off just before the draw in one place, at the top of work(). All that is worked out here comes
    from what is left, so neither the draw itself nor anything after it can reach its forecast.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, sections 10, 11 and 13; of exchange/PCF/PCF_BASELINE.md DRW-2, SNG-1 to SNG-5,
    GRD-4, EVD-1, EVD-9 and PBL-4 to PBL-6 (RAT-206).

Which of the project's own modules it uses
    pcf_rules      what is known before the draw, the starts, the circles, the random numbers
    pcf_path       the paths, and which circles are met
    pcf_flight     the flight
    research.work_pool    shared(): what the main program has shared with this worker

What uses it
    pcf_run.py, by its name, as the task of a worker; pcf_database.py and pcf_report.py, its names and keys; the tests.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

import pcf_flight
import pcf_path
import pcf_rules as rules
from research import work_pool

# A key says what it is of. A prediction's number is its draw times this, and its recipe's ID: 159711140601.
PER_TARGET = 100_000_000
# What else belongs to a draw (a run's work on it, a set of launches, a path) has the draw times this, and a number.
PER_DRAW = 100_000
# A set of launches: its way's three figures times this, and its seed under ANY.
PER_WAY = 10
# The kinds of recipe: one combination of the loops; the last draw again; the most and the least drawn so far. The last
# two, the controls, have IDs of their own, which never change either.
COMBINATION, LAST, FREQUENCY = 'COMBINATION', 'LAST', 'FREQUENCY'
CONTROLS = {LAST: 90_000_001, FREQUENCY: 90_000_002}
CONTROLS_IN_ENGLISH = {
    LAST: 'Nothing flies: the last draw\'s numbers are played again.',
    FREQUENCY: 'Nothing flies: TOP plays the numbers drawn most often so far, and WORST those drawn least often.'}
TOP, WORST = 'TOP', 'WORST'
# A place on a path as one number: its piece times this, and its step. More than any piece has boxes.
PER_PIECE = 1 << 20


# The tables that a draw's work has rows for, in the order in which they can be written.
TABLES = ('target', 'number_before', 'launch_set', 'path', 'start', 'path_box', 'prediction', 'flight', 'ticket',
          'chance_bin')


@dataclass(frozen=True)
class Recipe:
    """Who makes a prediction. kind: one of the three above. For a COMBINATION its way, its kind of circle and its
    seed."""
    kind: str
    way: rules.Way | None = None
    field: rules.Field | None = None
    seed: int | None = None

    @property
    def id(self) -> int:
        """Its ID, which never changes: eight figures, the same in every database."""
        return CONTROLS[self.kind] if self.kind in CONTROLS else rules.recipe_id(self.way, self.field, self.seed)

    @property
    def words(self) -> str:
        """What it is, in plain English."""
        return CONTROLS_IN_ENGLISH[self.kind] if self.kind in CONTROLS else rules.in_english(
            self.way, self.field, self.seed)


@dataclass(frozen=True)
class Shared:
    """What every draw of a game needs, given to each worker once.

    game: POWERBALL or OZLOTTO.  first: the number of the history's first draw.  history: {the barrel's name: its draws,
    each its numbers from 0 in the order they came out}.  recipes: {its ID: Recipe}.  pulses: {seed: its value}."""
    game: str
    first: int
    history: dict
    recipes: dict
    pulses: dict


def shared_name(game: str) -> str:
    """The key under which a game's Shared is given to the workers."""
    return f'PCF {game}'


class OnBoard:
    """The flights of some recipes on one board before one target."""

    def __init__(self, its: Shared, board: rules.Board, target: int, earlier: list, combinations: dict,
                 saved: dict) -> None:
        """earlier: the draws before the target on this board.  combinations: {recipe's ID: Recipe}, in the order in
        which they are to be flown.  saved: of an old draw {the number of a set of launches within the draw: {board:
        its headings}}. They are taken as they were saved: another computer, or another Python, may work out a heading
        that differs in the 16th figure, and a path that is there already must stay the same path."""
        self.board, self.recipes = board, list(combinations)
        self.known = known = rules.Before(board, earlier, rules.tie_ranks(its.game, board, target))
        recipes = list(combinations.values())
        self.fields = list(dict.fromkeys(one.field for one in recipes))
        self.kinds = {field: kind for kind, field in enumerate(self.fields)}
        self.radii = np.array([known.radii(field) for field in self.fields])
        self.paths = pcf_path.Paths(board, known.ranks, float(self.radii.max()))
        seeds = sorted({one.seed for one in recipes})
        catch, turned = (rules.RandomRows([rules.run_name(use, its.game, board.name, target, its.pulses[seed])
                                           for seed in seeds]) for use in (rules.CATCH, rules.ANY))
        turned = rules.turns(turned.values[:, :board.particles]).tolist()
        self.launches, path = {}, []                                    # {(way's number, seed under ANY or 0): starts}
        for one in recipes:
            name = launch_name(one)
            if name not in self.launches:
                starts = known.starts(one.way, turned[seeds.index(one.seed)])
                self.launches[name] = [replace(start, heading=heading) for start, heading in zip(
                    starts, saved[name][board.key], strict=True)] if name in saved else starts
            path.append([self.paths.path(start.number, (start.heading,)) for start in self.launches[name]])
        self.kind = np.array([self.kinds[one.field] for one in recipes])
        self.runs = pcf_flight.Runs(pcf_flight.Tables(self.paths), path, self.radii[self.kind], range(len(recipes)),
                                    catch, [seeds.index(one.seed) for one in recipes], ends=True)

    def ended(self) -> tuple:
        """Where every flight ended: (launch, millionths, row, col), each recipes x flights."""
        runs, flights = self.runs, self.board.numbers - self.board.particles
        path = runs.path[:, np.arange(flights) % self.board.particles]
        piece, step = runs.end_piece[:, :flights], runs.end_step[:, :flights]
        found = tuple(np.empty(piece.shape, dtype=np.int64) for _ in range(3))
        names, which = np.unique(np.stack([path.ravel(), piece.ravel()]), axis=1, return_inverse=True)
        order = np.argsort(which, kind='stable')
        ends = np.cumsum(np.bincount(which, minlength=names.shape[1]))
        for (one, its), some in zip(names.T.tolist(), np.split(order, ends[:-1])):
            for table, values in zip(found, self.paths.where(one, its)):
                table.ravel()[some] = values[step.ravel()[some]]
        return piece // pcf_path.PIECES + 1, *found

    def boxes_met(self, path_ids: list) -> list:
        """The rows of path_box: every box whose circle some flight met, up to where that flight ended.
        path_ids: each path's number in the database, by its place here."""
        runs, flights = self.runs, self.board.numbers - self.board.particles
        path = runs.path[:, np.arange(flights) % self.board.particles]
        ended = runs.end_piece[:, :flights] * PER_PIECE + runs.end_step[:, :flights]
        # How far the furthest flight got on each path with each kind of circle; -1 where there was none.
        furthest = np.full((len(self.paths.paths), len(self.fields)), -1, dtype=np.int64)
        np.maximum.at(furthest, (path, self.kind[:, None]), ended)
        rows = []
        for place, far in enumerate(furthest):
            for piece in range(int(far.max()) // PER_PIECE + 1):
                _, near, number, _ = self.paths.pieces[place, piece]
                near, number = near[0], number[0]
                there = piece * PER_PIECE + np.arange(len(near)) <= far[:, None]
                met = np.flatnonzero((pcf_path.meets(near, self.radii[:, number]) & there).any(axis=0))
                if not len(met):
                    continue
                millionths, row, col = self.paths.where(place, piece)
                launch, number = piece // pcf_path.PIECES + 1, number[met]
                rows += [(path_ids[place], launch, *one) for one in zip(
                    millionths[met].tolist(), self.paths.ranks[number].tolist(), row[met].tolist(), col[met].tolist(),
                    (number + 1).tolist(), near[met].tolist())]
        return rows


def launch_name(recipe: Recipe) -> int:
    """The number of a recipe's set of launches within its draw: its way's three figures, and its seed under ANY or 0,
    for example 1110."""
    return recipe.way.id * PER_WAY + (recipe.seed if recipe.way.vector == rules.ANY else 0)


def ticket(prediction: int, end: str, numbers: list) -> tuple:
    """A row of ticket. numbers: for each board its numbers, from 0. They are stored from 1, the lowest first, for
    example (159811140601, 'TOP', '3 8 12 19 20 31 34', 7); the last is the Powerball, None in Oz Lotto."""
    seven, *ball = numbers
    return prediction, end, ' '.join(str(one + 1) for one in sorted(seven)), ball[0][0] + 1 if ball else None


def work(game: str, target: int, missing: list, fresh: bool, paths: dict, sets: dict) -> dict:
    """Forecast one draw with the recipes that are missing there.

    target: the draw's number.  missing: the recipes' IDs.  fresh: whether the draw has nothing at all in the
    database yet.  paths: of an old draw the paths it has, {(board's number, starting number from 1, down, across):
    path's number}.  sets: of an old draw the sets of launches it has, {its number: {the board's number: the heading of
    each particle}}.
    Returns {table: [row, ...]} for TABLES, each row in the order of the table's columns; but a prediction's without
    the run that made it, which the main program knows. Refuses (Stopped) what the rules refuse, and a particle that is
    never caught, naming the recipe and the draw."""
    its, boards = work_pool.shared(shared_name(game)), rules.BOARDS[game]
    before = target - its.first
    earlier = {name: draws[:before] for name, draws in its.history.items()}         # the one place where it is cut off
    top, paths = target * PER_TARGET, dict(paths)
    rows = {name: [] for name in TABLES}
    combinations = {one: its.recipes[one] for one in missing if its.recipes[one].kind == COMBINATION}
    saved = {name - target * PER_DRAW: headings for name, headings in sets.items()}
    on_boards = [OnBoard(its, board, target, earlier[board.name], combinations, saved) for board in boards
                 if combinations]
    try:
        for one in on_boards:                                               # TOP on every board first ...
            one.runs.fly(one.board.particles)
        for one in on_boards:                                               # ... and then on, until WORST is left
            one.runs.fly(one.board.numbers - one.board.particles)
    except pcf_flight.NeverCaught as fault:
        recipe = combinations[list(combinations)[fault.run]]
        raise rules.Stopped(f'{game} {target}, {recipe.way}, {recipe.field}, seed {recipe.seed}: {fault}') from None
    if fresh:
        rows['target'].append((target, before))
    for one in on_boards:
        add_flights(rows, one, target, paths, sets)
        add_bins(rows, one, combinations, target)
    for recipe, its_recipe in combinations.items():
        rows['prediction'].append((top + recipe, target, recipe, target * PER_DRAW + launch_name(its_recipe)))
    if on_boards:
        add_tickets(rows, on_boards, top)
    known = [one.known for one in on_boards] or [
        rules.Before(board, earlier[board.name], rules.tie_ranks(game, board, target)) for board in boards]
    if fresh:
        for board, its_known in zip(boards, known):
            rows['number_before'] += numbers_before(board, its_known, target, its.first)
    add_controls(rows, known, {its.recipes[one].kind: one for one in missing if one not in combinations}, target)
    return rows


def numbers_before(board: rules.Board, known: rules.Before, target: int, first: int) -> list:
    """The rows of number_before for one board. first: the number of the history's first draw."""
    return [(target, board.key, number + 1, known.times[number], known.times_recent[number],
             None if known.last_draw[number] is None else first + known.last_draw[number],
             None if known.last_place[number] is None else known.last_place[number] + 1, known.ranks[number])
            for number in range(board.numbers)]


def add_flights(rows: dict, its: OnBoard, target: int, paths: dict, sets: dict) -> None:
    """The rows of one board's launches, paths, boxes, flights and bins. target: the draw's number.  paths: those that
    the draw has already; the new ones are added to it.  sets: the sets of launches that it has already."""
    board, top, path_ids = its.board, target * PER_DRAW, []
    for number, fan in its.paths.paths:
        name = board.key, number + 1, *fan.headings[0]
        if name not in paths:
            paths[name] = top + len(paths) + 1
            rows['path'].append((paths[name], target, *name))
        path_ids.append(paths[name])
    for name, starts in its.launches.items():
        if top + name in sets:
            continue
        if board.key == 1:
            way, seed = divmod(name, PER_WAY)
            rows['launch_set'].append((top + name, target, way, seed or None))
        rows['start'] += [
            (top + name, board.key, particle, None if one.place is None else one.place + 1, one.down, one.across,
             int(one.borrowed), int(one.no_direction), paths[board.key, one.number + 1, *one.heading])
            for particle, one in enumerate(starts, 1)]
    flights, many = board.numbers - board.particles, len(its.recipes)
    launch, millionths, row, col = its.ended()
    rows['flight'] += zip(
        np.repeat(target * PER_TARGET + np.array(its.recipes), flights).tolist(), [board.key] * (many * flights),
        np.tile(np.arange(1, flights + 1), many).tolist(), *(one.ravel().tolist() for one in (
            launch, millionths, row, col, its.runs.caught[:, :flights] + 1)))
    rows['path_box'] += its.boxes_met(path_ids)


def add_bins(rows: dict, its: OnBoard, combinations: dict, target: int) -> None:
    """The rows of one board's bins: for each way and kind of circle the seeds together, since A's own flights tell them
    apart."""
    settings = {}
    for run, recipe in enumerate(combinations.values()):
        name = recipe.way.id, recipe.field.id
        settings[name] = settings.get(name, 0) + its.runs.bins[run]
    for (way, field), bins in settings.items():
        for end, tenths in zip((TOP, WORST), bins):
            rows['chance_bin'] += [
                (target, way, field, 0, its.board.key, end, tenth, int(asked), int(caught), expected, int(taken))
                for tenth, (asked, caught, expected, taken) in enumerate(tenths.tolist()) if asked or taken]


def add_tickets(rows: dict, on_boards: list, top: int) -> None:
    """The rows of TOP, the numbers caught first, and of WORST, the numbers that are left, for every recipe."""
    for run, recipe in enumerate(on_boards[0].recipes):
        first = [one.runs.caught[run, :one.board.particles].tolist() for one in on_boards]
        left = [np.flatnonzero(one.runs.taken[run] == 0).tolist() for one in on_boards]
        rows['ticket'] += [ticket(top + recipe, end, numbers) for end, numbers in ((TOP, first), (WORST, left))]


def add_controls(rows: dict, known: list, controls: dict, target: int) -> None:
    """The predictions and tickets of the two controls. known: what is known before the draw, on each board.
    controls: {kind: the recipe's ID}, those that are missing. LAST plays the last draw again, and has no WORST.
    FREQUENCY plays the seven drawn most often so far, and as WORST the last seven of the same order; equal counts go by
    the tie order."""
    top, orders = target * PER_TARGET, [sorted(range(one.board.numbers), key=lambda number, one=one: (
        -one.times[number], one.ranks[number])) for one in known]
    for kind, recipe in controls.items():
        ends = {TOP: [one.last for one in known]} if kind == LAST else {
            TOP: [order[:one.board.particles] for order, one in zip(orders, known)],
            WORST: [order[-one.board.particles:] for order, one in zip(orders, known)]}
        rows['prediction'].append((top + recipe, target, recipe, None))
        rows['ticket'] += [ticket(top + recipe, end, numbers) for end, numbers in ends.items()]
