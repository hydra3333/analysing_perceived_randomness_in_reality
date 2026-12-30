"""Tests of the worked examples of the results database (R-052, DB/examples/): each runs, and shows what it says.

The examples are the ones doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 3.1,
names. They are run through the owner's own commands on databases that the real build made from invented trees; where
an example shows a right way beside a wrong one, rows are changed in a copy so that the two must differ.

Which of the project's own modules it uses
    db_query, db_session (DB/system/)     the command the .sql examples are run by; the helper
    file_form (deploy/)              the project's checker of a file's form
    db_fixtures, research_fixtures, test_research_db_build (tests/)      the invented trees, and the real build in them

What uses it
    The project's test suite.
"""
import functools
import re
import runpy
import shutil
import sqlite3
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_query                                             # noqa: E402  (after the path lines above)
import db_session                                           # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from db_fixtures import GAME, everything_in, printed        # noqa: E402
from test_research_db_build import GAMES, build, made, worked_tree      # noqa: E402

EXAMPLES = REPOSITORY_ROOT / 'DB' / 'examples'
SQL_EXAMPLES = sorted(path.name for path in EXAMPLES.glob('*.sql'))
METHOD_A, METHOD_B = 'E_901/TOY_A_V1', 'E_901/TOY_B_V1'
# How many answers each .sql example gives.
ANSWERS = {'01_missing_history.sql': 2, '02_draws_in_common.sql': 1, '03_unique_picks.sql': 1, '04_joint_successes.sql': 1,
           '05_ranking_at_a_past_draw.sql': 2, '06_leaders_or_a_complementary_group.sql': 1, '07_choose_then_look_later.sql': 1,
           '08_common_draws_or_whole_history.sql': 2, '09_a_join_that_multiplies_rows.sql': 2}


# What DB_PYTHON says on the error stream of a script that has nothing to say there itself: its times, no more.
ONLY_THE_TIMES = r'^DB_PYTHON - START - .+\nStarted .+\.\nStarted .+; ended .+; elapsed .+\.\nDB_PYTHON - END - .+\n$'


def answers_in(said: str) -> list:
    """The tables a run printed, each as [{heading: value}, ...], the values as the words shown."""
    found = []
    for table in re.findall(r'(?m)^\+-[-+]*\n(\|.*\|)\n\+-[-+]*\n((?:\|.*\|\n)*)\+-', said):
        names = [word.strip() for word in table[0].strip('|').split('|')]
        found.append([dict(zip(names, (word.strip() for word in line.strip('|').split('|')))) for line in table[1].splitlines()])
    return found


class TheExamples(fx.JobCase):

    def setUp(self):
        super().setUp()
        self.made = worked_tree(self)
        self.assertEqual(build(self.made, 'BOTH')[0], 0)
        self.paths = {name.split('_')[1]: self.made / 'DB' / name for name in made(self.made)['databases']}

    def run_example(self, name: str, word: str = GAME, *options) -> list:
        """Run one .sql example by DB_QUERY and return its answers."""
        code, said = printed(db_query.main, [word, str(EXAMPLES / name), *options], self.made)
        self.assertEqual(code, 0, said)
        return answers_in(said)

    def test_every_sql_example_runs_on_both_games_changes_nothing_and_answers_with_rows(self):
        self.assertEqual(SQL_EXAMPLES, sorted(ANSWERS))
        for game in GAMES:
            before = everything_in(self.paths[game])
            for name in SQL_EXAMPLES:
                with self.subTest(game=game, name=name):
                    found = self.run_example(name, game)
                    self.assertEqual(len(found), ANSWERS[name])
                    self.assertTrue(all(found), 'each answer has rows')
            self.assertEqual(everything_in(self.paths[game]), before)

    def test_the_right_way_and_the_wrong_way_differ_where_they_must(self):
        path = self.paths[GAME]
        with sqlite3.connect(path) as database:
            first, last = database.execute('SELECT gam_first_drw_number, bld_last_drw_number FROM game, build').fetchone()
            middle = (first + last) // 2
            set_hits = 'UPDATE ticket_result SET tkr_main_matches = ? WHERE tkr_var_identity = ? AND tkr_drw_number {} ?'
            for method, early, late in ((METHOD_A, 2, 0), (METHOD_B, 1, 5)):
                database.execute(set_hits.format('<='), (early, method, middle))
                database.execute(set_hits.format('>'), (late, method, middle))
            rows = database.execute("SELECT count(*), sum(tkr_main_matches) FROM ticket_result WHERE tkr_type = 'TOP' AND "
                                    'tkr_var_identity = ?', (METHOD_A,)).fetchone()
        database.close()
        right, wrong = self.run_example('07_choose_then_look_later.sql')[0]
        self.assertEqual((right['method'], wrong['method']), (METHOD_A, METHOD_B), 'the later wins leak into the wrong choice')
        self.assertEqual((right['d'], right['later_draws']), (str(middle), str(last - middle)))
        self.assertLess(float(right['above_luck_later']), 0)
        self.assertGreater(float(wrong['above_luck_later']), 3)
        alone, joined, cured = self.run_example('09_a_join_that_multiplies_rows.sql')[0]
        self.assertEqual((alone['tickets'], alone['main_hits']), tuple(map(str, rows)))
        self.assertEqual((joined['tickets'], joined['main_hits']), tuple(str(value * 55) for value in rows))
        self.assertEqual((cured['tickets'], cured['main_hits']), (alone['tickets'], alone['main_hits']))
        whole, left_out = self.run_example('08_common_draws_or_whole_history.sql')
        self.assertEqual([row['common_draws'] for row in whole], [whole[1]['whole_draws']] * 2, 'B began a draw later than A')
        self.assertEqual(int(whole[0]['whole_draws']), int(whole[1]['whole_draws']) + 1)
        self.assertEqual({row['why'] for row in left_out}, {'not yet due'})
        common = self.run_example('02_draws_in_common.sql')[0]
        self.assertEqual({row['scored_for']: row['draws'] for row in common}, {'both': whole[1]['whole_draws'], 'only A': '1'})

    def test_two_tracks_of_his_own_put_in_as_the_example_says_answer_and_a_small_group_says_its_size(self):
        text = (EXAMPLES / '02_draws_in_common.sql').read_text(encoding='utf-8')
        example = re.search(r'--     (VALUES .*)', text)[1].replace('E_002/RECUR_MEAN_ALL_V1', METHOD_A)
        begins = text.index('AS (', text.index('WITH chosen')) + 4
        mine = self.made / 'DB' / 'mine.sql'
        mine.write_text(text[:begins] + example + text[text.index('\n)', begins):], encoding='utf-8')
        code, said = printed(db_query.main, [GAME, str(mine)], self.made)
        self.assertEqual(code, 0, said)
        self.assertEqual([(row['scored_for'], row['track_b']) for row in answers_in(said)[0]], [('both', f'{METHOD_A} WORST')])
        groups = self.run_example('06_leaders_or_a_complementary_group.sql')[0]
        for row in groups:
            self.assertEqual(int(row['group_size']), len(row['methods'].split(', ')))
        self.assertLess(int(groups[1]['group_size']), 3, 'with two methods there are no three')

    def test_joint_outcomes_and_unique_picks_agree_with_a_count_made_another_way(self):
        path = self.paths[GAME]
        with sqlite3.connect(path) as database:
            won = {method: dict(database.execute("SELECT tkr_drw_number, tkr_division > 0 FROM ticket_result WHERE tkr_type = "
                                                 "'TOP' AND tkr_var_identity = ?", (method,))) for method in (METHOD_A, METHOD_B)}
            picks = database.execute("SELECT tkn_bar_id, tkn_number FROM ticket_number WHERE tkn_type = 'TOP' AND tkn_drw_number = "
                                     '(SELECT bld_last_drw_number FROM build)').fetchall()
        database.close()
        both = [(won[METHOD_A][draw], won[METHOD_B][draw]) for draw in set(won[METHOD_A]) & set(won[METHOD_B])]
        found = {row['outcome']: int(row['draws']) for row in self.run_example('04_joint_successes.sql')[0]}
        self.assertEqual(found, {'both won': both.count((1, 1)), 'only A won': both.count((1, 0)),
                                 'only B won': both.count((0, 1)), 'neither won': both.count((0, 0))})
        unique = {(row['barrel'], int(row['picked'])) for row in self.run_example('03_unique_picks.sql')[0]}
        self.assertEqual(unique, {pick for pick in picks if picks.count(pick) == 1})

    def test_the_python_examples_run_as_his_scripts_and_the_one_that_saves_makes_a_new_file_only(self):
        for name in ('src/research', 'src/reporting', 'src/methods/_common', 'infrastructure'):   # the tree's own, for the helper
            shutil.copytree(REPOSITORY_ROOT / name, self.made / name, dirs_exist_ok=True)
        path = self.paths[GAME]
        before = everything_in(path)

        def start(*words):
            """Run a script by the tree's own db_python.py from its DB folder."""
            return subprocess.run([sys.executable, '-I', '-B', '-u', str(self.made / 'DB/system/db_python.py'), *words],
                                  cwd=self.made / 'DB', capture_output=True, encoding='utf-8', timeout=300)
        done = start('examples/10_one_row_of_everything.py', GAME)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertRegex(done.stderr, ONLY_THE_TIMES)
        self.assertIn('55 tables and views.', done.stdout)
        self.assertIn('\nv_draw_wide (view, 10 fields): ', done.stdout)
        self.assertIn('    drw_number = 1144\n', done.stdout)
        self.assertIn('more fields (give ALL to see them)', done.stdout)
        self.assertNotIn('more fields', start('examples/10_one_row_of_everything.py', GAME, 'ALL').stdout)
        for name in ('shared', 'backup', 'installer'):      # a helper of his own by the name of one of our folders is not hidden (RAT-202)
            (self.made / 'DB' / f'{name}.py').write_text('VALUE = 7\n', encoding='ascii')
            (self.made / 'DB/his_script.py').write_text(f'import {name}\nimport db_session\nprint({name}.VALUE, db_session.__name__)\n',
                                                        encoding='ascii')
            done = start('his_script.py')
            self.assertEqual((done.returncode, done.stdout.strip()), (0, '7 db_session'), done.stdout + done.stderr)
            (self.made / 'DB' / f'{name}.py').unlink()
        (self.made / 'DB/his_script.py').unlink()
        done = start('examples/11_work_in_memory.py', GAME, 'my_copy.sqlite')
        if sys.platform != 'win32':         # the size check has no RAM to read here: the refusal is its own words
            self.assertIn('RAM cannot be read from Windows', done.stderr)
        else:
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            self.assertRegex(done.stderr, ONLY_THE_TIMES)
            self.assertIn('SAVED:', done.stdout)
        self.assertEqual(everything_in(path), before)
        new = self.root / 'my_copy.sqlite'
        with mock.patch.object(db_session, 'installed_ram', return_value=db_session.GIGABYTE), \
                mock.patch.object(db_session, 'connect', functools.partial(db_session.connect, tree_folder=self.made)), \
                mock.patch.object(sys, 'argv', ['11_work_in_memory.py', GAME, str(new)]):
            _, said = printed(runpy.run_path, str(EXAMPLES / '11_work_in_memory.py'), run_name='__main__')
        self.assertIn(f'SAVED: {new}', said)
        self.assertEqual(everything_in(path), before, 'the database it started from is not changed')
        with sqlite3.connect(new) as database:
            self.assertEqual(database.execute('SELECT count(*) FROM example_wins').fetchone(), (2,))
        database.close()


class TheForm(unittest.TestCase):

    def test_the_examples_are_in_their_form_and_say_that_they_are_exploration(self):
        names = [f'DB/examples/{path.name}' for path in sorted(EXAMPLES.iterdir()) if path.is_file()]
        names.append('tests/test_research_db_examples.py')
        faults = file_form.faults_of_files(REPOSITORY_ROOT, names)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in names:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        for path in sorted(EXAMPLES.iterdir()):
            self.assertIn(b'EXPLORATION', path.read_bytes()[:140], path.name)
        for name in SQL_EXAMPLES:
            text = (EXAMPLES / name).read_bytes().decode('utf-8')
            self.assertTrue(text.startswith('-- EXPLORATION'), name)
            self.assertIn(f'DB_QUERY.bat POWERBALL examples\\{name}\r\n', text)


if __name__ == '__main__':
    unittest.main()
