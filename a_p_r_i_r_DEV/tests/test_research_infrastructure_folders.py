"""Tests of the folder infrastructure: what may lie in it, how its modules are named, and how its two folders are protected and delivered.

What this file is for
    RAT-202 gave what runs a tree, and is no research, a folder of its own. Each test here holds one rule of
    exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md: sections 4 and 5, and the transitions of section 6 that need no
    second release of the project (those between today's released software and this one were run by the programs' own commands, with the
    scripts of exchange/CLAUDE_WEB_TOOLS/infra_trial).

Which of the project's own modules it uses
    infrastructure.shared.parts and infrastructure.shared.installed_record, the code under test; the installer and DEV's tools, through the
    cases of test_research_release.py and test_research_db_delivery.py
"""
from __future__ import annotations

import ast
import hashlib
import os
import shutil
import subprocess
import sys
import unittest
import zipfile
from contextlib import contextmanager
from datetime import timedelta
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from test_research_db_delivery import DeliveryCase
from test_research_release import FAMILY, LATER, MOMENT, TREE_OF_THIS_FILE, ReleaseCase, environment_as_listed

import db_lists  # noqa: E402  (infrastructure/deploy/, on the path by the line above)
import dev_tools  # noqa: E402
import release_tools  # noqa: E402
from infrastructure.backup import backup  # noqa: E402
from infrastructure.shared import installed_record, parts, settings  # noqa: E402
from installer import copying, receiver, release_check    # noqa: E402
from research import code_identity, method_flags, research_job  # noqa: E402

# The twelve root files of the releases before the two folders. If a launcher is ever added to parts.LAUNCHER_FILES, the record of a tree
# or a backup from before it must still be judged by this list: this copy is here so that such a change is noticed.
TWELVE = ('Backup.bat', 'Reinstate_Method.bat', 'Retire_Method.bat', 'Run_Reports.bat', 'Run_Research.bat', 'Run_Results_Updater.bat',
          'Run_Studies.bat', 'activate_venv.bat', 'create_venv.bat', 'deactivate_venv.bat', 'install_upgrade_dependencies_into_venv.bat',
          'requirements.txt')
SHARED_FILE, BACKUP_FILE = 'infrastructure/shared/settings.py', 'infrastructure/backup/backup.py'
# The modules that calculate a forecast or a score, or keep them, and the worker pool they are calculated in.
SCIENCE = ('forecast_engine', 'scoring', 'readout', 'reader', 'ov1_ledger', 'ov1_numeric', 'game_state', 'variant_lists', 'variant_folders',
           'science_identity', 'look_first', 'work_pool', 'processor_layout', 'method_flags')
# Who uses a module of infrastructure/shared, by the folder the user lies in: two of these must, or it belongs with its one user.
USERS = (('src/reporting/', 'reporting'), ('src/', 'the commands'), ('infrastructure/backup/', 'the backup'),
         ('infrastructure/installer/', 'the installer'), ('infrastructure/deploy/', 'DEV\'s tools'), ('DB/', 'DB'))


def as_an_older_release_reads(tree: Path) -> str:
    """The launchers' fingerprint as every release before the two folders works it out, written here apart from the project's code."""
    lines = [f'{name}\t{hashlib.sha256((tree / name).read_bytes()).hexdigest() if (tree / name).is_file() else "MISSING"}\n'
             for name in TWELVE]
    return hashlib.sha256(''.join(lines).encode('utf-8')).hexdigest()


def programs(dev: Path = TREE_OF_THIS_FILE) -> list:
    """Every Python file of a DEV that is the project's own, but the tests: (its path from the tree, its syntax tree). Of DB only what the
    project's list names: whatever else lies there is the owner's, and no test reads it."""
    names = [f'{folder}/{name}' for folder in ('src', 'infrastructure', 'method_template')
             for name in code_identity.files_of_folder(dev / folder)]
    listed = db_lists.read_list(dev / db_lists.DB_FOLDER, db_lists.PROJECT_LIST)
    assert listed.sound and listed.files, listed.faults
    names += [f'{db_lists.DB_FOLDER}/{name}' for name in listed.files]
    return [(name, ast.parse((dev / name).read_bytes())) for name in names if name.endswith('.py')]


def imported_by(tree: ast.AST) -> set:
    """Every module a file imports, by its full name, for example {'infrastructure.shared.settings', 'json'}."""
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found |= {alias.name for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0:      # not "from . import x", which names no other folder
            found |= {node.module} | {f'{node.module}.{alias.name}' for alias in node.names}
    return found


def wrongly_named(files: list) -> list:
    """Each import, in the files that programs() gives, that is not by a module's full name, in words; [] if every one is."""
    found = []
    for name, tree in files:
        for module in sorted(imported_by(tree)):
            if module.split('.')[0] in ('shared', 'backup', 'deploy'):
                found.append(f'{name}: {module} would hide a file of the owner\'s of that name')
            if module.startswith(('infrastructure.installer', 'infrastructure.deploy')):
                found.append(f'{name}: {module} has one name in DEV and another in a release')
    return found


def link_to(case: unittest.TestCase, link: Path, folder: Path) -> None:
    """Make a link (on Windows perhaps a junction) to a folder, or skip the test where this machine allows neither."""
    if fx.make_folder_link(link, folder) is None:
        case.skipTest('this machine allows neither a symbolic link nor a junction')


def take_away(path: Path) -> None:
    """Remove a file, or a link to a folder and never what it points to."""
    os.rmdir(path) if os.name == 'nt' and path.is_dir() else os.unlink(path)


@contextmanager
def closed_to_questions(folder: Path):
    """While this lasts, Windows or Linux will not even say whether a folder is there: access denied, as for a folder in one that is
    closed to this user."""
    real = os.lstat

    def asked(path, **words):
        if isinstance(path, (str, os.PathLike)) and Path(path) == folder:
            raise PermissionError(13, 'Permission denied', str(path))
        return real(path, **words)
    with mock.patch.object(os, 'lstat', asked):
        yield


class TheFolderItself(fx.JobCase):
    """Plan sections 4 and 5: what lies in infrastructure, and that no science needs it."""

    def test_it_holds_its_four_folders_and_no_file_of_its_own(self):
        home = TREE_OF_THIS_FILE / parts.HOME
        self.assertEqual(sorted(path.name for path in home.iterdir()), ['backup', 'deploy', 'installer', 'shared'],
                         'a file directly in infrastructure would be in no fingerprint and in no release')

    def test_its_modules_are_called_by_their_full_names_everywhere(self):
        self.assertEqual(wrongly_named(programs()), [])

    def test_of_db_only_what_the_projects_list_names_is_read(self):
        dev = self.root / 'invented_DEV'
        for name, text in (('DB/DB_INSTALL_PROJECT.ini', '[Folders]\r\nsystem\r\n[Files]\r\nDB_INSTALL_PROJECT.ini\r\n'),
                           ('DB/DB_INSTALL_OWNER.ini', '[Files]\r\nprize.py\r\n'), ('DB/prize.py', 'import backup\r\n'),
                           ('DB/mine/half_written.py', 'def (\r\n'), ('DB/system/I_AM_INSTALLABLE', ''),
                           ('DB/system/good.py', 'from . import beside\r\nfrom infrastructure.shared import settings\r\n')):
            (dev / name).parent.mkdir(parents=True, exist_ok=True)
            (dev / name).write_bytes(text.encode('ascii'))
        self.assertEqual([name for name, _ in programs(dev)], ['DB/system/good.py'])
        self.assertEqual(wrongly_named(programs(dev)), [])
        (dev / 'DB/system/bad.py').write_bytes(b'from backup import make_backup\r\nimport infrastructure.deploy.db_lists\r\n')
        self.assertEqual([line.split(':')[0] for line in wrongly_named(programs(dev))], ['DB/system/bad.py'] * 3)

    def test_a_module_is_in_shared_only_if_two_of_its_users_need_it(self):
        users = {}
        for name, tree in programs():
            group = next((words for folder, words in USERS if name.startswith(folder)), None)
            for module in imported_by(tree):
                if group and module.startswith('infrastructure.shared.'):
                    users.setdefault(module.split('.')[2], set()).add(group)
        modules = {name.removesuffix('.py') for name in code_identity.files_of_folder(TREE_OF_THIS_FILE / parts.HOME / 'shared')
                   if name != '__init__.py'}
        self.assertEqual({module: sorted(users.get(module, ())) for module in modules if len(users.get(module, ())) < 2}, {})

    def test_no_module_that_calculates_a_forecast_or_a_score_needs_it(self):
        folders = [str(TREE_OF_THIS_FILE / name) for name in ('src', 'src/methods', '.')]
        code = (f'import sys; sys.path[:0] = {folders!r}\n'
                f'import importlib\nfor name in {SCIENCE!r}: importlib.import_module("research." + name)\n'
                'print(sorted(name for name in sys.modules if name.startswith("infrastructure")))')
        done = subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, encoding='utf-8', timeout=300)
        self.assertEqual((done.returncode, done.stdout.strip()), (0, '[]'), done.stderr)


class TheOneFingerprint(fx.JobCase):
    """Plan section 5: the record's "launchers" covers the root files that run and the two folders."""

    def with_launchers(self) -> Path:
        """An invented QA with its root files that run and nothing of infrastructure: the layout before RAT-202."""
        tree = self.tree(role='QA')
        for name in parts.LAUNCHER_FILES:
            (tree / name).write_bytes(b'rem ' + name.encode('ascii') + b'\r\n')
        return tree

    def test_the_root_files_that_run_are_the_twelve_an_older_release_knows(self):
        self.assertEqual(sorted(parts.LAUNCHER_FILES), sorted(TWELVE), 'an older tree is judged by these: see the note at TWELVE')

    def test_without_the_folders_it_is_what_an_older_release_made_and_with_them_it_is_not(self):
        tree = self.with_launchers()
        self.assertEqual(parts.launchers_fingerprint(tree), as_an_older_release_reads(tree))
        (tree / 'Backup.bat').unlink()
        self.assertEqual(parts.launchers_fingerprint(tree), as_an_older_release_reads(tree), 'one that is missing too')
        fx.make_infrastructure_folders(tree)
        self.assertNotEqual(parts.launchers_fingerprint(tree), as_an_older_release_reads(tree),
                            'or an older copier would take a newer backup and leave the folders out')

    def test_a_file_changed_missing_or_added_is_a_stop_and_pythons_caches_are_not(self):
        tree = self.with_launchers()
        fx.make_infrastructure_folders(tree)
        installed_record.write_record(tree, installed_record.record_of(tree, 'RELEASE_3900X_20261231_101500', 'ab' * 32,
                                                                       installed_record.methods_now(tree)))
        (tree / 'infrastructure/shared/__pycache__').mkdir()
        (tree / 'infrastructure/shared/__pycache__/invented.cpython-315.pyc').write_bytes(b'x')
        installed_record.check(tree)
        for folder in parts.GIVEN_FOLDERS:
            path = tree / folder / 'invented.py'
            good = path.read_bytes()
            for change in (lambda: path.write_bytes(good + b'#'), path.unlink, lambda: (tree / folder / 'extra.py').write_bytes(b'')):
                change()
                with self.assertRaises(installed_record.SoftwareDiffers) as raised:
                    installed_record.check(tree)
                self.assertIn(installed_record.WORDS_OF_LAUNCHERS, str(raised.exception))
                path.write_bytes(good)
                (tree / folder / 'extra.py').unlink(missing_ok=True)
                installed_record.check(tree)

    def test_only_names_inside_the_tree_are_judged(self):
        place = self.root / '__pycache__' / 'work_QA'
        plain = self.root / 'work_QA'
        for tree in (place, plain):
            tree.mkdir(parents=True)
            fx.make_infrastructure_folders(tree)
            (tree / 'src/updater').mkdir(parents=True)
            (tree / 'src/updater/results_updater.py').write_bytes(b'# invented\r\n')
        self.assertEqual(parts.folder_files(place), ['infrastructure/backup/invented.py', 'infrastructure/shared/invented.py'])
        self.assertEqual(code_identity.updater_files(place), ['src/updater/results_updater.py'])
        self.assertEqual(parts.launchers_fingerprint(place), parts.launchers_fingerprint(plain))

    def test_a_folder_that_cannot_be_listed_is_a_stop_and_never_an_empty_one(self):
        tree = self.with_launchers()
        fx.make_infrastructure_folders(tree)
        for name in ('infrastructure/shared/deeper', 'src/research'):
            (tree / name).mkdir(parents=True, exist_ok=True)
        installed_record.write_record(tree, installed_record.record_of(tree, 'RELEASE_3900X_20261231_101500', 'ab' * 32,
                                                                       installed_record.methods_now(tree)))
        real = os.scandir
        for closed in ('infrastructure/shared', 'infrastructure/shared/deeper', 'src/research'):
            def listing(path='.', closed=closed):
                if Path(path) == tree / closed:
                    raise PermissionError(13, 'Permission denied', str(path))
                return real(path)
            with self.subTest(closed), mock.patch.object(os, 'scandir', listing):
                with self.assertRaises(installed_record.SoftwareDiffers) as raised:
                    installed_record.check(tree)
                self.assertIn('the software could not be read', str(raised.exception))
        installed_record.check(tree)

    def test_a_folder_that_cannot_be_asked_about_is_a_stop_and_one_that_is_not_there_is_none(self):
        tree = self.with_launchers()
        self.assertEqual((parts.folder_files(tree), code_identity.updater_files(tree)), ([], []), 'a tree from before the folders')
        fx.make_infrastructure_folders(tree)
        (tree / 'src').mkdir(exist_ok=True)
        installed_record.write_record(tree, installed_record.record_of(tree, 'RELEASE_3900X_20261231_101500', 'ab' * 32,
                                                                       installed_record.methods_now(tree)))
        for closed in ('infrastructure/shared', 'infrastructure/backup', 'src/reporting', 'src'):
            with self.subTest(closed), closed_to_questions(tree / closed), \
                    self.assertRaises(installed_record.SoftwareDiffers) as raised:
                installed_record.check(tree)
            self.assertIn('PermissionError', str(raised.exception))
        with closed_to_questions(tree / 'src'), self.assertRaises(research_job.StoredWorkUnreachable) as raised:
            research_job.whole_tree_rebuild(tree, False)
        self.assertIn('Nothing was deleted', str(raised.exception))
        installed_record.check(tree)

    def test_a_folder_that_is_a_link_to_another_place_is_an_error_and_is_not_followed(self):
        tree = self.with_launchers()
        fx.make_infrastructure_folders(tree)
        elsewhere = self.root / 'elsewhere'
        elsewhere.mkdir()
        (elsewhere / 'his.py').write_bytes(b'# not of this tree\r\n')
        for place, listing in (('infrastructure/shared/deeper', parts.folder_files),
                               ('src/research/deeper', code_identity.infrastructure_files),
                               ('src/reporting', code_identity.reporting_files), ('src/updater', code_identity.updater_files)):
            (tree / place).parent.mkdir(parents=True, exist_ok=True)
            link_to(self, tree / place, elsewhere)
            with self.subTest(place), self.assertRaisesRegex(OSError, f'{Path(place).name} is a link or a junction'):
                listing(tree)
            take_away(tree / place)
            (tree / place).mkdir()
            with self.subTest(place, kind='a junction'), self.assertRaisesRegex(OSError, 'is a link or a junction'), \
                    mock.patch.object(os.path, 'isjunction', lambda path, place=place: Path(path) == tree / place):
                listing(tree)
            listing(tree)


class ApprovedAndReleased(ReleaseCase):
    """Plan section 5: DEV's approval, a release and its own check go by the one list of the two folders."""

    def test_what_cannot_be_read_is_neither_approved_nor_released_nor_passed(self):
        dev = self.dev()
        release = self.release(dev)
        flag = dev / 'src' / method_flags.INSTALLABLE_NAME
        flag.unlink()
        for folder in parts.GIVEN_FOLDERS:
            said = []
            with self.subTest(folder), closed_to_questions(dev / folder):
                code = dev_tools.make_installable(settings.read_settings(dev), ['ALL', 'INFRA'], MOMENT, say=said.append)
                self.assertEqual(code, dev_tools.EXIT_NOT_ALL, said)
                self.assertIn('NOT FLAGGED: the infrastructure: PermissionError', '\n'.join(said))
                self.assertFalse(flag.exists())
                code = release_tools.make_release(settings.read_settings(dev), [str(self.root / 'transfer')], LATER, say=said.append)
                self.assertEqual(code, release_tools.EXIT_REFUSED, said)
                self.assertIn('REFUSED: a file of DEV could not be read', '\n'.join(said))
            with self.subTest(folder), closed_to_questions(release.tree / folder), self.assertRaises(release_check.ReleaseRefused):
                release_check.check_release(release.root)
        release_check.check_release(release.root)

    def test_an_approval_needs_both_folders_and_ends_with_a_change_in_either(self):
        dev = self.dev()
        flag = dev / 'src' / method_flags.INSTALLABLE_NAME
        for folder in parts.GIVEN_FOLDERS:
            with self.subTest(folder):
                aside = dev / 'aside'
                (dev / folder).rename(aside)
                flag.unlink()
                said = []
                code = dev_tools.make_installable(settings.read_settings(dev), ['ALL', 'INFRA'], MOMENT, say=said.append)
                self.assertEqual(code, dev_tools.EXIT_NOT_ALL, said)
                self.assertIn(f'NOT FLAGGED: the infrastructure: there is no file in {folder}', '\n'.join(said))
                self.assertFalse(flag.exists())
                aside.rename(dev / folder)
                self.flag(dev)
        for name in (SHARED_FILE, BACKUP_FILE):
            good = (dev / name).read_bytes()
            (dev / name).write_bytes(good + b'# changed\r\n')
            self.assertEqual(method_flags.installable_state(dev / 'src', dev_tools.infrastructure_fingerprints(dev)),
                             'flagged, but its flag is older than its files')
            (dev / name).write_bytes(good)

    def test_a_release_holds_the_two_folders_in_its_tree_and_nothing_else_of_infrastructure(self):
        release = self.release(self.dev())
        names = code_identity.files_of_folder(release.tree / parts.HOME)
        self.assertEqual({name.split('/')[0] for name in names}, {'backup', 'shared'})
        self.assertEqual([f'{parts.HOME}/{name}' for name in names], release.document['parts']['infrastructure_folders']['files'])
        self.assertEqual(release.document['parts']['infrastructure_folders']['fingerprint'], parts.folders_fingerprint(release.tree))

    def test_a_release_with_a_file_of_theirs_changed_missing_or_added_is_refused_whole(self):
        release = self.release(self.dev())
        path = release.tree / SHARED_FILE
        good = path.read_bytes()
        for change in (lambda: path.write_bytes(good + b'#'), path.unlink, lambda: path.with_name('extra.py').write_bytes(b'')):
            change()
            with self.assertRaises(release_check.ReleaseRefused):
                release_check.check_release(release.root)
            path.write_bytes(good)
            path.with_name('extra.py').unlink(missing_ok=True)
        release_check.check_release(release.root)


class InstalledAndCopied(ReleaseCase):
    """Plan section 6: an install and a copy bring the two folders whole, take away what is no longer theirs, and look at nothing else."""

    def before_the_folders(self, tree: Path) -> Path:
        """Turn an invented tree into one of the layout before RAT-202: the modules in src/research, no infrastructure, its record right."""
        for name in parts.folder_files(tree):
            old = tree / 'src/research' / Path(name).name
            old.parent.mkdir(exist_ok=True)
            os.replace(tree / name, old)                # both have an __init__.py, and Windows renames over nothing
        for folder in (*parts.GIVEN_FOLDERS, parts.HOME):
            (tree / folder).rmdir()
        record = installed_record.read_record(tree)
        installed_record.write_record(tree, {**record, 'parts': installed_record.parts_now(tree)})
        self.assertEqual(record['parts'].keys(), installed_record.parts_now(tree).keys(), 'the form is the same')
        self.assertEqual(installed_record.read_record(tree)['parts']['launchers'], as_an_older_release_reads(tree))
        return tree

    def zipped(self, prod: Path) -> Path:
        """A backup of an invented PROD whose job has run."""
        self.made = getattr(self, 'made', 0) + 1
        return backup.make_backup(settings.read_settings(prod), 'for a copy', MOMENT + timedelta(seconds=self.made))

    def test_an_install_into_a_tree_from_before_the_folders_moves_it_over_and_leaves_nothing_old(self):
        release = self.release(self.dev())
        qa = self.before_the_folders(self.fresh_tree(release))
        his = qa / parts.HOME / 'his_own.txt'
        his.parent.mkdir()
        his.write_bytes(b'a file of the owner\'s beside the two\r\n')
        code, said = self.receive(release, qa)
        self.assertEqual(code, 0, said)
        self.assertEqual(parts.folder_files(qa), parts.folder_files(release.tree))
        self.assertFalse((qa / 'src/research/settings.py').exists())
        self.assertTrue(his.is_file())
        self.assertEqual(set(installed_record.read_record(qa)), {'format', 'release', 'copied_from_backup', 'parts', 'methods'})
        installed_record.check(qa)

    def test_a_later_release_that_drops_a_file_of_theirs_removes_it_and_the_engine_is_as_it_was(self):
        dev = self.dev()
        (dev / 'infrastructure/shared/one_more.py').write_bytes(b'"""One more."""\r\n')
        self.flag(dev)
        qa = self.fresh_tree(self.release(dev))
        self.assertTrue((qa / 'infrastructure/shared/one_more.py').is_file())
        engine = code_identity.infrastructure_fingerprint(qa)
        (dev / 'infrastructure/shared/one_more.py').unlink()
        self.flag(dev)
        code, said = self.receive(self.release(dev, LATER), qa)
        self.assertEqual(code, 0, said)
        self.assertFalse((qa / 'infrastructure/shared/one_more.py').exists())
        self.assertEqual(code_identity.infrastructure_fingerprint(qa), engine)

    def test_software_copied_between_the_two_layouts_is_whole_and_sound_in_each(self):
        release = self.release(self.dev())
        prod, zip_new = self.prod_with_work(release)
        qa = self.fresh_tree(release)
        (qa / 'infrastructure/shared/left_over.py').write_bytes(b'# not of the backup\r\n')
        code, said = self.copy(release, zip_new, qa, copying.SOFTWARE)
        self.assertEqual(code, 0, said)
        self.assertEqual(parts.folder_files(qa), parts.folder_files(prod))
        installed_record.check(qa)
        zip_old = self.zipped(self.before_the_folders(prod))
        kept = self.fresh_tree(release, name='kept')
        (kept / 'infrastructure/his_own.txt').write_bytes(b'x')
        for tree, there in ((qa, False), (kept, True)):
            code, said = self.copy(release, zip_old, tree, copying.SOFTWARE)
            self.assertEqual(code, 0, said)
            self.assertEqual(parts.folder_files(tree), [])
            self.assertEqual((tree / parts.HOME).exists(), there, 'the empty folder goes, one with a file of the owner\'s stays')
            self.assertTrue((tree / 'src/research/settings.py').is_file())
            installed_record.check(tree)

    def test_a_tree_with_one_of_its_folders_elsewhere_or_in_the_way_is_refused_before_anything_is_changed(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release)
        (qa / 'Backup.bat').write_bytes(b'rem changed, so that an install has something to do\r\n')
        elsewhere = self.root / 'elsewhere'
        for name in (parts.HOME, *parts.GIVEN_FOLDERS, 'src'):
            aside, outside = self.root / 'aside', elsewhere / name.replace('/', '_')
            (qa / name).rename(aside)
            shutil.copytree(aside, outside)
            (outside / 'his.txt').write_bytes(b'a file of the owner\'s, in another place\r\n')
            for kind, put in (('a link', lambda: link_to(self, qa / name, outside)), ('a file', lambda: (qa / name).write_bytes(b'x'))):
                if (name, kind) == ('src', 'a file'):
                    continue                                        # then it is no established tree, and refused as that
                put()
                before = fx.files_under(self.root, folder='.', leave_out=())
                for act in (lambda *words: self.receive_stage_two(release, qa, *words),
                            lambda *words: self.copy(release, zip_path, qa, copying.SOFTWARE, *words),
                            lambda *words: self.copy(release, zip_path, qa, copying.BOTH, *words)):
                    for words in (('--show',), ()):
                        with self.subTest(name=name, kind=kind, words=words):
                            code, said = act(*words)
                            self.assertEqual(code, receiver.EXIT_REFUSED, said)
                            self.assertRegex('\n'.join(said), 'is a link or a junction|is not a real folder of this tree')
                            self.assertEqual(fx.files_under(self.root, folder='.', leave_out=()), before)
                take_away(qa / name)
            aside.rename(qa / name)
        code, said = self.receive(release, qa)
        self.assertEqual(code, 0, said)

    # Every folder inside those, where a link would lead an install or a copy out of the tree: a part with a fingerprint of its own, the
    # methods, a family and a variant whose next version arrives, and folders that no release has.
    INSIDE = ('src/reporting', 'src/updater', 'src/methods', f'src/methods/{FAMILY}', f'src/methods/{FAMILY}/TOY_A_V1',
              'src/of_his_own', 'infrastructure/shared/of_his_own')

    def two_releases(self) -> tuple:
        """A QA of a first release, a second release that changes a method, the reporting part and the updater, and a backup with work."""
        dev = self.dev()
        first = self.release(dev)
        _, zip_path = self.prod_with_work(first)
        qa = self.fresh_tree(first)
        for name in ('src/reporting/__init__.py', 'src/updater/__init__.py', f'src/methods/{FAMILY}/TOY_A_V1/method.py'):
            (dev / name).write_bytes((dev / name).read_bytes() + b'# the next version\r\n')
        self.flag(dev)
        return qa, self.release(dev, LATER), zip_path

    def put_elsewhere(self, qa: Path, place: str) -> Path:
        """Put one folder of a tree in another place, with a file of the owner's in it, and a link where it lay. Returns the other place."""
        outside = self.root / 'elsewhere' / place.replace('/', '_')
        if (qa / place).is_dir():
            outside.parent.mkdir(exist_ok=True)
            (qa / place).rename(outside)
        outside.mkdir(parents=True, exist_ok=True)
        (outside / 'only_here.txt').write_bytes(b'a file of the owner\'s, in another place\r\n')
        link_to(self, qa / place, outside)
        return outside

    def all_places(self, qa: Path) -> list:
        """Every file, with what it holds, of a tree, of the other place and of the tree's backups."""
        return [fx.files_under(folder, folder='.', leave_out=()) for folder in (qa, self.root / 'elsewhere', fx.backup_place(qa, 'QA'))]

    def put_back(self, qa: Path, place: str, outside: Path) -> None:
        """Take the link away and put the folder back as it was (none, for a folder that no release has)."""
        take_away(qa / place)
        (outside / 'only_here.txt').unlink()
        if not place.endswith('of_his_own'):
            outside.rename(qa / place)

    def test_a_folder_inside_them_that_lies_elsewhere_is_refused_too_however_deep(self):
        qa, release, zip_path = self.two_releases()
        for place in self.INSIDE:
            outside = self.put_elsewhere(qa, place)
            before = fx.files_under(self.root, folder='.', leave_out=())
            for act in (lambda *words: self.receive_stage_two(release, qa, *words),
                        lambda *words: self.copy(release, zip_path, qa, copying.SOFTWARE, *words),
                        lambda *words: self.copy(release, zip_path, qa, copying.BOTH, *words)):
                for words in (('--show',), ()):
                    with self.subTest(place=place, words=words):
                        code, said = act(*words)
                        self.assertEqual(code, receiver.EXIT_REFUSED, said)
                        self.assertIn(f'{qa / place} is a link or a junction', '\n'.join(said))
                        self.assertEqual(fx.files_under(self.root, folder='.', leave_out=()), before)
            self.put_back(qa, place, outside)
        code, said = self.receive(release, qa)
        self.assertEqual(code, 0, said)
        installed_record.check(qa)

    def test_a_folder_that_cannot_be_looked_at_is_refused_and_never_taken_for_none(self):
        qa, release, zip_path = self.two_releases()
        before = self.all_places(qa)
        for place in ('src', parts.HOME, *parts.GIVEN_FOLDERS):
            for act in (lambda: self.receive_stage_two(release, qa), lambda: self.copy(release, zip_path, qa, copying.SOFTWARE)):
                with self.subTest(place=place), closed_to_questions(qa / place):
                    code, said = act()
                    self.assertEqual(code, receiver.EXIT_REFUSED, said)
                    self.assertIn('cannot be looked at (PermissionError', '\n'.join(said))
        self.assertEqual(self.all_places(qa), before)

    def test_a_folder_put_elsewhere_after_the_plan_was_shown_is_met_under_the_lock(self):
        link_to(self, self.root / 'a_link', self.root)      # asked first: where none can be made, the whole test is skipped
        take_away(self.root / 'a_link')
        qa, release, zip_path = self.two_releases()
        for place in self.INSIDE:
            for act, asked_before in ((lambda ask: self.receive_stage_two(release, qa, ask=ask), 1),
                                      (lambda ask: self.copy(release, zip_path, qa, copying.SOFTWARE, ask=ask), 2)):
                asked, outside, before = [], [], []

                def ask(python, place=place, asked=asked, outside=outside, before=before, asked_before=asked_before):
                    """Answers as the environment does; while the plan to be shown is made, its folders looked at, one goes elsewhere."""
                    asked.append(python)
                    if len(asked) == asked_before:
                        outside.append(self.put_elsewhere(qa, place))
                        before.append(self.all_places(qa))
                    return environment_as_listed(python)
                with self.subTest(place=place, asked_before=asked_before):
                    code, said = act(ask)
                    self.assertEqual(code, receiver.EXIT_REFUSED, said)
                    self.assertIn(f'{qa / place} is a link or a junction', '\n'.join(said))
                    self.assertEqual(self.all_places(qa), before[0], 'nothing changed, there or elsewhere, and no backup was made')
                self.put_back(qa, place, outside[0])

    def test_the_plan_of_a_copy_names_the_two_folders_and_says_when_they_go(self):
        release = self.release(self.dev())
        prod, zip_new = self.prod_with_work(release)
        qa = self.fresh_tree(release)
        zip_old = self.zipped(self.before_the_folders(prod))
        gone = 'infrastructure\\shared and infrastructure\\backup are taken away from this tree'
        for zip_path, expected in ((zip_new, False), (zip_old, True)):
            code, said = self.copy(release, zip_path, qa, copying.SOFTWARE, '--show')
            self.assertEqual(code, 0, said)
            self.assertIn('retirement files), infrastructure\\shared, infrastructure\\backup, the root files', '\n'.join(said))
            self.assertEqual(gone in '\n'.join(said), expected, said)

    def test_a_backup_without_a_folder_or_with_a_file_changed_is_no_source_of_software(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release)
        before = fx.files_under(qa, folder='.', leave_out=())
        for number, spoilt in enumerate((lambda name, data: None if 'infrastructure/' in name else data,
                                         lambda name, data: None if 'infrastructure/backup/' in name else data,
                                         lambda name, data: data + b'#' if name.endswith(SHARED_FILE) else data)):
            path = zip_path.with_name(zip_path.name.replace('for_a_copy', f'spoilt_{number}'))
            self.assertNotEqual(path, zip_path)
            with zipfile.ZipFile(zip_path) as whole, zipfile.ZipFile(path, 'w') as less:
                for name in whole.namelist():
                    data = spoilt(name, whole.read(name))
                    if data is not None:
                        less.writestr(name, data)
            code, said = self.copy(release, path, qa, copying.SOFTWARE)
            self.assertEqual(code, receiver.EXIT_REFUSED, said)
            self.assertIn('infrastructure\\shared or infrastructure\\backup differ', '\n'.join(said))
            self.assertEqual(fx.files_under(qa, folder='.', leave_out=()), before)


class DbProgramsThatStay(DeliveryCase):
    """Plan section 3, point 9: the plan says it when a tree would keep DB programs that did not come with the software."""
    WORDS = 'the DB programs this tree keeps did not come with this software and may not start with it'

    def test_an_install_and_a_copy_without_db_say_it_and_those_with_db_or_to_a_tree_without_do_not(self):
        dev = self.dev()
        bare = self.next_release(dev)                       # DB not approved: the release carries none
        without = self.established(bare, name='without')
        self.assertNotIn(self.WORDS, self.install(bare, without, '--show'))
        self.approve(dev)
        release = self.next_release(dev)
        holding = self.established(release, name='holding')
        self.assertNotIn(self.WORDS, self.install(release, holding, '--show'))
        (dev / 'DB/system/db_build.py').write_bytes(b'# changed: its approval is out of date\r\n')
        later = self.next_release(dev)
        self.assertIn(self.WORDS, self.install(later, holding, '--show'))
        _, zip_path = self.prod_with_work(bare)
        for tree, expected in ((holding, True), (without, False)):
            code, said = self.copy(later, zip_path, tree, copying.SOFTWARE, '--older', '--show')
            self.assertEqual(code, 0, said)
            self.assertEqual(self.WORDS in '\n'.join(said), expected, said)


if __name__ == '__main__':
    unittest.main()
