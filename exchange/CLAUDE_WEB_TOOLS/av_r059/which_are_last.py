"""AV, R-059 turn 3 and R-058: how often is a combination's TOP forecast simply the last draw again, all seven? By pairing and arrows, and
by edge rule and matrix. FAIR INVENTED histories 1 to 4. Run as yardstick_on_fair_draws.py, with no words."""
import numpy as np

import av_games
import av_invented
import av_rules
import av_walk

for name, game in av_games.GAMES.items():
    settings, same = av_rules.settings(game.numbers), []
    for number in range(1, 5):
        mains, more = av_invented.history(game, number)
        last, row = np.sort(np.array(mains[av_games.FIRST_TARGET_PLACE - 1:-1]) - 1, axis=1), []
        av_walk.walk(game, mains, more, with_worst=False, keep=lambda place, found: place is not None and row.append(
            (np.sort(found.given, axis=1) == last).all(axis=1).mean()))
        same.append(row)
    share = np.mean(same, axis=0)
    print(f'\n{name}: of all TOP forecasts {share.mean():.1%} are the last draw itself; combinations that are it on more than half the draws: '
          f'{(share > .5).sum()} of {len(settings)}; on 9 in 10: {(share > .9).sum()}')
    arrows = sorted({one.arrows for one in settings})
    print(f'  {"":10}' + ''.join(f'{many:>7} arrow{"s" * (many > 1)}' for many in arrows))
    for way in dict.fromkeys(one.way for one in settings):
        print(f'  {way:10}' + ''.join(f'{np.mean([share[at] for at, one in enumerate(settings) if (one.way, one.arrows) == (way, many)]):13.1%}'
                                      for many in arrows))
    for factor, of in (('edge rule', lambda one: one.edge), ('matrix', lambda one: one.layout.name)):
        print(f'  by {factor}: ' + ', '.join(f'{value} {np.mean([share[at] for at, one in enumerate(settings) if of(one) == value]):.0%}'
                                             for value in dict.fromkeys(of(one) for one in settings)))
