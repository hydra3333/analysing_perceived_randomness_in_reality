"""Tests of the UTF-8 file form (the UTF-8 amendment, RAT-142; the multiprocessing design's slice S6).

What this file is for
    Every project text is UTF-8 without a signature, its lines ending CRLF. These tests prove that the readers of
    ordinary project text refuse invalid UTF-8, a signature and a NUL, naming the file and the place; that ordinary
    non-ASCII text goes through each writer and reader of rule 6 as exact UTF-8 bytes with CRLF once and no
    signature; that a record with a non-ASCII value keeps its canonical bytes (escapes) and its line on disk ASCII;
    that the project's checker refuses a signature and finds code that reads or writes text without naming its
    encoding, and finds none in the living code; that an entry point's redirected output is UTF-8 with CRLF once,
    a traceback included; and that the launchers print only fixed ASCII text.

Which part of the project's rules it tests
    doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md (RAT-142) rules 1 to 8 and 10, and section 5.

Which of the project's own modules it uses
    research.windows_text, research.settings, research.method_flags, research.tree_lock, research.variant_lists,
    reporting.printouts, reporting.inventory, reporting.report_settings, deploy/file_form.py, and the fixtures.
"""
import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT / 'deploy') not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT / 'deploy'))

import file_form                                            # noqa: E402  (after the path line above)
import research_fixtures as fx                              # noqa: E402
from _common.canonical_encoding import canonical_bytes     # noqa: E402
from reporting import inventory, printouts, report_settings  # noqa: E402
from research import method_flags, reader, settings, tree_lock, variant_lists  # noqa: E402
from research.windows_text import (SIGNATURE, TextRefused, line_feeds_only, say_line, text_bytes,  # noqa: E402
                                   text_of)

GAME = fx.GAME
# Ordinary text with characters outside ASCII (built from their numbers, so that this file stays ASCII): an
# accented letter, a Greek letter, a CJK character and an emoji.
E_ACUTE = chr(0xE9)
NON_ASCII = f'Caf{E_ACUTE} {chr(0x3C3)} {chr(0x5B9F)} {chr(0x1F600)}'
BACKSLASH = chr(0x5C)
# Bytes that are not project text, with what the refusal must name.
NOT_TEXT = {'a signature': (SIGNATURE + b'role = DEV\r\n', 'signature'),
            'a NUL': (b'role = DEV\r\n\x00\r\n', 'NUL byte at byte 13'),
            'invalid UTF-8': (b'role = D\xffEV\r\n', 'not UTF-8 at byte 9')}


def inventory_or_none(folder):
    """read_inventory's answer to a damaged inventory: set aside (None, or its own refusal) and started again."""
    try:
        return inventory.read_inventory(folder)
    except inventory.InventoryFault:
        return None


class TheReader(unittest.TestCase):

    def test_project_text_is_read_and_anything_else_refused_with_the_file_and_the_place(self):
        self.assertEqual(text_of(text_bytes(NON_ASCII + '\n'), 'x'), NON_ASCII + '\r\n')
        for what, (data, words) in NOT_TEXT.items():
            with self.subTest(what), self.assertRaises(TextRefused) as refused:
                text_of(data, 'THE_FILE.ini')
            self.assertIn('THE_FILE.ini', str(refused.exception))
            self.assertIn(words, str(refused.exception))

    def test_each_reader_of_ordinary_text_refuses_bytes_that_are_not_project_text(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for number, (what, (data, _)) in enumerate(NOT_TEXT.items()):
                with self.subTest(what):
                    (root / report_settings.SETTINGS_NAME).write_bytes(data)
                    with self.assertRaises(report_settings.ReportSettingsRefused):
                        report_settings.read_settings(root)
                    (root / method_flags.RETIRED_NAME).write_bytes(data)
                    with self.assertRaises(method_flags.FlagFault):
                        method_flags.status_of(root, GAME)
                    tree = fx.make_tree(root / f'bad{number}')
                    (tree / settings.SETTINGS_FILE_NAME).write_bytes(data)
                    with self.assertRaises(settings.SettingsRefused):
                        settings.read_settings(tree)
                    (root / 'reports').mkdir(exist_ok=True)
                    inventory.inventory_path(root / 'reports').write_bytes(data)
                    self.assertIsNone(inventory_or_none(root / 'reports'))


class TheWriters(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)

    def test_a_report_and_its_side_file_carry_non_ascii_text_as_utf8_crlf_once_no_signature(self):
        writer = printouts.ReportWriter(self.root, GAME, '2026-12-01 20:10')
        self.assertTrue(writer.write('a.txt', f'{NON_ASCII}\nsecond\n'))
        data = (writer.root / 'a.txt').read_bytes()
        self.assertEqual(data, f'{NON_ASCII}\r\nsecond\r\n'.encode('utf-8'))
        self.assertEqual(file_form.faults_in_bytes(data, file_form.CRLF), [])
        self.assertFalse(writer.write('a.txt', f'{NON_ASCII}\nsecond\n'), 'the same bytes were written again')
        writer.write(f'caf{E_ACUTE}.txt', 'x\n')
        writer.tidy_times()
        side = (writer.root / printouts.MADE_TIMES_NAME).read_bytes()
        self.assertFalse(side.startswith(SIGNATURE))
        self.assertEqual(file_form.faults_in_bytes(side, file_form.CRLF), [])
        self.assertIn(f'caf{E_ACUTE}.txt,2026-12-01 20:10,current\r\n'.encode('utf-8'), side)

    def test_a_retirement_reason_and_the_report_settings_keep_non_ascii_text(self):
        method_flags.write_retired(self.root, {GAME: 1601}, f'retired: {NON_ASCII}')
        data = (self.root / method_flags.RETIRED_NAME).read_bytes()
        self.assertEqual(file_form.faults_in_bytes(data, file_form.CRLF), [])
        self.assertEqual(method_flags.status_of(self.root, GAME).withdrawn_reason, f'retired: {NON_ASCII}')
        (self.root / report_settings.SETTINGS_NAME).write_bytes(text_bytes(f'; {NON_ASCII}\n'))
        self.assertEqual(len(report_settings.read_settings(self.root).text_digest()), 64)

    def test_a_tree_and_its_lock_at_a_path_with_non_ascii_characters(self):
        tree = fx.make_tree(self.root / f'tr{E_ACUTE}e {chr(0x5B9F)}')
        self.assertEqual(settings.read_settings(tree).tree_root, tree)
        path = tree / tree_lock.RECORDS_FOLDER / tree_lock.LOCK_NAME
        with tree_lock.FileLock(path, 'research job', '2026-12-01 20:10'):
            self.assertEqual(file_form.faults_in_bytes(path.read_bytes(), file_form.CRLF), [])
        self.assertFalse(path.exists())

    def test_a_record_with_a_non_ascii_value_keeps_its_canonical_bytes_and_its_line_is_ascii(self):
        record = {'draw': 1601, 'note': NON_ASCII}
        line = variant_lists.record_bytes(record)
        line.decode('ascii')
        self.assertEqual(line, canonical_bytes(record)[:-1] + b'\r\n')
        self.assertIn((BACKSLASH + 'u00e9').encode('ascii'), line)
        self.assertEqual(json.loads(line.decode('ascii')), record)


class WhatIsWrittenAndRead(unittest.TestCase):
    """S6-C03: prohibited bytes are refused where text is written, and the results files are checked whole."""

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)

    def test_the_writer_refuses_a_leading_signature_character_and_a_nul_and_writes_valid_text_as_it_is(self):
        for text, words in ((chr(0xFEFF) + 'x\n', 'U+FEFF'), ('x' + chr(0) + '\n', 'NUL at character 2')):
            with self.subTest(words), self.assertRaises(TextRefused) as refused:
                text_bytes(text)
            self.assertIn(words, str(refused.exception))
        with self.assertRaises(UnicodeEncodeError):
            text_bytes('a lone surrogate ' + chr(0xDCFF) + '\n')
        self.assertEqual(text_bytes(f'x{chr(0xFEFF)}y\n'), f'x{chr(0xFEFF)}y\r\n'.encode('utf-8'))
        writer = printouts.ReportWriter(self.root, GAME, '2026-12-01 20:10')
        with self.assertRaises(TextRefused):
            writer.write('a.txt', 'one' + chr(0) + '\n')
        self.assertFalse((writer.root / 'a.txt').exists())
        with self.assertRaises(method_flags.FlagFault):
            method_flags.write_retired(self.root, {GAME: 1601}, 'a' + chr(0) + 'b')

    def test_a_side_file_that_is_not_project_text_is_written_afresh_never_added_to(self):
        """The side file of making times is derived by the reports: one that is not project text is never read as
        valid and never added to; it is written afresh in the standard form, the kept file's time "unknown", with
        the warning W4 (S4 v0.4 item 3, RAT-163, replacing this file's refusal under RAT-142). Other files that
        are not project text are still refused (the tests above and below)."""
        writer = printouts.ReportWriter(self.root, GAME, '2026-12-01 20:10')
        writer.root.mkdir(parents=True)
        times = writer.root / printouts.MADE_TIMES_NAME
        (writer.root / 'kept.txt').write_bytes(b'kept\r\n')
        for data, words in NOT_TEXT.values():
            with self.subTest(words):
                times.write_bytes(data)
                (writer.root / 'a.txt').unlink(missing_ok=True)
                writer = printouts.ReportWriter(self.root, GAME, '2026-12-01 20:10')
                self.assertTrue(writer.write('a.txt', 'one\n'))
                writer.tidy_times()
                self.assertIn(words, writer.times_note)
                self.assertTrue(writer.times_note.startswith(f'WARNING W4: {GAME}: '), writer.times_note)
                self.assertEqual(times.read_bytes(), b'file,made,status\r\na.txt,2026-12-01 20:10,current\r\n'
                                                     b'kept.txt,unknown,current\r\n')

    def test_the_results_master_and_its_ledger_are_ascii_text_in_every_byte(self):
        tree = fx.make_tree(self.root / 'results')
        fx.write_results(tree, GAME, 1160)
        self.assertEqual(reader.results_on_file(tree, GAME).last_draw, 1160)
        master, ledger = reader.results_paths(tree, GAME)
        good_master, good_ledger = master.read_bytes(), ledger.read_bytes()
        for path, good in ((master, good_master), (ledger, good_ledger)):
            for bad in (b'\x00', E_ACUTE.encode('utf-8')):
                with self.subTest(path=path.name, bad=bad):
                    at = good.rindex(b',') + 1            # in the last row's last field, which no check reads
                    path.write_bytes(good[:at] + bad + good[at:])
                    with self.assertRaises(reader.ResultsRefused) as refused:
                        reader.results_on_file(tree, GAME)
                    self.assertIn(f'byte {at + 1} is', str(refused.exception))
                    self.assertIn(path.name, str(refused.exception))
                    path.write_bytes(good)


class TheChecker(unittest.TestCase):

    def test_a_signature_is_a_fault_and_is_never_converted(self):
        faults = file_form.faults_in_bytes(SIGNATURE + b'one\r\n', file_form.CRLF)
        self.assertEqual(len(faults), 1)
        self.assertIn('signature', faults[0])
        with self.assertRaises(file_form.FileFormRefused):
            file_form.to_form(SIGNATURE + b'one\n', file_form.CRLF)
        self.assertIn('UTF-8 without a signature', file_form.RULE_IN_SHORT)

    def test_text_read_or_written_without_an_encoding_is_found(self):
        source = ("from pathlib import Path\nopen('a')\nopen('a', 'w', newline='')\nopen('a', 'rb')\n"
                  "Path('a').read_text()\nPath('a').write_text('x', encoding='utf-8', newline='')\n"
                  "open('a', 'r', encoding='utf-8')\n")
        self.assertEqual([line for line, _ in file_form.text_without_a_named_encoding(source)], [2, 3, 5])

    def test_the_living_code_names_every_encoding_and_every_line_ending(self):
        for top in ('src', 'deploy'):
            for path in sorted((REPOSITORY_ROOT / top).rglob('*.py')):
                source = path.read_bytes().decode('utf-8')
                with self.subTest(path=path.relative_to(REPOSITORY_ROOT).as_posix()):
                    self.assertEqual(file_form.text_without_a_named_encoding(source), [])
                    self.assertEqual(file_form.writes_without_a_named_line_ending(source), [])


class TheStandardStreams(unittest.TestCase):

    def assert_project_text(self, data: bytes) -> None:
        self.assertFalse(data.startswith(SIGNATURE))
        data.decode('utf-8')
        self.assertNotIn(b'\r\r', data)
        self.assertEqual(file_form.faults_in_bytes(data, file_form.CRLF), [], data)

    def test_redirected_output_and_a_traceback_are_utf8_with_crlf_once(self):
        code = ("import sys; sys.path[:0] = ['src']\n"
                "from research.windows_text import set_up_standard_streams, line_feeds_only\n"
                "set_up_standard_streams()\n"
                f"print({NON_ASCII!r})\n"
                "print(line_feeds_only('from a child' + chr(13) + chr(10) + 'second' + chr(13) + chr(10)), end='')\n"
                "print('a lone surrogate: ' + chr(0xDCFF), file=sys.stderr)\n"
                f"raise ValueError({NON_ASCII!r})\n")
        done = subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, cwd=REPOSITORY_ROOT,
                              timeout=120)
        self.assertNotEqual(done.returncode, 0)
        self.assert_project_text(done.stdout)
        self.assertEqual(done.stdout, f'{NON_ASCII}\r\nfrom a child\r\nsecond\r\n'.encode('utf-8'))
        self.assert_project_text(done.stderr)
        self.assertIn((BACKSLASH + 'udcff').encode('ascii'), done.stderr)
        self.assertIn(b'Traceback (most recent call last):\r\n', done.stderr)
        self.assertIn(f'ValueError: {NON_ASCII}\r\n'.encode('utf-8'), done.stderr)

    def test_an_entry_points_own_output_is_crlf(self):
        done = subprocess.run([sys.executable, '-I', '-B', str(REPOSITORY_ROOT / 'src' / 'research_command.py')],
                              capture_output=True, timeout=120)
        self.assertEqual(done.returncode, 2)
        self.assertTrue(done.stdout.endswith(b'Run_Research.bat.\r\n'), done.stdout)
        self.assert_project_text(done.stdout)

    def test_line_feeds_only_leaves_no_carriage_return(self):
        self.assertEqual(line_feeds_only('a\r\nb\rc\n'), 'a\nb\nc\n')

    def test_the_default_say_gives_the_stream_line_feeds_only(self):
        caught = io.StringIO()
        with contextlib.redirect_stdout(caught):
            say_line('Traceback ...\r\n  a line\r\n')
        self.assertEqual(caught.getvalue(), 'Traceback ...\n  a line\n\n')


# What the environment scripts may echo: values the script itself sets, all ASCII (S6-C02).
FIXED_VALUES = {'%MODE%', '%INSTALL_POLICY%', '%DIRECT_PACKAGES%', '%%P', '%STAMP%', '%RC%'}


class TheLaunchers(unittest.TestCase):

    def test_every_launcher_of_a_program_prints_only_fixed_ascii_text(self):
        for path in sorted(REPOSITORY_ROOT.glob('*.bat')):
            data = path.read_bytes()
            data.decode('ascii')
            if b'research_command.py' not in data and b'dev_command.py' not in data:
                continue
            with self.subTest(path.name):
                for line in data.decode('ascii').splitlines():
                    if line.lstrip().lower().startswith('echo'):
                        self.assertNotIn('%', line, 'a launcher echoes a path or a variable')

    def test_the_environment_scripts_echo_no_path_and_replace_nothing(self):
        for name in ('create_venv.bat', 'install_upgrade_dependencies_into_venv.bat', 'activate_venv.bat',
                     'deactivate_venv.bat'):
            text = (REPOSITORY_ROOT / name).read_bytes().decode('ascii')
            with self.subTest(name):
                self.assertIsNone(re.search(r"""['"]replace['"]""", text), 'a decode that replaces')
                for line in text.splitlines():
                    if 'echo ' in line.lower():
                        echoed = line[line.lower().index('echo '):]
                        self.assertEqual(set(re.findall(r'%%P|%[~\w]+%?', echoed)) - FIXED_VALUES, set(), line)

    def test_the_dependency_comparison_reads_strictly_and_writes_utf8_crlf(self):
        line = next(line for line in (REPOSITORY_ROOT / 'install_upgrade_dependencies_into_venv.bat')
                    .read_bytes().decode('ascii').splitlines() if 'ck=lambda' in line)
        code = line[line.index('-c "') + 4:line.index('" "%BEFORE%"')]
        with tempfile.TemporaryDirectory() as folder:
            before, after = Path(folder) / 'before.txt', Path(folder) / 'after.txt'
            before.write_bytes(b'numpy==2.0\r\npip==24\r\n')
            after.write_bytes(b'numpy==2.1\r\npip==24\r\n')
            done = subprocess.run([sys.executable, '-I', '-c', code, str(before), str(after)], capture_output=True,
                                  timeout=60)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(done.stdout.split(b'\r\n')[0], b'[DEPS] CHANGED numpy: 2.0 -> 2.1')
            self.assertNotIn(b'\r\r', done.stdout)
            for data, words in ((SIGNATURE + b'numpy==2.0\r\n', b'before.txt begins with a byte-order mark'),
                                (b'numpy==2.0\r\n\x00', b'before.txt begins with a byte-order mark or holds a NUL'),
                                (b'numpy==2.\xff\r\n', b'before.txt is not UTF-8 at byte 10')):
                before.write_bytes(data)
                done = subprocess.run([sys.executable, '-I', '-c', code, str(before), str(after)],
                                      capture_output=True, timeout=60)
                self.assertNotEqual(done.returncode, 0, data)
                self.assertTrue(done.stderr.startswith(b'[DEPS] ERROR: ' + words), done.stderr)
                self.assertTrue(done.stderr.endswith(b'it is not compared.\r\n'), done.stderr)
                self.assertNotIn(b'Traceback', done.stderr)

    def test_every_inline_python_of_the_environment_scripts_sets_both_streams(self):
        for name in ('create_venv.bat', 'install_upgrade_dependencies_into_venv.bat'):
            for line in (REPOSITORY_ROOT / name).read_bytes().decode('ascii').splitlines():
                if '" -c "' in line:
                    with self.subTest(name=name, line=line[:60]):
                        self.assertIn('sys.stdout', line)
                        self.assertIn('sys.stderr', line)
                        self.assertIn("encoding='utf-8'", line)
                        self.assertIn("newline='" + BACKSLASH + 'r' + BACKSLASH + "n'", line)

    def test_the_scripts_snapshot_and_package_listing_print_utf8_crlf(self):
        lines = (REPOSITORY_ROOT / 'install_upgrade_dependencies_into_venv.bat').read_bytes().decode('ascii')
        snapshot = next(line for line in lines.splitlines() if 'Installer_SHA256' in line)
        listing = next(line for line in lines.splitlines() if 'importlib.metadata' in line)
        code = snapshot[snapshot.index('-c "') + 4:snapshot.index('" "%~f0"')]
        done = subprocess.run([sys.executable, '-I', '-c', code, __file__], capture_output=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue(done.stdout.startswith(b'Python: '))
        self.assertTrue(done.stdout.endswith(b'Installed packages:\r\n'))
        self.assertNotIn(b'\r\r', done.stdout)
        code = listing[listing.index('-c "') + 4:listing.index('" %DIRECT_PACKAGES%')]
        done = subprocess.run([sys.executable, '-I', '-c', code, 'pip', 'no-such-package-here'],
                              capture_output=True, timeout=60)
        self.assertEqual(done.returncode, 7)
        self.assertTrue(done.stdout.endswith(b'no-such-package-here NOT INSTALLED\r\n'), done.stdout)


if __name__ == '__main__':
    unittest.main()
