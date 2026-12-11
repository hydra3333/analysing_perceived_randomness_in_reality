"""Tests of the environment scripts and the one exact list (the integrated design, S6 section 4; S1 section 1).

create_venv makes .venv only with the Python the list names, and never overwrites, deletes or repairs one;
install_upgrade_dependencies_into_venv's VERIFY reports every difference from the list as a failure; the list is read
as data (research.package_list), never by running the script; the four pairs are thin BATs with their programs.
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


class TheFourPairs(unittest.TestCase):

    def test_each_environment_bat_has_its_program_and_starts_it_isolated(self):
        for name, python in (('create_venv', 'python'), ('install_upgrade_dependencies_into_venv', '"%PY%"')):
            with self.subTest(name):
                text = (TREE_OF_THIS_FILE / f'{name}.bat').read_bytes().decode('ascii')
                self.assertIn(f'set "TOOL=%ROOT%{name}.py"\r\n', text)
                self.assertIn(f'{python} -I -B -u "%TOOL%" %*\r\n', text)
        for name in ('activate_venv', 'deactivate_venv'):
            with self.subTest(name):
                self.assertTrue((TREE_OF_THIS_FILE / f'{name}.py').is_file())
                done = run(TREE_OF_THIS_FILE / f'{name}.py')
                self.assertEqual(done.returncode, 0, done)
                self.assertIn('in the window that calls it', done.stdout)


if __name__ == '__main__':
    unittest.main()
