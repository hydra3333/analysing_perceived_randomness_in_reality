"""Tests of DB_OPEN and DB_PYTHON (R-052): the status and the shipped shell, and the owner's own Python scripts.

The tests hold the rules of doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4,
commands 4 and 5, and section 11. The shell itself is a Windows program: where it is there (Windows, with sqlite3.exe
in DB/system/tools) it is started; elsewhere a stand-in is, which writes down what it was given.

Which of the project's own modules it uses
    db_open, db_python, db_build (DB/system/)     the code under test
    file_form (deploy/)                           the project's checker of a file's form
    db_fixtures (tests/)                          the invented databases

What uses it
    The project's test suite.
"""
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_open                                              # noqa: E402  (after the path lines above)
import file_form                                            # noqa: E402
from db_fixtures import GAME, LAST_DRAW, DatabaseCase, printed      # noqa: E402

DONE, REFUSED = 0, 2
NEW_FILES = ('DB/DB_OPEN.bat', 'DB/DB_PYTHON.bat', 'DB/system/db_open.py', 'DB/system/db_python.py',
             'DB/system/shell_start.sql', 'tests/test_research_db_open.py')
ON_WINDOWS = sys.platform == 'win32'
# How DB_BUILD.bat ends, where every other launcher ends with its program's exit code.
THEN_THE_PAGE = ('if not "%ERRORLEVEL%"=="0" exit /b %ERRORLEVEL%\ncall "%HERE%DB_MOVIE.bat"\n'
                 'if "%ERRORLEVEL%"=="0" exit /b 0\necho.\n'
                 'echo THE DATABASES ARE BUILT, BUT THE PAGE DB_MOVIE.html WAS NOT MADE AGAIN: see NOT MADE above. The page there, if\n'
                 'echo any, is the one made before and does not show this build. When it is put right, run DB_MOVIE.bat.\nexit /b 0\n')
# A stand-in for the shell: it says a version, or writes down the words it was started with and ends with code 7.
STAND_IN = ('@echo off\r\nif "%~1"=="-version" (echo 9.9.9 stand-in& exit /b 0)\r\necho %*>"%~dp0given.txt"\r\nexit /b 7\r\n'
            if ON_WINDOWS else
            '#!/bin/sh\nif [ "$1" = "-version" ]; then echo 9.9.9 stand-in; exit 0; fi\n'
            'for word in "$@"; do echo "$word"; done > "$(dirname "$0")/given.txt"\nexit 7\n')
HIS_SCRIPT = '''
import json, sys
import db_session                       # the supplied helper
import beside                           # a module of his own, beside the script
import db_find, random                  # names he has taken for files of his own too: the supplied and Python's win
database = db_session.connect(sys.argv[1], tree_folder=sys.argv[2])
last = database.execute('SELECT max(drw_number) FROM draw WHERE drw_has_drawn_results = 1').fetchone()[0]
print(json.dumps([last, beside.WORD, hasattr(db_find, 'find'), hasattr(random, 'Random'), __name__, sys.argv[0]]))
sys.exit(5)
'''


class TheShell(DatabaseCase):
    """DB_OPEN with a stand-in for the shell."""

    def setUp(self):
        super().setUp()
        self.tools = self.root / 'tools with a space'
        self.tools.mkdir()
        self.shell = self.tools / ('sqlite3.bat' if ON_WINDOWS else 'sqlite3.exe')
        self.shell.write_bytes(STAND_IN.encode())
        self.shell.chmod(0o755)

    def open(self, *words) -> tuple:
        """Run DB_OPEN. Returns (exit code, what it printed with its wrapped lines joined)."""
        code, said = printed(db_open.main, list(words), self.made, self.shell)
        return code, ' '.join(said.split())

    def test_the_status_is_said_then_the_one_shell_is_started_on_that_file_with_the_supplied_start_up(self):
        elsewhere = self.root / 'elsewhere'
        elsewhere.mkdir()
        shutil.copy(self.shell, elsewhere / self.shell.name)
        with mock.patch.dict(os.environ, {'PATH': f'{elsewhere}{os.pathsep}{os.environ["PATH"]}'}):
            code, said = self.open(GAME)
        self.assertEqual(code, 7, 'the shell\'s own exit code')
        given = (self.tools / 'given.txt').read_text()
        self.assertLess(given.index('-init'), given.index('shell_start.sql'))
        self.assertIn(self.path.name, given)
        self.assertFalse((elsewhere / 'given.txt').exists(), 'one of the same name on the PATH is never picked up')
        self.assertLess(said.index('accepted results'), said.index('SQLite: 9.9.9 in the shell;'))
        self.assertIn(f'POWERBALL through draw {LAST_DRAW}', said)
        self.assertIn('in this tree\'s Python', said)
        self.assertRegex(said, r'Started \S+ \S+\. .*Started \S+ \S+; ended \S+ \S+; elapsed 000 \S+\. DB_OPEN - END')

    def test_a_shell_that_is_missing_or_does_not_answer_and_a_wrong_word_are_refused_and_nothing_is_started(self):
        self.assertEqual(self.open()[0], REFUSED)
        self.assertEqual(self.open(GAME, 'more')[0], REFUSED)
        code, said = self.open('absent.sqlite')
        self.assertEqual(code, REFUSED)
        self.assertIn('there is no file', said)
        self.shell.write_bytes(b'@exit /b 3\r\n' if ON_WINDOWS else b'#!/bin/sh\nexit 3\n')
        code, said = self.open(GAME)
        self.assertEqual(code, REFUSED)
        self.assertIn('does not say its version (exit code 3)', said)
        self.shell.unlink()
        code, said = self.open(GAME)
        self.assertEqual(code, REFUSED)
        self.assertIn('is not there. In DEV: take the Windows x64 tools ZIP from sqlite.org\'s download page', said)
        self.assertIn('install a release that carries DB', said)
        self.assertIn('accepted results', said, 'how the database stands is said all the same')
        self.assertFalse((self.tools / 'given.txt').exists())
        self.assertEqual(db_open.SHELL, REPOSITORY_ROOT / 'DB' / 'system' / 'tools' / 'sqlite3.exe')

    def test_a_ctrl_c_is_the_shells_to_answer_and_the_command_waits_for_it(self):
        running = mock.Mock()
        running.wait.side_effect = [KeyboardInterrupt, KeyboardInterrupt, 0]
        with mock.patch.object(db_open.subprocess, 'Popen', return_value=running):
            self.assertEqual(db_open.run_shell(self.shell, self.path), 0)
        self.assertEqual(running.wait.call_count, 3)

    @unittest.skipUnless(ON_WINDOWS and db_open.SHELL.is_file(), 'the shipped shell is a Windows program')
    def test_the_real_shell_starts_with_his_settings_on_and_shows_a_boxed_table_with_null_a_word(self):
        self.assertRegex(db_open.shell_version(db_open.SHELL), r'^3\.\d+\.\d+$')
        ask = 'PRAGMA foreign_keys;\nPRAGMA recursive_triggers;\nPRAGMA journal_mode;\nPRAGMA synchronous;\n'
        ask += 'SELECT NULL AS none, bld_stamp FROM build;\n.quit\n'
        done = subprocess.run([str(db_open.SHELL), '-init', str(db_open.START_UP), str(self.path)], input=ask,
                              capture_output=True, encoding='utf-8', timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('foreign_keys', done.stdout)
        self.assertRegex(done.stdout, r'(?s)foreign_keys.*?\b1\b.*?recursive_triggers.*?\b1\b.*?'
                                      r'journal_mode.*?\bdelete\b.*?synchronous.*?\b2\b.*?none.*?NULL')
        self.assertIn('\u2502', done.stdout, 'the box')
        self.assertRegex(done.stdout, r'NULL(?s:.*?)\nRun Time: real \d+\.\d+', 'how long each statement took')


class HisScripts(DatabaseCase):
    """DB_PYTHON, started as its launcher starts it."""

    def start(self, *words, folder: Path) -> subprocess.CompletedProcess:
        """Start db_python.py by the Python running, isolated and writing no cache, from a folder."""
        return subprocess.run([sys.executable, '-I', '-B', '-u', str(REPOSITORY_ROOT / 'DB/system/db_python.py'),
                               *map(str, words)], cwd=folder, capture_output=True, encoding='utf-8', timeout=120)

    def test_a_script_of_his_has_the_helper_its_own_words_and_its_own_modules_and_never_loses_a_supplied_name(self):
        his = self.root / 'his scripts'
        his.mkdir()
        (his / 'my_script.py').write_text(HIS_SCRIPT, encoding='utf-8')
        (his / 'beside.py').write_text("WORD = 'his'\n", encoding='utf-8')
        for name in ('db_find.py', 'random.py', 'research.py'):
            (his / name).write_text('raise SystemExit("the wrong module")\n', encoding='utf-8')
        done = self.start('my_script.py', GAME, self.made, folder=his)
        self.assertEqual(done.returncode, 5, done.stdout + done.stderr)
        self.assertRegex(done.stderr, r'^DB_PYTHON - START - my_script\.py\nStarted (\d{4}-\d\d-\d\d [\d:]{8}\.\d{3})\.\n'
                                      r'Started \1; ended \d{4}-\d\d-\d\d [\d:]{8}\.\d{3}; elapsed 000 00:0\d:\d\d\.\d{3}\.\n'
                                      r'DB_PYTHON - END - my_script\.py\n$')
        self.assertNotIn('DB_PYTHON', done.stdout, 'what the script prints is its own')
        self.assertEqual(json.loads(done.stdout.strip().split('\n')[-1]),
                         [LAST_DRAW, 'his', True, True, '__main__', str(his.resolve() / 'my_script.py')])
        self.assertIn('accepted results', done.stdout, 'how the database stands is said at every opening')
        self.assertEqual(sorted(path.name for path in his.iterdir()), ['beside.py', 'db_find.py', 'my_script.py',
                                                                       'random.py', 'research.py'])

    def test_no_script_and_one_that_is_not_there_are_refused_and_a_scripts_own_fault_is_shown(self):
        for words in ((), ('absent.py',)):
            done = self.start(*words, folder=self.root)
            self.assertEqual((done.returncode, done.stderr), (REFUSED, ''))
            self.assertIn('Usage: DB_PYTHON.bat', done.stdout)
        (self.root / 'faulty.py').write_text('print("began")\n1 / 0\n', encoding='utf-8')
        done = self.start('faulty.py', folder=self.root)
        self.assertEqual((done.returncode, done.stdout.strip()), (1, 'began'))
        self.assertIn('ZeroDivisionError', done.stderr)
        self.assertRegex(done.stderr, r'elapsed 000 [\d:.]+\nDB_PYTHON - END - faulty\.py\n', 'the times all the same')


class TheForm(unittest.TestCase):

    def test_the_new_files_are_in_their_form_and_within_their_widths_and_the_launchers_are_plain(self):
        faults = file_form.faults_of_files(REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        for name in ('DB_OPEN.bat', 'DB_PYTHON.bat'):
            bat = (REPOSITORY_ROOT / 'DB' / name).read_bytes()
            self.assertTrue(bat.isascii())
            self.assertIn(b'"%PY%" -I -B -u "%TOOL%" %*\r\nexit /b %ERRORLEVEL%\r\n', bat)

    def test_every_launcher_is_on_the_projects_list_and_they_differ_only_in_their_words_their_program_and_the_page(self):
        import db_lists
        listed = db_lists.read_list(REPOSITORY_ROOT / 'DB', db_lists.PROJECT_LIST)
        launchers = sorted(path.name for path in (REPOSITORY_ROOT / 'DB').glob('*.bat'))
        self.assertEqual(launchers, ['DB_BUILD.bat', 'DB_BUILD_AND_RUN_AV.bat', 'DB_MOVIE.bat', 'DB_OPEN.bat', 'DB_PYTHON.bat',
                                     'DB_QUERY.bat', 'DB_SAVE.bat'])
        self.assertEqual([name for name in launchers if name not in listed.files], [])
        launchers.remove('DB_BUILD_AND_RUN_AV.bat')         # it starts no program of its own, only two of these BATs
        bodies = set()
        for name in launchers:
            lines = (REPOSITORY_ROOT / 'DB' / name).read_text(encoding='ascii').split('\n')
            body = '\n'.join(line for line in lines if not line.startswith('rem '))
            if name == 'DB_BUILD.bat':          # the one that goes on to another: the page of movies, after its build
                self.assertEqual(body.count(THEN_THE_PAGE), 1)
                body = body.replace(THEN_THE_PAGE, 'exit /b %ERRORLEVEL%\n')
            bodies.add(body.replace(name, '<NAME>').replace(name[:-4].lower(), '<program>'))
        self.assertEqual(len(bodies), 1)


if __name__ == '__main__':
    unittest.main()
