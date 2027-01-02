"""PCF (R-062), step 7a, part 3: what the page shows in a browser, beside plain SQL on the databases it was made from.

A short run on an invented history is made as the command makes it (66 recipes, the 200 test draws and two later ones, both games), and the
page of its ZIP is opened in Chrome. Then, by the page's own controls: every order, TOP, WORST and both, every choice of draws and a run of
draws of his own: the table of the best entries whole, row by row, with its ranks; and the groups of the choices, every level opened, in
several orders of the loops, with their averages. Then the favourites, number by number, the chart's last point, and the next tickets.
Last, one single score is changed in a copy of the page, and the same comparison must notice it.
In the cloud, with Chrome and playwright.   Run from anywhere:   python3 -B part3_page_against_sql.py"""
import re
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
from itertools import product
from pathlib import Path

from playwright.sync_api import sync_playwright

from part2_whole_run import BUILD_C
from part2_windows_rehearsal import shorten, tree

CHROME = '/usr/bin/google-chrome'
LOOPS = ('starting_numbers', 'history', 'vector', 'circle', 'share', 'seed')
ROWS = '''id => [...document.querySelectorAll('#' + id + ' tr')].map(row => [row.dataset.row || '', ...[...row.cells].map(cell =>
  cell.innerText.replace(/\\s+/g, ' ').trim())])'''


def entries(base: sqlite3.Connection, first: int, last: int) -> dict:
    """{(recipe, end): (hits, points, points as if, extra, {division: wins})} over some draws, of the combinations."""
    found = {}
    for recipe, end, hits, points, asif, extra, division in base.execute(
            "SELECT recipe, \"end\", hits, points, points_as_if, extra, division FROM v_ticket WHERE kind = 'COMBINATION' AND "
            'hits IS NOT NULL AND target BETWEEN ? AND ?', (first, last)):
        its = found.setdefault((recipe, end), [0, 0, 0, 0, {}])
        for place, value in enumerate((hits, points, asif, extra)):
            its[place] += value
        if division:
            its[4][division] = its[4].get(division, 0) + 1
    return found


def order_of(by: str, mean: float):
    """What an order goes by: a function of an entry's sums that gives (first, then), the larger the better."""
    if by == 'apart':
        return lambda its: (round(abs(its[0] - mean), 6), round(its[0] - mean, 6))
    if by.startswith('division'):
        return lambda its: (its[4].get(int(by[8:]), 0), its[0])
    return lambda its: {'hits': (its[0], its[1]), 'points': (its[1], its[0]), 'asif': (its[2], its[0])}[by]


def compare(page, base: sqlite3.Connection, game: str, chosen: dict) -> tuple:
    """(how many figures were compared, what was not the same) with the page's controls set as chosen."""
    ids, names = page.evaluate('G.ids'), {recipe: its for recipe, *its in base.execute(f'SELECT recipe, {", ".join(LOOPS)} FROM v_recipe')}
    (first, last), by, end = chosen['draws'], chosen['by'], chosen['end']
    its = {key: one for key, one in entries(base, first, last).items() if end in ('BOTH', key[1])}
    mean = (last - first + 1) * 49 / (35 if game == 'POWERBALL' else 47)
    worth, odd, seen = order_of(by, mean), [], 0
    wanted = sorted(its.values(), key=lambda one: [-x for x in worth(one)])
    shown = [row for row in page.evaluate(ROWS, 'hundred') if row[0]]
    if len(shown) != len(its):
        odd.append(('so many rows', len(shown), len(its)))
    extra = game == 'POWERBALL'
    for place, row in enumerate(shown):
        recipe, which = map(int, row[0].split(','))
        one = its[ids[recipe], ('TOP', 'WORST')[which]]
        better = sum(worth(other) > worth(one) for other in its.values())
        level = sum(worth(other) == worth(one) for other in its.values())
        told = ['=' * (level > 1) + str(better + 1), ('TOP', 'WORST')[which], str(one[0]), str(one[1]), *([str(one[2])] if extra else []),
                str(one[3]), ' '.join(f'{division}x{many}' for division, many in sorted(one[4].items())) or '-']
        seen += len(told)
        if row[1:len(told) + 1] != told or worth(one) != worth(wanted[place]):
            odd.append((row[:len(told) + 1], told))
    # the groups of the choices: every level, its averages over all its entries, in order
    groups = {}
    for (recipe, which), one in its.items():
        values = [names[recipe][loop] for loop in chosen['loops']]
        for depth in range(len(values)):
            key = (values[0], which) if end == 'BOTH' else (values[0], which), *values[1:depth + 1]
            groups.setdefault(key, []).append(one)
    rows = [row for row in page.evaluate(ROWS, 'levels')[2:] if len(row) > 5]
    seen += 4 * len(rows)
    found = sorted((row[3], int(row[4].replace(',', '')), row[5], row[6]) for row in rows)
    wanted = sorted((key[0][1], len(some), *(f'{sum(one[at] for one in some) / len(some) + 1e-9:.2f}' for at in (0, 1)))
                    for key, some in groups.items())
    if found != wanted:
        odd.append(('groups', len(found), len(wanted), [one for one in found if one not in wanted][:3],
                    [one for one in wanted if one not in found][:3]))
    return seen, odd


def through_the_controls(page, bases: dict, short: bool = False) -> tuple:
    """(how many pages were compared, how many figures, what was not the same). short: one page for each game alone."""
    pages, figures, odd, loops = 0, 0, [], page.evaluate('state.order')
    for at, (game, base) in enumerate(bases.items()):
        page.select_option('#game', str(at))
        first, marked, last = base.execute('SELECT exp_first_marked, exp_last_marked, (SELECT MAX(drw_number) FROM draw) FROM '
                                           'experiment').fetchone()
        for name in ('second', 'deeper', 'best'):
            page.select_option(f'#{name}', '99999')
        orders = ['hits', 'points', 'apart', *(['asif'] if game == 'POWERBALL' else []),
                  *(f'division{one}' for one in range(1, 10 if game == 'POWERBALL' else 8))]
        windows = {'marked': (first, marked), 'half': (marked - 99, marked), 'since': (marked + 1, last), 'own': (first + 20, first + 52)}
        for by, end, window in product(orders, ('BOTH', 'TOP', 'WORST'), windows):
            page.locator('.by').first.select_option(by)
            page.locator('.end').first.select_option(end)
            page.locator('.window').first.select_option(window)
            if window == 'own':
                for name, draw in (('from', windows['own'][0]), ('to', windows['own'][1])):
                    page.locator(f'.{name}').first.fill(str(draw))
                    page.locator(f'.{name}').first.dispatch_event('change')
            page.locator('#order button[data-move="2,-1"]').click()                         # another order of the loops each time
            page.locator('#order button[data-move="0,1"]').click()
            loops[1], loops[2] = loops[2], loops[1]
            loops[0], loops[1] = loops[1], loops[0]
            while page.locator('#levels button[aria-expanded="false"]').count():
                page.evaluate("document.querySelectorAll('#levels button[aria-expanded=\"false\"]').forEach(one => state.open.add("
                              'one.dataset.open)); levels()')
            many, wrong = compare(page, base, game, {'draws': windows[window], 'by': by, 'end': end, 'loops': loops})
            pages, figures = pages + 1, figures + many
            odd += [(game, by, end, window, one) for one in wrong]
            if short:
                break
        if not short:
            odd += [(game, one) for one in the_rest(page, base, game, first, marked)]
    return pages, figures, odd


def the_rest(page, base: sqlite3.Connection, game: str, first: int, marked: int) -> list:
    """What is not the same in the favourites, the next tickets and the chart, for all the test draws, by hits."""
    page.locator('.by').first.select_option('hits')
    page.locator('.end').first.select_option('BOTH')
    page.locator('.window').first.select_option('marked')
    ids, odd = page.evaluate('G.ids'), []
    its = entries(base, first, marked)
    tickets = {(recipe, end): (seven, ball) for recipe, end, seven, ball in base.execute(
        "SELECT recipe, \"end\", numbers, powerball FROM v_ticket WHERE part = 'NEXT'")}
    place = {recipe: at for at, recipe in enumerate(ids)}
    picked = {row[1]: (row[2], row[4]) for row in page.evaluate(ROWS, 'picked')[3:]}
    for column, key in enumerate((lambda one: (-its[one][0], -its[one][1]), lambda one: (-its[one][1], -its[one][0]))):
        leaders = sorted(its, key=lambda one: (*key(one), one[1] == 'WORST', place[one[0]]))[:100]
        counts = {}
        for one in leaders:
            for number in tickets[one][0].split():
                counts[number] = counts.get(number, 0) + 1
        wrong = {number: (shown[column], counts.get(number, 0)) for number, shown in picked.items()
                 if shown[column] != str(counts.get(number, 0))}
        if wrong or len(picked) != (35 if game == 'POWERBALL' else 47):
            odd.append(('favourites', column, wrong))
    for row in page.evaluate(ROWS, 'next')[1:]:
        _, _, end, seven, *more = row
        there = {(one[0], str(one[1])) for (_, which), one in tickets.items() if which == end}
        if (seven, more[0] if game == 'POWERBALL' else 'None') not in there:
            odd.append(('next', row))
    best = page.locator('#hundred tr[data-row]').nth(3)
    recipe, which = map(int, best.get_attribute('data-row').split(','))
    best.click()
    its_own = its[ids[recipe], ('TOP', 'WORST')[which]]
    for score, value in (('hits', f'{its_own[0]} hits'), ('points', f'{its_own[1]} points')):
        page.select_option('#scores', score)
        if f'It ended with {value} where luck averages' not in page.locator('#say6').inner_text():
            odd.append(('chart', score, value, page.locator('#say6').inner_text()[:300]))
    question = page.locator('#sql').inner_text()
    met = base.execute(question).fetchall()
    caught = [number for _, number, _, _, outcome in met if outcome == 'CAUGHT'][:7]
    top, = base.execute("SELECT numbers FROM v_ticket WHERE prediction = ? AND \"end\" = 'TOP'",
                        (int(re.search(r'prediction = (\d+)', question)[1]),)).fetchone()
    if sorted(caught) != sorted(map(int, top.split())):
        odd.append(('the question of section 8', caught, top))
    return odd


def main() -> None:
    with tempfile.TemporaryDirectory() as name:
        made = tree(Path(name), 'page_DEV', 2)
        shorten(made)
        subprocess.run([sys.executable, '-B', '-c', BUILD_C], cwd=made, check=True)
        said = subprocess.run([sys.executable, '-I', '-B', str(made / 'DB/PCF/pcf_run.py'), 'INVENTED', '6202'], capture_output=True,
                              text=True, check=True).stdout
        report = Path(re.search(r'(?m)^REPORT: (.*\.zip), ', said)[1])
        with zipfile.ZipFile(report) as its:
            its.extractall(name)
        html = next(Path(name).glob('*.html'))
        text = html.read_text('ascii')
        where = text.index('"codes":[["') + len('"codes":[["') + 20
        changed = html.with_name('changed.html')
        changed.write_text(text[:where] + ('4' if text[where] != '4' else '8') + text[where + 1:])
        bases = {game: sqlite3.connect(next(report.parents[1].glob(f'*{game}*.sqlite'))) for game in ('POWERBALL', 'OZLOTTO')}
        with sync_playwright() as play:
            browser = play.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
            page, errors = browser.new_page(viewport={'width': 1400, 'height': 900}), []
            page.on('pageerror', lambda fault: errors.append(str(fault)))
            page.goto(html.as_uri())
            pages, figures, odd = through_the_controls(page, bases)
            print(f'{report.name}: {html.stat().st_size / 1e6:.2f} MB; {pages} choices of order, ticket and draws, {figures:,} figures '
                  f'compared with SQL. Errors on the page: {errors or "none"}. Not the same: {len(odd)}')
            for one in odd[:12]:
                print('   ', one)
            page.goto(changed.as_uri())
            _, _, odd = through_the_controls(page, bases, short=True)
            print(f'One score changed in a copy of the page: {"noticed" if odd else "NOT NOTICED"}: {str(odd[:1])[:200]}')
            browser.close()
        for base in bases.values():
            base.close()


if __name__ == '__main__':
    main()
