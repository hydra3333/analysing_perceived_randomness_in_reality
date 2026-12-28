"""AV, R-059: are the invented histories fair where it matters here, that is, do draws repeat numbers of the draw before as often as fair
draws do? From the chance files: LAST's hits, the draw before simply repeated, in all 9,999 fair histories; and in the first
300, whose rankings were counted. INVENTED DRAWS ONLY. Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file>"""
import numpy as np
from scipy.stats import norm

import av_chance
import av_games

for name, game in av_games.GAMES.items():
    held, draws = av_chance.read(game).histories, game.draws - av_games.FIRST_TARGET_PLACE
    must, spread = 49 / game.numbers * draws, (draws * 7 * 7 / game.numbers * (1 - 7 / game.numbers) * (1 - 6 / (game.numbers - 1))) ** .5
    print(f'{name}: any seven must average {must:.2f} hits, with a spread of {spread:.2f}')
    for title, part in (('LAST, all', held['last_hits']), ('LAST, histories 1 to 300', held['last_hits'][:300]),
                        ('the hits follower, all', held['follow_hits_hits'])):
        due = must if title.startswith('LAST') else 49 / game.numbers * (draws - 50)
        error = part.std(ddof=1) / len(part) ** .5
        print(f'  {title:26} {len(part):>6,}: {part.mean():.2f}, give or take {error:.2f}; due {due:.2f}; chance of being as far off '
              f'{2 * norm.sf(abs(part.mean() - due) / error):.2f}; spread {part.std(ddof=1):.2f}')
    for low, high in (('best_hits', 'worst_cost_hits_high'), ('lowest_hits', 'worst_cost_hits_low')):
        top, worst = held[low][:999].astype(float), held[high][:999].astype(float)
        apart = worst - top
        print(f'  {high} less {low}, 999 histories: {apart.mean():+.2f}, give or take {apart.std(ddof=1) / 999 ** .5:.2f}')
