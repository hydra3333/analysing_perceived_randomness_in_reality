"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: the reviewer's joint turn 15 (495ba996), two of its points tried.

1. "Capture is not guaranteed": a straight path that comes round on itself meets only a few numbers; if earlier particles took them all, it
   can fly for ever. How often does that happen in the grid? fly.c gives up after 2,000 boxes and counts it.
2. "Settle RECENT OWN": the pilot halves a move's weight for every three APPEARANCES of the number later; the paper said three DRAWS. How
   much would one single move decide the direction, each way?
Every 10th of the 200 targets, every pair of start and vector, every circle, weighting off and on, 10,000 sevens.   Run as any_angle.py."""
import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS, boxes
from first_pass_grid import FIELDS, PAIRS, launched
from weighted_fields import weights


def main() -> None:
    print('FAIR INVENTED DRAWS ONLY. One history a game, every 10th of the last 200 targets.')
    for name in BOARDS:
        numbers = av_games.GAMES[name].numbers
        draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
        runs = trapped_runs = 0
        flights, trapped, none, launches, where = 0, 0, 0, 0, {}
        heavy = {'appearances': [], 'draws': []}
        for target in range(len(draws) - 200, len(draws), 10):
            weigh = weights(draws[:target], numbers)
            for pair, (seven, moves) in launched(name, draws, target).items():
                launches += 7
                none += sum(len(move) == 1 and not np.any(np.abs(move[0]) > 1e-12) for move in moves)
                for field, size in FIELDS.items():
                    for radius in (size, size * weigh):
                        lost = round(simulate(name, seven, moves, radius, False, target)[5] * 70000)
                        runs, flights = runs + 1, flights + 70000
                        trapped, trapped_runs = trapped + lost, trapped_runs + (lost > 0)
                        if lost:
                            where[pair, field] = where.get((pair, field), 0) + lost
            for number in range(numbers):
                came = np.flatnonzero((draws[:target - 1] == number).any(axis=1))
                if len(came):
                    order, ago = np.arange(len(came))[::-1], target - 1 - came
                    for kind, back in (('appearances', order), ('draws', ago - ago[-1])):
                        share = 2. ** (-back / 3)
                        heavy[kind].append(share.max() / share.sum())
        print(f'{name}: {trapped:,} of {flights:,} flights were never caught in 2,000 boxes, in {trapped_runs} of {runs:,} runs; '
              f'{none} of {launches:,} launches had no direction')
        for (pair, field), lost in sorted(where.items(), key=lambda one: -one[1])[:6]:
            print(f'      {" ".join(pair):<20} {field[0]} {field[1]}%: {lost:,}')
        for kind, shares in heavy.items():
            print(f'   RECENT OWN, half for every three {kind:<11}: the latest single move carries {100 * np.mean(shares):.0f}% of the weight on '
                  f'average, over 80% for {100 * np.mean(np.array(shares) > .8):.0f}% of the numbers')
    print(f'({len(PAIRS)} pairs, {len(FIELDS)} circles; boards {BOARDS}, {len(boxes("POWERBALL"))} and {len(boxes("OZLOTTO"))} numbers)')


if __name__ == '__main__':
    main()
