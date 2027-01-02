"""Is the count of the leaders' favourites fair (pcf_report.py, favourites)? The tickets of the sample are scored again and again on FRESH
invented fair draws, and the whole of it, the leaders of each moment too, is worked out anew each time. If nothing leaks from a draw into
the choice made for it, the average is blind luck's and the spread is one ticket's. In the cloud, on the two sample databases.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:DB/AV:../exchange/PCF/PREVIEW:
    python3 -B ../exchange/PCF/PREVIEW/pcf_favourites_fair.py <folder with the databases> <times>"""
import sqlite3
import sys
from pathlib import Path

import numpy as np

import pcf_report as report


def main(folder: Path, times: int) -> None:
    for game, _ in report.GAMES:
        base = sqlite3.connect(f'file:{folder / f"R062A_SINGLE_{game}_INVENTED_PREVIEW.sqlite"}?mode=ro', uri=True)
        first, last = base.execute('SELECT exp_first_marked, exp_last_marked FROM experiment').fetchone()
        numbers = base.execute('SELECT brl_numbers FROM barrel WHERE brl_id = 1').fetchone()[0]
        prizes = {(hits, more): (division, points) for hits, more, division, points in base.execute('SELECT * FROM prize')}
        recipes = base.execute('SELECT recipe FROM v_recipe ORDER BY recipe').fetchall()
        inside = np.zeros((2, len(recipes) - 2, last - first + 1, numbers))
        for recipe, target, end, seven in base.execute(
                'SELECT prd_rcp_id, prd_tgt_number, tkt_end, tkt_numbers FROM ticket JOIN prediction ON prd_id = tkt_prd_id '
                'WHERE prd_tgt_number BETWEEN ? AND ?', (first, last)):
            if recipe <= len(recipes) - 2:
                inside[int(end == 'WORST'), recipe - 1, target - first, [int(one) - 1 for one in seven.split()]] = 1
        dice, got = np.random.default_rng(20270102), []
        for _ in range(times):
            drawn = np.zeros((inside.shape[2], numbers))
            for row in drawn:
                row[dice.choice(numbers, 7, replace=False)] = 1
            hits = np.einsum('ertn,tn->ert', inside, drawn).astype(int)
            codes = {(recipe, end): [report.CODE[4 * one] for one in hits[at, row]]
                     for at, end in enumerate(('TOP', 'WORST')) for row, (recipe,) in enumerate(recipes[:-2])}
            found = report.favourites(inside, drawn, codes, recipes, prizes)
            got.append((found['hits'], found['points']))
        law = report.one_draw(game, numbers, prizes)['hits']
        mean, spread = report.mean_and_spread(law, found['draws'])
        for name, its in zip(('hits', 'points'), np.array(got).T):
            print(f'{game}, leaders by {name}, {times} fresh histories: average {its.mean():.1f}, spread {its.std(ddof=1):.1f}; '
                  f'blind luck {mean:.1f}, spread {spread:.1f}; the gap of the averages, in its own spreads: '
                  f'{(its.mean() - mean) / spread * times ** .5:+.1f}')


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]))
