"""Tests of DB_MOVIE (R-052): the page that plays the draws as movies, made from the latest databases.

On invented trees and invented draws. What the page then does in a browser is checked apart, by the cloud's
exchange/CLAUDE_WEB_TOOLS/db_movie/check_db_movie_page.js.
"""
import json
import random
import re
import sqlite3
import subprocess
import sys
import unittest
import unittest.mock
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_movie                                             # noqa: E402  (after the path lines above)
import file_form                                            # noqa: E402
from db_fixtures import LATER_STAMP, DatabaseCase, printed, small_database      # noqa: E402

MADE, NOT_MADE = 0, 2
NEW_FILES = ('DB/DB_MOVIE.bat', 'DB/system/db_movie.py', 'DB/system/movie_page.txt', 'tests/test_research_db_movie.py')
FIRST = {'POWERBALL': 1144, 'OZLOTTO': 1474}
HIGHEST = {'POWERBALL': 35, 'OZLOTTO': 47}


class ThePage(DatabaseCase):

    def fill(self, path: Path, game: str, last: int, seed: int = 1) -> list:
        """Give a small database its drawn numbers, invented: the mains and the others. Returns the page's draws."""
        dice, draws = random.Random(seed), []
        with sqlite3.connect(path) as database:
            for draw in range(FIRST[game], last + 1):
                mains = dice.sample(range(1, HIGHEST[game] + 1), 7)
                draws.append([draw, *mains])
                other = 'POWERBALL' if game == 'POWERBALL' else 'SUPPLEMENTARY'
                rows = [('MAIN', 'MAIN', order, number) for order, number in enumerate(mains, 1)]
                rows += [(other, 'POWERBALL', 1, dice.randint(1, 20))] if game == 'POWERBALL' else [
                    (other, 'MAIN', 1, next(n for n in range(1, 48) if n not in mains))]
                for role, barrel, order, number in reversed(rows):          # not in their order: the page must order them
                    database.execute('INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, '
                                     'dnm_is_supplementary, dnm_is_powerball, dnm_bar_id, dnm_number) '
                                     'VALUES (?, ?, ?, ?, ?, ?, ?)',
                                     (draw, role, order, int(role == 'SUPPLEMENTARY'), int(role == 'POWERBALL'), barrel, number))
        database.close()
        return draws

    def run_it(self, *words) -> tuple:
        """Run the command in the invented tree. Returns (exit code, what it printed)."""
        return printed(db_movie.main, list(words), self.made)

    def games(self) -> list:
        """What the page made holds, read back from it."""
        page = (self.db / db_movie.PAGE_NAME).read_bytes()
        self.assertEqual(page.count(b'\n'), page.count(b'\r\n'))
        return json.loads(re.search(r'const GAMES = (\[.*\]);\r\n', page.decode('ascii'))[1])

    def test_the_page_holds_every_draw_of_the_latest_database_of_each_game_in_the_order_drawn_and_changes_none(self):
        self.fill(self.path, 'POWERBALL', 1160, seed=1)
        newer = small_database(self.db, last_draw=1165, stamp=LATER_STAMP)
        powerball = self.fill(newer, 'POWERBALL', 1165, seed=2)
        ozlotto = self.fill(small_database(self.db, 'OZLOTTO', 1480), 'OZLOTTO', 1480)
        before = self.files()
        code, said = self.run_it()
        self.assertEqual(code, MADE, said)
        self.assertEqual([(game['game'], game['name'], game['numbers'], game['layout'], game['database'])
                          for game in self.games()],
                         [('POWERBALL', 'Powerball', 35, '7x5', newer.name),
                          ('OZLOTTO', 'Oz Lotto', 47, '7x7', 'DB_OZLOTTO_d1480_20261223_025612347.sqlite')])
        self.assertEqual([game['draws'] for game in self.games()], [powerball, ozlotto])
        after = self.files()
        self.assertEqual(after.pop('DB_MOVIE.html')[:15], b'<!DOCTYPE html>')
        self.assertEqual(after, before, 'the databases are as they were, and nothing else was written')
        self.assertIn(f'POWERBALL: draws 1144 to 1165, from {newer.name}', said)
        self.assertRegex(said, r'(?s)^DB_MOVIE - START.*Made: .*DB_MOVIE\.html\. Open it.*elapsed 000 .*DB_MOVIE - END\n$')

    def test_it_is_made_afresh_under_the_same_name_and_a_game_without_a_database_is_left_out_and_said(self):
        (self.db / 'DB_MOVIE.html').write_bytes(b'an earlier page')
        draws = self.fill(self.path, 'POWERBALL', 1160)
        code, said = self.run_it()
        self.assertEqual(code, MADE, said)
        self.assertEqual([game['draws'] for game in self.games()], [draws])
        self.assertIn('OZLOTTO: it has no database in', said)

    def test_a_wrong_word_no_database_and_a_draw_that_is_not_whole_make_nothing_and_leave_the_page_before(self):
        page = self.db / 'DB_MOVIE.html'
        page.write_bytes(b'an earlier page')
        self.assertEqual(self.run_it('POWERBALL')[0], NOT_MADE)
        code, said = self.run_it()              # a small database has no drawn numbers until it is given them
        self.assertEqual(code, NOT_MADE)
        self.assertIn('draw 1144 does not hold 7 different main numbers from 1 to 35', said)
        self.fill(self.path, 'POWERBALL', 1160)
        with sqlite3.connect(self.path) as database:
            database.execute("DELETE FROM drawn_number WHERE dnm_drw_number = 1150 AND dnm_drawn_order = 3")
        database.close()
        self.assertIn('draw 1150 does not have its main numbers in the places 1 to 7', self.run_it()[1])
        with sqlite3.connect(self.path) as database:
            database.execute('DELETE FROM drawn_number WHERE dnm_drw_number = 1150 AND dnm_drawn_order = 7')
            database.execute("UPDATE drawn_number SET dnm_drawn_order = dnm_drawn_order - 1 WHERE dnm_drw_number = 1150 "
                             "AND dnm_role = 'MAIN' AND dnm_drawn_order > 3")
        database.close()
        self.assertIn('draw 1150 does not hold 7', self.run_it()[1])
        with sqlite3.connect(self.path) as database:                    # edited by hand: a draw beyond its stated last
            database.execute("INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, "
                             "dnm_is_powerball, dnm_bar_id, dnm_number) VALUES (1161, 'MAIN', 1, 0, 0, 'MAIN', 5)")
            database.execute('DELETE FROM drawn_number WHERE dnm_drw_number = 1150')
        database.close()
        self.assertIn('main numbers of draw 1161, outside its draws 1144 to 1160', self.run_it()[1])
        self.path.write_bytes(b'not a database' * 100)
        code, said = self.run_it()
        self.assertEqual((code, 'NOT MADE: ' in said), (NOT_MADE, True))
        self.path.unlink()
        self.assertIn('there is no database to make it from. DB_BUILD.bat builds one.', self.run_it()[1])
        self.assertEqual(page.read_bytes(), b'an earlier page')

    def test_a_page_that_cannot_be_put_in_its_place_leaves_the_one_before_and_nothing_else(self):
        page = self.db / 'DB_MOVIE.html'
        page.write_bytes(b'an earlier page')
        self.fill(self.path, 'POWERBALL', 1160)
        with unittest.mock.patch.object(Path, 'replace', side_effect=PermissionError('held by another program')):
            code, said = self.run_it()
        self.assertEqual((code, 'held by another program. No page was written' in said), (NOT_MADE, True), said)
        self.assertEqual(page.read_bytes(), b'an earlier page')
        self.assertEqual([path.name for path in self.db.glob('*.writing')], [])
        with unittest.mock.patch.object(Path, 'write_bytes', side_effect=OSError('the disk is full')):
            self.assertEqual(self.run_it()[0], NOT_MADE)
        self.assertEqual(page.read_bytes(), b'an earlier page')

    def test_it_starts_as_its_launcher_starts_it(self):
        done = subprocess.run([sys.executable, '-I', '-B', '-u', str(REPOSITORY_ROOT / 'DB/system/db_movie.py'), 'more'],
                              capture_output=True, encoding='utf-8', timeout=120)
        self.assertEqual((done.returncode, done.stderr), (NOT_MADE, ''))
        self.assertIn('usage: DB_MOVIE.bat', done.stdout)


class TheForm(unittest.TestCase):

    def test_the_new_files_are_in_their_form_and_within_their_widths_and_the_page_asks_nothing_of_the_network(self):
        faults = file_form.faults_of_files(REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            limit = 140 if path.startswith('tests/') else 120
            data = (REPOSITORY_ROOT / path).read_bytes()
            self.assertTrue(data.isascii(), path)
            self.assertEqual([number for number, line in enumerate(data.decode('ascii').split('\r\n'), 1) if len(line) > limit],
                             [], path)
        template = db_movie.TEMPLATE.read_text(encoding='ascii')
        self.assertEqual(template.count(db_movie.PLACE), 1)
        self.assertNotRegex(template, r'https?://|src=|fetch\(|import ')

    def test_git_keeps_no_page_and_the_projects_list_carries_the_command_but_not_the_page(self):
        import db_lists
        listed = db_lists.read_list(REPOSITORY_ROOT / 'DB', db_lists.PROJECT_LIST)
        self.assertEqual([name for name in ('DB_MOVIE.bat', 'system/db_movie.py', 'system/movie_page.txt', 'DB_MOVIE.html')
                          if name in listed.files], ['DB_MOVIE.bat', 'system/db_movie.py', 'system/movie_page.txt'])
        self.assertIn('/DB/DB_MOVIE.html\n', (REPOSITORY_ROOT / '.gitignore').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
