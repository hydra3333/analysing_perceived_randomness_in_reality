"""Fixtures for the updater's tests: the updater loaded with a fetcher that refuses, invented pages and invented trees.

What this file is for
    tests/test_research_updater.py runs DEV's results updater on invented results pages, in trees that hold
    invented results only. The helpers it needs are here. They were in deploy/compare_updater_with_frozen.py, the
    tool that compared the updater with the first system's reviewed one; that comparison was made and passed
    (decision log entry 357), and the tool was retired at the tidy of 1 December 2026 (RAT-108; read it from the
    tag before_tidy_20261201). The helpers were moved here unchanged. No helper reaches a website: the class that
    starts a real browser is replaced by one that refuses, and every page is made from invented draws by a formula.

Which of the project's own modules it uses
    none by import: it loads the updater from its file.

What uses it
    tests/test_research_updater.py.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import date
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
    while module.derived_date(game, number) <= b:
        day = module.derived_date(game, number)
        if a <= day <= b and not (what == 'skipped' and number == which):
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
    order; ('skipped', draw) the page leaves that draw out; ('repeated', draw) that draw shows a number twice;
    ('label', draw) the label before that draw's secondary numbers is missing.
    """

    def __init__(self, module, plant=None):
        """module: the updater whose own page parser reads the pages."""
        self.module, self.plant = module, plant

    def fetch(self, game, a, b, **mode_h):
        """The draws the invented page for a game and the dates a..b shows, read by the updater's own parser.
        mode_h: what the frozen updater passes besides (its quarantine switch), handed on unchanged."""
        return self.module.parse_gov(game, page_text(self.module, game, a, b, self.plant), a, b, **mode_h)


def make_tree(module, folder: Path, held: dict, frozen: bool) -> Path:
    """An invented tree holding each game's results through held[game], written by the updater's own functions.
    For the frozen updater the owner records of an opened and sealed holdout are planted too (invented, and
    holding no draw value), so that it is in its ordinary state after Mode H."""
    for game in module.ERAS:
        draws = [module.Draw(game, number, module.derived_date(game, number).isoformat(),
                             *(tuple(part) for part in invented_draw(game, number)))
                 for number in range(module.ERAS[game].first_draw, held[game] + 1)]
        store = module.Store(folder, game)
        store.dir.mkdir(parents=True, exist_ok=True)
        digest = module.write_new(store.master, module.to_csv_bytes(game, draws))
        store.append_ledger({'version': 1, 'utc': 't', 'action': 'INIT', 'master_sha256': digest,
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
