"""AV: can the next, undrawn draw be forecast by the program as it stands? INVENTED DRAWS ONLY (fair history 7).
The last draw's forecasts, made when it is in the history, beside those made when it is not there at all.
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file>"""
import numpy as np

import av_games
import av_invented
import av_rules

for name, game in av_games.GAMES.items():
    mains, _ = av_invented.history(game, 7)
    full, cut = av_rules.History(mains, game.numbers), av_rules.History(mains[:-1], game.numbers)
    origin, same, made = np.array([game.draws - 2]), 0, 0
    for setting in av_rules.settings(game.numbers):
        there, gone = (av_rules.forecasts(history, setting, origin) for history in (full, cut))
        for one, other in ((there.given, gone.given), *((there.worst[rule], gone.worst[rule]) for rule in there.worst)):
            made += 1
            same += sorted(one[0]) == sorted(other[0])
    print(f'{name}: {made} sevens for an undrawn draw; the same as when it had been drawn: {same}')
