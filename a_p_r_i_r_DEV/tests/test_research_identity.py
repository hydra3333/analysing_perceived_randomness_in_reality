"""Tests of the engine's identity code: the settings file, method folders and their fingerprints, and the engine's
own fingerprint.

Each test is named for the rule it proves and plants the fault that rule must catch.
(The simple scheme v0.2 section 4; the settings file: the integrated design, S6 v0.3 section 1.)
"""
import configparser
import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import research_fixtures as fixtures
from infrastructure.shared import settings
from research import code_identity, method_flags, variant_folders

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
# How the supplied example switches a setting off: a ; with no space after it, at the start of the setting's line.
SWITCHED_OFF = re.compile(r'^;(?=[a-z_]+ = )', re.MULTILINE)


class SettingsFile(unittest.TestCase):
    """The settings file in the form of the integrated design (S6 v0.3 section 1): the role, the backup folder and
    the PC; no tree's folder; the folder's name ends in the role; the backup and transfer folders outside the tree;
    the earlier form refused; another PC a warning, never a refusal."""

    def setUp(self):
        """An invented QA tree in a temporary folder."""
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.tree = fixtures.make_tree(Path(self.folder.name) / 'research_QA', role='QA')
        self.backups = fixtures.backup_place(self.tree, 'QA')

    def write(self, **lines) -> None:
        """Write the tree's settings file with its usual lines, each given one replacing it (None leaves it out)."""
        values = {'role': 'QA', 'backup_root': self.backups, 'pc': settings.pc_name(), **lines}
        text = '[environment]\n' + ''.join(f'{key} = {value}\n' for key, value in values.items() if value is not None)
        (self.tree / 'ENVIRONMENT.ini').write_text(text, encoding='utf-8')

    def refused(self, pattern: str, folder: Path | None = None, **read) -> None:
        """Reading the tree's settings is refused with words matching the pattern."""
        with self.assertRaisesRegex(settings.SettingsRefused, pattern):
            settings.read_settings(folder or self.tree, **read)

    def test_a_valid_file_gives_this_trees_role_its_folder_its_backups_and_its_pc(self):
        read = settings.read_settings(self.tree)
        self.assertEqual((read.role, read.tree_root, read.backup_root, read.transfer_root, read.instance, read.pc),
                         ('QA', self.tree, self.backups, None, None, settings.pc_name()))
        self.assertIsNone(read.other_pc())

    def test_the_tracked_example_has_every_setting_switched_off_and_is_right_once_switched_on(self):
        text = (TREE_OF_THIS_FILE / settings.EXAMPLE_FILE_NAME).read_bytes().decode('ascii')
        for switched_on, keys in ((False, []), (True, ['backup_root', 'experiment_db_root', 'instance', 'pc', 'role',
                                                       'spread', 'transfer_root', 'workers'])):
            with self.subTest(switched_on):
                parser = configparser.ConfigParser(interpolation=None, delimiters=('=',), strict=True)
                parser.read_string(SWITCHED_OFF.sub('', text) if switched_on else text)
                self.assertEqual((parser.sections(), sorted(parser['environment'])), (['environment'], keys))
        self.assertEqual(settings.role_of_text(SWITCHED_OFF.sub('', text), 'example'), 'DEV')

    def test_the_example_copied_unchanged_is_refused(self):
        example = (TREE_OF_THIS_FILE / settings.EXAMPLE_FILE_NAME).read_bytes()
        (self.tree / 'ENVIRONMENT.ini').write_bytes(example)
        self.refused(r'\[environment\] role: this setting is missing')

    def test_a_folder_without_a_settings_file_is_not_a_tree(self):
        (self.tree / 'ENVIRONMENT.ini').unlink()
        self.refused('there is no settings file here, so this folder is not a tree')

    def test_a_missing_key_refuses_naming_it(self):
        for key in ('role', 'backup_root', 'pc'):
            with self.subTest(key):
                self.write(**{key: None})
                self.refused(rf'\[environment\] {key}: this setting is missing')

    def test_an_unknown_role_or_a_bad_word_refuses(self):
        for lines, pattern in (({'role': 'TEST'}, 'is not one of DEV, QA, PROD'),
                               ({'instance': 'two words'}, 'instance: "two words" is not a short word'),
                               ({'pc': 'my pc!'}, 'pc: "my pc!" is not a PC')):
            with self.subTest(lines):
                self.write(**lines)
                self.refused(pattern)

    def test_the_role_must_be_the_ending_of_the_folders_name_and_the_one_meant(self):
        self.write(role='PROD')
        self.refused('does not end with PROD')
        self.write()
        self.refused('this tree is QA, but the command means the PROD tree', must_be='PROD')

    def test_a_file_in_the_earlier_form_is_refused_with_its_remedy(self):
        (self.tree / 'ENVIRONMENT.ini').write_text(
            f'[environment]\nrole = QA\n[QA]\ntree_root = {self.tree}\nbackup_root = {self.backups}\n',
            encoding='utf-8')
        self.refused('the earlier form, which names all three trees. Write it afresh from ENVIRONMENT.example.ini')
        self.assertEqual(settings.role_of_text((self.tree / 'ENVIRONMENT.ini').read_text(), 'x'), 'QA',
                         'its role is still read, for a backup\'s facts and the comparison tool')

    def test_the_backup_and_transfer_folders_lie_outside_the_tree(self):
        for key in ('backup_root', 'transfer_root'):
            for place in (self.tree, self.tree / 'backups'):
                with self.subTest(key=key, place=place):
                    self.write(**{key: place})
                    self.refused(rf'{key}: .* must be a folder outside the tree')
        self.write(transfer_root=self.tree.parent / 'transfer')
        self.assertEqual(settings.read_settings(self.tree).transfer_root, self.tree.parent / 'transfer')

    def test_a_relative_path_refuses(self):
        self.write(backup_root='backups')
        self.refused(r'backup_root: "backups" is not an absolute path')

    def test_a_file_or_a_network_place_as_a_folder_and_a_settings_file_that_cannot_be_read_refuse(self):
        a_file = self.tree.parent / 'a_file'
        a_file.write_text('x', encoding='ascii')
        self.write(backup_root=a_file)
        self.refused(r'backup_root: ".*a_file" is a file, not a folder')
        self.write(transfer_root='//server/share/releases')
        self.refused(r'transfer_root: "//server/share/releases" is a network location')
        self.write()
        with mock.patch.object(Path, 'read_bytes', mock.Mock(side_effect=PermissionError(13, 'Permission denied'))):
            self.refused(r'ENVIRONMENT.ini: cannot be read \(PermissionError')

    def test_a_path_through_a_link_refuses(self):
        link = self.tree.parent / 'link_place'
        if fixtures.make_folder_link(link, self.tree.parent) is None:
            self.skipTest('this machine allows neither a symbolic link nor a junction')
        self.write(backup_root=link / 'backups')
        self.refused('is not its own real path')

    def test_another_pc_is_a_warning_never_a_refusal(self):
        self.write(pc='OTHERPC')
        read = settings.read_settings(self.tree)
        self.assertIn('was written for the PC "OTHERPC"', read.other_pc())
        self.assertIn('Check its workers, its backup folder and its .venv', read.other_pc())


class VariantFolders(unittest.TestCase):
    """Specification 3.4: the declaration, the folder's files, and the fingerprint."""

    def setUp(self):
        """An invented tree with one toy variant that lists one helper."""
        self.folder = tempfile.TemporaryDirectory()
        self.tree = fixtures.make_tree(Path(self.folder.name) / 'dev')
        self.methods = self.tree / 'src' / 'methods'
        (self.methods / '_shared').mkdir()
        (self.methods / '_shared' / 'toy_helper_v1.py').write_text('VALUE = 1\n')
        self.variant_folder = fixtures.add_toy_variant(self.tree, 'E_901', 'TOY_COUNTS_V1',
                                                       helpers=['_shared/toy_helper_v1.py'])

    def tearDown(self):
        """Remove the temporary folder."""
        self.folder.cleanup()

    def fingerprint(self) -> str:
        """The toy variant's fingerprint as the tree stands."""
        return variant_folders.read_variant(self.methods, 'E_901', 'TOY_COUNTS_V1').fingerprint

    def rewrite_declaration(self, **changes) -> None:
        """Change keys of the toy variant's VARIANT.json (None removes a key)."""
        path = self.variant_folder / 'VARIANT.json'
        declaration = json.loads(path.read_text())
        for key, value in changes.items():
            if value is None:
                declaration.pop(key)
            else:
                declaration[key] = value
        path.write_text(json.dumps(declaration))

    def test_the_fingerprint_is_the_sha256_of_the_sorted_hashed_file_list(self):
        variant = variant_folders.read_variant(self.methods, 'E_901', 'TOY_COUNTS_V1')
        self.assertEqual([path for path, _ in variant.fingerprint_lines],
                         ['E_901/TOY_COUNTS_V1/VARIANT.json', 'E_901/TOY_COUNTS_V1/method.py',
                          '_shared/toy_helper_v1.py'])
        self.assertEqual(variant.fingerprint, variant_folders.fingerprint_of(variant.fingerprint_lines))
        self.assertEqual(variant.method_id, 'E_901')
        self.assertEqual(variant.fingerprint, self.fingerprint())

    def test_a_changed_byte_in_each_listed_file_changes_the_fingerprint(self):
        for path in (self.variant_folder / 'method.py', self.variant_folder / 'VARIANT.json',
                     self.methods / '_shared' / 'toy_helper_v1.py'):
            before, original = self.fingerprint(), path.read_bytes()
            path.write_bytes(original + b'\n')
            self.assertNotEqual(self.fingerprint(), before, path.name)
            path.write_bytes(original)
            self.assertEqual(self.fingerprint(), before)

    def test_the_three_small_files_and_pythons_cache_do_not_enter_the_fingerprint(self):
        before = self.fingerprint()
        for name in method_flags.PASSED_OVER_NAMES:
            (self.variant_folder / name).write_text('x')
        (self.variant_folder / '__pycache__').mkdir()
        (self.variant_folder / '__pycache__' / 'method.cpython-315.pyc').write_bytes(b'\0')
        self.assertEqual(self.fingerprint(), before)

    def test_an_editors_backup_file_in_the_folder_is_named_and_refused(self):
        (self.variant_folder / 'method.py.bak').write_text('x')
        with self.assertRaisesRegex(variant_folders.VariantRefused, r'method\.py\.bak.*remove it or list it'):
            self.fingerprint()

    def test_a_missing_helper_and_a_missing_listed_file_refuse(self):
        (self.methods / '_shared' / 'toy_helper_v1.py').unlink()
        with self.assertRaisesRegex(variant_folders.VariantRefused, 'toy_helper_v1.py.*missing'):
            self.fingerprint()
        self.rewrite_declaration(helpers=[], files=['method.py', 'extra.py'])
        with self.assertRaisesRegex(variant_folders.VariantRefused, 'extra.py.*missing'):
            self.fingerprint()

    def test_each_fault_in_a_declaration_refuses(self):
        original = (self.variant_folder / 'VARIANT.json').read_text()
        for changes, message in (
                ({'title': None}, 'exactly the keys'),
                ({'variant': 'OTHER_NAME_V1'}, 'equal the folder names'),
                ({'games': ['POWERBALL', 'KENO'], 'minimum_earlier_draws': {'POWERBALL': 3, 'KENO': 3}}, 'not a game'),
                ({'minimum_earlier_draws': {'POWERBALL': 0, 'OZLOTTO': 3}}, 'whole number of 1 or more'),
                ({'minimum_earlier_draws': {'POWERBALL': 3}}, 'exactly those games'),
                ({'observation_view': 'EVERYTHING'}, 'observation_view'),
                ({'files': ['other.py']}, 'method.py among them'),
                ({'helpers': ['..\\\\outside.py']}, 'forward slashes'),
                ({'helpers': ['../outside.py']}, 'forward slashes')):
            (self.variant_folder / 'VARIANT.json').write_text(original)
            self.rewrite_declaration(**changes)
            with self.assertRaisesRegex(variant_folders.VariantRefused, message, msg=str(changes)):
                self.fingerprint()

    def test_find_variants_returns_valid_folders_and_names_refused_ones(self):
        fixtures.add_toy_variant(self.tree, 'E_901', 'TOY_BROKEN_V1')
        (self.methods / 'E_901' / 'TOY_BROKEN_V1' / 'scratch.txt').write_text('x')
        (self.methods / 'E_901' / '__pycache__').mkdir()
        (self.methods / 'not_a_family').mkdir()
        found, refused = variant_folders.find_variants(self.methods)
        self.assertEqual([v.identity for v in found], ['E_901/TOY_COUNTS_V1'])
        self.assertEqual([identity for identity, _ in refused], ['E_901/TOY_BROKEN_V1'])
        self.assertIn('scratch.txt', refused[0][1])

    def test_load_method_imports_this_trees_file_and_refuses_another_trees(self):
        variant = variant_folders.read_variant(self.methods, 'E_901', 'TOY_COUNTS_V1')
        with fixtures.ImportPath(self.tree):
            module = variant_folders.load_method(variant)
            self.assertEqual(Path(module.__file__).resolve(), (self.variant_folder / 'method.py').resolve())
            other = fixtures.make_tree(Path(self.folder.name) / 'other')
            fixtures.add_toy_variant(other, 'E_901', 'TOY_COUNTS_V1')
            elsewhere = variant_folders.read_variant(other / 'src' / 'methods', 'E_901', 'TOY_COUNTS_V1')
            with self.assertRaisesRegex(variant_folders.VariantRefused, 'Another tree'):
                variant_folders.load_method(elsewhere)

    def test_a_method_file_without_verify_refuses(self):
        path = self.variant_folder / 'method.py'
        path.write_text(path.read_text().replace('def verify(', 'def check('))
        with fixtures.ImportPath(self.tree):
            with self.assertRaisesRegex(variant_folders.VariantRefused, r'no verify\(\)'):
                variant_folders.load_method(variant_folders.read_variant(self.methods, 'E_901', 'TOY_COUNTS_V1'))


class TheEnginesFingerprint(unittest.TestCase):
    """Scheme section 4: one SHA-256 over every file under src/ outside the method families."""

    def setUp(self):
        """An invented tree with one engine file, a shared module and one method."""
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.tree = fixtures.make_tree(Path(self.folder.name) / 'dev')
        (self.tree / 'src' / 'methods' / '_common').mkdir()
        (self.tree / 'src' / 'methods' / '_common' / 'shared.py').write_text('# shared\n', encoding='ascii')
        self.method = fixtures.add_toy_variant(self.tree, 'E_901', 'TOY_A_V1')

    def test_it_is_the_sha256_of_the_sorted_hashed_file_list(self):
        files = code_identity.infrastructure_files(self.tree)
        self.assertEqual(files, ['src/methods/_common/shared.py', f'src/{fixtures.ENGINE_FILE}'])
        text = ''.join(f'{name}\t{hashlib.sha256((self.tree / name).read_bytes()).hexdigest()}\n' for name in files)
        self.assertEqual(code_identity.infrastructure_fingerprint(self.tree),
                         hashlib.sha256(text.encode('utf-8')).hexdigest())

    def test_a_changed_added_or_removed_engine_file_changes_it(self):
        seen = {code_identity.infrastructure_fingerprint(self.tree)}
        (self.tree / 'src' / fixtures.ENGINE_FILE).write_text('# changed\n', encoding='ascii')
        seen.add(code_identity.infrastructure_fingerprint(self.tree))
        (self.tree / 'src' / 'research').mkdir()
        (self.tree / 'src' / 'research' / 'new_module.py').write_text('# new\n', encoding='ascii')
        seen.add(code_identity.infrastructure_fingerprint(self.tree))
        (self.tree / 'src' / 'methods' / '_common' / 'shared.py').unlink()
        seen.add(code_identity.infrastructure_fingerprint(self.tree))
        self.assertEqual(len(seen), 4)

    def test_the_methods_the_small_files_and_pythons_cache_are_not_part_of_it(self):
        before = code_identity.infrastructure_fingerprint(self.tree)
        (self.method / 'method.py').write_text('# another method\n', encoding='ascii')
        (self.method.parent / 'family_helper.py').write_text('# a helper of the family\n', encoding='ascii')
        (self.tree / 'src' / 'methods' / '_shared').mkdir()
        (self.tree / 'src' / 'methods' / '_shared' / 'helper.py').write_text('# a helper methods list\n', encoding='ascii')
        for name in method_flags.PASSED_OVER_NAMES:
            (self.tree / 'src' / name).write_bytes(b'; a flag\r\n')
            (self.method / name).write_bytes(b'; a flag\r\n')
        (self.tree / 'src' / '__pycache__').mkdir()
        (self.tree / 'src' / '__pycache__' / 'toy_engine.cpython-315.pyc').write_bytes(b'\0')
        self.assertEqual(code_identity.infrastructure_fingerprint(self.tree), before)

    def test_it_is_kept_beside_the_results_and_read_back(self):
        self.assertIsNone(code_identity.stored_fingerprint(self.tree))
        code_identity.store_fingerprint(self.tree, 'ab12')
        self.assertEqual(code_identity.stored_fingerprint(self.tree), 'ab12')
        path = self.tree / 'results' / 'research' / code_identity.STORED_NAME
        self.assertTrue(path.read_bytes().endswith(b'fingerprint = ab12\r\n'))
        path.write_bytes(b'damaged')
        self.assertIsNone(code_identity.stored_fingerprint(self.tree), 'unreadable is the same as not kept')


if __name__ == '__main__':
    unittest.main()
