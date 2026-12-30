"""Fixtures for the updater's tests: the updater loaded with a fetcher that refuses, invented pages and invented trees.

What this file is for
    tests/test_research_updater.py runs DEV's results updater on invented results pages, in trees that hold
    invented results only. The helpers it needs are here. They were in infrastructure/deploy/compare_updater_with_frozen.py, the
    tool that compared the updater with the first system's reviewed one; that comparison was made and passed
    (decision log entry 357), and the tool was retired at the tidy of 1 December 2026 (RAT-108; read it from the
    tag before_tidy_20261201). The helpers were moved here unchanged. No helper reaches a website: the class that
    starts a real browser is replaced by one that refuses, and every page is made from invented draws by a formula.

    Since RAT-157 the pages can also be asked for more than one search (a catch-up, a first fill), can show a
    draw a week late or nothing before a given day, and note every search they were asked for; and a tree can be
    made for some of the games only, or with a draw whose recorded date is off the weekly rule.

Which of the project's own modules it uses
    none by import: it loads the updater from its file. (The updater itself imports the games' definitions and
    the research folder's name from this tree's own code, so the tests run with this tree's src and src/methods
    on Python's path, as every test of the living system does.)

What uses it
    tests/test_research_updater.py.
"""
from __future__ import annotations

import csv
import importlib.util
import json
import sys
from datetime import date, timedelta
from pathlib import Path

NEW_FILE = Path(__file__).resolve().parents[1] / 'src' / 'updater' / 'results_updater.py'

# The day every invented update is made on, and the last draw each invented tree holds before it.
TODAY = date(2027, 1, 20)
HELD = {'POWERBALL': 1590, 'OZLOTTO': 1700}


def load(path: Path, name: str):
    """Load an updater from its file as a module of the given name, and replace its real fetcher by one that
    refuses, so that nothing in this comparison can start a browser."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    class NoBrowser:
        """Stands in for the real fetcher: the comparison never fetches."""

        def __init__(self, *arguments):
            """Refuse to be made."""
            raise RuntimeError('the comparison never starts a browser')

    module.BrowserFetcher = NoBrowser
    return module


def ledger_lines(ledger: Path) -> list[dict]:
    """A ledger's lines as records, oldest first, for example [{'version': '1', 'action': 'INIT', ...}]: read
    plainly, for a test's own assertions about what the updater wrote. (The software's check of a ledger is
    research.reader.accepted_last_line; this helper checks nothing.)"""
    with ledger.open(newline='', encoding='ascii') as stream:
        return list(csv.DictReader(stream))


def invented_draw(game: str, number: int) -> tuple:
    """An invented draw by a formula (never a real one): (the seven main numbers, the secondary numbers)."""
    highest = 35 if game == 'POWERBALL' else 47
    main = []
    for k in range(7):
        x = ((number * 7 + k * 5) % highest) + 1
        while x in main:
            x = x % highest + 1
        main.append(x)
    if game == 'POWERBALL':
        return main, [(number % 20) + 1]
    secondary, x = [], (number * 3) % 47 + 1
    while len(secondary) < 3:
        if x not in main and x not in secondary:
            secondary.append(x)
        x = x % 47 + 1
    return main, secondary


def page_text(module, game: str, a, b, plant=None) -> str:
    """The visible text of an invented results page for a game and the dates a..b, as the real page reads.
    module: the updater whose calendar is used.  plant: see InventedPages."""
    lines, number = [], module.ERAS[game].first_draw
    what, which = plant or (None, None)
    left_out = set(which) if what == 'skipped' and not isinstance(which, int) else {which} if what == 'skipped' else ()
    while module.derived_date(game, number) <= b:
        day = module.derived_date(game, number)
        if what == 'redated' and number == which:
            day += timedelta(days=7)
        if a <= day <= b and number not in left_out and not (what == 'nothing_before' and day < which):
            main, secondary = invented_draw(game, number)
            if number == which and what == 'differs':
                main = main[1:] + main[:1]
            if number == which and what == 'repeated':
                main = main[:6] + main[:1]
            label = 'Powerball:' if game == 'POWERBALL' else 'Supplementary numbers:'
            heading = f'{day.strftime("%A")} {day.day} {module.MONTH_NAMES[day.month - 1]} {day.year}'
            lines += [f'Draw {number}', heading, 'Winning numbers:', *map(str, main),
                      *([] if number == which and what == 'label' else [label]), *map(str, secondary),
                      'View prizes']
        number += 1
    return '\n'.join(lines)


class InventedPages:
    """A fetcher that reads invented results pages instead of the website, for one updater.

    plant: None, or what is wrong with the pages: ('differs', draw) the main numbers of that draw are in another
    order; ('skipped', draw) the page leaves that draw out (or, given several draws, all of them); ('repeated',
    draw) that draw shows a number twice; ('label', draw) the label before that draw's secondary numbers is
    missing; ('redated', draw) that draw is shown a week after its date by the weekly rule; ('nothing_before',
    day) the pages show no draw dated before that day, as a source that no longer serves its early history would.
    games: None, or the games the plant applies to (the other games' pages are then as they should be).
    asked: every search the pages were asked for, as (game, first date, last date), in order.
    """

    def __init__(self, module, plant=None, games=None):
        """module: the updater whose own page parser reads the pages."""
        self.module, self.plant, self.games, self.asked = module, plant, games, []

    def fetch(self, game, a, b, **mode_h):
        """The draws the invented page for a game and the dates a..b shows, read by the updater's own parser.
        mode_h: what the frozen updater passes besides (its quarantine switch), handed on unchanged."""
        self.asked.append((game, a, b))
        plant = self.plant if self.games is None or game in self.games else None
        return self.module.parse_gov(game, page_text(self.module, game, a, b, plant), a, b, **mode_h)


def invented_draws(module, game: str, last: int, a_week_late: int | None = None) -> list:
    """The invented draws of a game from its first through `last`, as the updater's own Draw records, each dated
    by the weekly rule; a_week_late: one draw whose recorded date is a week after that (a date off the weekly
    rule, which the updater accepts with a warning)."""
    return [module.Draw(game, number, (module.derived_date(game, number)
                                       + timedelta(days=7 if number == a_week_late else 0)).isoformat(),
                        *(tuple(part) for part in invented_draw(game, number)))
            for number in range(module.ERAS[game].first_draw, last + 1)]


def make_tree(module, folder: Path, held: dict, frozen: bool, a_week_late: int | None = None) -> Path:
    """An invented tree holding each game's results through held[game], written by the updater's own functions
    (a game that held does not name gets no results file and no ledger).  a_week_late: see invented_draws.
    For the frozen updater the owner records of an opened and sealed holdout are planted too (invented, and
    holding no draw value), so that it is in its ordinary state after Mode H."""
    for game in module.ERAS:
        if game not in held:
            continue
        draws = invented_draws(module, game, held[game], a_week_late)
        store = module.Store(folder, game)
        store.dir.mkdir(parents=True, exist_ok=True)
        digest = module.write_new(store.master, module.to_csv_bytes(game, draws))
        store.create_ledger({'version': 1, 'utc': 't', 'action': 'INIT', 'master_sha256': digest,
                             'first_draw': draws[0].number, 'last_draw': held[game], 'draw_count': len(draws),
                             'added_count': len(draws), 'tool_version': 'invented'})
        if frozen:
            batch = 'wf-' + '0' * 32
            holdout = folder / 'results' / 'real' / 'holdout'
            (holdout / 'wf_batches' / game / batch).mkdir(parents=True)
            (holdout / game).mkdir(parents=True)
            for path, record in (
                    (folder / 'source_data' / f'HOLDOUT_OPENED_{game}.json',
                     {'schema': 'HOLDOUT_OPENED_V1', 'game': game, 'opened_utc': 'x', 'study_manifest_sha256': 'b' * 64,
                      'owner_statement': 'opened', 'freeze_version': 1, 'freeze_master_sha256': digest}),
                    (holdout / game / 'MODE_H_BATCH_ID.json',
                     {'schema': module.BATCH_ID_SCHEMA, 'game_id': game, 'batch_id': batch}),
                    (holdout / 'wf_batches' / game / batch / 'MODE_H_SEALED.json',
                     {'schema': module.SEAL_SCHEMA, 'batch_id': batch})):
                path.write_bytes(json.dumps(record).encode('ascii'))
    return folder
