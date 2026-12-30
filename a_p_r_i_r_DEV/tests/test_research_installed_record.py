"""Tests of the installed record of a QA or a PROD and the check at the start of a command (S1 section 4).

Each STOP of S1 section 4: the record missing or unreadable; a part that differs; a listed method missing or
different; a method folder the record does not list. A document changed (the manual) is not software and stops
nothing; nothing is changed by the check.
"""
import json
import shutil
import sys
import unittest
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from infrastructure.shared import installed_record, parts
from research import code_identity

if str(Path(__file__).resolve().parents[1] / 'infrastructure' / 'deploy') not in sys.path:
    sys.path.append(str(Path(__file__).resolve().parents[1] / 'infrastructure' / 'deploy'))     # for tree_parts below


class TheInstalledRecord(fx.JobCase):

    def recorded_tree(self, role: str = 'PROD') -> Path:
        """A tree of the role with two toy methods, its launchers and manual, and the record the receiver would
        write for exactly this software."""
        tree = self.tree(role=role)
        for name in parts.LAUNCHER_FILES + ('OPERATIONS_MANUAL.md',):
            (tree / name).write_bytes(b'rem ' + name.encode('ascii') + b'\r\n')
        (tree / 'src' / 'updater').mkdir()
        (tree / 'src' / 'updater' / 'results_updater.py').write_bytes(b'# the updater\r\n')
        installed_record.write_record(tree, installed_record.record_of(
            tree, 'RELEASE_3900X_20261214_101500', 'ab' * 32, installed_record.methods_now(tree)))
        return tree

    def stopped(self, tree: Path) -> str:
        """The STOP's words; fails if there is none."""
        with self.assertRaises(installed_record.SoftwareDiffers) as raised:
            installed_record.check(tree)
        text = str(raised.exception)
        self.assertIn('Nothing has been changed.', text)
        self.assertIn('the release\'s installer again', text)
        return text

    def test_the_software_as_recorded_passes_and_a_document_changed_stops_nothing(self):
        tree = self.recorded_tree()
        installed_record.check(tree)
        (tree / 'OPERATIONS_MANUAL.md').write_bytes(b'my own note\r\n')
        installed_record.check(tree)
        record = json.loads((tree / installed_record.RECORD).read_bytes())
        self.assertEqual(sorted(record['methods']), ['E_901/TOY_A_V1', 'E_901/TOY_B_V1'])
        self.assertEqual(record['release'], {'name': 'RELEASE_3900X_20261214_101500', 'zip_sha256': 'ab' * 32})
        self.assertTrue((tree / installed_record.RECORD).read_bytes().endswith(b'}\r\n'))

    def test_software_that_cannot_be_read_is_the_same_stop_naming_it(self):
        tree = self.recorded_tree()
        fault = PermissionError(13, 'Permission denied', str(tree / 'src' / 'research' / 'job.py'))
        with mock.patch.object(installed_record, 'parts_now', mock.Mock(side_effect=fault)):
            text = self.stopped(tree)
        self.assertIn('the software could not be read', text)
        self.assertIn('job.py: PermissionError: Permission denied', text)

    def test_the_example_settings_file_is_shipped_and_approved_but_never_the_trees_own_settings(self):
        from tree_parts import ROOT_FILES
        self.assertIn('ENVIRONMENT.example.ini', ROOT_FILES)
        self.assertNotIn('ENVIRONMENT.ini', ROOT_FILES)

    def test_a_record_missing_or_unreadable_is_a_stop(self):
        tree = self.recorded_tree()
        path = tree / installed_record.RECORD
        good = path.read_bytes()
        for data, words in ((None, 'the installed record is missing'), (b'{', 'cannot be read'),
                            (good.replace(b'"INSTALLED-1"', b'"OTHER"'), 'cannot be read')):
            with self.subTest(words):
                if data is None:
                    path.unlink()
                else:
                    path.write_bytes(data)
                self.assertIn(words, self.stopped(tree))
                path.write_bytes(good)

    def test_each_difference_of_the_software_is_a_stop_naming_it_and_nothing_is_changed(self):
        tree = self.recorded_tree()
        record = (tree / installed_record.RECORD).read_bytes()
        updater = tree / 'src' / 'updater' / 'results_updater.py'
        updater.write_bytes(b'# changed\r\n')
        self.assertIn('the updater differs from the record', self.stopped(tree))
        updater.write_bytes(b'# the updater\r\n')
        launcher = (tree / 'Run_Research.bat').read_bytes()
        (tree / 'Run_Research.bat').unlink()
        self.assertIn('the launchers, infrastructure\\shared or infrastructure\\backup differ from the record', self.stopped(tree))
        (tree / 'Run_Research.bat').write_bytes(launcher)
        installed_record.check(tree)
        method = fx.method_folder(tree, 'E_901', 'TOY_A_V1') / 'method.py'
        method.write_bytes(method.read_bytes() + b'# changed\r\n')
        self.assertIn('E_901/TOY_A_V1 differs from the record', self.stopped(tree))
        shutil.rmtree(fx.method_folder(tree, 'E_901', 'TOY_A_V1'))
        self.assertIn('E_901/TOY_A_V1 is listed but missing', self.stopped(tree))
        self.add_variant(tree, 'TOY_A_V1')
        installed_record.check(tree)
        self.add_variant(tree, 'TOY_C_V1')
        self.assertIn('E_901/TOY_C_V1 is there but not listed', self.stopped(tree))
        self.assertEqual((tree / installed_record.RECORD).read_bytes(), record, 'the check never writes the record')
        self.assertTrue(fx.method_folder(tree, 'E_901', 'TOY_C_V1').is_dir(), 'nor deletes anything')


if __name__ == '__main__':
    unittest.main()
