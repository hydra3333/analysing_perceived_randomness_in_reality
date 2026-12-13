"""Tests of the environment scripts and the list of required packages (the integrated design, S6 section 4; S1
section 1; RAT-170).

The list names the required packages without versions; no Python or package version is prescribed or compared, and
no package beside them is named. create_venv makes .venv with whichever Python runs it, saying which, and never
overwrites, deletes or repairs one; install_upgrade_dependencies_into_venv installs (and, but for INSTALL, upgrades)
the required packages, ready-made only, and VERIFY reports a required package missing or a failed pip check as a
failure; the list is read as data (research.package_list), never by running the script, and an older list with a
Python and versions is read as its names. create_venv and the dependency script are thin BATs with their programs,
activate_venv and deactivate_venv BATs alone.
Installing packages is not tested here (it needs the network): the owner's PC proves it when a .venv is made.
"""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TREE_OF_THIS_FILE / 'src')]
from research import package_list                           # noqa: E402  (after the path line above)

LIST_FILE = TREE_OF_THIS_FILE / package_list.LIST_FILE_NAME
CREATE = TREE_OF_THIS_FILE / 'create_venv.py'
THE_FIVE = ['numpy', 'scipy', 'selenium', 'threadpoolctl', 'xlsxwriter']


def loaded(path: Path):
    """A root program loaded as a module, without running its main()."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def a_tree(folder: str) -> Path:
    """A tree holding the two environment programs."""
    tree = Path(folder) / 'x_DEV'
    tree.mkdir()
    shutil.copyfile(CREATE, tree / CREATE.name)
    shutil.copyfile(LIST_FILE, tree / LIST_FILE.name)
    return tree


def run(program: Path, *words, python: str = sys.executable) -> subprocess.CompletedProcess:
    """Run a program, without an active environment. Returns what it did."""
    environment = {key: value for key, value in os.environ.items() if key != 'VIRTUAL_ENV'}
    return subprocess.run([python, '-I', '-B', str(program), *words], capture_output=True, text=True, timeout=300,
                          env=environment)


class TheList(unittest.TestCase):

    def test_the_list_is_read_as_data_is_the_scripts_own_and_names_five_packages_without_versions(self):
        listed = package_list.read_list(LIST_FILE)
        self.assertEqual(listed, loaded(LIST_FILE).THE_LIST)
        self.assertEqual(listed, {'packages': THE_FIVE}, 'the owner\'s short list, no Python, no versions (RAT-170)')

    def test_an_older_list_with_a_python_and_versions_is_read_as_its_names(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / package_list.LIST_FILE_NAME
            path.write_text("THE_LIST = {'python': '3.15.2', 'packages': {'scipy': '1.18.1', 'numpy': '2.5.5'}}\n")
            self.assertEqual(package_list.read_list(path), {'packages': ['numpy', 'scipy']})

    def test_a_list_of_another_form_is_named_as_unreadable(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / package_list.LIST_FILE_NAME
            for text in ('THE_LIST = 7\n', 'THE_LIST = {"packages": []}\n', 'THE_LIST = {"packages": [2]}\n',
                         'THE_LIST = {"packages": ["numpy"], "python": "3.15.2"}\n',
                         'THE_LIST = {"python": "3.15.2", "packages": {"numpy": 2}}\n', 'OTHER = {}\n',
                         'THE_LIST = {\n'):
                with self.subTest(text):
                    path.write_text(text)
                    with self.assertRaises(package_list.ListUnreadable):
                        package_list.read_list(path)

    def test_only_a_required_package_missing_is_named(self):
        the_list = {'packages': ['numpy', 'selenium', 'typing_extensions']}
        found = {'numpy': '0.0.1', 'typing-extensions': '9.9', 'pandas': '3.1.1', 'pip': '26.0'}
        self.assertEqual(package_list.differences(the_list, found), ['selenium: not installed'])
        self.assertEqual(loaded(LIST_FILE).missing(the_list, found), ['selenium: not installed'], 'the installer\'s')
        self.assertEqual(package_list.differences(the_list, dict(found, selenium='1.0')), [],
                         'any versions, and packages beside them, are never named')


class CreateVenv(unittest.TestCase):

    def test_an_incomplete_venv_is_named_and_never_touched(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder)
            (tree / '.venv').mkdir()
            (tree / '.venv' / 'mine.txt').write_text('kept')
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 2, done)
            self.assertEqual([path.name for path in (tree / '.venv').iterdir()], ['mine.txt'])

    def test_usage_and_an_active_environment_are_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder)
            self.assertEqual(run(tree / CREATE.name, 'now').returncode, 8)
            done = subprocess.run([sys.executable, '-I', '-B', str(tree / CREATE.name)], capture_output=True,
                                  text=True, timeout=60, env={**os.environ, 'VIRTUAL_ENV': 'elsewhere'})
            self.assertEqual(done.returncode, 3, done)
            self.assertFalse((tree / '.venv').exists())

    def test_any_python_makes_the_venv_saying_which_and_verify_names_each_missing_package(self):
        # One environment, made for real, serves both scripts' tests: making one takes some seconds. The Python
        # running these tests is whatever this machine has: no version is prescribed (RAT-170).
        with tempfile.TemporaryDirectory() as folder:
            tree = a_tree(folder)
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 0, done)
            self.assertIn(f'with Python {sys.version.split()[0]} (', done.stdout)
            self.assertIn('SUCCESS: .venv is made', done.stdout)
            python = loaded(tree / CREATE.name).PYTHON
            self.assertTrue(python.is_file())
            done = run(tree / CREATE.name)
            self.assertEqual(done.returncode, 0, done)
            self.assertIn('already there; it is left as it is', done.stdout)
            # VERIFY by the tree's own Python: nothing is installed; each required package is named as missing.
            done = run(tree / LIST_FILE.name, 'VERIFY', python=str(python))
            self.assertEqual(done.returncode, 1, done)
            self.assertIn('[DEPS] DIFFERENT: numpy: not installed', done.stdout)
            self.assertIn('NOT READY', done.stdout)
            self.assertNotIn('WARNING', done.stdout)
            records = list((tree / 'transitory_data' / 'dependency_snapshots').iterdir())
            self.assertEqual(len(records), 1)
            self.assertTrue(records[0].read_bytes().startswith(b'Python: '))
            self.assertIn(b'\r\nInstalled packages:\r\n', records[0].read_bytes())
            self.assertEqual(run(tree / LIST_FILE.name, 'LATER', python=str(python)).returncode, 2)
            done = run(tree / LIST_FILE.name, 'VERIFY')
            self.assertEqual(done.returncode, 2, 'not this tree\'s own Python: refused')


class TheDependencyScript(unittest.TestCase):
    # S6 section 4 as RAT-170 made it: the words, and what is a failure. Pip, the .venv and the record stood in for.

    def main(self, words: list, found: dict, check_code: int = 0) -> tuple:
        """Run the dependency script's main(words) in this process. found: {canonical name: version} as installed;
        check_code: pip check's exit code. Returns (exit code, what it said, the pip install commands given)."""
        script = loaded(LIST_FILE)
        installs = []

        def called(command):
            installs.append(command)
            return 0

        def ran(command, **_):
            faulty = 'check' in command and check_code
            out = 'scipy 1.0 requires numpy, which is not installed.\n' if faulty else 'numpy==0.0.1\n'
            return subprocess.CompletedProcess(command, check_code if 'check' in command else 0, stdout=out, stderr='')
        printed = StringIO()
        with mock.patch.object(script, 'same_folder', return_value=True), \
                mock.patch.object(script, 'installed', return_value=found), \
                mock.patch.object(script.subprocess, 'call', side_effect=called), \
                mock.patch.object(script.subprocess, 'run', side_effect=ran), \
                mock.patch.object(script, 'write_record', return_value=script.TREE / 'record.txt'), \
                redirect_stdout(printed):
            code = script.main(words)
        return code, printed.getvalue(), installs

    def test_no_word_install_upgrade_and_upgrade_install_and_upgrade_the_five_ready_made(self):
        found = {name: '0.0.1' for name in THE_FIVE}
        for words in ([], ['INSTALL_UPGRADE'], ['upgrade']):
            with self.subTest(words):
                code, said, installs = self.main(words, found)
                self.assertEqual(code, 0, said)
                self.assertEqual(len(installs), 1)
                self.assertEqual(installs[0][1:], ['-m', 'pip', 'install', '--only-binary=:all:', '--upgrade',
                                                   *THE_FIVE])
                self.assertIn('[DEPS] Mode: INSTALL_UPGRADE.', said)

    def test_install_upgrades_nothing_and_verify_installs_nothing(self):
        found = {name: '0.0.1' for name in THE_FIVE}
        code, said, installs = self.main(['INSTALL'], found)
        self.assertEqual(code, 0, said)
        self.assertEqual(installs[0][1:], ['-m', 'pip', 'install', '--only-binary=:all:', *THE_FIVE])
        code, said, installs = self.main(['VERIFY'], found)
        self.assertEqual(code, 0, said)
        self.assertEqual(installs, [])

    def test_any_versions_and_packages_beside_them_are_success_with_no_warning(self):
        code, said, _ = self.main(['VERIFY'], dict({name: '0.0.1' for name in THE_FIVE}, pandas='3.1.1', pip='26.0'))
        self.assertEqual(code, 0, said)
        self.assertIn('[DEPS] SUCCESS: this .venv is at the list.\n', said)
        self.assertNotIn('WARNING', said)
        self.assertIn(f'This .venv runs Python {sys.version.split()[0]}.', said)

    def test_a_required_package_missing_or_a_failed_pip_check_is_a_failure(self):
        code, said, _ = self.main(['VERIFY'], {name: '1.0' for name in THE_FIVE if name != 'scipy'})
        self.assertEqual(code, 1, said)
        self.assertIn('[DEPS] DIFFERENT: scipy: not installed', said)
        self.assertIn('NOT READY: 1 fault(s)', said)
        code, said, _ = self.main(['VERIFY'], {name: '1.0' for name in THE_FIVE}, check_code=1)
        self.assertEqual(code, 1, said)
        self.assertIn('[DEPS] DIFFERENT: inconsistent: scipy 1.0 requires numpy, which is not installed.', said)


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
