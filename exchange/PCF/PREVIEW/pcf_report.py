"""PCF (R-062), step 2, the preview: the sample report of A, as a page to open and as plain text, made from the databases alone.

It reads the two sample databases and simulates nothing. The page holds each ticket's hits at every draw, so the rankings by levels and the
Top 100 are worked out in the browser, in any order he puts the loops, without the databases; so are its sentences, from the same figures
as the tables. The text is the same in short. What luck gives is counted exactly from its chances at one draw (baseline, JDG-4); a group's
lead is told in usual spreads (JDG-5). Everything but the forecast is of the marked draws, unless it says otherwise.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:DB/AV:
    python3 -B ../exchange/PCF/PREVIEW/pcf_report.py <folder with the databases> <folder for the report>"""
import json
import sqlite3
import sys
from collections import Counter
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
GAMES = (('POWERBALL', 'Powerball'), ('OZLOTTO', 'Oz Lotto'))
CODE = '0123456789ABCDEFGHIJKLMNOPQRSTUV'
LOOPS = ('starting_numbers', 'history', 'vector', 'circle', 'share', 'seed')


def one_draw(game: str, numbers: int, prizes: dict) -> dict:
    """What luck gives any ticket at one draw: the chances of 0, 1, 2 ... hits; of 0, 1, 2 ... points, and as if the Powerball were right;
    of each division; and the average of Powerballs or supplementaries right."""
    found = {'hits': np.zeros(8), 'points': np.zeros(19), 'asif': np.zeros(19), 'division': np.zeros(10), 'more': 0.}
    for (right, more), (division, worth) in prizes.items():
        mains = comb(7, right) * comb(numbers - 7, 7 - right) / comb(numbers, 7)
        if game == 'POWERBALL':
            chance = mains * (1 / 20 if more else 19 / 20)
            found['asif'][worth] += mains if more else 0
        else:
            chance = mains * comb(7 - right, more) * comb(numbers - 14 + right, 3 - more) / comb(numbers - 7, 3)
            found['asif'][worth] += chance
        found['hits'][right] += chance
        found['points'][worth] += chance
        found['division'][division] += chance
        found['more'] += more * chance
    return found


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
    luck = one_draw(game, numbers, prizes)
    flights = ask('SELECT brl_name, CASE WHEN flt_order <= brl_particles THEN 1 ELSE 0 END, COUNT(*), SUM(flt_launch > 1), MAX(flt_launch) '
                  'FROM flight JOIN barrel ON brl_id = flt_brl_id JOIN prediction ON prd_id = flt_prd_id '
                  'WHERE prd_tgt_number BETWEEN ? AND ? GROUP BY 1, 2 ORDER BY 1, 2 DESC', (first, last)).fetchall()
    starts = ask('SELECT stt_flag, COUNT(*) FROM start JOIN launch_set ON lcs_id = stt_lcs_id WHERE lcs_tgt_number BETWEEN ? AND ? '
                 'GROUP BY 1', (first, last)).fetchall()
    return {
        'game': game, 'shown': shown, 'first': first, 'last': last, 'marked': marked, 'targets': targets, 'scored': len(scored),
        'numbers': numbers, 'prizes': [[*key, *one] for key, one in prizes.items()], 'recipes': [list(one[1:]) for one in recipes],
        'codes': [[''.join(codes[recipe, end]) for end in ('TOP', 'WORST')] for recipe, *_ in recipes],
        'next': [[tops.get((recipe, end), '') for end in ('TOP', 'WORST')] for recipe, *_ in recipes],
        'luck': {key: one.tolist() if key != 'more' else one for key, one in luck.items()}, 'levels': levels,
        'bins': bins(base, first, last), 'flights': flights,
        'flags': [one for one in starts if one[0]], 'starts': sum(one[1] for one in starts),
        'behaviour': behaviour(base, its, inside, first, last),
        'run': ask('SELECT run_source, run_last_draw, run_python, run_started, run_ended FROM run').fetchone(),
        'megabytes': round(size / 1e6), 'favourites': favourites(inside, drawn, codes, recipes, prizes),
        'before': [[name, number, recent, times, last_] for name, number, recent, times, last_ in ask(
            'SELECT brl_name, nbf_number, nbf_times_recent, nbf_times, nbf_last_draw FROM number_before JOIN barrel ON brl_id = nbf_brl_id '
            'WHERE nbf_tgt_number = ? ORDER BY brl_id, nbf_number', (targets[-1],))], **pairs(its, inside, drawn, hits)}


def favourites(inside: np.ndarray, drawn: np.ndarray, codes: dict, recipes: list, prizes: dict, leaders: int = 100,
               wait: int = 50) -> dict:
    """Do the leaders' favourite numbers come up? At each marked draw after the first `wait`, take the `leaders` entries that had most hits
    (or most points) in the marked draws before it, and play the seven main numbers their tickets for it hold most often, the lower number
    first among equals. {'hits': the hits of those tickets in all, 'points': the same, leaders by points, 'draws': over how many}."""
    ends, many, draws, numbers = inside.shape
    picks, found = inside.reshape(ends * many, draws, numbers), {'draws': draws - wait, 'leaders': leaders, 'wait': wait}
    got = np.zeros((2, ends * many, draws))
    for end, name in enumerate(('TOP', 'WORST')):
        for row, (recipe, *_) in enumerate(recipes[:-2]):
            for at, code in enumerate(codes[recipe, name][:draws]):
                right, more = divmod(CODE.index(code), 4)
                got[:, end * many + row, at] = right, prizes[right, more][1]
    for which, (score_, tie) in {'hits': got, 'points': got[::-1]}.items():
        total = 0
        for at in range(wait, draws):
            order = np.lexsort((-tie[:, :at].sum(axis=1), -score_[:, :at].sum(axis=1)))[:leaders]
            seven = np.argsort(-picks[order, at].sum(axis=0), kind='stable')[:7]
            total += int(drawn[at, seven].sum())
        found[which] = total
    return found


def bins(base: sqlite3.Connection, first: int, last: int) -> list:
    """[board, TOP or WORST, tenth of the chance (10: exactly 100%), asked, caught, the chances added up, taken, gap in usual spreads].
    Every setting of a draw uses the same random numbers, so the spread is taken from draw to draw, where they are fresh, and not from the
    count of circles; a draw without such a circle counts as no gap. None: no spread to measure by."""
    sums, gaps = {}, {}
    for board, end, tenth, target, asked, caught, expected, taken in base.execute(
            'SELECT bin_brl_id, bin_end, bin_tenth, bin_tgt_number, SUM(bin_asked), SUM(bin_caught), SUM(bin_expected), SUM(bin_taken) '
            'FROM chance_bin WHERE bin_tgt_number BETWEEN ? AND ? GROUP BY 1, 2, 3, 4', (first, last)):
        key = board, end, tenth
        sums[key] = sums.get(key, np.zeros(4)) + (asked, caught, expected, taken)
        gaps.setdefault(key, np.zeros(last - first + 1))[target - first] = caught - expected
    names, rows = dict(base.execute('SELECT brl_id, brl_name FROM barrel')), []
    for (board, end, tenth), (asked, caught, expected, taken) in sorted(sums.items()):
        gap = gaps[board, end, tenth]
        spread = gap.std(ddof=1) * len(gap) ** .5
        rows.append([names[board], end, tenth, int(asked), int(caught), round(expected, 1), int(taken),
                     round(float(gap.sum() / spread), 2) if spread > 1e-6 else None])
    return rows


def behaviour(base: sqlite3.Connection, its: np.ndarray, inside: np.ndarray, first: int, last: int) -> list:
    """How the tickets behave, by starting numbers: [what, TOP or WORST, of the last draw's seven, of those again, changed, seeds share]."""
    rows, repeated = [], dict(((one, end), (many, again)) for one, end, many, again in base.execute(
        'SELECT starting_numbers, scr_end, AVG(scr_from_last), AVG(scr_hits_from_last) FROM score JOIN prediction ON prd_id = scr_prd_id '
        'JOIN v_recipe ON recipe = prd_rcp_id WHERE prd_tgt_number BETWEEN ? AND ? GROUP BY 1, 2', (first, last)))
    for start in dict.fromkeys(its[:, 0]):
        who = np.flatnonzero(its[:, 0] == start)
        for end, name in enumerate(('TOP', 'WORST')):
            its_, groups = inside[end, who], inside[end, who].reshape(-1, 5, *inside.shape[2:])
            alike = np.mean([(groups[:, a] * groups[:, b]).sum(axis=2).mean() for a in range(5) for b in range(a)])
            rows.append([start, name, round(repeated[start, name][0], 2), round(repeated[start, name][1], 2),
                         round(7 - float((its_[:, 1:] * its_[:, :-1]).sum(axis=2).mean()), 2), round(float(alike), 2)])
    return rows


def pairs(its: np.ndarray, inside: np.ndarray, drawn: np.ndarray, hits: np.ndarray) -> dict:
    """Two values of one loop against each other, all else alike; and the figure named beforehand, with its match against ANY (JDG-7)."""
    index, found = {tuple(one): i for i, one in enumerate(its)}, []

    def against(this: str, other: str, left: list, right: list) -> None:
        for end, name in enumerate(('TOP', 'WORST')):
            shares = (inside[end, left].mean(axis=0) - inside[end, right].mean(axis=0))
            alike = (inside[end, left] * inside[end, right]).sum(axis=2).mean()
            found.append([this, other, name, len(left), round(hits[end, left].mean(), 2), round(hits[end, right].mean(), 2),
                          round(lead(shares, drawn), 2), round(float(alike), 2)])

    def matched(change) -> tuple:
        both = [(i, index.get(tuple(change(list(one))))) for one, i in index.items() if change(list(one)) is not None]
        return [a for a, b in both if b is not None], [b for a, b in both if b is not None]

    def swap(place: int, old: str, new: str):
        return lambda one: None if one[place] != old else one[:place] + [new] + one[place + 1:]
    for size in ('small', 'large'):
        against(f'weighted circles ({size})', f'unweighted circles ({size})',
                *matched(swap(3, f'{size}_radius_weighted', f'{size}_radius_unweighted')))
    against('EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED', *matched(swap(2, 'EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED')))
    for vector in ('EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED', 'SAME_NUMBER_AVERAGE'):
        against(vector, 'ANY (a random direction)', *matched(lambda one, vector=vector: None if one[2] != vector else
                [one[0], 'NOT_USED' if one[0] == 'LAST_DRAW' else one[1], 'ANY', *one[3:]]))
    against('large circles', 'small circles', *matched(lambda one: None if 'large' not in one[3] else
                                                 [*one[:3], one[3].replace('large', 'small'), *one[4:]]))
    against('RECENT history', 'ALL history', *matched(swap(1, 'RECENT', 'ALL')))
    weighted = np.array(['_weighted' in one[3] for one in its])
    named = np.flatnonzero(weighted & (its[:, 2] != 'ANY'))
    match = [index[one[0], 'NOT_USED' if one[0] == 'LAST_DRAW' else one[1], 'ANY', *one[3:]] for one in its[named]]
    return {'pairs': found, 'named': [len(named), round(hits[0, named].mean(), 2), round(lead(inside[0, named].mean(axis=0), drawn), 2),
                                      len(named) // 3, round(hits[0, match].mean(), 2),
                                      round(lead(inside[0, named].mean(axis=0) - inside[0, match].mean(axis=0), drawn), 2)]}


def a_lot(spreads: float) -> str:
    """Whether a lead is more than luck commonly gives, in words; the page says it in the same way."""
    size = abs(spreads)
    return f'{"ordinary" if size <= 2 else "unusual" if size <= 3 else "very unusual"} ({spreads:+.2f})'


def so_many(average: float) -> str:
    if average < .01:
        return 'under 0.01'
    return f'{average:,.0f}' if average >= 10 else f'{average:.1f}' if average >= 1 else f'{average:.2f}'


def text(games: list) -> str:
    """The report in short: hits first, then points, over the marked draws."""
    out = ['PCF EXPERIMENT A: DO EARLIER DRAWS HELP US PICK? (R-062A, single prediction)', '',
           'SAMPLE ON INVENTED DRAWS: EVERY LEAD HERE IS LUCK.', '',
           'Seven particles fly over the board of numbers until circles round the numbers catch them. Where they start, and which',
           'way they fly, comes from earlier draws. The first seven numbers to catch one are a ticket, TOP. The particles fly on',
           'until seven numbers are left: a second ticket, WORST. We expect neither to do better than blind luck.', '',
           'WORDS',
           '  Hit: one main number right.   Recipe: one full set of choices, the seed included.',
           '  Entry: one recipe\'s TOP, or its WORST, followed through all the test draws.',
           '  8x4 9x2: Division 8 four times and Division 9 twice.   Points: a score for wins, not money; bigger wins score more.',
           '  Ordinary: luck often gives as much. The figure in brackets counts usual spreads; beyond 2 is unusual, beyond 3 very',
           '  unusual. Among many results side by side, one or two unusual ones are to be expected.', '',
           'This text ranks by hits, then points. The page beside it does any other order, and explains each part.']
    for one in games:
        prize = {(hits, more): (division, points) for hits, more, division, points in one['prizes']}
        draws, rows, law = one['marked'], [], np.array(one['luck']['hits'])
        mean, spread = mean_and_spread(law, draws)
        for recipe, codes in zip(one['recipes'], one['codes']):
            for end, code in zip(('TOP', 'WORST'), codes):
                got = [divmod(CODE.index(each), 4) for each in code[:draws] if each != '.']
                if got:
                    won = [prize[each][0] for each in got]
                    wins = ' '.join(f'{division}x{won.count(division)}' for division in range(1, 10) if won.count(division))
                    rows.append((recipe, end, sum(each[0] for each in got), sum(prize[each][1] for each in got), wins or '-'))
        named = one['named']
        out += ['', '=' * 118,
                f"{one['shown'].upper()}: the {draws} test draws, {one['first']} to {one['last']}. Blind luck gives an entry "
                f'{mean:.1f} hits, commonly within {spread:.0f} either way.', '=' * 118, '',
                '1. DID EARLIER DRAWS HELP?',
                f'  The {named[0]} recipes we named beforehand (weighted circles, direction from earlier draws) average {named[1]} hits '
                'with TOP.', f'  Against blind luck: {a_lot(named[2])}.',
                f'  The same recipes with random directions (ANY) average {named[4]}. The difference: {a_lot(named[5])}.', '',
                'TWO VERY SIMPLE CHOICES, TO COMPARE']
        out += [f'  {"the last draw again" if "LAST" in recipe[0] else "the most drawn" if end == "TOP" else "the least drawn":<22}'
                f'{hits:>4} hits {points:>3} points   {won}' for recipe, end, hits, points, won in rows if recipe[0].startswith('CONTROL')]
        ours = [row for row in rows if not row[0][0].startswith('CONTROL')]
        out += ['', '3. WHICH CHOICES DID BEST ON AVERAGE?']
        for i, loop in enumerate(LOOPS):
            out.append(f'  {loop.replace("_", " ")}')
            groups = {}
            for row in ours:
                groups.setdefault((row[0][i], row[1]), []).append(row)
            means = [(key, len(its), np.mean([row[2] for row in its]), np.mean([row[3] for row in its])) for key, its in groups.items()]
            for (value, end), many, hits, points in sorted(means, key=lambda each: (-each[2], -each[3])):
                spreads = one['levels'][f'{loop}|{value}'][int(end == 'WORST')]
                out.append(f'    {str(value):<30}{end:<6}{hits:8.2f} hits {points:6.2f} points   {hits - mean:+6.2f} hits against luck: '
                           f'{a_lot(spreads):<22} {many:>4} entries')
        tail = at_least(law, draws) * len(ours)
        out += ['', f'4. WHICH ENTRIES DID BEST OF ALL {len(ours):,}? (the first 20; the page has 100)',
                '  They look good because they are the best of so many. The last figure of the line says how many entries as good, or',
                '  better, luck alone gives among so many, on average.']
        for place, (recipe, end, hits, points, won) in enumerate(sorted(ours, key=lambda row: (-row[2], -row[3]))[:20], 1):
            out.append(f'  {place:>3} {end:<6}{hits:>4} hits {points:>3} points  {won:<18} {recipe[0]}, {recipe[1]}, {recipe[2]}, '
                       f'{recipe[3]}, {recipe[4]}%, seed {recipe[5]}: {so_many(tail[hits])}')
        out += ['', f"7. THE NUMBERS THE LEADERS PICK MOST FOR THE NEXT DRAW, {one['targets'][-1]} (the 100 best; how many pick each)"]
        tickets = {(tuple(recipe), end): ticket for recipe, its in zip(one['recipes'], one['next'])
                   for end, ticket in zip(('TOP', 'WORST'), its)}
        for name, order in (('hits', lambda row: (-row[2], -row[3])), ('points', lambda row: (-row[3], -row[2]))):
            its = [tickets[tuple(row[0]), row[1]].split(' + ') for row in sorted(ours, key=order)[:100]]
            picked = Counter(int(number) for main, *_ in its for number in main.split())
            seven = sorted(picked, key=lambda number: (-picked[number], number))[:7]
            balls = Counter(int(ball) for _, *extra in its for ball in extra)
            ball = min(balls, key=lambda number: (-balls[number], number)) if balls else None
            out.append(f'  the best on {name:<7} {"  ".join(f"{number} ({picked[number]})" for number in sorted(seven))}'
                       + (f'   Powerball {ball} ({balls[ball]})' if balls else ''))
        luck = one['favourites']['draws'] * mean / draws
        out.append(f'  Blind tickets would give a number about {700 / one["numbers"]:.0f}. Such tickets, tried on the last '
                   f'{one["favourites"]["draws"]} test draws, got {one["favourites"]["hits"]} and {one["favourites"]["points"]} hits; '
                   f'blind luck averages {luck:.1f}.')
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
