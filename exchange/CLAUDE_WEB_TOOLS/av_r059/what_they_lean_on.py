"""AV, R-059: (1) how much of a seven is of, or beside, the draw it starts from, for TOP and WORST; (2) how many of the first 50 places
one side holds when the two sides' averages lie so far apart, if each side's totals were a bell curve about its average.
Fair histories 1 to 6, then the drawn history from the first real report's page (SUGGESTIVE). Run as who_chooses_what.py:
PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file> <real page>"""
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

import av_games
import av_invented
import av_rules
import who_chooses_what as who

FIRST = 50


def leaning(name: str, mains: list, more: list) -> tuple:
    """{kind: [average numbers of a seven that are in the last draw, that are in it or one from it]}, and the totals of hits."""
    game = av_games.GAMES[name]
    marks, _, totals = who.chosen(name, mains, more)
    last = np.zeros((game.draws - av_games.FIRST_TARGET_PLACE, game.numbers), dtype=bool)
    np.put_along_axis(last, np.array(mains[av_games.FIRST_TARGET_PLACE - 1:-1]) - 1, True, axis=1)
    near = last.copy()
    near[:, 1:] |= last[:, :-1]
    near[:, :-1] |= last[:, 1:]
    by_draw = {kind: all_of.mean(axis=1, dtype=float) for kind, all_of in marks.items()}
    repeats = (marks['TOP'] * last[:, None, :]).sum(axis=2).mean(axis=0)         # of each combination, a draw
    # the group's average against LAST, which forecasts the last draw again: their correlation over fair draws, from the counts
    apart, home = by_draw['TOP'] - 7 / game.numbers, last - 7 / game.numbers
    along = float((apart * home).sum() / ((apart ** 2).sum() * (home ** 2).sum()) ** .5)
    avoid = by_draw[who.COST] - 7 / game.numbers
    against = float((avoid * home).sum() / ((avoid ** 2).sum() * (home ** 2).sum()) ** .5)
    return {kind: [float((one * mark).sum(axis=1).mean()) for mark in (last, near)] for kind, one in by_draw.items()}, \
        7 * near.sum(axis=1).mean() / game.numbers, totals, repeats, (along, against)


def held(gap: float, spreads: tuple, size: int) -> float:
    """How many of the first 50 of both sides are of the side whose average is gap higher, by two bell curves."""
    def above(mark):
        """How many of each side lie above a mark."""
        return size * norm.sf(mark, gap, spreads[0]), size * norm.sf(mark, 0, spreads[1])
    return above(brentq(lambda mark: sum(above(mark)) - FIRST, -300, 300))[0]


if __name__ == '__main__':
    drawn = who.real(sys.argv[1])
    for name, game in av_games.GAMES.items():
        fair = [leaning(name, *av_invented.history(game, number)) for number in range(1, 7)]
        for title, found in (('fair histories 1 to 6', fair), ('THE DRAWN HISTORY (SUGGESTIVE)', [leaning(name, *drawn[name])])):
            print(f'\n{name}, {title}: of a seven, how many are numbers of the draw it starts from; and of it or one beside')
            for kind in who.KINDS:
                print(f'  {kind:8}' + '   '.join(f'{np.mean([part[0][kind][at] for part in found]):.2f}' for at in (0, 1)))
            print(f'  unrelated {49 / game.numbers:.2f}   {np.mean([part[1] for part in found]):.2f}')
            settings = av_rules.settings(game.numbers)
            home = np.mean([part[3] for part in found], axis=0)
            for factor, of in (('arrows', lambda s: s.arrows), ('pairing', lambda s: s.way), ('edge rule', lambda s: s.edge),
                               ('matrix', lambda s: s.layout.name)):
                values = list(dict.fromkeys(of(one) for one in settings))
                print(f'  TOP, numbers of the last draw by {factor}: ' + ', '.join(
                    f'{value} {np.mean([home[at] for at, one in enumerate(settings) if of(one) == value]):.2f}' for value in values))
            print(f'  over fair draws the fortune of TOP\'s average goes with LAST\'s, correlation '
                  f'{np.mean([part[4][0] for part in found]):.2f}; WORST by cost\'s {np.mean([part[4][1] for part in found]):.2f}')
        totals = found[0][2]
        spreads, size = [totals[kind].std() for kind in who.KINDS[:2]], len(totals['TOP'])
        gap = totals['TOP'].mean() - totals[who.COST].mean()
        print(f'  drawn history: spread within TOP {spreads[0]:.1f}, within WORST by cost {spreads[1]:.1f}; TOP is {gap:.1f} ahead')
        print('  the side ahead by so many hits holds, of the first 50: ' + ', '.join(
            f'{ahead:.0f}: {held(ahead, spreads, size):.0f}' for ahead in (0, 5, gap, 14, 20, 28)))
