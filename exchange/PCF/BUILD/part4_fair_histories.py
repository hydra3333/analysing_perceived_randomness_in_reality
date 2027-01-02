"""PCF (R-062), step 7a, part 4: the counting of luck, held to fair histories by the real program (I-1, I-2, I-3 of the open items).

Each history is pure chance, for both games. The whole of A is made on it by the program's own work of one draw (pcf_draw.work, in the
project's own workers): 1,380 recipes, TOP and WORST, the 200 test draws. Nothing is written in a database; the tickets are scored here, by
the program's own table of prizes. Of each history and game one line is kept: the best of all entries by hits and by points, how many
entries reach certain marks, the leads over luck that the report would show, how often a flight was launched again, and how far ANY's
seeds are apart. Then, over all histories, each is set beside what the report says luck gives:
  - how many entries reach a mark: K times the chance of one entry, on average over the histories;
  - the mark that luck reaches at most 5 times in 100: in how many histories the best entry reached it;
  - the leads in usual spreads: their average, their spread, and how many are beyond 2 and beyond 3.
A history that is there already is not made again, so it can be stopped and gone on with.
In the cloud, with gcc.   Run from anywhere:   python3 -B part4_fair_histories.py HOW_MANY [the file for the lines]"""
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np

TREE = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
sys.path[:0] = [str(TREE / 'tests')]
import pcf_fixtures                                                     # noqa: E402,F401  (it builds the C file and sets the paths)
import pcf_database                                                     # noqa: E402
import pcf_draw                                                         # noqa: E402
import pcf_report                                                       # noqa: E402
import pcf_rules as rules                                               # noqa: E402
import pcf_run                                                          # noqa: E402
import pcf_source                                                       # noqa: E402
from research.work_pool import Task, Workers                            # noqa: E402

FIRST_HISTORY = 7001
LISTS = pcf_run.read_lists(pcf_run.LISTS)[1]
RECIPES = {number: one for number, one in pcf_database.asked_for(LISTS).items() if one.kind == pcf_draw.COMBINATION}
IDS = sorted(RECIPES)
ENTRIES = 2 * len(IDS)
ENDS = {'TOP': 0, 'WORST': 1}


def one_draw(game: str, draw: int) -> tuple:
    """In a worker: the tickets of one draw, and how many flights there were and were launched again, TOP's and the others apart."""
    rows = pcf_draw.work(game, draw, IDS, False, {}, {})
    first = {board.key: board.particles for board in rules.BOARDS[game]}
    flights = [[0, 0, 0], [0, 0, 0]]                                                        # how many, again, the most launches
    for _, board, order, launch, *_ in rows['flight']:
        its = flights[order > first[board]]
        its[0] += 1
        its[1] += launch > 1
        its[2] = max(its[2], launch)
    return [(prediction % pcf_draw.PER_TARGET, end, seven, ball) for prediction, end, seven, ball in rows['ticket']], flights


def laid_out(source, game: str, workers) -> tuple:
    """(what pcf_report.Held would have of the test draws, how many flights were launched again)."""
    first, last = pcf_source.MARKED[game]
    numbers, marked, place = rules.BOARDS[game][0].numbers, last - first + 1, {number: at for at, number in enumerate(IDS)}
    its, hits = np.zeros((2, len(IDS), marked, numbers), dtype=bool), np.zeros((2, len(IDS), marked), dtype=int)
    extra, drawn, flights = np.zeros_like(hits), np.zeros((marked, numbers)), np.zeros((2, 3), dtype=int)
    shared = pcf_draw.Shared(game, source.first, source.history, RECIPES, {seed: pulse for seed, (_, pulse) in rules.SEEDS.items()})
    workers.share(pcf_draw.shared_name(game), shared)
    tasks = (Task('part4_fair_histories', 'one_draw', (game, draw), str(draw)) for draw in range(first, last + 1))
    for at, (_, reply) in enumerate(workers.run(tasks, game, marked)):
        assert reply.ok, reply.error_trace
        drawn[at, source.history[rules.MAIN][first + at - source.first]] = 1
        for number, end, seven, ball in reply.value[0]:
            where = ENDS[end], place[number], at
            its[where][[int(one) - 1 for one in seven.split()]] = True
            if ball:
                extra[where] = ball - 1 == source.history[rules.POWERBALL_BARREL][first + at - source.first][0]
        more = [one - 1 for one in source.extra[first + at - source.first]]
        if more:
            extra[:, :, at] = its[:, :, at, more].sum(axis=2)
        flights[:, :2] += np.array(reply.value[1])[:, :2]
        flights[:, 2] = np.maximum(flights[:, 2], np.array(reply.value[1])[:, 2])
    workers.drop(pcf_draw.shared_name(game))
    hits[:] = (its & (drawn > 0)[None, None]).sum(axis=3)
    values = [[one.way.start, one.way.length, one.way.vector, one.field.circle, round(100 * one.field.share), one.seed] for one in (
        RECIPES[number] for number in IDS)]
    return SimpleNamespace(its=its, hits=hits, extra=extra, drawn=drawn, marked=marked, whole=np.arange(len(IDS)), recipes=values,
                           game=game, numbers=numbers), flights.tolist()


def told_of(held, flights: list) -> dict:
    """The line that is kept of one history and game."""
    table = np.zeros((8, 4), dtype=int)
    for right, extra, _, points in pcf_database.prizes(held.game):
        table[right, extra] = points
    hits, points = held.hits.sum(axis=2), table[held.hits, held.extra].sum(axis=2)
    named = pcf_report.named_figure(held, hits, held.drawn, len(rules.SEEDS))
    pairs = pcf_report.pairs(held, False)['pairs']
    return {'hits': np.bincount(hits.ravel()).tolist(), 'points': np.bincount(points.ravel()).tolist(),
            'named': [named[3], named[7]], 'levels': [one for its in pcf_report.leads_of_levels(held).values() for one in its],
            'pairs': [one[6] for one in pairs], 'flights': flights,
            'seeds_apart': seeds_apart(held, hits)}


def seeds_apart(held, hits: np.ndarray) -> list:
    """[under ANY, under the three vectors that go by history]: how far TOP's hits of the five seeds are apart for one and the same
    setting: the usual spread, over all such settings."""
    groups = {True: {}, False: {}}
    for at, its in enumerate(held.recipes):
        groups[its[pcf_report.VECTOR] == rules.ANY].setdefault(tuple(its[:pcf_report.SEED]), []).append(hits[0, at])
    return [round(float(np.mean([np.var(one, ddof=1) for one in groups[which].values()])) ** .5, 2) for which in (True, False)]


def make(many: int, lines: Path) -> None:
    """The histories that are not there yet, a line for each game."""
    there = {(one['history'], one['game']) for one in map(json.loads, lines.read_text().splitlines())} if lines.exists() else set()
    with Workers(2) as workers:
        for history in range(FIRST_HISTORY, FIRST_HISTORY + many):
            for game in rules.BOARDS:
                if (history, game) in there:
                    continue
                began = time.monotonic()
                held, flights = laid_out(pcf_source.invented(game, history), game, workers)
                with lines.open('a') as file:
                    file.write(json.dumps({'history': history, 'game': game} | told_of(held, flights)) + '\n')
                print(f'{history} {game}: {time.monotonic() - began:.0f} s', flush=True)


def at_least(counts: list, mark: int) -> int:
    """How many entries reach a mark. counts: how many have 0, 1, 2 ..."""
    return sum(counts[mark:])


def beside_luck(lines: list, game: str) -> None:
    """Print what the histories of one game gave beside what the report says luck gives."""
    numbers, draws = rules.BOARDS[game][0].numbers, pcf_source.MARKED[game][1] - pcf_source.MARKED[game][0] + 1
    prizes = {(hits, extra): (division, points) for hits, extra, division, points in pcf_database.prizes(game)}
    law = pcf_report.one_draw(game, numbers, prizes)
    print(f'\n{game}: {len(lines)} fair histories, each {ENTRIES:,} entries over {draws} draws')
    for name in ('hits', 'points'):
        tails = ENTRIES * pcf_report.at_least(law[name], draws)
        mean, spread = pcf_report.mean_and_spread(law[name], draws)
        every = [sum(at * many for at, many in enumerate(one[name])) / ENTRIES for one in lines]
        print(f'  {name}: luck averages {mean:.2f}, usual spread {spread:.2f}; the average of all entries of a history: '
              f'{np.mean(every):.2f}, from {min(every):.2f} to {max(every):.2f}')
        for wanted in (1000, 300, 100, 30, 10, 3, 1, 0.3, 0.1):
            mark = int(np.argmax(tails <= wanted))
            counts = [at_least(one[name], mark) for one in lines]
            print(f'    {mark:>4} {name} or more: luck gives {tails[mark]:8.2f} entries on average; here {np.mean(counts):8.2f} '
                  f'(give or take {np.std(counts, ddof=1) / len(lines) ** .5:.2f}), from {min(counts)} to {max(counts)}')
        mark = int(np.argmax(tails <= 0.05))
        reached = sum(at_least(one[name], mark) > 0 for one in lines)
        print(f'    the mark that luck reaches at most 5 times in 100: {mark} {name}; reached in {reached} of {len(lines)}')
    for name, its in (('the figure named beforehand, against luck', [[one['named'][0]] for one in lines]),
                      ('the same, against ANY', [[one['named'][1]] for one in lines]),
                      ('the averages of section 3', [one['levels'] for one in lines]),
                      ('the pairs of section 5', [one['pairs'] for one in lines])):
        every = np.array(its, dtype=float)
        print(f'  leads in usual spreads, {name}: {every.size:,} of them; average {every.mean():+.2f}, spread {every.std():.2f}; '
              f'beyond 2: {100 * (abs(every) > 2).mean():.1f} in 100, beyond 3: {100 * (abs(every) > 3).mean():.1f}')
        if every.shape[1] > 1:
            beyond = [int(one) for one in (abs(every) > 2).sum(axis=1)]
            print(f'    beyond 2 in one history: {np.mean(beyond):.1f} of {every.shape[1]} on average; in each, the most first: '
                  f"{', '.join(map(str, sorted(beyond, reverse=True)))}")
    flights = np.array([one['flights'] for one in lines])
    for at, name in enumerate(('that made TOP', 'that went on for WORST')):
        print(f'  flights {name}: {flights[:, at, 0].sum():,}, launched again {flights[:, at, 1].sum():,} '
              f'({100 * flights[:, at, 1].sum() / flights[:, at, 0].sum():.3f} in 100), the most launches of one {flights[:, at, 2].max()}')
    seeds = np.array([one['seeds_apart'] for one in lines])
    any_, history = (float((seeds[:, at] ** 2).mean() ** .5) for at in range(2))
    print(f"  TOP's hits of one setting from seed to seed, usual spread: under ANY {any_:.1f}, under the vectors that go by history "
          f'{history:.1f}; two blind tickets {pcf_report.mean_and_spread(law["hits"], draws)[1]:.1f}')


def main() -> None:
    lines = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).with_name('part4_fair_histories.jsonl')
    make(int(sys.argv[1]), lines)
    its = [json.loads(one) for one in lines.read_text().splitlines()]
    for game in rules.BOARDS:
        beside_luck([one for one in its if one['game'] == game], game)
    print('\nBoth games together, results side by side that are beyond 2 usual spreads; the report says the same (pcf_report.BY_LUCK):')
    for name, told in pcf_report.BY_LUCK.items():
        beyond = [sum(abs(one) > 2 for one in history[name]) for history in its]
        largest = max(abs(one) for history in its for one in history[name])
        found = len(its[0][name]), round(np.mean(beyond) + 1e-9, 1), max(beyond), round(largest, 1)
        as_told = (len(its), found) == (pcf_report.HISTORIES, told)
        print(f'  {name}: {len(its)} histories, {np.mean(beyond):.3f} of {len(its[0][name])} on average, {max(beyond)} in one, '
              f'the largest {largest:.2f} usual spreads: '
              f"{'yes' if as_told else 'NO'}")


if __name__ == '__main__':
    main()
