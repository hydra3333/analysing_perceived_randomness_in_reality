"""PCF (R-062), step 7a, part 1, on INVENTED DRAWS ONLY: a circle that a path only touches (the reviewer's joint turn 35, section 1).

By FLT-3 touching the edge is no meeting. In the last digits of a sum a touch can come out just inside, and then it uses up a random
number, though its chance is nought; everything after it in that run is moved on by one. Here:
  1. the reviewer's five draws, flown by the program itself, with the field alone and beside wider ones;
  2. a path at just 45 degrees, which touches the whole large circle of every box beside it, since that circle reaches the corners;
  3. a centre just beside the start, neither ahead nor behind;
  4. how often it happens: A's 1,380 recipes over the preview's invented histories, without and with a limit at the edge (EDGE, a
     thousand-millionth of a box); and whether what lies within that limit is a touch in truth, worked out with 60 digits.
For flying without the limit pcf_flight.c is copied and one line of it changed. (Until the owner approved the limit, RAT-207, the program
was without it and the copy had it; the counts are the same.)
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:DB/PCF:tests:../exchange/PCF/PREVIEW:../exchange/PCF/BUILD :
    python3 -B ../exchange/PCF/BUILD/part1_edges.py <draws of each game> [POWERBALL | OZLOTTO]"""
import math
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

import mpmath
import numpy as np

import av_games
import av_invented
import part1_against_preview as part1
import pcf_fixtures
import pcf_flight
import pcf_path
import pcf_preview as old
import pcf_rules as rules

EDGE, LIMITED = pcf_path.EDGE, pcf_flight.FILE
mpmath.mp.dps = 60
MAINS = rules.BOARDS[rules.POWERBALL][0]


def without_a_limit() -> Path:
    """The C file without the limit at the edge, built in a folder of its own."""
    text, folder, line = pcf_fixtures.SOURCE.read_bytes().decode('ascii'), Path(tempfile.mkdtemp()), '#define EDGE 1e-9'
    assert text.count(line) == 1
    (folder / 'without.c').write_text(text.replace(line, '#define EDGE 0.0'))
    subprocess.run([*pcf_fixtures.BUILD, '-o', str(folder / 'without.so'), str(folder / 'without.c')], check=True)
    return folder / 'without.so'


class Given:
    """Random numbers that are simply given."""

    def __init__(self, numbers) -> None:
        self.values = np.array([list(numbers) + [0.999] * 200])


def flown(file: Path, known: rules.Before, way: rules.Way, fields: list, which: int, numbers, flights: int) -> pcf_flight.Runs:
    """One run with one of the fields, the widest of them all setting how far the paths look."""
    pcf_flight.FILE = file
    radii = [known.radii(field) for field in fields]
    paths = pcf_path.Paths(known.board, known.ranks, max(map(max, radii)))
    path = [[paths.path(one.number, (one.heading,)) for one in known.starts(way)]]
    runs = pcf_flight.Runs(pcf_flight.Tables(paths), path, [radii[which]], [0], Given(numbers), [0], ends=True)
    runs.fly(flights)
    return runs


def told(runs: pcf_flight.Runs, flights: int) -> str:
    bins = runs.bins[0, 0]
    return (f'caught {(runs.caught[0, :flights] + 1).tolist()}, random numbers used {int(runs.used[0])}, '
            f'circles asked by tenth {bins[:, 0].astype(int).tolist()}')


def the_cases(without: Path) -> None:
    draws = [[22, 7, 12, 14, 15, 16, 17], [28, 3, 12, 14, 18, 19, 21], [34, 4, 12, 23, 24, 25, 26], [5, 10, 12, 27, 29, 30, 31],
             [1, 11, 12, 32, 33, 35, 6]]
    known = rules.Before(MAINS, [[one - 1 for one in draw] for draw in draws], range(1, 36))
    way = rules.Way(rules.LAST_DRAW, rules.ALL, rules.AVERAGE)
    print('1. THE REVIEWER\'S FIVE DRAWS, small_radius_weighted at 20%, random numbers 0.5, 0.25, 0.75')
    for beside in ((20,), (20, 60, 100)):
        for name, file in (('without the limit', without), ('with it', LIMITED)):
            runs = flown(file, known, way, rules.fields(['small_radius_weighted'], beside), 0, (0.5, 0.25, 0.75), 2)
            print(f'   {"alone" if len(beside) == 1 else "beside wider circles"}, {name}: {told(runs, 2)}')
    print('2. A PATH AT JUST 45 DEGREES, large_radius_unweighted at 100%: it touches the circle of every box beside it')
    for size in (1, 3, 7):
        down, across = rules.heading_of(float(size), float(size))[0]
        inside = sum(abs(row * across - col * down) < rules.LARGE for row in range(1, 700) for col in (row - 1, row + 1))
        print(f'   an average of {size} down and {size} across: of the 1,398 boxes just beside the first 699, {inside} come out inside')
    print('3. A CENTRE JUST BESIDE THE START: direction 3 down and 4 across, the boxes (-4, 3) and (4, -3), 5 boxes away on either side')
    heading = rules.heading_of(3.0, 4.0)[0]
    for row, col in ((-4, 3), (4, -3)):
        along = row * heading.down + col * heading.across
        print(f'   ({row}, {col}): ahead by {along!r}, which is nought in truth; taken as ahead: {along > 0}')


def exact_average(known: rules.Before, way: rules.Way, start: rules.Start) -> tuple:
    """(down, across) of the average behind a start, with 60 digits; None under ANY."""
    if way.vector == rules.ANY:
        return None
    moves = known.own_moves(start.number) if start.place is None else [its[start.place] for its in known.moves]
    parts = [mpmath.mpf(2) ** (mpmath.mpf(-later) / 3) if way.length == rules.RECENT else mpmath.mpf(1)
             for later in range(len(moves) - 1, -1, -1)]
    return tuple(sum(part * one[side] for part, one in zip(parts, moves)) for side in range(2))


def how_often(game: str, draws: int, without: Path) -> None:
    facts = av_games.GAMES[game].through(av_games.GAMES[game].last + old.SINCE)
    mains = np.array(av_invented.history(facts, old.HISTORY[game])[0]) - 1
    balls = np.array([[int(20 * one)] for one in old.first(len(mains), 'INVENTED POWERBALLS', old.HISTORY[game])])
    whole, near_edge, where, draws_touched = Counter(), Counter(), Counter(), set()
    for target in range(len(mains) + 1 - draws, len(mains) + 1):
        for board, history in zip(rules.BOARDS[game], (mains, balls)):
            earlier, number = history[:target].tolist(), facts.first + target
            both = []
            for file in (without, LIMITED):
                pcf_flight.FILE = file
                both.append(part1.by_the_program(game, board, earlier, number))
            one, two = both
            top, end = board.particles, board.numbers - board.particles
            for name, differ in (('predictions', np.ones(1380, dtype=bool)), ('used another random number somewhere', one.used != two.used),
                                 ('another TOP', (np.sort(one.caught[:, :top]) != np.sort(two.caught[:, :top])).any(axis=1)),
                                 ('another WORST', (one.taken != two.taken).any(axis=1)),
                                 ('another order of capture', (one.caught[:, :end] != two.caught[:, :end]).any(axis=1))):
                whole[board.name, name] += int(differ.sum())
            known = rules.Before(board, earlier, rules.tie_ranks(game, board, number))
            radii, paths, averages = [known.radii(field) for field in part1.FIELDS], one.tables.paths, {}
            for way in part1.WAYS:
                if way.vector != rules.ANY:
                    for start in known.starts(way):
                        averages.setdefault(paths.places[start.number, (start.heading,)], (exact_average(known, way, start), way, start))
            for (path, piece), (_, near, label, _) in paths.pieces.items():
                for kind, radius in enumerate(radii):
                    for step in np.flatnonzero(np.abs(near[0] - np.array(radius)[label[0]]) < EDGE):
                        its = int(label[0, step])
                        launch, _, row, col = paths.box(path, 0, piece, int(step))
                        if path not in averages or launch > 1 or averages[path][2].no_direction:
                            near_edge['not looked into: ANY, or a turned launch'] += 1
                            continue
                        (down, across), way, _ = averages[path]
                        field = part1.FIELDS[kind]
                        size = mpmath.mpf(1) / 2 if field.size == rules.SMALL else mpmath.sqrt(mpmath.mpf(1) / 2)
                        weight = mpmath.mpf(max(known.times[its], 1) * board.numbers) / (board.particles * target) if field.weighted else 1
                        true = abs(row * across - col * down) / mpmath.sqrt(down ** 2 + across ** 2)
                        is_touch = abs(true - size * round(field.share * 100) / 100 * weight) < mpmath.mpf(10) ** -40
                        near_edge['a touch in truth' if is_touch else 'NOT A TOUCH'] += 1
                        if near[0, step] < radius[its]:
                            near_edge['of the touches, come out inside'] += 1
                        where[f'{field.circle} {round(100 * field.share)}%'] += 1
                        draws_touched.add(number)
    print(f'4. {game}, {draws} invented draws, all 1,380 recipes')
    for board in rules.BOARDS[game]:
        its = {name: many for (barrel, name), many in whole.items() if barrel == board.name}
        print(f'   {board.name}: ' + '; '.join(f'{name} {many:,}' for name, many in its.items()))
    print(f'   boxes on the paths flown that lie within a thousand-millionth of an edge: {dict(near_edge)}, in {len(draws_touched)} draws')
    print(f'   by circle: {dict(where.most_common())}', flush=True)


if __name__ == '__main__':
    assert pcf_fixtures.flight_is_there()
    WITHOUT = without_a_limit()
    the_cases(WITHOUT)
    for one_game in sys.argv[2:] or rules.BOARDS:
        how_often(one_game, int(sys.argv[1]), WITHOUT)
