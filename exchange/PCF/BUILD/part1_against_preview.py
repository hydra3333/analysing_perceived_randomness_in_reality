"""PCF (R-062), step 7a, part 1, on FAIR INVENTED DRAWS ONLY: the new modules beside the preview that the owner approved.

All 1,380 recipes of A on the last draws of the preview's two histories, flown to TOP and on to WORST: once by the preview's plain
Python (exchange/PCF/PREVIEW/pcf_preview.py), once by DB/PCF with its one C routine. Compared for every flight: the number that caught it
and where it ended (launch, millionths, row, column). And timed, in the cloud on one core.
The preview was made before the limits at a circle's edge and at the launch (RAT-207). It is flown as it was, and with them.
Then B's kind of runs, 10,000 repeats of a few settings in C, timed.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:DB/PCF:tests:../exchange/PCF/PREVIEW :
    python3 -B ../exchange/PCF/BUILD/part1_against_preview.py <draws of each game>"""
import json
import sys
from time import perf_counter

import numpy as np

import av_games
import av_invented
import pcf_fixtures                                         # it builds the C file in the cloud
import pcf_flight
import pcf_path
import pcf_preview as old
import pcf_rules as rules

WAYS = rules.ways(rules.STARTING_NUMBERS_TYPES, rules.PRIOR_HISTORY_LENGTHS, rules.INITIAL_VECTOR_TYPES)
FIELDS = rules.fields(rules.CIRCLES, (20, 60, 100))
SEEDS = list(rules.SEEDS)
AS_IT_WAS = old.Path_.circles
assert [tuple(way) for way in WAYS] == old.WAYS and [(one[0], one[1], one[2], one[3]) for one in FIELDS] == old.FIELDS


def with_the_limits(self: old.Path_, kind: int, at: int) -> list:
    """As the preview's own Path_.circles, but that a circle is met only if the path comes inside its edge by a thousand-millionth of a
    box, and only from the first whole millionth of a box on."""
    known = self.met[kind]
    while len(known) <= at:
        now = len(known)
        if now == len(self.rows):
            self.rows.append(self.piece(now))
            self.begins.append(self.begins[-1] + len(self.rows[-1]))
        radius, begin = self.radii[kind], self.begins[now] + 1
        known.append([(begin + i, 1 - one[6] / radius[one[5]], one[5]) for i, one in enumerate(self.rows[now])
                      if one[6] < radius[one[5]] - 1e-9 and one[1] > 0])
    return known[at]


def by_the_preview(board: old.Board, target: int, number: int, pulses: list) -> list:
    """[(number, launch, millionths, row, col), ...] of each recipe's flights, in the order of the recipes."""
    known = board.before(target, number)
    weight = np.maximum(known['times'], 1) * board.numbers / (board.places * target)
    radii = [(size * share * (weight if weighted else np.ones(board.numbers))).tolist() for _, size, weighted, share in old.FIELDS]
    reach, paths, ways, found = max(map(max, radii)), {}, board.starts(target, known), []

    def path(one: int, down: float, across: float) -> old.Path_:
        far = old.hypot(down, across)
        angle = 1. if far < 1e-12 else old.atan2(down, across)
        heading = (old.sin(1.), old.cos(1.)) if far < 1e-12 else (down / far, across / far)
        if (one, heading) not in paths:
            paths[one, heading] = old.Path_(0, board, one, angle, heading, radii, reach, known['rank'].tolist())
        return paths[one, heading]
    for start, length, vector in old.WAYS:
        its = ways[start, 'RECENT' if length == 'NOT_USED' else length][vector]
        for kind in range(len(FIELDS)):
            for pulse in pulses:
                turned = [(old.floor(360 * one) + .5) * old.pi / 180
                          for one in old.first(board.places, 'ANY', board.game, board.name, number, 'seed', pulse)] \
                    if vector == old.ANY else None
                fly_on = [path(one, *((old.sin(turned[i]), old.cos(turned[i])) if turned else (down, across)))
                          for i, (one, _, down, across, _) in enumerate(its)]
                dice = old.chances('CATCH', board.game, board.name, number, 'seed', pulse)
                bins = [[[0, 0, 0., 0] for _ in range(11)] for _ in range(2)]
                flights = old.fly(fly_on, kind, board.numbers, board.places, dice, bins)
                boxes = [next(rows[place - begin - 1] for begin, rows in zip(one.begins, one.rows) if begin < place <= begin + len(rows))
                         for one, place, _ in flights]
                found.append([(caught, box[0], box[1], box[3], box[4]) for (_, _, caught), box in zip(flights, boxes)])
    return found


def by_the_program(game: str, board: rules.Board, earlier: list, number: int) -> pcf_flight.Runs:
    """The same by DB/PCF: one list of 1,380 runs, one call for TOP and one for the going on."""
    known = rules.Before(board, earlier, rules.tie_ranks(game, board, number))
    radii = [known.radii(field) for field in FIELDS]
    paths = pcf_path.Paths(board, known.ranks, max(map(max, radii)))
    catch, turned = (rules.RandomRows([rules.run_name(use, game, board.name, number, rules.SEEDS[seed][1]) for seed in SEEDS])
                     for use in (rules.CATCH, rules.ANY))
    turned = rules.turns(turned.values[:, :board.particles]).tolist()
    path, radius, row = [], [], []
    for way in WAYS:
        its = [[paths.path(one.number, (one.heading,)) for one in known.starts(way, turned[seed])]
               for seed in range(len(SEEDS) if way.vector == rules.ANY else 1)]
        for one in radii:
            for seed in range(len(SEEDS)):
                path.append(its[seed % len(its)])
                radius.append(one)
                row.append(seed)
    runs = pcf_flight.Runs(pcf_flight.Tables(paths), path, radius, range(len(path)), catch, row, ends=True)
    runs.fly(board.particles)
    runs.fly(board.numbers - board.particles)
    return runs


def main(draws: int) -> None:
    pulses = [(one['outputValue']) for one in json.loads(old.SEEDS.read_text())['seeds']]
    whole = {'the preview in plain Python': 0., 'DB/PCF, flying in C': 0., 'DB/PCF, its answers told': 0.}
    for game in rules.BOARDS:
        facts = av_games.GAMES[game].through(av_games.GAMES[game].last + old.SINCE)
        mains = np.array(av_invented.history(facts, old.HISTORY[game])[0]) - 1
        balls = [[int(20 * one)] for one in old.first(len(mains), 'INVENTED POWERBALLS', old.HISTORY[game])]
        flights, differ, tickets = 0, [0, 0], [0, 0]
        for target in range(len(mains) + 1 - draws, len(mains) + 1):
            for board, old_facts, history in zip(rules.BOARDS[game], old.BOARDS[game], (mains, np.array(balls))):
                number, wanted = facts.first + target, []
                for circles in (AS_IT_WAS, with_the_limits):
                    old.Path_.circles, begun = circles, perf_counter()
                    wanted.append(by_the_preview(old.Board(game, old_facts, history), target, number, pulses))
                then = perf_counter()
                runs = by_the_program(game, board, history[:target].tolist(), number)
                flown = perf_counter()
                its = [[(int(runs.caught[run, flight]), *runs.ending(run, flight)) for flight in range(board.numbers - board.particles)]
                       for run in range(len(runs.setting))]
                for name, spent in zip(whole, (then - begun, flown - then, perf_counter() - flown)):
                    whole[name] += spent
                flights += sum(map(len, its))
                for form, theirs in enumerate(wanted):
                    differ[form] += sum(a != b for one, two in zip(its, theirs) for a, b in zip(one, two))
                    tickets[form] += sum([a[0] for a in one] != [b[0] for b in two] for one, two in zip(its, theirs))
        for form, words in enumerate(('as it was', 'with the limits')):
            print(f'{game}: {draws} draws, 1,380 recipes each: {flights:,} flights; beside the preview {words} {differ[form]:,} differ in '
                  f'who caught or where, and {tickets[form]} runs in the order of capture', flush=True)
    for name, spent in whole.items():
        print(f'{name}: {spent / draws:.2f} s for a draw of both games')
    board, earlier = rules.BOARDS[rules.OZLOTTO][0], mains.tolist()
    known = rules.Before(board, earlier, rules.tie_ranks(rules.OZLOTTO, board, facts.last + 1))
    radii = [known.radii(field) for field in FIELDS]
    for way in (WAYS[0], WAYS[3]):
        tables = pcf_flight.Tables(pcf_path.Paths(board, known.ranks, max(map(max, radii))))
        name = rules.OZLOTTO, board.name, facts.last + 1, rules.SEEDS[1][1]
        begun, catch = perf_counter(), rules.RandomRows([rules.run_name(rules.CATCH, *name)], 10000)
        heading = None
        if way.vector == rules.ANY:
            heading = rules.turns(rules.RandomRows([rules.run_name(rules.ANY, *name)], 10000).values[:, :7])
            path = [tables.paths.path(one, rules.ANY_HEADINGS) for one in known.starting_numbers(way.start, way.length)]
        else:
            path = [tables.paths.path(one.number, (one.heading,)) for one in known.starts(way)]
        for radius in radii:
            pcf_flight.Runs(tables, [path], [radius], [0] * 10000, catch, range(10000), heading).fly(7)
        print(f'B, 10,000 repeats, one seed, the 12 circles of {way.start} {way.length} {way.vector}: {perf_counter() - begun:.2f} s')


if __name__ == '__main__':
    assert pcf_fixtures.flight_is_there()
    main(int(sys.argv[1]))
