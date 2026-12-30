"""Tests of the environment scripts and the list of required packages (the integrated design, S6 section 4; S1
section 1; RAT-170; RAT-171).

The environment scripts are four plain BATs alone, with no Python program beside them (RAT-171). The dependency BAT is
the one place the required packages are listed, without versions; each run writes them, one per line, to
requirements.txt, which the other programs read (infrastructure.shared.package_list), never the BAT itself. No Python or package
version is prescribed or compared, and no package beside them is named.
The BATs cannot run here (they need Windows): they are checked as text, and the owner's PC proves them when a .venv
is made.
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TREE_OF_THIS_FILE / 'src'), str(TREE_OF_THIS_FILE)]
from infrastructure.shared import package_list  # noqa: E402  (after the path line above)

DEPS = TREE_OF_THIS_FILE / 'install_upgrade_dependencies_into_venv.bat'
CREATE = TREE_OF_THIS_FILE / 'create_venv.bat'
THE_FIVE = ['numpy', 'scipy', 'selenium', 'threadpoolctl', 'xlsxwriter']
# A line of the dependency BAT that adds a required package to its list.
LIST_LINE = re.compile(r'set "REQUIRED=%REQUIRED% ([A-Za-z0-9._-]+)"\Z')


def text(path: Path) -> str:
    """A BAT's text (ASCII, CRLF)."""
    return path.read_bytes().decode('ascii')


class TheList(unittest.TestCase):

    def test_the_bats_list_is_the_five_and_requirements_txt_is_exactly_what_it_writes(self):
        names = [match.group(1) for line in text(DEPS).splitlines() if (match := LIST_LINE.match(line))]
        self.assertEqual(names, THE_FIVE, 'the owner\'s short list, no versions')
        # What "> requirements.txt (for %%P in (%REQUIRED%) do echo %%P)" writes: each name, CRLF, nothing else.
        written = ''.join(f'{name}\r\n' for name in names).encode('ascii')
        self.assertEqual((TREE_OF_THIS_FILE / 'requirements.txt').read_bytes(), written, 'DEV\'s copy, byte for byte')
        self.assertIn('> "%LIST%" (for %%P in (%REQUIRED%) do echo %%P)\r\nif errorlevel 1 goto :cannot_write_list',
                      text(DEPS))
        self.assertEqual(package_list.read_list(TREE_OF_THIS_FILE / 'requirements.txt'), {'packages': THE_FIVE})

    def test_a_list_missing_empty_or_with_a_line_that_is_not_a_name_is_unreadable(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / package_list.LIST_FILE_NAME
            with self.assertRaises(package_list.ListUnreadable):
                package_list.read_list(path)
            for data in (b'', b'\r\n\r\n', b'numpy==2.5\r\n', b"THE_LIST = {'packages': ['numpy']}\r\n",
                         b'numpy scipy\r\n', 'n\u00fcmpy\r\n'.encode('utf-8')):
                with self.subTest(data):
                    path.write_bytes(data)
                    with self.assertRaises(package_list.ListUnreadable):
                        package_list.read_list(path)
            path.write_bytes(b'numpy\r\n\r\nscipy\n')
            self.assertEqual(package_list.read_list(path), {'packages': ['numpy', 'scipy']}, 'blank lines ignored')

    def test_only_a_required_package_missing_is_named(self):
        the_list = {'packages': ['numpy', 'selenium', 'typing_extensions']}
        found = {'numpy': '0.0.1', 'typing-extensions': '9.9', 'pandas': '3.1.1', 'pip': '26.0'}
        self.assertEqual(package_list.differences(the_list, found), ['selenium: not installed'])
        self.assertEqual(package_list.differences(the_list, dict(found, selenium='1.0')), [],
                         'any versions, and packages beside them, are never named')


class TheDependencyBat(unittest.TestCase):
    # S6 section 4 as RAT-171 made it, read as text.

    def test_it_uses_only_this_trees_own_venv_python_and_upgrades_pip_first_ready_made_and_fresh(self):
        bat = text(DEPS)
        self.assertIn('set "PY=%~dp0.venv\\Scripts\\python.exe"\r\n', bat)
        lines = [line for line in bat.splitlines() if ' -m pip install ' in line]
        self.assertEqual(lines, [
            '"%PY%" -m pip install --upgrade --no-cache-dir --only-binary=:all: pip',
            '"%PY%" -m pip install --no-cache-dir --only-binary=:all: %REQUIRED%',
            '"%PY%" -m pip install --upgrade --upgrade-strategy eager --no-cache-dir --only-binary=:all: %REQUIRED%'])
        self.assertLess(bat.index('pip install --upgrade --no-cache-dir --only-binary=:all: pip'),
                        bat.index('%REQUIRED%\r\nif errorlevel 1 goto :failed'))
        for word in ('--verbose', '--check-build-dependencies', 'python.exe -c', '-I -B'):
            self.assertNotIn(word, bat)

    def test_the_words_and_every_failure_gate(self):
        bat = text(DEPS)
        for line in ('if not "%~2"=="" goto :usage', 'if "%MODE%"=="" set "MODE=UPGRADE"',
                     'if /i "%MODE%"=="INSTALL_UPGRADE" set "MODE=UPGRADE"', 'if /i "%MODE%"=="VERIFY" goto :check',
                     'if not exist "%PY%" goto :no_venv', '"%PY%" -m pip check\r\nif errorlevel 1 goto :failed',
                     '"%PY%" --version > "%RECORD%"\r\nif errorlevel 1 goto :cannot_record',
                     '"%PY%" -m pip freeze --all >> "%RECORD%"\r\nif errorlevel 1 goto :cannot_record',
                     'setlocal EnableExtensions DisableDelayedExpansion'):
            with self.subTest(line):
                self.assertIn(line, bat)
        self.assertEqual(bat.count('echo [DEPS] SUCCESS'), 1)
        self.assertLess(bat.index('if not exist "%PY%" goto :no_venv'), bat.index('> "%LIST%"'),
                        'refusals come before the list is written')
        self.assertNotIn('& rem', bat.lower())


class CreateVenv(unittest.TestCase):

    def test_it_uses_the_pcs_python_never_overwrites_and_leaves_nothing_active(self):
        bat = text(CREATE)
        for line in ('if not "%~1"=="" goto :usage', 'if defined VIRTUAL_ENV goto :active',
                     'if exist "%VENV%" goto :already_there', 'python --version', 'python -m venv "%VENV%"',
                     'setlocal EnableExtensions DisableDelayedExpansion'):
            with self.subTest(line):
                self.assertIn(line, bat)
        self.assertNotIn('activate', bat.lower().replace('does not leave the .venv\r\nrem active', ''),
                         'it activates nothing')
        self.assertNotIn('rmdir', bat.lower())
        self.assertNotIn(' del ', bat.lower())


class TheEnvironmentScripts(unittest.TestCase):
    # S6 section 4 (RAT-171): four BATs alone, with no Python program beside any.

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
