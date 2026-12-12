"""Tests of the environment scripts and the one exact list (the integrated design, S6 section 4; S1 section 1).

create_venv makes .venv only with the Python the list names, and never overwrites, deletes or repairs one;
install_upgrade_dependencies_into_venv's VERIFY reports every difference from the list as a failure, but a package
not on the list only as a warning (RAT-167); the list is read as data (research.package_list), never by running the
script; create_venv and the dependency script are thin BATs with their programs, activate_venv and deactivate_venv
BATs alone.
Installing packages is not tested here (it needs the network): the owner's PC proves it when DEV's .venv is rebuilt.
"""
import importlib.util
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TREE_OF_THIS_FILE / 'src')]
from research import package_list                           # noqa: E402  (after the path line above)

LIST_FILE = TREE_OF_THIS_FILE / package_list.LIST_FILE_NAME
CREATE = TREE_OF_THIS_FILE / 'create_venv.py'


def loaded(path: Path):
    """A root program loaded as a module, without running its main()."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def a_tree(folder: str, python: str) -> Path:
    """A tree holding the two environment programs, its list naming the given Python version."""
    tree = Path(folder) / 'x_DEV'
    tree.mkdir()
    shutil.copyfile(CREATE, tree / CREATE.name)
    text = LIST_FILE.read_bytes().decode('ascii').replace(f"'python': '{package_list.read_list(LIST_FILE)['python']}'",
                                                          f"'python': '{python}'", 1)
    (tree / LIST_FILE.name).write_bytes(text.encode('ascii'))
    return tree


def run(program: Path, *words, python: str = sys.executable) -> subprocess.CompletedProcess:
    """Run a program, without an active environment. Returns what it did."""
    environment = {key: value for key, value in os.environ.items() if key != 'VIRTUAL_ENV'}
    return subprocess.run([python, '-I', '-B', str(program), *words], capture_output=True, text=True, timeout=300,
                          env=environment)


class TheList(unittest.TestCase):

    def test_the_list_is_read_as_data_and_is_the_scripts_own(self):
        listed = package_list.read_list(LIST_FILE)
        self.assertEqual(listed, loaded(LIST_FILE).THE_LIST)
        self.assertEqual(listed['python'], '3.15.2', 'Python stays at 3.15.2 until the scheduled upgrade (R-036)')
        for name in ('numpy', 'scipy', 'selenium', 'xlsxwriter'):
            self.assertIn(name, listed['packages'], 'the owner\'s short list (entry 836)')

    def test_a_list_of_another_form_is_named_as_unreadable(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / package_list.LIST_FILE_NAME
            for text in ('THE_LIST = 7\n', 'THE_LIST = {"python": "3.15.2", "packages": {"numpy": 2}}\n',
                         'OTHER = {}\n', 'THE_LIST = {\n'):
                with self.subTest(text):
                    path.write_text(text)
                    with self.assertRaises(package_list.ListUnreadable):
                        package_list.read_list(path)

    def test_each_difference_is_named(self):
        the_list = {'python': '3.15.2', 'packages': {'numpy': '2.5.5', 'typing_extensions': '4.16.0',
                                                     'selenium': '4.54.0'}}
        found = {'numpy': '2.5.3', 'typing-extensions': '4.16.0', 'pandas': '3.1.1', 'pip': '26.0'}
        expected = ['Python 3.15.2: this environment runs 3.13.1', 'numpy 2.5.5: 2.5.3 is installed',
                    'selenium 4.54.0: not installed', 'pandas 3.1.1: installed, not on the list']
        self.assertEqual(package_list.differences(the_list, found, '3.13.1'), expected)
        self.assertEqual(loaded(LIST_FILE).differences(the_list, found, '3.13.1'), expected, 'the installer\'s own')
        exact = {'numpy': '2.5.5', 'typing-extensions': '4.16.0', 'selenium': '4.54.0', 'pip': '26.0'}
        self.assertEqual(package_list.differences(the_list, exact, '3.15.2'), [], 'pip alone may be off the list')


class CreateVenv(unittest.TestCase):

    def test_another_python_is_refused_and_nothing_is_made(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder, '3.0.1')
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 9, done)
            self.assertIn(f'this PC\'s Python is {platform.python_version()}', done.stdout)
            self.assertIn('needs Python 3.0.1. Nothing was made.', done.stdout)
            self.assertFalse((tree / '.venv').exists())

    def test_an_incomplete_venv_is_named_and_never_touched(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder, platform.python_version())
            (tree / '.venv').mkdir()
            (tree / '.venv' / 'mine.txt').write_text('kept')
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 2, done)
            self.assertEqual([path.name for path in (tree / '.venv').iterdir()], ['mine.txt'])

    def test_usage_and_an_active_environment_are_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder, platform.python_version())
            self.assertEqual(run(tree / CREATE.name, 'now').returncode, 8)
            done = subprocess.run([sys.executable, '-I', '-B', str(tree / CREATE.name)], capture_output=True,
                                  text=True, timeout=60, env={**os.environ, 'VIRTUAL_ENV': 'elsewhere'})
            self.assertEqual(done.returncode, 3, done)
            self.assertFalse((tree / '.venv').exists())

    def test_the_listed_python_makes_the_venv_and_verify_names_every_difference(self):
        # One environment, made for real, serves both scripts' tests: making one takes some seconds.
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder, platform.python_version())
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 0, done)
            self.assertIn('SUCCESS: .venv is made', done.stdout)
            python = loaded(tree / CREATE.name).PYTHON
            self.assertTrue(python.is_file())
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 0, done)
            self.assertIn('already there; it is left as it is', done.stdout)
            # VERIFY by the tree's own Python: nothing is installed; each listed package is named as missing.
            done = run(tree / LIST_FILE.name, 'VERIFY', python=str(python))
            self.assertEqual(done.returncode, 1, done)
            self.assertIn('[DEPS] DIFFERENT: numpy 2.5.5: not installed', done.stdout)
            self.assertIn('NOT AT THE LIST', done.stdout)
            records = list((tree / 'transitory_data' / 'dependency_snapshots').iterdir())
            self.assertEqual(len(records), 1)
            self.assertTrue(records[0].read_bytes().startswith(b'Python: '))
            self.assertIn(b'\r\nInstalled packages:\r\n', records[0].read_bytes())
            self.assertEqual(run(tree / LIST_FILE.name, 'LATER', python=str(python)).returncode, 2)
            done = run(tree / LIST_FILE.name, 'VERIFY')
            self.assertEqual(done.returncode, 2, 'not this tree\'s own Python: refused')


class AnExtraPackage(unittest.TestCase):
    # S6 section 4 (RAT-167; the owner, entry 1036, L2): a package installed but not on the list is a warning only;
    # the script ends 0 when all else is at the list, and still fails for a listed package at another version.

    def verify(self, found: dict) -> tuple:
        """Run the dependency script's VERIFY in this process, its .venv, pip and record stood in for.
        found: {canonical name: version} as installed. Returns (exit code, what it said)."""
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest import mock
        script = loaded(LIST_FILE)
        done = subprocess.CompletedProcess([], 0, stdout='numpy==2.5.5\n', stderr='')
        printed = StringIO()
        with mock.patch.object(script, 'same_folder', return_value=True), \
                mock.patch.object(script, 'installed', return_value=found), \
                mock.patch.object(script.platform, 'python_version', return_value=script.THE_LIST['python']), \
                mock.patch.object(script.subprocess, 'run', return_value=done), \
                mock.patch.object(script, 'write_record', return_value=script.TREE / 'record.txt'), \
                redirect_stdout(printed):
            code = script.main(['VERIFY'])
        return code, printed.getvalue()

    def test_an_extra_package_is_a_warning_and_the_script_ends_0(self):
        script = loaded(LIST_FILE)
        at_list = {script.canonical(name): version for name, version in script.THE_LIST['packages'].items()}
        code, said = self.verify(dict(at_list, pip='26.0', pandas='3.1.1'))
        self.assertEqual(code, script.EXIT_AT_LIST, said)
        self.assertIn('[DEPS] WARNING: pandas 3.1.1: installed, not on the list', said)
        self.assertIn('SUCCESS: this .venv is at the list. 1 package(s) not on the list, warned of above.', said)
        self.assertNotIn('DIFFERENT', said)
        code, said = self.verify(dict(at_list, pip='26.0'))
        self.assertEqual(code, script.EXIT_AT_LIST, said)
        self.assertIn('SUCCESS: this .venv is at the list.\n', said)

    def test_a_listed_package_at_another_version_still_fails(self):
        script = loaded(LIST_FILE)
        found = {script.canonical(name): version for name, version in script.THE_LIST['packages'].items()}
        found['numpy'], found['pandas'] = '2.5.3', '3.1.1'
        code, said = self.verify(found)
        self.assertEqual(code, script.EXIT_NOT_AT_LIST, said)
        self.assertIn('[DEPS] DIFFERENT: numpy 2.5.5: 2.5.3 is installed', said)
        self.assertIn('[DEPS] WARNING: pandas 3.1.1: installed, not on the list', said)
        self.assertIn('NOT AT THE LIST: 1 difference(s)', said)


class TheEnvironmentScripts(unittest.TestCase):
    # S6 section 4 (RAT-167): two BAT and Python pairs, whose Python programs do the work, and two BATs alone.

    def test_each_environment_bat_has_its_program_and_starts_it_isolated(self):
        for name, python in (('create_venv', 'python'), ('install_upgrade_dependencies_into_venv', '"%PY%"')):
            with self.subTest(name):
                text = (TREE_OF_THIS_FILE / f'{name}.bat').read_bytes().decode('ascii')
                self.assertIn(f'set "TOOL=%ROOT%{name}.py"\r\n', text)
                self.assertIn(f'{python} -I -B -u "%TOOL%" %*\r\n', text)
                self.assertTrue((TREE_OF_THIS_FILE / f'{name}.py').is_file())

    def test_activate_and_deactivate_are_bats_alone_acting_in_the_calling_window(self):
        for name, script in (('activate_venv', 'activate.bat'), ('deactivate_venv', 'deactivate.bat')):
            with self.subTest(name):
                text = (TREE_OF_THIS_FILE / f'{name}.bat').read_bytes().decode('ascii')
                self.assertIn(f'call "%~dp0.venv\\Scripts\\{script}"', text)
                self.assertNotIn('%PY%', text)
                self.assertNotIn('.py"', text)
                self.assertFalse((TREE_OF_THIS_FILE / f'{name}.py').exists(), 'no Python program beside it')


if __name__ == '__main__':
    unittest.main()
