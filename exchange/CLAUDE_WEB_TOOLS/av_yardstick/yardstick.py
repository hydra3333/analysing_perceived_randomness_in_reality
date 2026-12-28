"""AV: does an average vector choose better than repeating the last draw (LAST)? And do touching blobs move whole more than luck allows?

The rule is the reviewer's turn 4, section 2 (29 December 2026), with the crowd first and the best single combination second.
CHOICE SCORE of some forecasts: at each target r of the last draw's seven came again. Each label has a weight, 1 or 0 for one
combination, the share of the combinations that choose it for the CROWD. In each pool, the last draw's seven and the other numbers, the
weights are taken about the pool's mean and those of the drawn labels are added: the excess. Its variance is K (1 - K/M) / (M - 1) times the
pool's sum of squares, K drawn of M. Score = all the excess / the root of all the variance. No variance: no score (LAST has none).
SIGHTING: a pair of consecutive draws where some whole step across and down but none, no wrapping, lays 3 or more numbers that touch
(diagonals too) on numbers of the next draw; once a pair, however many. A touching PART of a draw may move; the rest need not.

  python3 -B yardstick.py CHECK                        the checks, on made cases
  python3 -B yardstick.py FAIR <first> <last> <folder>   fair invented histories, kept as they are made; goes on where it stopped
  python3 -B yardstick.py REHEARSE <number> <folder>     a fair history laid beside those, as the drawn one would be
  python3 -B yardstick.py REAL <first real page> <folder>   THE DRAWN HISTORY. SUGGESTIVE. ONLY ON THE OWNER'S GO
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/system:DB/AV"""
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
import av_rules
import av_walk

NOTHING = 1e-9                                   # a variance below this is none
BOARDS = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}     # rows, columns
BLOB, SHUFFLES = 3, 999
HISTORIES = range(301, 1300)                     # the fair histories that a history is laid beside: these 999, each once
TOUCH = np.zeros((3, 3, 3), dtype=int)
TOUCH[1] = 1                                     # neighbours within a draw, diagonals too, never between draws


def parts(weights: np.ndarray, drawn: np.ndarray, last: np.ndarray) -> tuple:
    """(excess on repeaters, excess on newcomers, variance), each added over the draws. weights: (draws, combinations, numbers)."""
    excess, variance = [], 0.
    for pool in (last, ~last):
        size, came = pool.sum(axis=1), (drawn & pool).sum(axis=1)
        inside = weights * pool[:, None, :]
        mean = inside.sum(axis=2) / size[:, None]
        excess.append((np.einsum('dmn,dn->dm', inside, drawn.astype(float)) - mean * came[:, None]).sum(axis=0))
        around = (inside ** 2).sum(axis=2) - size[:, None] * mean ** 2
        variance = variance + (around * (came * (1 - came / size) / (size - 1))[:, None]).sum(axis=0)
    return excess[0], excess[1], variance


def raw(weights: np.ndarray, drawn: np.ndarray, last: np.ndarray) -> dict:
    """The plain counts beside the scores, each added over the draws; an array with one value for each combination."""
    came = (drawn & last).sum(axis=1)[:, None]
    kept = np.einsum('dmn,dn->dm', weights, last.astype(float))
    hits = np.einsum('dmn,dn->dm', weights, drawn.astype(float))
    due = kept * came / 7 + (7 - kept) * (7 - came) / (drawn.shape[1] - 7)
    return {'hits': hits.sum(axis=0), 'less LAST': (hits - came).sum(axis=0), 'the mix': (due - came).sum(axis=0),
            'swapped': (7 - kept).sum(axis=0), 'draws changed': (kept < 7 - NOTHING).sum(axis=0)}


def scores(right: np.ndarray, new: np.ndarray, variance: np.ndarray) -> np.ndarray:
    """The choice scores; NaN where there is no variance."""
    has = variance > NOTHING
    return np.divide(right + new, np.sqrt(np.where(has, variance, 1)), out=np.full(len(variance), np.nan), where=has)


def forecasts(game: av_games.Game, mains: list, more: list) -> tuple:
    """(every TOP as marks (draws, combinations, numbers), the drawn, the last draw's: marks (draws, numbers))."""
    held, first = [], av_games.FIRST_TARGET_PLACE

    def keep(place, found):
        """Keep one combination's sevens."""
        if place is not None:
            mark = np.zeros((len(found.given), game.numbers), dtype=np.float32)
            np.put_along_axis(mark, found.given, 1, axis=1)
            held.append(mark)
    av_walk.walk(game, mains, more, with_worst=False, keep=keep)
    drawn, last = np.zeros((2, len(mains) - first, game.numbers), dtype=bool)
    np.put_along_axis(drawn, np.array(mains[first:]) - 1, True, axis=1)
    np.put_along_axis(last, np.array(mains[first - 1:-1]) - 1, True, axis=1)
    return np.stack(held, axis=1), drawn, last


def sightings(name: str, mains: list, board=None) -> int:
    """In how many pairs of consecutive draws a blob is seen to move. board: the box of each number, from 0; the usual one if None."""
    rows, cols = BOARDS[name]
    numbers = av_games.GAMES[name].numbers
    boxes = (np.arange(numbers) if board is None else board)[np.array(mains) - 1]
    flat = np.zeros((len(mains), rows * cols), dtype=bool)
    np.put_along_axis(flat, boxes, True, axis=1)
    whole = flat.reshape(-1, rows, cols)
    one, two, seen = whole[:-1], whole[1:], np.zeros(len(mains) - 1, dtype=bool)
    for down in range(1 - rows, rows):
        for across in range(1 - cols, cols):
            if (down, across) != (0, 0):
                here = one[:, max(0, -down):rows - max(0, down), max(0, -across):cols - max(0, across)]
                both = here & two[:, max(0, down):rows - max(0, -down), max(0, across):cols - max(0, -across)]
                possible = np.flatnonzero((both.sum(axis=(1, 2)) >= BLOB) & ~seen)
                if len(possible):
                    blobs, _ = label(both[possible], structure=TOUCH)
                    sizes = np.bincount(blobs.ravel())
                    sizes[0] = 0
                    seen[possible] = (sizes[blobs] >= BLOB).any(axis=(1, 2))
    return int(seen.sum())


def measure(game: av_games.Game, mains: list, more: list) -> dict:
    """The three figures of a history, and what stands behind them."""
    marks, drawn, last = forecasts(game, mains, more)
    crowd = marks.mean(axis=1, dtype=float, keepdims=True)
    behind = {'one': (parts(marks, drawn, last), raw(marks, drawn, last)), 'crowd': (parts(crowd, drawn, last), raw(crowd, drawn, last))}
    single = scores(*behind['one'][0])
    assert np.isfinite(single).any(), 'no combination has a score'
    return {'crowd': float(scores(*behind['crowd'][0])[0]), 'best': float(np.nanmax(single)), 'blobs': sightings(game.id, mains),
            'behind': behind, 'single': single}


def fair(asked: tuple) -> tuple:
    """(history's number, the crowd's score, the best's, the sightings) of a fair history."""
    game = av_games.GAMES[asked[0]]
    found = measure(game, *av_invented.history(game, asked[1]))
    return asked[1], found['crowd'], found['best'], found['blobs']


def references(folder: Path, name: str) -> np.ndarray:
    """The kept fair histories of a game, by their numbers: rows of number, crowd, best, blobs."""
    path = folder / f'fair_{name}.csv'
    rows = [line.split(',') for line in path.read_text(encoding='ascii').split('\n')[1:] if line] if path.is_file() else []
    return np.array(sorted([float(part) for part in row] for row in rows)).reshape(-1, 4)


def fit(kept: np.ndarray) -> bool:
    """Whether these are the 999 fair histories, each once, and every figure a number."""
    return sorted(kept[:, 0]) == list(HISTORIES) and bool(np.isfinite(kept).all())


def make_references(first: int, last: int, folder: Path) -> None:
    """Make those that are not there yet."""
    folder.mkdir(parents=True, exist_ok=True)
    with Pool(2) as pool:
        for name in av_games.GAMES:
            path, held = folder / f'fair_{name}.csv', {int(row[0]) for row in references(folder, name)}
            with open(path, 'a', encoding='ascii', newline='\n') as file:
                if not held:
                    file.write('history,crowd,best,blobs\n')
                owed = [(name, number) for number in range(first, last + 1) if number not in held]
                for number, crowd, best, blobs in pool.imap_unordered(fair, owed, chunksize=2):
                    file.write(f'{number},{crowd!r},{best!r},{blobs}\n')
                    file.flush()
            print(f'{name}: {len(references(folder, name))} fair histories are kept', flush=True)


def chance(reached: int, many: int) -> str:
    """The chance of being as far out, with its counts and how rough it is."""
    value = (1 + reached) / (1 + many)
    return f'{value:.3f} ({reached} of {many} fair histories as far out; give or take {(value * (1 - value) / many) ** .5:.3f})'


def lay_beside(name: str, mains: list, more: list, folder: Path) -> None:
    """Print a history's answers, and what stands behind them, beside the fair ones."""
    game, kept = av_games.GAMES[name], references(folder, name)
    many = len(kept)
    assert fit(kept), 'the fair histories are not 301 to 1299, each once, with every figure: settle that before comparing'
    found = measure(game, mains, more)
    settings = av_rules.settings(game.numbers)
    print(f'\n=== {name}: {len(mains) - av_games.FIRST_TARGET_PLACE} targets, {len(settings)} combinations; {many} fair histories, '
          f'{kept[0, 0]:.0f} to {kept[-1, 0]:.0f}')
    if not np.isfinite(found['crowd']):
        print('1. THE CROWD has no score: no comparison')
    else:
        reached = int((np.abs(kept[:, 1]) >= abs(found['crowd']) - NOTHING).sum())
        print(f'1. THE CROWD, all the TOPs\' average: choice score {found["crowd"]:+.2f}; '
              f'chance {chance(reached, many)}, either way; mark .025')
        tell(found['behind']['crowd'], 0)
    reached = int((kept[:, 2] >= found['best'] - NOTHING).sum())
    leaders = np.flatnonzero(found['single'] >= found['best'] - NOTHING)
    print(f'2. THE BEST SINGLE ONE: choice score {found["best"]:+.2f}; chance {chance(reached, many)}, upwards; mark .025')
    for at in leaders:
        print(f'   {settings[at].key}')
        tell(found['behind']['one'], at)
    print(f'   combinations with no score (zero variance): {int(np.isnan(found["single"]).sum())}; the same as LAST at every draw: '
          f'{int((found["behind"]["one"][1]["draws changed"] == 0).sum())}')
    print(f'3. BLOBS THAT MOVE (described, no test): seen in {found["blobs"]} of {len(mains) - 1} steps; fair histories '
          f'{kept[:, 3].mean():.1f} on average, 95 in 100 between {np.quantile(kept[:, 3], .025):.0f} and {np.quantile(kept[:, 3], .975):.0f}; '
          f'{int((kept[:, 3] >= found["blobs"]).sum())} of {many} have as many or more')
    rng = np.random.default_rng(20261229)
    boxes = np.array([sightings(name, mains, rng.permutation(game.numbers)) for _ in range(SHUFFLES)])
    print(f'   the same draws on {SHUFFLES} boards with the numbers shuffled: {boxes.mean():.1f} on average, 95 in 100 between '
          f'{np.quantile(boxes, .025):.0f} and {np.quantile(boxes, .975):.0f}; '
          f'{int((boxes >= found["blobs"]).sum())} have as many or more', flush=True)


def tell(behind: tuple, at: int) -> None:
    """Print the three questions' plain figures of one combination, or of the crowd."""
    (right, new, variance), plain = ([part[at] for part in behind[0]], {what: value[at] for what, value in behind[1].items()})
    print(f'   (a) the right repeaters: {right:+.1f} hits beyond luck; (b) the right newcomers: {new:+.1f}; together {right + new:+.1f}, '
          f'one unit being {variance ** .5:.1f}')
    print(f'   (c) against LAST: {plain["less LAST"]:+.1f} hits ({plain["hits"]:.1f} in all), of which {plain["the mix"]:+.1f} is luck\'s '
          f'part of swapping and {right + new:+.1f} the choice; {plain["swapped"]:.0f} numbers swapped, on '
          f'{plain["draws changed"]:.0f} draws')


def largest(name: str, one: list, two: list) -> int:
    """The largest touching blob that some step lays on the next draw, found slowly and simply: only to check sightings()."""
    rows, cols = BOARDS[name]
    here, there = ({divmod(number - 1, cols) for number in draw} for draw in (one, two))
    most, around = 0, [(down, across) for down in (-1, 0, 1) for across in (-1, 0, 1)]
    for down in range(1 - rows, rows):
        for across in range(1 - cols, cols):
            landed = {(row + down, col + across) for row, col in here} & there if (down, across) != (0, 0) else set()
            while landed:
                waiting, size = [landed.pop()], 0
                while waiting:
                    (row, col), size = waiting.pop(), size + 1
                    beside = {(row + step, col + side) for step, side in around} & landed
                    landed -= beside
                    waiting += beside
                most = max(most, size)
    return most


def check() -> None:
    """The checks on made cases. Each says PASS, or stops."""
    def passed(what: str, right) -> None:
        """One check."""
        assert right, what
        print(f'PASS  {what}')
    rng = np.random.default_rng(1)

    def marks(sevens, numbers: int) -> np.ndarray:
        """(rows, numbers) from sevens of numbers from 0."""
        return np.array([[number in seven for number in range(numbers)] for seven in sevens])
    last = marks([range(7)], 35)
    for r in (0, 1, 7):
        drawn = marks([[*range(r), *range(20, 27 - r)]], 35)
        right, new, variance = parts(last[:, None].astype(float), drawn, last)
        plain = raw(last[:, None].astype(float), drawn, last)
        passed(f'LAST itself, {r} repeating: no excess, no variance, no score, nothing against LAST',
               abs(right[0]) + abs(new[0]) + variance[0] < NOTHING and np.isnan(scores(right, new, variance))[0]
               and plain['less LAST'][0] == 0)
    swap, drawn = marks([[0, 1, 2, 3, 4, 20, 21]], 35), marks([[0, 5, 20, 30, 31, 32, 33]], 35)
    right, new, _ = parts(swap[:, None].astype(float), drawn, last)
    passed('a known swap: keeps 5, 1 of the 2 repeaters among them; 2 new, 1 right: excess 1 - 10/7 and 1 - 10/28',
           np.allclose((right[0], new[0]), (1 - 10 / 7, 1 - 10 / 28)))
    passed('   and against LAST: 1 newcomer hit less 1 repeater left out is 0',
           raw(swap[:, None].astype(float), drawn, last)['less LAST'][0] == 0)
    small, weights = marks([range(7)], 11), rng.random((1, 1, 11))
    for r in (3, 5):
        every = [sum(part[0] for part in parts(weights, marks([[*old, *fresh]], 11), small)[:2])
                 for old in combinations(range(7), r) for fresh in combinations(range(7, 11), 7 - r)]
        said = parts(weights, marks([[*range(r), *range(7, 14 - r)]], 11), small)[2][0]
        passed(f'the variance with {r} repeating is that of all {len(every)} ways to draw it, written out; the mean is 0',
               np.isclose(np.var(every), said) and abs(np.mean(every)) < 1e-9)
    whole = np.array([[number, 0., 1., 9.] for number in HISTORIES])
    wrong = [whole[1:], np.concatenate([whole, whole[:1]]), np.concatenate([whole[1:], whole[1:2]]), whole + [1, 0, 0, 0], whole.copy(),
             whole[:0]]
    wrong[4][5, 2] = np.nan
    passed('fair histories 301 to 1299 are taken; one missing, one twice, one in another\'s place, 302 to 1300, one without a figure, '
           'and none at all are refused', fit(whole) and not any(fit(rows) for rows in wrong))
    drawn = marks([range(7)], 35)
    passed('all 7 repeating: a combination that is not LAST has no score either, so the two are counted apart',
           parts(swap[:, None].astype(float), drawn, last)[2][0] < NOTHING
           and raw(swap[:, None].astype(float), drawn, last)['draws changed'][0] == 1)
    game = av_games.GAMES['POWERBALL']
    chosen, drawn, last = forecasts(game, *av_invented.history(game, 1))
    (right, new, variance), plain = parts(chosen, drawn, last), raw(chosen, drawn, last)
    passed('a whole fair history, 500 combinations: gain on LAST = luck\'s part of swapping + (a) + (b)',
           np.allclose(plain['less LAST'], plain['the mix'] + right + new, atol=1e-3))
    omitted = np.einsum('dmn,dn->m', 1 - chosen, (last & drawn).astype(float))
    fresh = np.einsum('dmn,dn->m', chosen, (~last & drawn).astype(float))
    passed('   and = newcomers hit less repeaters left out', np.allclose(plain['less LAST'], fresh - omitted))
    crowd = [scores(*parts(some.mean(axis=1, dtype=float, keepdims=True), drawn, last))[0]
             for some in (chosen, np.concatenate([chosen, chosen], axis=1))]
    passed('the whole grid twice over leaves the crowd\'s score as it was', np.isclose(*crowd))
    mean = [part.mean() for part in (right, new)]
    of_crowd = parts(chosen.mean(axis=1, dtype=float, keepdims=True), drawn, last)
    passed('the crowd\'s excess is the average of the combinations\'', np.allclose(mean, [part[0] for part in of_crowd[:2]], atol=1e-3))
    for name, draws, seen, what in (
            ('POWERBALL', ([1, 2, 7, 20, 24, 28, 35], [9, 10, 15, 5, 21, 33, 31]), 1,
             'a touching three moved one box down and three across is one sighting'),
            ('POWERBALL', ([1, 2, 7, 20, 24, 28, 35], [1, 2, 7, 5, 21, 33, 31]), 0, 'the same three where they were is none'),
            ('OZLOTTO', ([1, 7, 43, 47, 25, 11, 37], [2, 8, 44, 20, 32, 5, 29]), 0, 'numbers that do not touch, moved alike, are none')):
        passed(f'{name}: {what}', sightings(name, list(draws)) == seen)
    for name, game in av_games.GAMES.items():
        mains = av_invented.history(game, 1)[0]
        seen = sightings(name, mains)
        passed(f'{name}: fair history 1, {seen} sightings, the same by a plain walk from box to box',
               seen == sum(largest(name, *pair) >= BLOB for pair in zip(mains, mains[1:], strict=False)))
        passed('   and a shuffled board that is the usual one changes nothing', seen == sightings(name, mains, np.arange(game.numbers)))


def main(words: list) -> None:
    """What was asked for."""
    if words[0] == 'CHECK':
        check()
    elif words[0] == 'FAIR':
        make_references(int(words[1]), int(words[2]), Path(words[3]))
    elif words[0] == 'REHEARSE':
        print(f'A REHEARSAL on fair invented history {words[1]}. No real draw.')
        for name, game in av_games.GAMES.items():
            lay_beside(name, *av_invented.history(game, int(words[1])), Path(words[2]))
    elif words[0] == 'REAL':
        print('THE DRAWN HISTORY. SUGGESTIVE: a look at draws already seen. The first real run of 28 December stays the only test.')
        held = json.loads(re.search(r'\{"kind":"REAL".*?\}(?=;?\s*\n)', Path(words[1]).read_text(encoding='ascii')).group(0))
        for one in held['games']:
            name, mains = one['run']['run_game'], [draw[1:] for draw in one['draws']]
            assert len(mains) == av_games.GAMES[name].draws and one['draws'][-1][0] == av_games.GAMES[name].last
            lay_beside(name, mains, one['supplementaries'], Path(words[2]))


if __name__ == '__main__':
    main(sys.argv[1:])
