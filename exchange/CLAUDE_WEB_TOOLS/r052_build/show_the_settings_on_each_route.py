"""R-052 stage 4: the settings actually in force on each route into a results database, read back from SQLite.

What this file is for
    Paper A's section 4.5 has a table of the settings each route has. The reviewer asked (R10, 24 December 2026) that
    they be shown read back, not only set. This makes a small invented database in a temporary tree and, on each
    route, asks SQLite for its foreign keys, recursive triggers, journal mode and synchronous setting, and whether it
    takes a double-quoted text as a text; and prints them. Through DB_QUERY it asks by a file of SQL, as the owner
    would. The shell is a Windows program: where it is not run, that is said, and nothing is claimed for it.
Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 4.5, the table of settings.
Which of the project's own modules it uses
    db_writer, db_session, db_query, db_open (DB/system/); db_fixtures, test_research_db_definitions (tests/)
What uses it
    Nothing: it is evidence. On Windows it starts the shipped shell too.
    Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:tests:deploy:DB/system:.
"""
import re
import sqlite3
import subprocess
import sys
import unittest
from unittest import mock

import db_open
import db_query
import db_session
import db_writer
from db_fixtures import GAME, DatabaseCase, printed
from test_research_db_definitions import definition_text

NAMES = ('foreign_keys', 'recursive_triggers', 'journal_mode', 'synchronous')
EXPECTED = {'the loader, while loading': ('1', '1', 'off', '0', 'refused'),
            'in memory': ('1', '1', 'memory', '2', 'a text')}
ORDINARY = ('1', '1', 'delete', '2', 'a text')
RESULTS = []


def quoted(database) -> str:
    """Whether a connection takes "no such field" for a text, as SQLite does by default, or refuses it."""
    try:
        database.execute('SELECT "no such field"')
        return 'a text'
    except sqlite3.Error:
        return 'refused'


def show(route: str, found: tuple, due: tuple) -> None:
    """Print one route's settings and whether they are those of the design's table."""
    RESULTS.append(found == due)
    print(f'  {"yes" if found == due else "NO "}  {route:<44}' + ''.join(f'{value:<10}' for value in found))


class Routes(DatabaseCase):
    """Each route in turn on one invented database."""

    def runTest(self):
        """Read the settings back on every route."""
        print('       ' + f'{"route":<44}' + ''.join(f'{name:<10}' for name in ('foreign', 'recursive', 'journal',
                                                                              'synchron.', '"text"')))
        database = db_writer.open_new(self.root / 'loading.sqlite', definition_text(GAME))
        show('the loader, while loading', (*map(str, db_writer.settings_of(database).values()), quoted(database)),
             EXPECTED['the loader, while loading'])
        database.close()
        with mock.patch.object(db_session, 'installed_ram', return_value=db_session.GIGABYTE):
            for route, options in (('the helper (and DB_SAVE, which uses it)', {}), ('the helper, read-only',
                                   {'readonly': True}), ('the helper, in memory', {'memory': True})):
                database = db_session.connect(GAME, tree_folder=self.made, say=lambda line: None, **options)
                show(route, (*map(str, db_writer.settings_of(database).values()), quoted(database)),
                     EXPECTED['in memory'] if options.get('memory') else ORDINARY)
                database.close()
            sql = self.db / 'settings.sql'
            sql.write_text('SELECT ' + ', '.join(f'(SELECT * FROM pragma_{name}) AS {name}' for name in NAMES)
                           + ', "no such field" AS quoted;', encoding='utf-8')
            for route, options in (('DB_QUERY', []), ('DB_QUERY --readonly', ['--readonly']),
                                   ('DB_QUERY --memory', ['--memory'])):
                _, said = printed(db_query.main, [GAME, str(sql), *options], self.made)
                row = [cell.strip() for cell in re.findall(r'(?m)^\|.*no such field.*\|$', said)[0].strip('|').split('|')]
                show(route, (*row[:4], 'a text' if row[4] == 'no such field' else 'refused'),
                     EXPECTED['in memory'] if options == ['--memory'] else ORDINARY)
        if sys.platform != 'win32' or not db_open.SHELL.is_file():
            print('  --   the shell (DB_OPEN): NOT RUN HERE, a Windows program; shown on Windows only')
            return
        ask = ''.join(f'SELECT * FROM pragma_{name};\n' for name in NAMES) + 'SELECT "no such field";\n.quit\n'
        done = subprocess.run([str(db_open.SHELL), '-init', str(db_open.START_UP), '-list', '-noheader', str(self.path)],
                              input=ask, capture_output=True, encoding='utf-8', timeout=60)
        said = [line.strip('\u2502 ') for line in done.stdout.split('\n') if line.strip()]
        print('\n'.join(f'       the shell says: {line}' for line in said))
        RESULTS.append(done.returncode == 0)


if __name__ == '__main__':
    print(f'SQLite {sqlite3.sqlite_version}, Python {sys.version.split()[0]}, {sys.platform}')
    ended = unittest.TextTestRunner(stream=sys.stderr).run(Routes())
    sound = ended.wasSuccessful() and all(RESULTS)
    print('SETTINGS ON EACH ROUTE - END - ' + (f'{len(RESULTS)} of {len(RESULTS)} as the design\'s table has them'
                                               if sound else 'NOT all as the design\'s table has them'))
    sys.exit(0 if sound else 1)
