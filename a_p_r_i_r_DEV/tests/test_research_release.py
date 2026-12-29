"""Tests of the release and its receiver (the integrated design, S7): Make_Release, the release's own check, the
one path-and-CRC check of a backup, installing a release, copying from a backup and checking one.

Each test is named for the rule it proves and plants the fault that rule must catch. Everything runs in invented
trees (a toy engine, toy methods, invented draws), in this process with the release's own functions, except two
tests that run a start program as the owner does, from an unpacked release of DEV's real engine, with numpy made
unimportable (the receiver runs on the PC's own Python, with the standard library alone). The tree's own job after
an install or a copy is a stand-in that says what it was given: it is the ordinary research job, tested elsewhere.
(S7 sections 1 to 5; S8 section 1, the exit codes 2, 6 and 7; S1 section 4, the installed record.)
"""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import unittest
import zipfile
from datetime import datetime
from pathlib import Path
from unittest import mock

import research_fixtures as fx

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
for folder in (TREE_OF_THIS_FILE / 'deploy', TREE_OF_THIS_FILE):
    if str(folder) not in sys.path:
        sys.path.append(str(folder))

import dev_tools                                            # noqa: E402  (after the path lines above)
import release_tools                                        # noqa: E402
from installer import copying, layout, planner, receiver, release_check, start_programs, zip_check   # noqa: E402
from research import backup, installed_record, method_flags, package_list, settings   # noqa: E402
from research.backup_exclude import MEGABYTE                # noqa: E402

GAME = fx.GAME
MOMENT = datetime(2026, 12, 12, 15, 30, 0)
LATER = datetime(2026, 12, 13, 9, 0, 0)
FAMILY = 'E_901'
LIST_SOURCE = TREE_OF_THIS_FILE / package_list.LIST_FILE_NAME
# Make_Release's own check of DEV's environment, kept before the cases stand it in for one that always passes.
REAL_ENVIRONMENT_DIFFERENCES = release_tools.environment_differences


def the_list() -> dict:
    """DEV's real list, read as data."""
    return package_list.read_list(LIST_SOURCE)


def environment_as_listed(python) -> tuple:
    """A stand-in for asking a .venv: it answers (version, {canonical name: version}) with every required package
    installed, at a version the list never names (RAT-170: no version is compared)."""
    return '3.15.2', {package_list.canonical(name): '1.0.0' for name in the_list()['packages']}


def environment_otherwise(python) -> tuple:
    """A stand-in for asking a .venv that lacks numpy, which the list requires."""
    version, packages = environment_as_listed(python)
    return version, {name: found for name, found in packages.items() if name != 'numpy'}


class ReleaseCase(fx.JobCase):
    """Invented DEV trees, their releases, and trees to receive them."""

    def setUp(self):
        super().setUp()
        self.jobs, self.handed_over, self.staged_seen = [], [], []
        patcher = mock.patch.object(release_tools, 'environment_differences', lambda dev: [])
        patcher.start()                     # this machine's own packages are not DEV's list
        self.addCleanup(patcher.stop)

    def dev(self, variants=('TOY_A_V1', 'TOY_B_V1'), name: str = 'work') -> Path:
        """An invented DEV: a toy engine, an updater and a reporting part of one file each, every root file
        (DEV's real dependency script among them, for its list), DEV's real installer folder, and toy methods,
        every part flagged (Make_Installable.bat ALL INFRA)."""
        dev = fx.make_tree(self.root / name, role='DEV')
        for part in ('updater', 'reporting'):
            (dev / 'src' / part).mkdir()
            (dev / 'src' / part / '__init__.py').write_bytes(f'"""An invented {part}."""\r\n'.encode('ascii'))
        for root_file in layout.ROOT_FILES:
            if root_file == package_list.LIST_FILE_NAME:
                shutil.copyfile(LIST_SOURCE, dev / root_file)
            else:
                (dev / root_file).write_bytes(f'an invented {root_file}\r\n'.encode('ascii'))
        shutil.copytree(TREE_OF_THIS_FILE / 'installer', dev / 'installer',
                        ignore=shutil.ignore_patterns('__pycache__'))
        for variant in variants:
            fx.add_toy_variant(dev, FAMILY, variant, games=(GAME,))
        fx.make_db_folder(dev)
        self.flag(dev)
        return dev

    @staticmethod
    def flag(dev: Path, names=('ALL', 'INFRA')) -> None:
        """Make_Installable.bat for the names given (by default ALL INFRA)."""
        code = dev_tools.make_installable(settings.read_settings(dev), list(names), MOMENT, say=lambda line: None)
        assert code == 0, code

    def release(self, dev: Path, moment=MOMENT) -> release_check.Release:
        """Make_Release.bat into a transfer folder, the ZIP unpacked whole beside it, and the release checked."""
        transfer = self.root / 'transfer'
        transfer.mkdir(exist_ok=True)
        said = []
        code = release_tools.make_release(settings.read_settings(dev), [str(transfer)], moment, say=said.append)
        self.assertEqual(code, 0, said)
        zip_path = transfer / f'{layout.release_name(settings.pc_name(), moment)}.zip'
        unpacked = self.root / f'unpacked_{moment:%H%M%S}'
        with zipfile.ZipFile(zip_path) as archive:
            archive.extractall(unpacked)
        return release_check.check_release(unpacked / zip_path.stem)

    def run_job(self, target, key, say) -> int:
        """The stand-in for the tree's own job: it records that it was started, with the lock's key."""
        lock = target.folder / 'records' / 'TREE.lock'
        self.jobs.append((target.folder, key, lock.read_bytes().decode('ascii').split()[-1]))
        return 0

    def receive(self, release, folder: Path, *words, ask=environment_as_listed, moment=MOMENT) -> tuple:
        """Install_Release into a folder, in this process: stage 1, which hands over to stage 2 (here called in this
        process, where the start program would start it on the target's own .venv Python). Returns (exit code, lines
        said)."""
        said = []
        show, older = '--show' in words, '--older' in words

        def stage_two(target):
            self.handed_over.append(target.folder)
            return receiver.install(release, folder, show, older, moment, say=said.append, ask=ask,
                                    run_job=self.run_job)
        code = receiver.install_stage_one(release, folder, show, older, moment, say=said.append, ask=ask,
                                          hand_over=stage_two)
        return code, said

    def receive_stage_two(self, release, folder: Path, *words, ask=environment_as_listed) -> tuple:
        """Install_Release's stage 2 alone, in this process. Returns (exit code, lines said)."""
        said = []
        code = receiver.install(release, folder, '--show' in words, '--older' in words, MOMENT, say=said.append,
                                ask=ask, run_job=self.run_job)
        return code, said

    def fresh_tree(self, release, role: str = 'QA', name: str = 'fresh') -> Path:
        """A fresh tree made as the checklist says: an empty folder, the install's pause, the settings and the .venv
        written by the owner, the install again."""
        folder = self.root / f'{name}_{role}'
        folder.mkdir()
        code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_PAUSED, said)
        self.write_settings_and_venv(folder, role)
        code, said = self.receive(release, folder)
        self.assertEqual(code, 0, said)
        return folder

    @staticmethod
    def write_settings_and_venv(folder: Path, role: str) -> None:
        """What the owner does at the pause: the settings file, and a .venv (here a stand-in Python file), with the
        record the real dependency script writes into the tree as it fills the .venv (B3's STOP, entry 1074)."""
        (folder / 'ENVIRONMENT.ini').write_text(fx.settings_text(role, fx.backup_place(folder, role)),
                                                encoding='utf-8', newline='\r\n')
        receiver.venv_python(folder).parent.mkdir(parents=True)
        receiver.venv_python(folder).write_bytes(b'')
        record = folder / 'transitory_data' / 'dependency_snapshots' / 'environment_20261213_092334_2156.txt'
        record.parent.mkdir(parents=True)
        record.write_bytes(b'numpy==2.5.5\r\n')

    def prod_with_work(self, release) -> tuple:
        """A PROD made by an install, with invented results of both games and its job's work, and a backup of it.
        Returns (the PROD's folder, the backup's path)."""
        prod = self.fresh_tree(release, role='PROD', name='prod')
        fx.write_results(prod, GAME, fx.LAST_AT_START)
        fx.write_results(prod, 'OZLOTTO', fx.get_profile('OZLOTTO').first_draw + 12)
        code, said = fx.run_job(prod, games=('POWERBALL', 'OZLOTTO'))
        self.assertEqual(code, 0, said)
        return prod, backup.make_backup(settings.read_settings(prod), 'for a copy', MOMENT)

    def copy(self, release, zip_path, folder, scope, *words, ask=environment_as_listed) -> tuple:
        """Copy_From_Backup, in this process: stage 1, which hands over to stage 2 (called in this process). Returns
        (exit code, lines said)."""
        said = []
        show, older = '--show' in words, '--older' in words

        def stage_two(target, staged):
            self.handed_over.append(target.folder)
            self.staged_seen.append(staged)
            return copying.copy_from_backup(release, str(staged), zip_path, folder, scope, show, older, LATER,
                                            say=said.append, ask=ask, run_job=self.run_job)
        code = copying.copy_stage_one(release, zip_path, folder, scope, show, older, LATER, say=said.append, ask=ask,
                                      hand_over=stage_two)
        return code, said


class MakingARelease(ReleaseCase):
    """S7 section 1: one ZIP of DEV's approved software, never written over, refused unless DEV is approved."""

    def test_a_release_is_one_zip_whose_one_top_folder_holds_the_start_programs_installer_tree_and_release_json(self):
        dev = self.dev()
        release = self.release(dev)
        top = sorted(path.name for path in release.root.iterdir())
        self.assertEqual(top, sorted(['RELEASE.json', 'installer', 'tree', *layout.START_PROGRAMS]))
        self.assertEqual(sorted(os.listdir(self.root / 'transfer')), [f'{release.name}.zip'], 'nothing beside it')
        self.assertEqual(release.document['pc'], settings.pc_name())
        self.assertEqual(release.included(), [f'{FAMILY}/TOY_A_V1', f'{FAMILY}/TOY_B_V1'])

    def test_a_release_carries_no_data_settings_draws_start_or_retirement_files_of_dev(self):
        dev = self.dev()
        fx.write_results(dev, GAME, fx.LAST_AT_START)
        folder = fx.method_folder(dev, FAMILY, 'TOY_B_V1')
        method_flags.write_flag(folder / method_flags.RETIRED_NAME, {'retired_from_POWERBALL': '1150',
                                                                     'reason': 'superseded'}, 'retired')
        fx.set_in_place(dev, FAMILY, 'TOY_A_V1', 1149)
        release = self.release(dev)
        names = [path.relative_to(release.root).as_posix() for path in release.root.rglob('*') if path.is_file()]
        for unwanted in ('source_data', 'ENVIRONMENT.ini', method_flags.RETIRED_NAME, method_flags.IN_PLACE_NAME):
            self.assertFalse([name for name in names if unwanted in name], unwanted)
        self.assertEqual(release.methods[f'{FAMILY}/TOY_B_V1'],
                         {'status': 'retired', 'reason': 'superseded', 'included': True,
                          'fingerprint': release.methods[f'{FAMILY}/TOY_B_V1']['fingerprint']})
        self.assertNotIn('1150', (release.root / 'RELEASE.json').read_text(encoding='utf-8'), 'never a draw')

    def test_a_method_not_approved_as_it_stands_is_left_out_with_its_status_still_listed(self):
        dev = self.dev()
        (fx.method_folder(dev, FAMILY, 'TOY_B_V1') / 'method.py').write_bytes(b'# changed after its flag\r\n')
        release = self.release(dev)
        self.assertEqual(release.methods[f'{FAMILY}/TOY_B_V1'],
                         {'status': 'active', 'reason': '', 'included': False, 'fingerprint': None})
        self.assertFalse((release.tree / 'src/methods' / FAMILY / 'TOY_B_V1').exists())

    def test_an_infrastructure_not_approved_as_it_stands_refuses_and_nothing_is_written(self):
        for change in ('src/toy_engine.py', 'OPERATIONS_MANUAL.md', 'installer/receiver.py'):
            with self.subTest(change=change):
                dev = self.dev(name=f'work_{change.replace("/", "_")}')
                with open(dev / change, 'ab') as stream:
                    stream.write(b'# a change after the flag\r\n')
                transfer = self.root / f'transfer_{change.replace("/", "_")}'
                transfer.mkdir()
                said = []
                code = release_tools.make_release(settings.read_settings(dev), [str(transfer)], MOMENT, say=said.append)
                self.assertEqual(code, release_tools.EXIT_REFUSED)
                self.assertTrue(any('Make_Installable.bat INFRA' in line for line in said), said)
                self.assertEqual(os.listdir(transfer), [])

    def test_any_python_any_versions_and_extra_packages_never_stop_a_release_and_are_never_warned_of(self):
        # RAT-170: Make_Release compares no Python or package version and names no extra package; with every required
        # package installed (whatever its version, and with others beside it) the release is made, with no warning.
        dev = self.dev()
        said = []
        (self.root / 'transfer').mkdir()
        found = {package_list.canonical(name): '0.0.1' for name in the_list()['packages']}
        found['an-extra-package'] = '9.9'
        with mock.patch.object(package_list, 'installed', lambda: found), \
                mock.patch.object(release_tools, 'environment_differences', REAL_ENVIRONMENT_DIFFERENCES):
            self.assertEqual(release_tools.environment_differences(dev), [])
            code = release_tools.make_release(settings.read_settings(dev), [str(self.root / 'transfer')], MOMENT,
                                              say=said.append)
        self.assertEqual(code, release_tools.EXIT_MADE, said)
        self.assertFalse(any('WARNING' in line or 'environment' in line for line in said), said)
        self.assertEqual(len(os.listdir(self.root / 'transfer')), 1)

    def test_a_required_package_missing_from_devs_environment_refuses(self):
        dev = self.dev()
        said = []
        (self.root / 'transfer').mkdir()
        found = {package_list.canonical(name): '1.0' for name in the_list()['packages'] if name != 'scipy'}
        with mock.patch.object(package_list, 'installed', lambda: found), \
                mock.patch.object(release_tools, 'environment_differences', REAL_ENVIRONMENT_DIFFERENCES):
            code = release_tools.make_release(settings.read_settings(dev), [str(self.root / 'transfer')], MOMENT,
                                              say=said.append)
        self.assertEqual(code, release_tools.EXIT_REFUSED)
        self.assertIn("REFUSED: DEV's environment lacks a package its list requires: scipy: not installed.", said)
        self.assertEqual(os.listdir(self.root / 'transfer'), [])

    def test_a_release_is_never_written_over(self):
        dev = self.dev()
        self.release(dev)
        before = (self.root / 'transfer' / f'{layout.release_name(settings.pc_name(), MOMENT)}.zip').read_bytes()
        said = []
        code = release_tools.make_release(settings.read_settings(dev), [str(self.root / 'transfer')], MOMENT,
                                          say=said.append)
        self.assertEqual(code, release_tools.EXIT_REFUSED)
        self.assertTrue(any('is never written over' in line for line in said), said)
        self.assertEqual((self.root / 'transfer' / f'{layout.release_name(settings.pc_name(), MOMENT)}.zip')
                         .read_bytes(), before)
        self.assertEqual(len(os.listdir(self.root / 'transfer')), 1, 'no unfinished file left')

    def test_a_folder_inside_dev_or_none_at_all_is_refused(self):
        dev = self.dev()
        for arguments in ([str(dev / 'records')], []):
            said = []
            code = release_tools.make_release(settings.read_settings(dev), arguments, MOMENT, say=said.append)
            self.assertEqual(code, release_tools.EXIT_REFUSED, arguments)


class TheReleasesOwnCheck(ReleaseCase):
    """S7 section 2: the unpacked release, whole, against its own list and DEV's approval (CP1-B01)."""

    def refused(self, release_root: Path) -> str:
        """The release check's refusal for a release folder, as text (the test fails if it passes)."""
        with self.assertRaises(release_check.ReleaseRefused) as caught:
            release_check.check_release(release_root)
        return str(caught.exception)

    def test_a_missing_changed_or_unlisted_file_refuses_the_release_whole(self):
        for number, (fault, path) in enumerate((('missing', 'Install_Release.py'), ('changed', 'Copy_From_Backup.bat'),
                            ('changed', 'installer/receiver.py'), ('changed', 'tree/OPERATIONS_MANUAL.md'),
                            ('changed', f'tree/src/methods/{FAMILY}/TOY_A_V1/method.py'),
                            ('missing', 'tree/src/toy_engine.py'),
                            ('unlisted', 'tree/src/research_extra.py'), ('unlisted', 'installer/extra.py'))):
            with self.subTest(fault=fault, path=path):
                release = self.release(self.dev(name=f'w_{fault}_{path.replace("/", "_")}'),
                                       moment=MOMENT.replace(second=number))
                target = release.root / path
                if fault == 'missing':
                    target.unlink()
                elif fault == 'changed':
                    with open(target, 'ab') as stream:
                        stream.write(b'# changed\r\n')
                else:
                    target.write_bytes(b'# not listed\r\n')
                words = self.refused(release.root)
                self.assertIn('THE RELEASE IS REFUSED', words)
                self.assertIn('unpack the ZIP again', words)

    def test_an_invalid_release_json_refuses(self):
        release = self.release(self.dev())
        path = release.root / 'RELEASE.json'
        document = json.loads(path.read_text(encoding='utf-8'))
        for change in ({'format': 'RELEASE-0'}, {'parts': {}}, {'name': 'RELEASE_X_1_2'},
                       {'methods': {f'{FAMILY}/TOY_A_V1': {'status': 'gone', 'reason': '', 'included': True,
                                                           'fingerprint': None}}}):
            with self.subTest(change=change):
                path.write_text(json.dumps({**document, **change}), encoding='utf-8', newline='\r\n')
                self.assertIn('RELEASE.json', self.refused(release.root))
        path.write_bytes(b'{not json')
        self.assertIn('cannot be read', self.refused(release.root))

    def test_a_link_inside_the_release_refuses_it(self):
        release = self.release(self.dev())
        if not fx.make_folder_link(release.root / 'tree' / 'linked', self.root):
            self.skipTest('this machine allows neither a symbolic link nor a junction')
        self.assertIn('not an ordinary file or folder', self.refused(release.root))

    def test_check_only_says_what_the_release_holds_and_that_the_zip_itself_was_not_checked(self):
        release = self.release(self.dev())
        said = []
        self.assertEqual(start_programs.install_main(release.root, ['--check'], say=said.append), 0)
        self.assertIn(release_check.NOT_CHECKED_WORDS, said)
        self.assertTrue(any(line.startswith(f'Release {release.name}: made on') for line in said), said)

    def test_a_release_folder_and_a_target_that_contain_each_other_are_refused_before_anything(self):
        release = self.release(self.dev())
        inside = release.root / 'a_QA'
        inside.mkdir()
        said = []
        self.assertEqual(start_programs.install_main(release.root, [str(inside)], say=said.append), 2)
        self.assertTrue(any('contain each other' in line for line in said), said)
        self.assertEqual(list(inside.iterdir()), [])


class TheOnePathAndCrcCheck(ReleaseCase):
    """S7 section 2: a backup ZIP whose names are not plain, or whose bytes fail the CRC test, is refused whole."""

    def zip_of(self, members) -> Path:
        """A ZIP of (name, bytes) members, each name written exactly as given on every system (the name is set
        after the ZipInfo is made, so that Python does not turn a backslash into '/' on Windows; RAT-167, T050)."""
        path = self.root / f'z{len(list(self.root.glob("z*.zip")))}.zip'
        with zipfile.ZipFile(path, 'w') as archive:
            for name, data in members:
                member = zipfile.ZipInfo('placeholder')
                member.filename = name
                archive.writestr(member, data)
        return path

    def test_unsafe_names_are_refused_whole_and_never_cleaned_up(self):
        for members in ([('../escape.txt', b'x')], [('/absolute.txt', b'x')], [('C:/drive.txt', b'x')],
                        [('a\\b.txt', b'x')], [('A.txt', b'x'), ('a.TXT', b'y')], [('a', b'x'), ('a/b', b'y')],
                        [('trailing. /x', b'x')], [('a.txt\x00b', b'x')], [('..\\escape.txt', b'x')]):
            with self.subTest(members=[name for name, _ in members]):
                with self.assertRaises(zip_check.ZipRefused):
                    zip_check.check_backup_zip(self.zip_of(members))

    def test_a_link_member_is_refused(self):
        path = self.root / 'link.zip'
        with zipfile.ZipFile(path, 'w') as archive:
            member = zipfile.ZipInfo('a_link')
            member.external_attr = (0o120777 << 16)
            archive.writestr(member, 'elsewhere')
        with self.assertRaises(zip_check.ZipRefused) as caught:
            zip_check.check_backup_zip(path)
        self.assertIn('a link', str(caught.exception))

    def test_a_member_whose_bytes_fail_the_crc_test_is_refused(self):
        path = self.zip_of([('records/JOB_LOG.jsonl', b'A' * 4000)])
        data = bytearray(path.read_bytes())
        start = data.index(b'A' * 100)
        data[start + 10] ^= 0x01
        path.write_bytes(bytes(data))
        with self.assertRaises(zip_check.ZipRefused) as caught:
            zip_check.check_backup_zip(path)
        self.assertIn('CRC', str(caught.exception))

    def test_a_plain_backup_passes_and_is_staged_into_a_new_folder_only(self):
        path = self.zip_of([('ENVIRONMENT.ini', b'x'), ('src/a.py', b'y'), ('records/', b'')])
        staged = zip_check.stage_backup(path, self.root / 'staged')
        self.assertEqual((staged / 'src' / 'a.py').read_bytes(), b'y')
        with self.assertRaises(zip_check.ZipRefused):
            zip_check.stage_backup(path, staged)


class InstallingARelease(ReleaseCase):
    """S7 sections 3 and 4: the receiver's contract and the install."""

    def test_a_fresh_tree_pauses_for_its_environment_then_installs_everything_but_runs_no_job(self):
        dev = self.dev()
        release = self.release(dev)
        folder = self.root / 'fresh_QA'
        folder.mkdir()
        code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_PAUSED, said)
        self.assertEqual(sorted(path.name for path in folder.iterdir() if path.is_file()),
                         sorted(layout.ENVIRONMENT_FILES + layout.EXAMPLE_SETTINGS), 'only these are put in')
        self.assertFalse((folder / 'records' / 'TREE.lock').exists(), 'the pause releases the lock')
        self.assertTrue(any('NOT FINISHED: paused for the environment' in line for line in said), said)
        self.write_settings_and_venv(folder, 'QA')
        code, said = self.receive(release, folder)
        self.assertEqual(code, 0, said)
        self.assertEqual(self.jobs, [], 'a fresh tree gets no job')
        installed_record.check(folder)                      # the record lists what was installed: no STOP
        record = installed_record.read_record(folder)
        self.assertEqual(record['release'], {'name': release.name, 'time': release.time})
        self.assertEqual(sorted(record['methods']), [f'{FAMILY}/TOY_A_V1', f'{FAMILY}/TOY_B_V1'])
        self.assertTrue(any('INSTALL COMPLETED. No job: a fresh tree' in line for line in said), said)

    def test_a_retired_method_is_never_installed_into_a_tree_that_lacks_it(self):
        dev = self.dev()
        method_flags.write_flag(fx.method_folder(dev, FAMILY, 'TOY_B_V1') / method_flags.RETIRED_NAME,
                                {'reason': 'superseded'}, 'retired')
        folder = self.fresh_tree(self.release(dev))
        self.assertFalse((folder / 'src/methods' / FAMILY / 'TOY_B_V1').exists())
        self.assertEqual(sorted(installed_record.read_record(folder)['methods']), [f'{FAMILY}/TOY_A_V1'])

    def test_an_established_tree_is_backed_up_then_installed_into_then_its_job_runs_under_the_lock(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        (fx.method_folder(dev, FAMILY, 'TOY_A_V1') / 'method.py').write_bytes(
            fx.TOY_METHOD.replace('@@BEHAVIOUR@@', repr({'scale': 2})).encode('ascii'))
        self.flag(dev)
        code, said = self.receive(self.release(dev, moment=LATER), folder)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(line.startswith('Backup made of the QA tree:') for line in said), said)
        self.assertTrue(any(f'replace: {FAMILY}/TOY_A_V1' in line for line in said), said)
        self.assertEqual(len(self.jobs), 1)
        self.assertEqual(self.jobs[0][1], self.jobs[0][2], 'the job was given the key of the lock held')
        self.assertFalse((folder / 'records' / 'TREE.lock').exists(), 'released after the job')
        self.assertTrue(any('INSTALL COMPLETED' in line for line in said), said)
        installed_record.check(folder)

    def test_the_backup_before_a_change_is_never_a_silent_wait(self):
        # The owner, 25 December 2026 (decision log entry 1466): "why is it frozen for minutes without a message".
        folder = self.fresh_tree(self.release(self.dev()))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        (folder / 'DB').mkdir(exist_ok=True)
        (folder / 'DB' / 'DB_POWERBALL_d1_20261225_000000000.sqlite').write_bytes(b'x' * 3 * MEGABYTE)
        target, moment, said = receiver.find_target(folder), MOMENT, []

        def slow(settings, why, at, before_change):
            """The real backup, held up while its unfinished file lies there."""
            waiting = settings.backup_root / f'x.zip.{receiver.os.getpid()}{receiver.backups.UNFINISHED_SUFFIX}'
            settings.backup_root.mkdir(parents=True, exist_ok=True)
            waiting.write_bytes(b'z' * 2 * MEGABYTE)
            until = time.monotonic() + 30
            while not any('so far' in line for line in said) and time.monotonic() < until:
                time.sleep(0.01)
            waiting.unlink()
            return receiver.backups.make_backup(settings, why, at, before_change)
        with mock.patch.object(receiver.backups, 'WORDS_SECONDS', 0.05):
            path = receiver.backup_first(target, 'before install', moment, slow, said.append)
            self.assertTrue(path.is_file())
            self.assertRegex(said[0], r'^Making the backup of the QA tree: [\d,]+ files, \d+ MB before compression, of which '
                                      r'1 database\(s\) in DB are 3 MB\. Nothing is changed until it is whole\.')
            self.assertEqual(said[1], '  no BACKUP_EXCLUDE.ini in this tree: nothing is left out')
            self.assertRegex(said[2], r'^    backup: 2 MB of the ZIP written; \d+ s so far$')
            self.assertEqual(said[-2], f'Backup made of the QA tree: {path}')
            self.assertRegex(said[-1], r'^    it took \d+ s$')
            count = len(said)
            time.sleep(0.2)
            self.assertEqual(len(said), count, 'nothing more is said once it has ended')

            # a backup that fails, or is stopped, ends the words too, and its own fault comes through unchanged
            for fault in (receiver.backups.BackupFailed('the disk is full'), KeyboardInterrupt()):
                with self.assertRaises(type(fault)):
                    receiver.backup_first(target, 'before install', moment, mock.Mock(side_effect=fault), said.append)
                self.assertNotIn('Backup made', said[-1])
                count = len(said)
                time.sleep(0.2)
                self.assertEqual(len(said), count)

    def test_a_ctrl_c_as_the_backups_words_are_about_to_begin_leaves_nothing_speaking(self):
        # R-055, the reviewer: the thread's start lies inside what ends it, and one that never started is not waited for
        folder, asked = self.fresh_tree(self.release(self.dev())), mock.Mock()
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        target, threads = receiver.find_target(folder), threading.active_count()
        with mock.patch.object(threading.Thread, 'start', side_effect=KeyboardInterrupt), \
                self.assertRaises(KeyboardInterrupt):
            receiver.backup_first(target, 'before install', MOMENT, asked, [].append)
        asked.assert_not_called()
        real = threading.Thread.start

        def started_then_stopped(thread):
            real(thread)
            raise KeyboardInterrupt
        with mock.patch.object(threading.Thread, 'start', started_then_stopped), self.assertRaises(KeyboardInterrupt):
            receiver.backup_first(target, 'before install', MOMENT, asked, [].append)
        asked.assert_not_called()
        self.assertEqual(threading.active_count(), threads)

    def test_the_two_start_programs_show_their_times_once_and_do_the_work_without_the_times_program(self):
        # R-056: stage 2 is inside stage 1's time and says nothing of its own
        times = self.root / 'a release' / 'tree' / 'DB' / 'system' / 'db_times.py'
        path_before = list(sys.path)
        try:
            for there, words, shown in ((False, ['T'], False), (True, ['T'], True), (True, ['T', '--stage-2'], False)):
                if there and not times.exists():
                    times.parent.mkdir(parents=True)
                    shutil.copyfile(TREE_OF_THIS_FILE / 'DB' / 'system' / 'db_times.py', times)
                with contextlib.redirect_stderr(io.StringIO()) as said:
                    self.assertEqual(start_programs.with_times(times.parents[3], 'Install_Release', words, lambda: 6), 6)
                self.assertEqual(bool(re.fullmatch(r'Install_Release - START\nStarted .+\.\nStarted .+; ended .+; elapsed '
                                                   r'.+\.\nInstall_Release - END\n', said.getvalue())), shown, said.getvalue())
        finally:
            sys.path[:] = path_before
            sys.modules.pop('db_times', None)
        for name in ('Install_Release', 'Copy_From_Backup'):
            text = (TREE_OF_THIS_FILE / 'installer' / 'start' / f'{name}.py').read_text(encoding='ascii')
            self.assertIn(f"with_times(RELEASE, '{name}', sys.argv[1:], ", text)

    def test_the_launchers_of_the_commands_that_make_a_backup_say_so_before_they_start(self):
        for name in ('Run_Research.bat', 'Backup.bat', 'Retire_Method.bat', 'Reinstate_Method.bat'):
            text = (Path(__file__).resolve().parents[1] / name).read_bytes().decode('ascii')
            words = [line for line in text.split('\r\n') if line.startswith('echo ') and 'takes minutes' in line]
            self.assertEqual(len(words), 1, name)
            self.assertIn('backup of', words[0])
            self.assertFalse(set('|&<>^()%!') & set(words[0]), 'plain words to CMD')
            self.assertLess(text.index(words[0]), text.index('"%PY%" -I -B -u'), name)

    def test_an_install_removes_the_two_retired_root_programs_by_name_and_nothing_else(self):
        # RAT-171: create_venv.py and install_upgrade_dependencies_into_venv.py left a tree's root; an install removes
        # them from a tree that still holds them (after its backup), by those names only.
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        for name in layout.RETIRED_ROOT_FILES + ('my_notes.py',):
            (folder / name).write_bytes(b'# an old file\r\n')
        code, said = self.receive(release, folder)
        self.assertEqual(code, 0, said)
        self.assertTrue(any('0 files added or replaced, 2 removed' in line for line in said), said)
        self.assertTrue(any(line.startswith('Backup made of the QA tree:') for line in said), said)
        for name in layout.RETIRED_ROOT_FILES:
            self.assertFalse((folder / name).exists(), name)
        self.assertTrue((folder / 'my_notes.py').exists(), 'no other root file is removed')
        self.assertTrue((folder / 'requirements.txt').is_file())
        installed_record.check(folder)

    def test_the_installed_record_covers_requirements_txt_an_identical_rewrite_kept_a_change_or_loss_seen(self):
        # RAT-171 (R171-B01): requirements.txt is among the root files that run, so the installed record covers it:
        # the dependency BAT's rewrite of the same bytes keeps the tree as installed; a changed or missing list is the
        # STOP of S1 step 4.
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        listed = folder / 'requirements.txt'
        same = listed.read_bytes()
        listed.write_bytes(same)
        installed_record.check(folder)
        for change in (same + b'pandas\r\n', None):
            with self.subTest(change):
                if change is None:
                    listed.unlink()
                else:
                    listed.write_bytes(change)
                with self.assertRaises(installed_record.SoftwareDiffers):
                    installed_record.check(folder)
                listed.write_bytes(same)
        installed_record.check(folder)

    def test_the_same_release_again_does_only_what_is_left_and_still_starts_the_job(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        code, said = self.receive(release, folder)
        self.assertEqual(code, 0, said)
        self.assertTrue(any('software: nothing to install' in line for line in said), said)
        self.assertEqual(len(self.jobs), 1, 'a repeat never leaves owed work behind')
        self.assertFalse(any('Backup made' in line for line in said), 'nothing changes, so no backup')
        self.assertTrue(any('not written again' in line for line in said), said)

    def test_a_later_release_of_the_same_bytes_backs_up_before_it_changes_the_installed_record(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        later = self.release(dev, moment=LATER)
        code, said = self.receive(later, folder)
        self.assertEqual(code, 0, said)
        self.assertTrue(any('software: nothing to install' in line for line in said), said)
        self.assertTrue(any(line.startswith('Backup made of the QA tree:') for line in said), said)
        self.assertEqual(installed_record.read_record(folder)['release']['name'], later.name)
        installed_record.check(folder)

    def test_a_tree_that_changes_between_the_plan_and_the_lock_is_refused_with_no_backup(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        later = self.release(dev, moment=LATER)
        real_lock = receiver.tree_lock

        def a_job_finished_first(tree, *given):
            fx.write_results(folder, GAME, fx.LAST_AT_START + 1)
            return real_lock(tree, *given)
        with mock.patch.object(receiver, 'tree_lock', a_job_finished_first):
            code, said = self.receive(later, folder)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('the plan differs' in line for line in said), said)
        self.assertFalse(any('Backup made' in line for line in said), said)
        self.assertFalse((folder / 'records' / 'TREE.lock').exists())
        self.assertEqual(installed_record.read_record(folder)['release']['name'], layout.release_name(
            settings.pc_name(), MOMENT))
        self.assertEqual(self.jobs, [])

    def test_the_tree_is_verified_against_the_record_it_is_to_have_before_the_record_is_written(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        before = installed_record.read_record(folder)
        with mock.patch.object(installed_record, 'differences', lambda tree, record: ['planted difference']):
            code, said = self.receive(self.release(dev, moment=LATER), folder)
        self.assertEqual(code, receiver.EXIT_FAILED, said)
        self.assertTrue(any('the installed record it is to have: planted difference' in line for line in said), said)
        self.assertEqual(installed_record.read_record(folder), before, 'the record is not written before it is verified')

    def test_a_job_that_cannot_be_started_after_the_change_keeps_the_lock_and_names_the_backup(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)

        def cannot_start(target, key, say):
            raise OSError('the .venv Python is not there')
        self.run_job = cannot_start
        code, said = self.receive(self.release(dev, moment=LATER), folder)
        self.assertEqual(code, receiver.EXIT_FAILED, said)
        self.assertTrue(any(line.startswith('FAILED after a change') and 'could not be started' in line
                            and 'The backup made before the change' in line for line in said), said)
        self.assertTrue((folder / 'records' / 'TREE.lock').exists(), 'the lock is kept')

    def test_an_older_release_is_refused_unless_the_owner_says_older(self):
        dev = self.dev()
        early = self.release(dev)
        late = self.release(dev, moment=LATER)
        folder = self.fresh_tree(late)
        code, said = self.receive(early, folder)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('is older' in line and '--older' in line for line in said), said)
        code, said = self.receive(early, folder, '--older')
        self.assertEqual(code, 0, said)
        self.assertEqual(installed_record.read_record(folder)['release']['name'], early.name)

    def test_show_writes_nothing(self):
        release = self.release(self.dev())
        folder = self.root / 'shown_QA'
        folder.mkdir()
        code, said = self.receive(release, folder, '--show')
        self.assertEqual(code, 0, said)
        self.assertEqual(list(folder.iterdir()), [])
        self.assertIn('Shown only (--show): nothing was written.', said)

    def test_a_method_whose_new_helper_would_change_another_method_behind_its_back_is_held_back(self):
        dev = self.dev(variants=())
        helper = dev / 'src/methods/_shared/helper_v1.py'
        helper.parent.mkdir(parents=True)
        helper.write_bytes(b'VALUE = 1\r\n')
        for variant in ('TOY_X_V1', 'TOY_Y_V1'):
            fx.add_toy_variant(dev, FAMILY, variant, games=(GAME,), helpers=['_shared/helper_v1.py'])
        self.flag(dev)
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        helper.write_bytes(b'VALUE = 2\r\n')
        self.flag(dev, names=(f'{FAMILY}/TOY_X_V1', 'INFRA'))           # TOY_Y_V1 is not approved again
        code, said = self.receive(self.release(dev, moment=LATER), folder)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(f'NOT INSTALLED: {FAMILY}/TOY_X_V1: it brings a changed helper file' in line
                            for line in said), said)
        self.assertEqual((folder / 'src/methods/_shared/helper_v1.py').read_bytes(), b'VALUE = 1\r\n')
        installed_record.check(folder)

    def test_a_method_whose_approval_cannot_be_established_refuses_the_install_and_nothing_is_deleted(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        fx.add_toy_variant(folder, 'E_902', 'STRAY_V1', games=(GAME,))
        before = sorted(path.relative_to(folder).as_posix() for path in folder.rglob('*'))
        code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('E_902/STRAY_V1' in line and 'approval cannot be established' in line for line in said))
        self.assertEqual(sorted(path.relative_to(folder).as_posix() for path in folder.rglob('*')), before)

    def test_statuses_follow_the_release_retired_with_its_reason_and_reinstated(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        retired = fx.method_folder(dev, FAMILY, 'TOY_B_V1') / method_flags.RETIRED_NAME
        method_flags.write_flag(retired, {'retired_from_POWERBALL': '1150', 'reason': 'superseded by C'}, 'retired')
        code, said = self.receive(self.release(dev, moment=LATER), folder)
        self.assertEqual(code, 0, said)
        status = self.status(folder, 'TOY_B_V1')
        self.assertEqual(status.withdrawn_from, fx.LAST_AT_START + 1, 'from this tree\'s own next draw')
        self.assertEqual(status.withdrawn_reason, 'superseded by C')
        retired.unlink()
        code, said = self.receive(self.release(dev, moment=LATER.replace(hour=10)), folder)
        self.assertEqual(code, 0, said)
        self.assertIsNone(self.status(folder, 'TOY_B_V1').withdrawn_from, 'reinstated')

    def test_a_status_that_already_agrees_is_left_untouched_with_its_own_reason(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        here = fx.method_folder(folder, FAMILY, 'TOY_B_V1') / method_flags.RETIRED_NAME
        method_flags.write_flag(here, {'retired_from_POWERBALL': '1155', 'reason': 'my own reason'}, 'retired')
        method_flags.write_flag(fx.method_folder(dev, FAMILY, 'TOY_B_V1') / method_flags.RETIRED_NAME,
                                {'reason': 'devs reason'}, 'retired')
        before = here.read_bytes()
        code, said = self.receive(self.release(dev, moment=LATER), folder)
        self.assertEqual(code, 0, said)
        self.assertEqual(here.read_bytes(), before)

    def test_a_venv_lacking_a_required_package_pauses_with_instructions_naming_no_python_version(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        code, said = self.receive(release, folder, ask=environment_otherwise)
        self.assertEqual(code, receiver.EXIT_PAUSED, said)
        self.assertTrue(any('the .venv lacks a package the list requires: numpy: not installed' in line
                            for line in said), said)
        self.assertIn('  2. Install Python on this PC if it is not there.', said)
        self.assertTrue(any('create_venv.bat, then install_upgrade_dependencies_into_venv.bat' in line
                            for line in said), said)

    def test_a_paused_folder_with_the_dependency_record_resumes_and_anything_else_is_refused(self):
        release = self.release(self.dev())
        folder = self.root / 'resumed_QA'
        folder.mkdir()
        code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_PAUSED, said)
        self.assertIn('  6. Run the same Install_Release.bat command again.', said)
        self.write_settings_and_venv(folder, 'QA')
        self.assertEqual(receiver.find_target(folder).kind, receiver.PAUSED)
        (folder / 'something_else.txt').write_bytes(b'x\r\n')
        with self.assertRaises(receiver.Refused):
            receiver.find_target(folder)
        (folder / 'something_else.txt').unlink()
        code, said = self.receive(release, folder)
        self.assertEqual(code, 0, said)
        self.assertTrue((folder / 'transitory_data' / 'dependency_snapshots').is_dir(), 'the record is kept')

    def test_a_ready_environment_is_handed_to_stage_two_and_one_not_ready_never_is(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        self.assertEqual(self.handed_over, [folder.resolve()], 'only the install after the pause was handed over')
        self.receive(release, folder, ask=environment_otherwise)
        self.assertEqual(len(self.handed_over), 1, 'stage 1 pauses itself; stage 2 is not started')

    def test_stage_two_never_pauses_it_refuses_an_environment_not_ready_and_changes_nothing(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        before = fx.files_under(folder)
        code, said = self.receive_stage_two(release, folder, ask=environment_otherwise)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('stage 2 finds the environment not ready' in line and 'never pauses' in line
                            for line in said), said)
        self.assertFalse(any('Backup made' in line or 'Put in:' in line for line in said), said)
        self.assertEqual(fx.files_under(folder), before)
        self.assertEqual(self.jobs, [])

    def test_stage_two_checks_the_environment_again_under_the_lock_and_refuses_with_no_backup(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        before = fx.files_under(folder)
        asked = []

        def changes_under_the_lock(python):
            asked.append(python)
            return (environment_as_listed if len(asked) < 3 else environment_otherwise)(python)
        code, said = self.receive(release, folder, ask=changes_under_the_lock)
        self.assertEqual(len(asked), 3, 'stage 1, stage 2 before the lock, stage 2 under the lock')
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('under the lock, stage 2 finds the environment not ready' in line for line in said))
        self.assertFalse(any('Backup made' in line for line in said), said)
        self.assertFalse((folder / 'records' / 'TREE.lock').exists(), 'the lock is released')
        self.assertEqual(fx.files_under(folder), before)

    def test_another_python_other_versions_and_an_extra_package_never_pause_and_are_never_warned_of(self):
        # RAT-170: with every required package installed, a .venv on any Python, with any versions and with other
        # packages beside them, takes the release without a pause or a warning.
        release = self.release(self.dev())
        folder = self.fresh_tree(release)

        def otherwise_but_complete(python):
            _, packages = environment_as_listed(python)
            return '3.99.0', {**{name: '0.0.1' for name in packages}, 'an-extra-package': '1.0'}
        code, said = self.receive(release, folder, ask=otherwise_but_complete)
        self.assertEqual(code, 0, said)
        self.assertFalse(any('WARNING' in line or 'NOT FINISHED' in line for line in said), said)

    def test_a_failure_after_a_change_keeps_the_lock_and_names_the_backup(self):
        dev = self.dev()
        folder = self.fresh_tree(self.release(dev))
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        (fx.method_folder(dev, FAMILY, 'TOY_A_V1') / 'method.py').write_bytes(b'# a new version\r\n' + (
            fx.TOY_METHOD.encode('ascii')).replace(b'@@BEHAVIOUR@@', b'{}'))
        self.flag(dev)
        release = self.release(dev, moment=LATER)
        with mock.patch.object(planner, 'copy_file', side_effect=OSError('the disk is full')):
            code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_FAILED, said)
        self.assertTrue((folder / 'records' / 'TREE.lock').exists(), 'the lock is kept')
        self.assertTrue(any('THE TREE\'S LOCK IS KEPT' in line and 'The backup made before the change' in line
                            for line in said), said)
        self.assertEqual(self.jobs, [])

    def test_a_settings_file_written_wrongly_at_the_pause_is_refused_naming_it(self):
        release = self.release(self.dev())
        folder = self.root / 'paused_QA'
        folder.mkdir()
        self.assertEqual(self.receive(release, folder)[0], receiver.EXIT_PAUSED)
        self.write_settings_and_venv(folder, 'PROD')                    # the role is not the folder's
        code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('does not end with PROD' in line for line in said), said)
        self.assertFalse((folder / 'src').exists())

    def test_a_locked_target_a_folder_without_a_role_dev_and_an_unknown_folder_are_refused(self):
        release = self.release(self.dev())
        folder = self.fresh_tree(release)
        (folder / 'records' / 'TREE.lock').write_bytes(b'held\r\n')
        self.assertEqual(self.receive(release, folder)[0], receiver.EXIT_REFUSED)
        for name, content in (('no_role', None), ('the_DEV', None), ('odd_QA', 'notes.txt')):
            other = self.root / name
            other.mkdir()
            if content:
                (other / content).write_bytes(b'x\r\n')
            code, said = self.receive(release, other)
            self.assertEqual(code, receiver.EXIT_REFUSED, (name, said))


class CopyingFromABackup(ReleaseCase):
    """S7 section 5: each scope of a copy, its refusals, and check-only."""

    def test_data_from_a_prods_backup_replaces_a_qas_calculations_and_keeps_what_the_tree_keeps(self):
        release = self.release(self.dev())
        prod, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START - 5)
        (qa / 'results/research' / GAME / 'reports').mkdir(parents=True)
        (qa / 'results/research' / GAME / 'reports' / 'mine.txt').write_bytes(b'kept\r\n')
        settings_before = (qa / 'ENVIRONMENT.ini').read_bytes()
        code, said = self.copy(release, zip_path, qa, 'data')
        self.assertEqual(code, 0, said)
        copied = {relative: data for relative, data in fx.files_under(prod).items() if '/reports/' not in relative}
        for relative, data in copied.items():
            self.assertEqual(fx.files_under(qa).get(relative), data, relative)
        self.assertNotIn('results/research/OZLOTTO/reports/README.txt', fx.files_under(qa), 'reports never copied')
        for relative in ('source_data/POWERBALL_results_master.csv', 'results/research/INFRASTRUCTURE',
                         f'results/research/{GAME}/SCIENCE_IDENTITY.json'):
            self.assertEqual((qa / relative).read_bytes(), (prod / relative).read_bytes(), relative)
        self.assertEqual((qa / 'results/research' / GAME / 'reports' / 'mine.txt').read_bytes(), b'kept\r\n')
        self.assertEqual((qa / 'ENVIRONMENT.ini').read_bytes(), settings_before)
        self.assertEqual(len(self.jobs), 1)
        self.assertTrue(any('backup' in line and 'tree' in line and 'last draws' in line for line in said), said)

    def beside_release(self, release) -> list:
        """What lies beside the release folder (where stage 1's one extraction is made)."""
        return sorted(os.listdir(release.root.parent))

    def test_a_copy_unpacks_the_backup_once_shares_it_with_stage_two_and_removes_it(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START - 5)
        before, files_before = self.beside_release(release), fx.files_under(qa)
        unpacked = []
        real_stage = zip_check.stage_backup

        def counted(*given):
            unpacked.append(given)
            return real_stage(*given)
        with mock.patch.object(zip_check, 'stage_backup', counted):
            code, said = self.copy(release, zip_path, qa, 'data', '--show')
            self.assertEqual(code, 0, said)
            self.assertEqual(fx.files_under(qa), files_before, '--show changes nothing of the tree')
            self.assertEqual(self.beside_release(release), before, '--show leaves no extraction')
            code, said = self.copy(release, zip_path, qa, 'data')
        self.assertEqual(code, 0, said)
        self.assertEqual(len(unpacked), 2, 'one extraction per command, shared by both stages')
        self.assertTrue(all(staged.name == copying.UNPACKED and staged.parent.name.startswith('STAGED_')
                            for staged in self.staged_seen), self.staged_seen)
        self.assertTrue(any(line.startswith('The backup\'s extraction') and line.endswith('was removed.')
                            for line in said), said)
        self.assertEqual(self.beside_release(release), before, 'the extraction is removed when the command ends')
        self.assertEqual(len(self.jobs), 1)

    def test_the_extraction_folder_is_this_commands_own_and_a_failed_removal_is_said(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        theirs = release.root.parent / f'STAGED_{zip_path.stem}'
        theirs.mkdir()
        (theirs / 'kept.txt').write_bytes(b'another command\'s\r\n')
        said = []
        with mock.patch.object(copying.shutil, 'rmtree', side_effect=OSError('in use')):
            self.assertEqual(copying.check_only(release, zip_path, said.append), 0)
        self.assertTrue((theirs / 'kept.txt').is_file(), 'a folder this command did not create is never removed')
        left = [line for line in said if line.startswith('WARNING: the backup\'s extraction')]
        self.assertEqual(len(left), 1, said)
        self.assertIn('could not be removed', left[0])
        self.assertFalse(any('was removed' in line for line in said), said)
        leftover = Path(left[0].split('extraction ', 1)[1].split(' could not', 1)[0])
        self.assertTrue(leftover.is_dir() and leftover.name.startswith(f'STAGED_{zip_path.stem}_'), leftover)
        shutil.rmtree(leftover)

    def test_stage_two_takes_only_stage_ones_extraction_beside_its_own_release(self):
        release = self.release(self.dev())
        prod, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        for given in (prod, self.root / 'STAGED_elsewhere', release.root.parent / 'not_staged'):
            given.mkdir(exist_ok=True)
            said = []
            code = copying.copy_from_backup(release, str(given), zip_path, qa, 'data', False, False, LATER,
                                            say=said.append, ask=environment_as_listed, run_job=self.run_job)
            self.assertEqual(code, receiver.EXIT_REFUSED, (given, said))
            self.assertTrue(any('is not a staged backup made by stage 1' in line for line in said), said)

    def test_a_copy_whose_target_changes_between_the_plan_and_the_lock_is_refused_with_no_backup(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START - 5)
        real_lock = copying.tree_lock

        def a_job_finished_first(tree, *given):
            fx.write_results(qa, GAME, fx.LAST_AT_START - 4)
            return real_lock(tree, *given)
        with mock.patch.object(copying, 'tree_lock', a_job_finished_first):
            code, said = self.copy(release, zip_path, qa, 'data')
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('the plan differs' in line for line in said), said)
        self.assertFalse(any('Backup made' in line for line in said), said)
        self.assertFalse((qa / 'records' / 'TREE.lock').exists())
        self.assertEqual(self.jobs, [])

    def test_a_copy_of_data_alone_ignores_another_python_other_versions_and_an_extra_package(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START - 5)

        def otherwise_but_complete(python):
            _, packages = environment_as_listed(python)
            return '3.99.0', {**{name: '0.0.1' for name in packages}, 'an-extra-package': '1.0'}
        code, said = self.copy(release, zip_path, qa, 'data', ask=otherwise_but_complete)
        self.assertEqual(code, 0, said)
        self.assertFalse(any('WARNING' in line for line in said), said)

    def test_a_backups_facts_include_its_instance_last_draws_and_unknown_where_unreadable(self):
        release = self.release(self.dev())
        prod, _ = self.prod_with_work(release)
        with (prod / 'ENVIRONMENT.ini').open('ab') as written:
            written.write(b'instance = i5\r\n')
        said = []
        copying.describe_backup(prod, Path('PROD_3900X_i5_20261215_203000_job.zip'), said.append)
        self.assertIn('  instance word (read from its settings file): i5', said)
        self.assertTrue(any('PC 3900X, made 20261215 203000' in line for line in said), said)
        self.assertIn(f'  {GAME}: last draw in its results file: {fx.LAST_AT_START} (read as text; not a check that '
                      f'the pair is accepted)', said)
        record = installed_record.read_record(prod)
        record['release'] = None
        installed_record.write_record(prod, record)
        said = []
        copying.describe_backup(prod, Path('not_a_backup_name.zip'), said.append)
        self.assertIn('  installed record: the release unknown (the record names none)', said)
        self.assertTrue(any('PC and time unknown' in line for line in said), said)
        self.assertTrue(any('names no release' in problem for problem in copying.software_record_problems(prod)))
        from research import reader
        self.assertEqual(Path(copying.RESULTS_FILE.format(game_id=GAME)).as_posix(),
                         reader.results_paths(Path('.'), GAME)[0].as_posix())

    def test_data_into_dev_and_the_scopes_that_are_never_allowed(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        dev = self.dev(name='other')
        (receiver.venv_python(dev)).parent.mkdir(parents=True, exist_ok=True)
        receiver.venv_python(dev).write_bytes(b'')
        (dev / 'src' / 'research_command.py').write_bytes(b'# the software is there\r\n')
        code, said = self.copy(release, zip_path, dev, 'data')
        self.assertEqual(code, 0, said)
        for scope in ('software', 'both'):
            code, said = self.copy(release, zip_path, dev, scope)
            self.assertEqual(code, receiver.EXIT_REFUSED, (scope, said))

    def test_older_data_is_refused_unless_the_owner_says_older(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START + 3)
        code, said = self.copy(release, zip_path, qa, 'data')
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('older than the tree' in line for line in said), said)
        self.assertEqual(self.copy(release, zip_path, qa, 'data', '--older')[0], 0)

    def test_software_from_a_prods_backup_brings_its_record_with_the_backups_name(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START)
        for name in layout.RETIRED_ROOT_FILES:                # RAT-171: removed by a copy of software too
            (qa / name).write_bytes(b'# an old file\r\n')
        code, said = self.copy(release, zip_path, qa, 'software')
        self.assertEqual(code, 0, said)
        record = installed_record.read_record(qa)
        self.assertEqual(record['copied_from_backup'], zip_path.name)
        installed_record.check(qa)
        for name in layout.RETIRED_ROOT_FILES:
            self.assertFalse((qa / name).exists(), name)

    def test_both_into_an_empty_prod_folder_replaces_a_prod_through_the_pause(self):
        release = self.release(self.dev())
        prod, zip_path = self.prod_with_work(release)
        new = self.root / 'new_PROD'
        new.mkdir()
        code, said = self.copy(release, zip_path, new, 'both')
        self.assertEqual(code, receiver.EXIT_PAUSED, said)
        self.write_settings_and_venv(new, 'PROD')
        code, said = self.copy(release, zip_path, new, 'both')
        self.assertEqual(code, 0, said)
        installed_record.check(new)
        self.assertEqual((new / 'results/research/INFRASTRUCTURE').read_bytes(),
                         (prod / 'results/research/INFRASTRUCTURE').read_bytes())

    def test_a_backup_of_unfinished_work_cannot_be_the_source_of_data(self):
        release = self.release(self.dev())
        prod, _ = self.prod_with_work(release)
        (prod / 'results/research' / GAME / 'SCIENCE_IDENTITY.json').unlink()
        zip_path = backup.make_backup(settings.read_settings(prod), 'unfinished', MOMENT)
        qa = self.fresh_tree(release, role='QA', name='qa')
        code, said = self.copy(release, zip_path, qa, 'data')
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('no record of finished work' in line for line in said), said)

    def test_check_only_describes_a_backup_says_its_pairs_were_not_checked_and_changes_nothing(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        before = sorted(os.listdir(self.root))
        said = []
        self.assertEqual(start_programs.copy_main(release.root, ['--check', str(zip_path)], say=said.append,
                                                  hand=self.no_hand_over), 0)
        self.assertTrue(any('role (read from its settings file): PROD' in line for line in said), said)
        self.assertTrue(any('the results pairs inside were NOT checked' in line for line in said), said)
        self.assertFalse(any('an accepted pair' in line for line in said), said)
        self.assertTrue(any(f'the release {release.name}' in line for line in said), said)
        self.assertEqual(sorted(os.listdir(self.root)), before)

    def test_check_with_a_tree_has_each_games_pair_checked_by_that_trees_python(self):
        release = self.release(self.dev())
        prod, zip_path = self.prod_with_work(release)
        said, handed = [], []

        def stage_two(release_given, program, owners, tree, say):
            handed.append((program, owners, tree))
            with mock.patch.object(start_programs, 'stage_two_python_problem', lambda tree: None):
                return start_programs.copy_main(release_given.root, [start_programs.STAGE_TWO] + owners, say=say)
        before = sorted(os.listdir(release.root.parent))
        code = start_programs.copy_main(release.root, ['--check', str(zip_path), str(prod)], say=said.append,
                                        hand=stage_two)
        self.assertEqual(code, 0, said)
        (program, owners, tree), = handed
        self.assertEqual((program, owners[:3], tree), ('Copy_From_Backup.py', ['--check', str(zip_path), str(prod)],
                                                       prod))
        self.assertTrue(owners[3].startswith(start_programs.STAGED), owners)
        self.assertEqual(sorted(os.listdir(release.root.parent)), before, 'the one extraction is removed')
        self.assertTrue(any(line.startswith('  POWERBALL: an accepted pair, through draw') for line in said), said)
        self.assertFalse(any('NOT completed' in line for line in said), said)

    def test_check_with_a_tree_says_not_completed_and_why_when_its_python_cannot_check(self):
        release = self.release(self.dev())
        prod, zip_path = self.prod_with_work(release)
        said = []
        code = start_programs.copy_main(release.root, ['--check', str(zip_path), str(prod)], say=said.append,
                                        hand=lambda *given: 9)
        self.assertEqual(code, 0, said)
        self.assertTrue(any('the pair check was NOT completed' in line and 'exit code 9' in line for line in said))
        bare = self.root / 'bare_QA'
        bare.mkdir()
        said = []
        self.assertEqual(start_programs.copy_main(release.root, ['--check', str(zip_path), str(bare)],
                                                  say=said.append, hand=self.no_hand_over), 0)
        self.assertTrue(any('the pair check was NOT completed' in line and 'has no .venv Python' in line
                            for line in said), said)

    def test_a_copy_of_data_alone_into_a_tree_whose_venv_is_not_at_its_list_is_refused_and_never_pauses(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START - 5)
        before, handed = fx.files_under(qa), len(self.handed_over)
        code, said = self.copy(release, zip_path, qa, 'data', ask=environment_otherwise)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('A copy of data alone never pauses' in line and 'create_venv.bat' in line
                            for line in said), said)
        self.assertEqual(fx.files_under(qa), before, 'nothing changed, no backup')
        self.assertEqual(len(self.handed_over), handed, 'stage 2 was not started')

    def test_stage_two_of_a_copy_refuses_an_environment_not_ready_and_never_pauses(self):
        release = self.release(self.dev())
        _, zip_path = self.prod_with_work(release)
        qa = self.fresh_tree(release, role='QA', name='qa')
        fx.write_results(qa, GAME, fx.LAST_AT_START)
        before = fx.files_under(qa)
        said = []
        with copying.staged_backup(release, zip_path, said.append) as staged:
            code = copying.copy_from_backup(release, str(staged), zip_path, qa, 'software', False, False, LATER,
                                            say=said.append, ask=environment_otherwise, run_job=self.run_job)
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any('It never pauses' in line for line in said), said)
        self.assertEqual(fx.files_under(qa), before)
        self.assertFalse((qa / 'records' / 'TREE.lock').exists())

    @staticmethod
    def no_hand_over(*given):
        raise AssertionError(f'stage 2 was not to be started: {given}')


class TheStartProgramsOnThePcsOwnPython(ReleaseCase):
    """S7 sections 2 and 3 (RAT-167): stage 1 of a start program runs from the unpacked release on the PC's own
    Python with the standard library alone (numpy made unimportable here): the check-only forms, the first pause,
    and the hand-over, which starts stage 2 on the target's own .venv Python."""

    def realistic_release(self) -> release_check.Release:
        """A release of DEV's real engine, updater and reporting part with toy methods."""
        dev = fx.make_tree(self.root / 'real', role='DEV')
        (dev / 'src' / fx.ENGINE_FILE).unlink()
        for name in ('research', 'updater', 'reporting', 'evaluation', 'methods/_common'):
            shutil.copytree(TREE_OF_THIS_FILE / 'src' / name, dev / 'src' / name,
                            ignore=shutil.ignore_patterns('__pycache__'))
        for name in [path.name for path in (TREE_OF_THIS_FILE / 'src').iterdir() if path.is_file()]:
            shutil.copyfile(TREE_OF_THIS_FILE / 'src' / name, dev / 'src' / name)
        (dev / 'src' / 'I_AM_INSTALLABLE').unlink(missing_ok=True)
        for root_file in layout.ROOT_FILES:
            shutil.copyfile(TREE_OF_THIS_FILE / root_file, dev / root_file)
        shutil.copytree(TREE_OF_THIS_FILE / 'installer', dev / 'installer',
                        ignore=shutil.ignore_patterns('__pycache__'))
        fx.add_toy_variant(dev, FAMILY, 'TOY_A_V1', games=(GAME,))
        fx.make_db_folder(dev)
        self.flag(dev)
        return self.release(dev)

    def run_start(self, release, program: str, *arguments) -> tuple:
        """Run a start program as a new process, with numpy made unimportable. Returns (exit code, output)."""
        script = (f'import runpy, sys; sys.modules["numpy"] = None; sys.argv = [{program!r}] + {list(arguments)!r}; '
                  f'runpy.run_path({str(release.root / program)!r}, run_name="__main__")')
        done = subprocess.run([sys.executable, '-I', '-B', '-c', script], capture_output=True, text=True,
                              timeout=600, cwd=self.root)
        return done.returncode, done.stdout + done.stderr

    def test_install_release_check_and_a_first_pause_run_with_the_standard_library_alone(self):
        release = self.realistic_release()
        code, output = self.run_start(release, 'Install_Release.py', '--check')
        self.assertEqual(code, 0, output)
        self.assertIn('were not checked by this program', output)
        folder = self.root / 'standalone_QA'
        folder.mkdir()
        code, output = self.run_start(release, 'Install_Release.py', str(folder))
        self.assertEqual(code, receiver.EXIT_PAUSED, output)
        self.assertIn('NOT FINISHED: paused for the environment', output)

    def test_copy_from_backup_check_runs_with_the_standard_library_alone(self):
        release = self.realistic_release()
        tree = self.tree(role='PROD', name='checked')
        fx.write_results(tree, 'OZLOTTO', fx.get_profile('OZLOTTO').first_draw + 12)
        zip_path = backup.make_backup(settings.read_settings(tree), 'for a check', MOMENT)
        code, output = self.run_start(release, 'Copy_From_Backup.py', '--check', str(zip_path))
        self.assertEqual(code, 0, output)
        self.assertIn('role (read from its settings file): PROD', output)
        self.assertIn('the results pairs inside were NOT checked', output)

    def test_the_hand_over_starts_stage_two_on_the_targets_own_python_with_the_one_word_more(self):
        release = self.release(self.dev())
        tree = self.root / 'handed_QA'
        tree.mkdir()
        python = receiver.venv_python(tree)
        python.parent.mkdir(parents=True)
        python.write_bytes(b'')
        started = []

        class Child:
            def wait(self, timeout=None):
                return 0
            returncode = 0

        def popen(command):
            started.append(command)
            return Child()
        with mock.patch.object(start_programs.subprocess, 'Popen', popen):
            code = start_programs.hand_over(release, 'Install_Release.py', [str(tree)], tree, say=lambda line: None)
        self.assertEqual(code, 0)
        self.assertEqual(started, [[str(python), '-I', '-B', '-u', str(release.root / 'Install_Release.py'),
                                    '--stage-2', str(tree)]])
        said = []
        with mock.patch.object(start_programs.subprocess, 'Popen', side_effect=OSError('not a program')):
            code = start_programs.hand_over(release, 'Install_Release.py', [str(tree)], tree, say=said.append)
        self.assertEqual(code, receiver.EXIT_REFUSED)
        self.assertTrue(any('stage 2 could not be started' in line for line in said), said)

    def test_stage_two_refuses_on_any_python_but_the_trees_own_and_when_its_code_cannot_load(self):
        release = self.release(self.dev())
        tree = self.root / 'other_QA'
        tree.mkdir()
        for main, words in ((start_programs.install_main, [str(tree)]),
                            (start_programs.copy_main, ['backup.zip', str(tree), 'data', '--staged=x'])):
            said = []
            self.assertEqual(main(release.root, [start_programs.STAGE_TWO] + words, say=said.append),
                             receiver.EXIT_REFUSED)
            self.assertTrue(any('stage 2 runs only on the target\'s own .venv Python' in line for line in said), said)
            self.assertFalse(any('HOW TO' in line for line in said), 'stage 2 leaves the steps to stage 1')
        said = []

        def cannot_load():
            raise ImportError('No module named numpy')
        with mock.patch.object(start_programs, 'stage_two_python_problem', lambda tree: None):
            self.assertEqual(start_programs.run_stage_two(tree, cannot_load, said.append), receiver.EXIT_REFUSED)
        self.assertTrue(any('could not be loaded' in line for line in said), said)

    def test_a_refusal_names_the_fault_then_numbered_steps_with_a_complete_example(self):
        release = self.release(self.dev())
        for main, words, heading, example in (
                (start_programs.install_main, [], 'HOW TO INSTALL A RELEASE', 'Install_Release.bat T:\\a_p_r_i_r_QA'),
                (start_programs.install_main, [str(self.root / 'nowhere_QA')], 'HOW TO INSTALL', '--show'),
                (start_programs.copy_main, ['backup.zip', 'T:\\x_QA'], 'HOW TO COPY FROM A BACKUP', ' data --show')):
            said = []
            self.assertEqual(main(release.root, words, say=said.append, hand=self.no_hand_over),
                             receiver.EXIT_REFUSED)
            self.assertTrue(said and any(line.startswith('REFUSED:') for line in said), said)
            steps = said[-1]
            self.assertTrue(steps.startswith(heading) and '  1. ' in steps and example in steps, steps)
        said = []
        dev = self.dev(name='dev_for_steps')
        self.assertEqual(release_tools.make_release(settings.read_settings(dev), ['a', 'b'], MOMENT, say=said.append),
                         release_tools.EXIT_REFUSED)
        self.assertTrue(said[-1].startswith('HOW TO MAKE A RELEASE') and 'Make_Release.bat D:\\transfer' in said[-1])

    @staticmethod
    def no_hand_over(*given):
        raise AssertionError(f'stage 2 was not to be started: {given}')


class TheLaunchersOfTheRelease(ReleaseCase):
    """S7 section 1 (RAT-167): the two start programs are thin BATs with the Python program that does their work
    beside them (it checks the Python running and puts the release's code on Python's path); Make_Release is a BAT
    that starts deploy\\dev_command.py (tested with the other launchers in test_research_tree_commands)."""

    def test_each_start_program_is_a_thin_bat_with_its_python_beside_it(self):
        pairs = [TREE_OF_THIS_FILE / 'installer' / 'start' / name for name in layout.START_PROGRAMS]
        self.assertFalse((TREE_OF_THIS_FILE / 'Make_Release.py').exists())
        for path in pairs:
            self.assertTrue(path.is_file(), path)
            if path.suffix == '.bat':
                self.assertTrue(path.with_suffix('.py').is_file(), path)
                text = path.read_text(encoding='ascii')
                self.assertNotIn('for ', text.lower().replace('for example', ''), 'no logic in a BAT')
                self.assertIn('-I -B -u', text)


if __name__ == '__main__':
    import unittest
    unittest.main()
