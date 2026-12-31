"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: what does luck alone give the best of many settings, without flying anything again?

THE QUESTION   PCF will show the best of 276 settings, or of 1,380 settings and seeds. A lead means something only against what the BEST
OF THAT MANY would have by luck. Making the whole grid again on fair histories costs hours for each history.
THE SHORT WAY  keep the forecasts as they are, and score them against fresh fair draws, thousands of times: seconds. In fair draws a
forecast's hits at a target have the same spread whatever came before, so the best of the total should behave alike in both.
THE TEST       cheap rules that lean on the past as PCF does (most and least drawn over several spans, the last draw moved across the
board, mixtures). For each fair history: its real best, and where that lies among the bests of the short way (its chance). If the short
way is right, those chances are spread evenly: 5 in 100 histories lie at or below .05, and so on.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:   python3 -B luck_of_the_best.py [histories] [fresh sets of draws]"""
import sys

import numpy as np

import av_games

BOARDS = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}       # rows, columns
TARGETS, SPANS = 200, (3, 5, 8, 12, 18, 25, 40, 60, 100, 10 ** 6)
MARKS = (.01, .05, .10, .25, .50, .75, .90)


def fair(name: str, sets: int, draws: int, dice: np.random.Generator) -> np.ndarray:
    """Fair sevens as marks: (sets, draws, numbers)."""
    numbers = av_games.GAMES[name].numbers
    seven = np.argpartition(dice.random((sets, draws, numbers)), 7, axis=2)[:, :, :7]
    marks = np.zeros((sets, draws, numbers), dtype=np.float32)
    np.put_along_axis(marks, seven, 1, axis=2)
    return marks


def forecasts(name: str, history: np.ndarray, dice: np.random.Generator) -> np.ndarray:
    """Every rule's seven at each target, from the draws before it alone, as marks: (targets, rules, numbers)."""
    numbers, (rows, cols), draws = history.shape[1], BOARDS[name], len(history)
    before = np.vstack([np.zeros((1, numbers), dtype=np.float32), history.cumsum(axis=0)])
    at = np.arange(draws - TARGETS, draws)
    counts = np.stack([(before[at] - before[np.maximum(at - span, 0)]) / np.minimum(at, span)[:, None] for span in SPANS], axis=1)
    board = np.zeros((TARGETS, rows * cols), dtype=np.float32)
    board[:, :numbers] = history[at - 1]
    board = board.reshape(TARGETS, rows, cols)
    moved = np.stack([np.roll(board, (down, across), axis=(1, 2)).reshape(TARGETS, -1)[:, :numbers]
                      for down in range(rows) for across in range(cols)], axis=1)
    mixed = np.stack([moved[:, one] + 2 * counts[:, two] for one in range(1, moved.shape[1], 2) for two in (2, 5, 9)], axis=1)
    worth = np.concatenate([counts, -counts, moved, mixed], axis=1)
    worth = worth + 1e-4 * dice.random((TARGETS, 1, numbers))        # one shuffled order of the numbers for each target settles ties
    marks = np.zeros_like(worth, dtype=np.float32)
    np.put_along_axis(marks, np.argpartition(-worth, 7, axis=2)[:, :, :7], 1, axis=2)
    return marks


def totals(marks: np.ndarray, drawn: np.ndarray, points: np.ndarray) -> tuple:
    """(hits, points) of every rule over the targets: (sets, rules) each. drawn: (sets, targets, numbers)."""
    hits = np.rint(np.einsum('trn,stn->str', marks, drawn, optimize=True)).astype(int)
    return hits.sum(axis=1), points[hits].sum(axis=1)


def main(histories: int, fresh: int) -> None:
    for name in BOARDS:
        game, dice = av_games.GAMES[name], np.random.default_rng([2027, 1, 1, len(name)])
        points = game.points_table()[game.division_table()[:, 0]]    # by hits alone: Oz Lotto's supplementaries are left out here
        chances, real, short = [], [], []
        for _ in range(histories):
            history = fair(name, 1, game.draws, dice)[0]
            marks = forecasts(name, history, dice)
            mine = [each[0].max() for each in totals(marks, history[None, -TARGETS:], points)]
            luck = [each.max(axis=1) for each in totals(marks, fair(name, fresh, TARGETS, dice), points)]
            real.append(mine)
            short.append([each.mean() for each in luck])
            chances.append([(1 + (each >= one).sum()) / (1 + fresh) for one, each in zip(mine, luck)])
        chances, real, short = np.array(chances), np.array(real), np.array(short)
        usual = TARGETS * 49 / game.numbers
        spread = np.sqrt(TARGETS * 49 / game.numbers * (1 - 7 / game.numbers) * (game.numbers - 7) / (game.numbers - 1))
        print(f'\n{name}: {marks.shape[1]} rules, {TARGETS} targets, {histories} fair histories, {fresh} fresh sets of draws for each')
        print(f'  one rule by luck: {usual:.1f} hits, give or take {spread:.1f}')
        for column, what in enumerate(('hits', 'points')):
            print(f'  best {what:<7} the histories\' own best: {real[:, column].mean():.1f} on average; '
                  f'by the short way: {short[:, column].mean():.1f}')
            print('    chance at or below ' + ''.join(f'{mark:>7.2f}' for mark in MARKS))
            print('    of the histories   ' + ''.join(f'{(chances[:, column] <= mark).mean():>7.3f}' for mark in MARKS)
                  + f'   (give or take {np.sqrt(.05 * .95 / histories):.3f} at .05)')


if __name__ == '__main__':
    main(*(int(one) for one in sys.argv[1:3]) if len(sys.argv) > 2 else (400, 400))
