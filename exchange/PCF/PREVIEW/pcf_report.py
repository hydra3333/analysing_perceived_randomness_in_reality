"""PCF (R-062), step 2, the preview: the sample report of A, as a page to open and as plain text, made from the databases alone.

It reads the two sample databases and simulates nothing. The page holds each ticket's hits at every draw, so the rankings by levels and the
Top 100 are worked out in the browser, in any order he puts the loops, without the databases. The text is the same in short, in the order
of the loops. What luck gives is counted exactly (baseline, JDG-4); a group's lead is told in usual spreads (JDG-5).
Run from a_p_r_i_r_DEV with PYTHONPATH=src:DB/AV:
    python3 -B ../exchange/PCF/PREVIEW/pcf_report.py <folder with the databases> <folder for the report>"""
import json
import sqlite3
import sys
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
GAMES = (('POWERBALL', 'Powerball'), ('OZLOTTO', 'Oz Lotto'))
CODE = '0123456789ABCDEFGHIJKLMNOPQRSTUV'
LOOPS = ('starting_numbers', 'history', 'vector', 'circle', 'share', 'seed')


def one_draw(game: str, numbers: int, prizes: dict) -> tuple:
    """The chances of 0, 1, 2 ... hits, and of 0, 1, 2 ... points, of any ticket at one draw."""
    hits, points = np.zeros(8), np.zeros(19)
    for (right, more), (_, worth) in prizes.items():
        chance = comb(7, right) * comb(numbers - 7, 7 - right) / comb(numbers, 7)
        if game == 'POWERBALL':
            chance *= 1 / 20 if more else 19 / 20
        else:
            chance *= comb(7 - right, more) * comb(numbers - 14 + right, 3 - more) / comb(numbers - 7, 3)
        hits[right] += chance
        points[worth] += chance
    return hits, points


def at_least(chances: np.ndarray, draws: int) -> np.ndarray:
    whole = np.ones(1)
    for _ in range(draws):
        whole = np.convolve(whole, chances)
    return np.cumsum(whole[::-1])[::-1]


def mean_and_spread(chances: np.ndarray, draws: int) -> tuple:
    steps = np.arange(len(chances))
    mean = (chances * steps).sum()
    return draws * mean, (draws * ((chances * steps ** 2).sum() - mean ** 2)) ** .5


def lead(shares: np.ndarray, drawn: np.ndarray) -> float:
    """JDG-5: the lead over luck in usual spreads. shares, drawn: (targets, numbers)."""
    numbers = drawn.shape[1]
    spread = (7 * (numbers - 7) / (numbers - 1) * shares.var(axis=1).sum()) ** .5
    return float(((shares * drawn).sum() - 7 * shares.mean(axis=1).sum()) / spread) if spread > 1e-9 else 0.


def facts(base: sqlite3.Connection, game: str, shown: str, size: int) -> dict:
    ask = base.execute
    first, last = ask('SELECT exp_first_marked, exp_last_marked FROM experiment').fetchone()
    numbers = ask('SELECT brl_numbers FROM barrel WHERE brl_id = 1').fetchone()[0]
    prizes = {(hits, more): (division, points) for hits, more, division, points in ask('SELECT * FROM prize')}
    recipes = ask(f'SELECT recipe, {", ".join(LOOPS)} FROM v_recipe ORDER BY recipe').fetchall()
    targets = [one for one, in ask('SELECT tgt_number FROM target ORDER BY 1')]
    scored = [one for one in targets if one <= ask('SELECT MAX(drw_number) FROM draw').fetchone()[0]]
    place = {one: i for i, one in enumerate(targets)}
    codes = {(recipe, end): ['.'] * len(scored) for recipe, *_ in recipes for end in ('TOP', 'WORST')}
    for recipe, target, end, hits, more in ask('SELECT prd_rcp_id, prd_tgt_number, scr_end, scr_hits, scr_more FROM score '
                                               'JOIN prediction ON prd_id = scr_prd_id'):
        codes[recipe, end][place[target]] = CODE[4 * hits + more]
    held, tops = np.zeros((2, len(recipes), len(targets), numbers), dtype=bool), {}
    for recipe, target, end, seven, ball in ask('SELECT prd_rcp_id, prd_tgt_number, tkt_end, tkt_numbers, tkt_powerball FROM ticket '
                                                'JOIN prediction ON prd_id = tkt_prd_id'):
        held[int(end == 'WORST'), recipe - 1, place[target], [int(one) - 1 for one in seven.split()]] = True
        if target == targets[-1]:
            tops[recipe, end] = seven + (f' + {ball}' if ball else '')
    marked = len([one for one in targets if first <= one <= last])
    drawn = np.zeros((marked, numbers))
    for target, number in ask('SELECT dwn_drw_number, dwn_number FROM drawn WHERE dwn_drw_number BETWEEN ? AND ?', (first, last)):
        drawn[place[target], number - 1] = 1
    its = np.array([one[1:] for one in recipes[:-2]], dtype=object)
    inside = held[:, :-2, :marked].astype(float)
    hits = np.einsum('ertn,tn->er', inside, drawn)
    levels = {}
    for i, loop in enumerate(LOOPS):
        for value in dict.fromkeys(its[:, i]):
            who = its[:, i] == value
            levels[f'{loop}|{value}'] = [round(lead(inside[end, who].mean(axis=0), drawn), 2) for end in range(2)]
    hit_law, point_law = one_draw(game, numbers, prizes)
    luck = {str(draws): {'hits': [float(f'{one:.3g}') for one in at_least(hit_law, draws)],
                         'points': [float(f'{one:.3g}') for one in at_least(point_law, draws)][:200],
                         'mean': [round(one, 2) for one in mean_and_spread(hit_law, draws)],
                         'mean_points': [round(one, 2) for one in mean_and_spread(point_law, draws)]} for draws in (marked, marked // 2)}
    flights = ask('SELECT brl_name, CASE WHEN flt_order <= brl_particles THEN 1 ELSE 0 END, COUNT(*), SUM(flt_launch > 1), MAX(flt_launch) '
                  'FROM flight JOIN barrel ON brl_id = flt_brl_id GROUP BY 1, 2 ORDER BY 1, 2 DESC').fetchall()
    return {
        'game': game, 'shown': shown, 'first': first, 'last': last, 'marked': marked, 'targets': targets, 'scored': len(scored),
        'numbers': numbers, 'prizes': [[*key, *one] for key, one in prizes.items()], 'recipes': [list(one[1:]) for one in recipes],
        'codes': [[''.join(codes[recipe, end]) for end in ('TOP', 'WORST')] for recipe, *_ in recipes],
        'next': [[tops.get((recipe, end), '') for end in ('TOP', 'WORST')] for recipe, *_ in recipes],
        'luck': luck, 'levels': levels, 'bins': bins(base), 'flights': flights,
        'flags': ask('SELECT stt_flag, COUNT(*) FROM start WHERE stt_flag IS NOT NULL GROUP BY 1').fetchall(),
        'starts': ask('SELECT COUNT(*) FROM start').fetchone()[0], 'behaviour': behaviour(base, its, inside),
        'run': ask('SELECT run_source, run_last_draw, run_python, run_started, run_ended FROM run').fetchone(),
        'megabytes': round(size / 1e6), **pairs(its, inside, drawn, hits)}


def bins(base: sqlite3.Connection) -> list:
    """v_bins with one column more: caught less what the chances add up to, in usual spreads. Every setting of a draw uses the same random
    numbers, so the spread is taken from draw to draw, where they are fresh, and not from the count of circles."""
    rows = [list(one) for one in base.execute('SELECT * FROM v_bins')]
    keys = base.execute('SELECT DISTINCT bin_brl_id, bin_end, bin_tenth FROM chance_bin JOIN experiment '
                        'ON bin_tgt_number <= exp_last_marked ORDER BY 1, 2, 3').fetchall()
    for row, key in zip(rows, keys, strict=True):
        gaps = np.array([one for one, in base.execute(
            'SELECT SUM(bin_caught) - SUM(bin_expected) FROM chance_bin JOIN experiment ON bin_tgt_number <= exp_last_marked '
            'WHERE bin_brl_id = ? AND bin_end = ? AND bin_tenth = ? GROUP BY bin_tgt_number', key)])
        spread = gaps.std(ddof=1) * len(gaps) ** .5 if len(gaps) > 1 else 0
        row.append(round(float(gaps.sum() / spread), 2) if spread > 1e-6 else 0.)
    return rows


def behaviour(base: sqlite3.Connection, its: np.ndarray, inside: np.ndarray) -> list:
    """How the tickets behave, by starting numbers: [what, TOP or WORST, of the last draw's seven, of those again, changed, seeds share]."""
    rows, last = [], dict(((one, end), (many, again)) for one, end, many, again in base.execute(
        'SELECT starting_numbers, scr_end, AVG(scr_from_last), AVG(scr_hits_from_last) FROM score JOIN prediction ON prd_id = scr_prd_id '
        'JOIN v_recipe ON recipe = prd_rcp_id GROUP BY 1, 2'))
    for start in dict.fromkeys(its[:, 0]):
        who = np.flatnonzero(its[:, 0] == start)
        for end, name in enumerate(('TOP', 'WORST')):
            its_, groups = inside[end, who], inside[end, who].reshape(-1, 5, *inside.shape[2:])
            alike = np.mean([(groups[:, a] * groups[:, b]).sum(axis=2).mean() for a in range(5) for b in range(a)])
            rows.append([start, name, round(last[start, name][0], 2), round(last[start, name][1], 2),
                         round(7 - float((its_[:, 1:] * its_[:, :-1]).sum(axis=2).mean()), 2), round(float(alike), 2)])
    return rows


def pairs(its: np.ndarray, inside: np.ndarray, drawn: np.ndarray, hits: np.ndarray) -> dict:
    """Two values of one loop against each other, all else alike; and the figure named beforehand, with its match against ANY (JDG-7)."""
    index, found = {tuple(one): i for i, one in enumerate(its)}, []

    def against(what: str, left: list, right: list) -> None:
        for end, name in enumerate(('TOP', 'WORST')):
            shares = (inside[end, left].mean(axis=0) - inside[end, right].mean(axis=0))
            alike = (inside[end, left] * inside[end, right]).sum(axis=2).mean()
            found.append([what, name, len(left), round(hits[end, left].mean(), 2), round(hits[end, right].mean(), 2),
                          round(lead(shares, drawn), 2), round(float(alike), 2)])

    def matched(change) -> tuple:
        both = [(i, index.get(tuple(change(list(one))))) for one, i in index.items() if change(list(one)) is not None]
        return [a for a, b in both if b is not None], [b for a, b in both if b is not None]

    def swap(place: int, old: str, new: str):
        return lambda one: None if one[place] != old else one[:place] + [new] + one[place + 1:]
    for size in ('small', 'large'):
        against(f'{size} circles: weighted, and not weighted', *matched(swap(3, f'{size}_radius_weighted', f'{size}_radius_unweighted')))
    against('EXIT_PLACE_AVERAGE, and its REVERSED', *matched(swap(2, 'EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED')))
    for vector in ('EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED', 'SAME_NUMBER_AVERAGE'):
        against(f'{vector}, and ANY', *matched(lambda one, vector=vector: None if one[2] != vector else
                [one[0], 'NOT_USED' if one[0] == 'LAST_DRAW' else one[1], 'ANY', *one[3:]]))
    against('large circles, and small', *matched(lambda one: None if 'large' not in one[3] else
                                                 [*one[:3], one[3].replace('large', 'small'), *one[4:]]))
    against('RECENT history, and ALL', *matched(swap(1, 'RECENT', 'ALL')))
    weighted = np.array(['_weighted' in one[3] for one in its])
    named = np.flatnonzero(weighted & (its[:, 2] != 'ANY'))
    match = [index[one[0], 'NOT_USED' if one[0] == 'LAST_DRAW' else one[1], 'ANY', *one[3:]] for one in its[named]]
    return {'pairs': found, 'named': [len(named), round(hits[0, named].mean(), 2), round(lead(inside[0, named].mean(axis=0), drawn), 2),
                                      len(named) // 3, round(hits[0, match].mean(), 2),
                                      round(lead(inside[0, named].mean(axis=0) - inside[0, match].mean(axis=0), drawn), 2)]}


def text(games: list) -> str:
    """The report in short, in the order of the loops, hits first and then points."""
    out = ['PCF, R-062A, SINGLE PREDICTION. SAMPLE ON FAIR INVENTED DRAWS: PURE CHANCE, NOTHING HERE MEANS ANYTHING.', '',
           'One scored ticket is what one run caught: TOP, the seven caught first; or WORST, the seven left last.',
           'Order of this text: hits, then points, over the marked 200 draws. The page does any other order.']
    for one in games:
        prize = {(hits, more): (division, points) for hits, more, division, points in one['prizes']}
        law, rows = one['luck'][str(one['marked'])], []
        for recipe, codes in zip(one['recipes'], one['codes']):
            for end, code in zip(('TOP', 'WORST'), codes):
                got = [divmod(CODE.index(each), 4) for each in code[:one['marked']] if each != '.']
                if got:
                    won = [prize[each][0] for each in got]
                    wins = ' '.join(f'{division}x{won.count(division)}' for division in range(1, 10) if won.count(division))
                    rows.append((recipe, end, sum(each[0] for each in got), sum(prize[each][1] for each in got), wins or '-'))
        named = one['named']
        out += ['', '=' * 110,
                f"{one['shown']}: draws {one['first']} to {one['last']}. Luck gives one ticket {law['mean'][0]} hits, "
                f"spread {law['mean'][1]}.", '=' * 110, '',
                f'THE FIGURE NAMED BEFOREHAND: average hits, TOP, of the {named[0]} weighted predictions with a direction from '
                'earlier draws:',
                f'  {named[1]} ({named[2]:+.2f} usual spreads). With ANY: {named[4]}; the difference is {named[5]:+.2f} usual spreads.',
                '', 'CONTROLS']
        out += [f'  {recipe[0]:<20} {end:<6} hits {hits:>4}  points {points:>3}  divisions {won}'
                for recipe, end, hits, points, won in rows if recipe[0].startswith('CONTROL')]
        ours = [row for row in rows if not row[0][0].startswith('CONTROL')]
        out += ['', 'EACH LOOP BY ITSELF: the average of all its predictions']
        for i, loop in enumerate(LOOPS):
            out.append(f'  {loop}')
            groups = {}
            for row in ours:
                groups.setdefault((row[0][i], row[1]), []).append(row)
            means = [(key, len(its), np.mean([row[2] for row in its]), np.mean([row[3] for row in its])) for key, its in groups.items()]
            for (value, end), many, hits, points in sorted(means, key=lambda each: (-each[2], -each[3])):
                spreads = one['levels'][f'{loop}|{value}'][int(end == 'WORST')]
                out.append(f'    {str(value):<30} {end:<6} {hits:7.2f} hits {points:6.2f} points  {spreads:+.2f} usual spreads  '
                           f'({many} predictions)')
        out += ['', f'THE TOP 20 of {len(ours):,} tickets (the page has 100). The figure after the divisions: how often in 100, at most, '
                'luck gives the best of so many as much']
        for place, (recipe, end, hits, points, won) in enumerate(sorted(ours, key=lambda row: (-row[2], -row[3]))[:20], 1):
            bound = min(100, 100 * len(ours) * law['hits'][hits])
            out.append(f'  {place:>3}  {end:<6}{hits:>4} hits {points:>3} points  {won:<20} {bound:>4.0f}  '
                       f'{recipe[0]}, {recipe[1]}, {recipe[2]}, {recipe[3]}, {recipe[4]}%, seed {recipe[5]}')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    games = []
    for its, name in GAMES:
        file = Path(sys.argv[1]) / f'R062A_SINGLE_{its}_INVENTED_PREVIEW.sqlite'
        games.append(facts(sqlite3.connect(f'file:{file}?mode=ro', uri=True), its, name, file.stat().st_size))
    page = (HERE / 'pcf_page.txt').read_text('ascii')
    out = Path(sys.argv[2])
    (out / 'PCF_SAMPLE_REPORT_A_INVENTED.html').write_text(page.replace('@FACTS@', json.dumps(games, separators=(',', ':'))), 'utf-8')
    (out / 'PCF_SAMPLE_REPORT_A_INVENTED.txt').write_text(text(games), 'ascii', newline='\r\n')
    print(', '.join(f'{one.name}: {one.stat().st_size / 1e6:.2f} MB' for one in sorted(out.glob('PCF_SAMPLE_REPORT*'))))
