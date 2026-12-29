"""R-061, the one small batch of joint turns 9 and 10. Two questions, three comparisons, one setting; then stop.

GO ON. Three draws running, A, B, C. Wherever 3 or more touching numbers of A (corners count) land whole on B after one same step, they are
sent on by that step again. Places off the board, or on a box without a number, fall away; the rest are put together, each number once,
before C is looked at. m numbers, h of them in C: a target's excess is h - 7m/N. Powerball is compared, upwards; Oz Lotto is described.
GROUND. Each main drawn leaves 1 at its number; what is there halves in three draws. A number's depth is the mean of what lies at all the
OTHER numbers, weighted exp(-d^2 / 2), d in boxes. From the seventh draw on: the seven drawn's depths less 7 times the mean of all N, added
up, over the root of the added variances for seven taken blind. Above 0: low ground, near recent places. Both games, either way.
Beside each: 999 whole fair histories, numbers 301 to 1299; chance = (1 + as far out)/1000; the mark .05/3, so 15 of them at most. And, to
read it by, never to pass by: the same draws on 999 boards with the numbers shuffled, the unused boxes left where they are.

From a_p_r_i_r_DEV, PYTHONPATH=src:src/methods:DB/system:DB/AV:   python3 -B small_batch.py CHECK
    FAIR <folder>     REHEARSE <history> <folder>     REAL <the first real run's page> <folder>"""
import json
import re
import sys
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.ndimage import label

import av_games
import av_invented

BOARDS, TOUCH, BLOB = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}, np.ones((3, 3), dtype=int), 3
FADE, FIRST, HISTORIES, SHUFFLES, MOST = 2 ** (-1 / 3), 6, range(301, 1300), 999, 15
HEADS = 'history,sightings,with_a_forecast,numbers,hits,excess_times_n,ground'


def sound(name: str, mains: list) -> np.ndarray:
    """The draws, as whole numbers from 0; anything amiss stops the run."""
    game, held = av_games.GAMES[name], np.array(mains)
    assert held.shape == (game.draws, 7), f'{name}: {held.shape}, not {game.draws} draws of 7'
    assert held.min() >= 1 and held.max() <= game.numbers and all(len(set(one)) == 7 for one in held.tolist()), f'{name}: a faulty draw'
    return held - 1


def go_on(name: str, draws: np.ndarray, board: np.ndarray) -> list:
    """[sightings, targets with a forecast, numbers forecast, hits, N times the excess]. board: the box of each number."""
    (rows, cols), numbers = BOARDS[name], av_games.GAMES[name].numbers
    whole = np.zeros((len(draws), rows * cols), dtype=bool)
    np.put_along_axis(whole, board[draws], True, axis=1)
    whole = whole.reshape(-1, rows, cols)
    one, two, seen = whole[:-2], whole[1:-1], np.zeros(len(draws) - 2, dtype=bool)
    sent = np.zeros_like(one)
    for down in range(1 - rows, rows):
        for across in range(1 - cols, cols):
            if (down, across) == (0, 0):
                continue
            here = one[:, max(0, -down):rows - max(0, down), max(0, -across):cols - max(0, across)]
            both = here & two[:, max(0, down):rows - max(0, -down), max(0, across):cols - max(0, -across)]
            for at in np.flatnonzero(both.sum(axis=(1, 2)) >= BLOB):
                blobs, many = label(both[at], structure=TOUCH)
                for blob in range(1, many + 1):
                    places = np.argwhere(blobs == blob) + (max(0, down), max(0, across))      # where they are in B
                    if len(places) >= BLOB:
                        seen[at] = True
                        places = places + (down, across)
                        places = places[((places >= 0) & (places < (rows, cols))).all(axis=1)]
                        sent[at, places[:, 0], places[:, 1]] = True
    has_number = np.zeros(rows * cols, dtype=bool)
    has_number[board] = True
    sent &= has_number.reshape(rows, cols)
    m, hits = sent.sum(axis=(1, 2)), (sent & whole[2:]).sum(axis=(1, 2))
    return [int(seen.sum()), int((m > 0).sum()), int(m.sum()), int(hits.sum()), int(numbers * hits.sum() - 7 * m.sum())]


def masses(numbers: int, draws: np.ndarray) -> np.ndarray:
    """(targets, numbers): what lies at each number just before each target, from the seventh draw on."""
    held, kept = np.zeros(numbers), []
    for draw in draws:
        kept.append(held)
        held = held * FADE
        held[draw] += 1
    return np.array(kept[FIRST:])


def ground(name: str, draws: np.ndarray, board: np.ndarray) -> tuple:
    """(the score; the excess before dividing; the part of it that leaving a number's own mark out makes by itself)."""
    numbers, cols = av_games.GAMES[name].numbers, BOARDS[name][1]
    at = np.stack([board // cols, board % cols], axis=1)
    weights = np.exp(-.5 * ((at[:, None] - at[None]) ** 2).sum(axis=2)) * ~np.eye(numbers, dtype=bool)
    lies = masses(numbers, draws)
    depth = lies @ (weights / weights.sum(axis=1, keepdims=True)).T
    left_out = (lies.sum(axis=1, keepdims=True) - lies) / (numbers - 1)

    def excess(of):
        return (np.take_along_axis(of, draws[FIRST:], axis=1).sum(axis=1) - 7 * of.mean(axis=1)).sum()
    variance = (7 * (1 - 7 / numbers) * depth.var(axis=1, ddof=1)).sum()
    assert variance > 0, 'no variance: nothing to compare'
    return excess(depth) / variance ** .5, excess(depth), excess(left_out)


def row(asked: tuple) -> list:
    """One fair history's figures."""
    name, number = asked
    draws, board = sound(name, av_invented.history(av_games.GAMES[name], number)[0]), np.arange(av_games.GAMES[name].numbers)
    return [number, *go_on(name, draws, board), ground(name, draws, board)[0]]


def shuffled(asked: tuple) -> list:
    """The same draws on one board with its numbers shuffled."""
    name, draws, board = asked
    return [*go_on(name, draws, board), ground(name, draws, board)[0]]


def references(folder: Path) -> None:
    """Make the fair histories' files."""
    with Pool(2) as pool:
        for name in BOARDS:
            rows = pool.map(row, [(name, number) for number in HISTORIES], chunksize=20)
            text = [HEADS, *(','.join([*map(str, one[:-1]), repr(float(one[-1]))]) for one in rows)]
            (folder / f'batch_fair_{name}.csv').write_text('\n'.join(text) + '\n', encoding='ascii', newline='\n')
            print(name, len(rows), 'fair histories')


def told(what: str, reached: int, tested: bool) -> str:
    """The chance, and whether it passes."""
    verdict = ('PASSES its mark' if reached <= MOST else 'does not pass') if tested else 'described, not a comparison'
    return f'   {what}: {reached} of 999 fair histories as far out; chance {(1 + reached) / 1000:.3f}; {verdict}'


def lay_beside(name: str, mains: list, folder: Path) -> None:
    """The batch for one history."""
    game = av_games.GAMES[name]
    draws, fair = sound(name, mains), np.loadtxt(folder / f'batch_fair_{name}.csv', delimiter=',', skiprows=1)
    assert sorted(fair[:, 0]) == list(HISTORIES) and np.isfinite(fair).all(), 'the fair histories are not 301 to 1299, each once'
    seen, targets, m, hits, excess = go_on(name, draws, np.arange(game.numbers))
    score, raw, left_out = ground(name, draws, np.arange(game.numbers))
    rng = np.random.default_rng(20261229)
    with Pool(2) as pool:
        others = np.array(pool.map(shuffled, [(name, draws, rng.permutation(game.numbers)) for _ in range(SHUFFLES)], chunksize=20))
    print(f'\n=== {name}, {"x".join(map(str, BOARDS[name]))}, {len(draws)} draws')
    print(f'GO ON ({len(draws) - 2} threes of draws): {seen} sightings, {targets} with a forecast, '
          f'{seen - targets} sent wholly off the board')
    print(f'   {m} numbers forecast, {hits} hits, by luck {7 * m / game.numbers:.1f}: {excess / game.numbers:+.1f}')
    usual = np.quantile(fair[:, 5], [.025, .975]) / game.numbers
    print(f'   fair histories: 95 in 100 from {usual[0]:+.1f} to {usual[1]:+.1f}; '
          f'their sightings {fair[:, 1].mean():.1f}, numbers {fair[:, 3].mean():.1f}')
    print(told('upwards', int((fair[:, 5] >= excess).sum()), name == 'POWERBALL'))
    print(f'   shuffled boards: {int((others[:, 4] >= excess).sum())} of {SHUFFLES} at or above it; '
          f'their mean {others[:, 4].mean() / game.numbers:+.1f}')
    print(f'GROUND ({len(draws) - FIRST} targets): score {score:+.2f}, {"low" if score > 0 else "high"} ground')
    print(f'   fair histories: mean {fair[:, 6].mean():+.2f}, spread {fair[:, 6].std():.2f}')
    print(told('either way', int((np.abs(fair[:, 6]) >= abs(score)).sum()), True))
    print(f'   shuffled boards: mean {others[:, 5].mean():+.2f}, spread {others[:, 5].std():.2f}; '
          f'{int((np.abs(others[:, 5]) >= abs(score)).sum())} of {SHUFFLES} as far out')
    print(f'   before dividing {raw:+.3f}: {left_out:+.3f} made by leaving out a number\'s own mark, '
          f'{raw - left_out:+.3f} by its place')


def slowly(name: str, mains: list) -> tuple:
    """Both counts again, by another road: sets of places, and plain sums."""
    (rows, cols), numbers = BOARDS[name], av_games.GAMES[name].numbers
    place = {one: divmod(one - 1, cols) for one in range(1, numbers + 1)}
    figures = [0] * 4
    for one, two, three in zip(mains, mains[1:], mains[2:], strict=False):
        at_one, at_two, at_three = ({place[number] for number in draw} for draw in (one, two, three))
        to, seen = set(), False
        for step in {(b[0] - a[0], b[1] - a[1]) for a in at_one for b in at_two} - {(0, 0)}:
            left = {(a[0] + step[0], a[1] + step[1]) for a in at_one} & at_two
            while left:
                blob, edge = set(), [left.pop()]
                while edge:
                    cell = edge.pop()
                    blob.add(cell)
                    near = {other for other in left if max(abs(other[0] - cell[0]), abs(other[1] - cell[1])) == 1}
                    left -= near
                    edge += near
                if len(blob) >= 3:
                    seen = True
                    to |= {(a[0] + step[0], a[1] + step[1]) for a in blob} & set(place.values())
        figures = [a + b for a, b in zip(figures, (seen, bool(to), len(to), len(to & at_three)), strict=True)]
    above = blind = 0.
    for target in range(6, len(mains)):
        lies = {one: sum(2 ** (-(target - 1 - back) / 3) for back in range(target) if one in mains[back]) for one in place}
        depth = {}
        for one, (row_, col) in place.items():
            weigh = {two: np.exp(-((row_ - r) ** 2 + (col - c) ** 2) / 2) for two, (r, c) in place.items() if two != one}
            depth[one] = sum(weigh[two] * lies[two] for two in weigh) / sum(weigh.values())
        mean = sum(depth.values()) / numbers
        above += sum(depth[one] - mean for one in mains[target])
        blind += 7 * (1 - 7 / numbers) * sum((one - mean) ** 2 for one in depth.values()) / (numbers - 1)
    return figures, above / blind ** .5


def check() -> None:
    """On invented draws only."""
    def passed(what: str, right) -> None:
        print(('PASS  ' if right else 'FAIL  ') + what)
        assert right, what
    for name, game in av_games.GAMES.items():
        for number in (1, 2):
            mains = av_invented.history(game, number)[0]
            draws, board = sound(name, mains), np.arange(game.numbers)
            quick, slow = (go_on(name, draws, board), ground(name, draws, board)[0]), slowly(name, mains)
            passed(f'{name} history {number}: both counts agree with a second, slower way ({quick[0][:4]}, {quick[1]:+.4f})',
                   quick[0][:4] == slow[0] and abs(quick[1] - slow[1]) < 1e-9)
    board = np.arange(35)
    three = np.array([[0, 1, 5, 14, 19, 24, 33], [6, 7, 11, 4, 9, 28, 30], [12, 13, 17, 3, 8, 20, 34]])
    found = go_on('POWERBALL', three, board)
    passed(f'a blob of three moved by hand down one and across one is forecast and hit three times ({found})',
           found[0] == 1 and found[3] >= 3)
    edge = np.array([[20, 21, 22, 4, 9, 14, 19], [30, 31, 32, 0, 6, 12, 18], [1, 2, 3, 5, 7, 8, 10]])
    passed('a blob sent wholly off the board is a sighting with no forecast', go_on('POWERBALL', edge, board)[:3] == [1, 0, 0])
    depth = np.random.default_rng(1).random(9)
    every = [sum(depth[list(some)]) for some in combinations(range(9), 7)]
    passed('the variance for seven taken blind, by every way of taking them',
           abs(np.var(every) - 7 * (1 - 7 / 9) * depth.var(ddof=1)) < 1e-12)
    wrong = av_invented.history(av_games.GAMES['POWERBALL'], 1)[0]
    refused = 0
    for faulty in (wrong[1:], [[1, 1, 2, 3, 4, 5, 6], *wrong[1:]], [[1, 2, 3, 4, 5, 6, 36], *wrong[1:]]):
        try:
            sound('POWERBALL', faulty)
        except AssertionError:
            refused += 1
    passed('a draw missing, a number twice, and a number off the range are refused', refused == 3)


def main(words: list) -> None:
    """What was asked for."""
    if words[0] == 'CHECK':
        check()
    elif words[0] == 'FAIR':
        references(Path(words[1]))
    elif words[0] == 'REHEARSE':
        print(f'A REHEARSAL on fair invented history {words[1]}. No real draw.')
        for name, game in av_games.GAMES.items():
            lay_beside(name, av_invented.history(game, int(words[1]))[0], Path(words[2]))
    elif words[0] == 'REAL':
        print('THE DRAWN HISTORY. SUGGESTIVE: a look at draws already seen. The first real run of 28 December stays the only test.')
        held = json.loads(re.search(r'\{"kind":"REAL".*?\}(?=;?\s*\n)', Path(words[1]).read_text(encoding='ascii')).group(0))
        for one in held['games']:
            name = one['run']['run_game']
            assert one['draws'][-1][0] == av_games.GAMES[name].last
            lay_beside(name, [draw[1:] for draw in one['draws']], Path(words[2]))


if __name__ == '__main__':
    main(sys.argv[1:])
