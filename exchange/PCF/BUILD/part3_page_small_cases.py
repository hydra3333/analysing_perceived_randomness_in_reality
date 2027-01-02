"""PCF (R-062), step 7a, part 3, after the reviewer's turn 41: the page and the text beside each other where little is there.

Small invented databases are made by the tests' own means (ten test draws) and changed in memory; of each the page and the text are made,
and the page is opened in Chrome. Held, in each case: the page has no error; its favourites for the next draw are the text's, number by
number, with the same count of leaders and the same words on who is left out; its look back gives the text's figures; section 1 has the
text's figures and says the same of ANY. And what each case is for, one line each. Last, an ID typed in, and the order by wins in a
division that nobody won.
In the cloud, with Chrome, playwright and gcc.   Run from anywhere:   python3 -B part3_page_small_cases.py"""
import contextlib
import json
import re
import sqlite3
import sys
import tempfile
from pathlib import Path
from unittest import mock

from playwright.sync_api import sync_playwright

TREE = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
sys.path[:0] = [str(TREE / 'tests')]
import pcf_fixtures                                                     # noqa: E402,F401  (it builds the C file and sets the paths)
import pcf_report                                                       # noqa: E402
import pcf_rules as rules                                               # noqa: E402
import pcf_source                                                       # noqa: E402
from test_pcf_report import FIRST, LIMITS, MARKED, copied, made         # noqa: E402

CHROME = '/usr/bin/google-chrome'
PB, OZ = rules.POWERBALL, rules.OZLOTTO
NEXT = '(SELECT MAX(tgt_number) FROM target) * 100000000'
BEST = "(SELECT recipe FROM v_total WHERE kind = 'COMBINATION' ORDER BY hits DESC, points DESC LIMIT 2)"
# (the name, the game, the lists, what is changed in the database, limit of the leaders, what the page must say, and must not)
ONE = {loop: values[:1] for loop, values in FIRST.items()}
NO_ANY = FIRST | {rules.VECTOR: ['EXIT_PLACE_AVERAGE', 'SAME_NUMBER_AVERAGE']}
CASES = (
    ('all is there', PB, FIRST, (), 100, ('say7b', 'the 100 entries'), ('say7b', 'no ticket for it')),
    ('the best have no ticket for the next draw', PB, FIRST, (f'DELETE FROM ticket WHERE tkt_prd_id - {NEXT} IN {BEST}',), 7,
     ('say7b', 'have no ticket for it: a value of theirs was not on the lists then. They are left out here.'), None),
    ('the same in Oz Lotto', OZ, FIRST, (f'DELETE FROM ticket WHERE tkt_prd_id - {NEXT} IN {BEST}',), 7, ('say7b', 'the 7 entries'), None),
    ('nobody has a ticket for the next draw', OZ, FIRST, (f'DELETE FROM ticket WHERE tkt_prd_id > {NEXT}',), 100,
     ('say7b', 'We tried such tickets on the test draws.'), None),
    ('one recipe alone', OZ, ONE, (), 100, ('say7b', 'the 2 leaders of that moment'), ('say1', 'with a random direction (ANY) average')),
    ('no ANY', PB, NO_ANY, (), 100, ('say1', 'it needs 180 threes of recipes, and 0 are there'), ('say1', 'The gap to the random')),
    ('a recipe stopped after six draws', PB, FIRST, (
        'DELETE FROM score WHERE scr_prd_id % 100000000 = 10410201 AND scr_prd_id / 100000000 > 1593',
        'DELETE FROM ticket WHERE tkt_prd_id % 100000000 = 10410201 AND tkt_prd_id / 100000000 BETWEEN 1594 AND 1597'), 100, ('cover',
         'They are in no comparison over all the test draws.'), None),
    ('every ticket of a draw alike', OZ, FIRST, (
        'UPDATE ticket SET tkt_numbers = (SELECT other.tkt_numbers FROM ticket AS other WHERE other.tkt_end = ticket.tkt_end AND '
        'other.tkt_prd_id = ticket.tkt_prd_id / 100000000 * 100000000 + 10410201)',), 100, ('pairs', 'no difference to measure'),
     ('pairs', 'ordinary')),
)


def squeezed(text: str) -> str:
    """Text with single blanks."""
    return ' '.join(text.split())


def the_same(page, text: str) -> list:
    """What the page and the text say differently of sections 1 and 7."""
    odd, flat = [], squeezed(text)
    words = {name: squeezed(page.locator(f'#{name}').inner_text()) for name in ('say1', 'say7b')}
    rows = page.evaluate("[...document.querySelectorAll('#picked tr')].slice(3).map(row => [...row.cells].map(one => one.innerText))")
    for column, name in ((1, 'hits'), (3, 'points')):
        line = re.search(rf'(?m)^  the best on {name:<7} (.*)$', text)
        if bool(line) != bool(rows):
            odd.append((name, 'only one of them has the favourites'))
        elif line:
            counts = {int(row[0]): int(row[column]) for row in rows}
            there = {int(a): int(b) for a, b in re.findall(r'(\d+) \((\d+)\)', line[1].split('Powerball')[0])}
            if any(counts[number] != many for number, many in there.items()) or sorted(there) != sorted(
                    sorted(counts, key=lambda number: (-counts[number], number))[:7]):
                odd.append((name, there, counts))
    for pattern in (r'[\d,]+ entr\w+ ha\w+ no ticket for it: [^.]*\.', r'the (\d+) leaders of that moment'):
        its = [re.search(pattern, its) and re.search(pattern, its)[0] for its in (flat, words['say7b'])]
        if its[0] != its[1]:
            odd.append(its)
    leaders = re.search(r'of the (\d+) best, how many', flat)
    if leaders and f'We took the {leaders[1]} entries' not in words['say7b']:
        odd.append(('so many leaders', leaders[1], words['say7b'][:80]))
    back = re.search(r'the best on hits (\d+) hits.*?the best on points (\d+) hits', flat)
    if re.findall(r'The leaders by hits got (\d+) hits.*?the leaders by points (\d+) hits', words['say7b']) != [back.groups()]:
        odd.append(('the look back', back.groups()))
    for pattern in (r'average (\d+\.\d\d) hits', r'it needs \d+ threes of recipes, and \d+ are there', r'\(ANY\) average [\d.]+'):
        its = [re.search(pattern, its) and re.search(pattern, its)[0] for its in (flat, words['say1'])]
        if its[0] != its[1]:
            odd.append(its)
    return odd


def main() -> None:
    faults = 0
    with tempfile.TemporaryDirectory() as name, mock.patch.dict(pcf_source.MARKED, MARKED), mock.patch.multiple(pcf_report, WAIT=4), \
            sync_playwright() as play:
        browser, kept = play.chromium.launch(executable_path=CHROME, args=['--no-sandbox']), {}
        page, errors = browser.new_page(viewport={'width': 1400, 'height': 900}), []
        page.on('pageerror', lambda fault: errors.append(str(fault)))
        for at, (what, game, lists, changes, limit, there, not_there) in enumerate(CASES):
            key = game, str(lists)
            if key not in kept:
                folder = Path(name) / str(at)
                folder.mkdir()
                kept[key] = made(folder, game, runs=((lists, 0),))
            with contextlib.closing(sqlite3.connect(kept[key])) as whole, copied(whole) as base:
                for change in changes:
                    base.execute(change)
                one, limits = pcf_report.facts_of(base, 1), LIMITS | {'FAVOURITES_OF_THE_BEST': limit}
                html, text = Path(name) / f'{at}.html', pcf_report.text_of_report([one], '', limits)
                html.write_text(pcf_report.page_of([one], limits))
                page.goto(html.as_uri())
                odd = the_same(page, text)
                said = squeezed(page.locator(f'#{there[0]}').inner_text())
                odd += [] if there[1] in said else [('not said', there, said[:400])]
                if not_there and not_there[1] in squeezed(page.locator(f'#{not_there[0]}').inner_text()):
                    odd.append(('said', not_there))
                if 'stopped' in what:
                    odd += partly(page, base)
                if at == 0:
                    odd += typed_in(page, base) + nobody_won(page)
                odd += errors
                errors.clear()
            faults += len(odd)
            print(f'{what}: {"as it should be" if not odd else json.dumps(odd)[:1200]}', flush=True)
        browser.close()
    print(f'{len(CASES)} cases; not as they should be: {faults}')


def partly(page, base: sqlite3.Connection) -> list:
    """The entry that has the first six draws alone, chosen over those six: no chart, and a question that finds its ticket."""
    page.locator('.window').first.select_option('own')
    for name, draw in (('from', '1588'), ('to', '1593')):
        page.locator(f'.{name}').first.fill(draw)
        page.locator(f'.{name}').first.press('Enter')
    page.select_option('#best', '99999')
    place = page.evaluate('G.ids.indexOf(10410201)')
    page.locator(f'#hundred tr[data-row="{place},0"]').click()
    said, odd = squeezed(page.locator('#say6').inner_text()), []
    if 'This entry has no ticket for 4 of the 10 test draws' not in said or page.locator('#chart svg').count():
        odd.append(('the chart', said))
    question = page.locator('#sql').inner_text()
    if 'prediction = 159310410201 ' not in question or not base.execute(question).fetchall():
        odd.append(('the question', question))
    if 'it picks' not in page.locator('#recipe').inner_text():
        odd.append(('its next ticket', page.locator('#recipe').inner_text()))
    return odd


def typed_in(page, base: sqlite3.Connection) -> list:
    """An ID typed into section 6 shows that recipe: its settings, its words as the database has them, and its own question. One that is not
    there is said to be not there, and what is shown stays."""
    page.select_option('#itsend', '1')
    page.locator('#typed').fill('21220202')
    page.locator('#typed').press('Enter')
    words, = base.execute('SELECT words FROM v_recipe WHERE recipe = 21220202').fetchone()
    said, odd = squeezed(page.locator('#recipe').inner_text()), []
    wanted = f'Showing WORST of 21220202: MOST_DRAWN, RECENT, EXIT_PLACE_AVERAGE_REVERSED, small_radius_weighted, 20%, seed 2. {words}'
    if not said.startswith(wanted) or 'prediction = 159721220202 ' not in page.locator('#sql').inner_text():
        odd.append(('the ID typed in', said))
    page.locator('#typed').fill('21220206')
    page.locator('#typed').press('Enter')
    if '21220206 is not in this database.' not in page.locator('#unknown').inner_text() or squeezed(
            page.locator('#recipe').inner_text()) != said:
        odd.append(('an ID that is not there', page.locator('#unknown').inner_text()))
    return odd


def nobody_won(page) -> list:
    """The order by wins in Division 1, which nobody won: both sections say so, and the order is by hits."""
    page.locator('.by').first.select_option('division1')
    words = 'No entry won in Division 1 over these draws, so the order is by hits alone.'
    odd = [name for name in ('say3', 'say4') if words not in squeezed(page.locator(f'#{name}').inner_text())]
    hits = page.evaluate("[...document.querySelectorAll('#hundred tr[data-row]')].map(row => +row.cells[3].innerText)")
    return odd + ([] if hits == sorted(hits, reverse=True) else ['not by hits'])


if __name__ == '__main__':
    main()
