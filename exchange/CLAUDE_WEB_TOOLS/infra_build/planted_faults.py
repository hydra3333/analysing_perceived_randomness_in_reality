"""Plant each fault that a rule of RAT-202 guards against, one at a time, and see that a test notices it. Each file is put back.

Usage, on a copy of the tree with nothing else at work in it:  python3 -B planted_faults.py <the a_p_r_i_r_DEV folder>"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
FOLDERS, EXCLUDE, BUILD = 'infrastructure_folders', 'backup_exclude', 'db_build'
S, I, D = 'infrastructure/shared/', 'infrastructure/installer/', 'infrastructure/deploy/'
CODE = 'src/research/code_identity.py'
# (what is wrong, the file, the text, what is put there, the test file); a text of None: the file does not exist, and is made.
FAULTS = (
    ('the two folders are not in the fingerprint of the record (J5-1)', S + 'parts.py',
     "    text += ''.join(f'{name}\\t{sha256_of_file(root / name)}\\n' for name in folder_files(root))\n", '', FOLDERS),
    ('a folder is not in the one list', S + 'parts.py', "GIVEN_FOLDERS = (f'{HOME}/backup', f'{HOME}/shared')",
     "GIVEN_FOLDERS = (f'{HOME}/shared',)", FOLDERS),
    ('a launcher is added without a thought for older trees', S + 'parts.py', "LAUNCHER_FILES = (",
     "LAUNCHER_FILES = ('New.bat', ", FOLDERS),
    ('a missing folder does not stop the approval', S + 'parts.py',
     "return [folder for folder in GIVEN_FOLDERS if not files_of_folder(Path(tree_root) / folder)]", 'return []', FOLDERS),
    ('the approval does not cover the two folders', I + 'layout.py',
     "            'folders_fingerprint': parts.folders_fingerprint(tree_root),", "            'folders_fingerprint': 'a' * 64,", FOLDERS),
    ('a folder that cannot be listed is taken for an empty one', CODE,
     'os.walk(top, onerror=cannot_be_listed)', 'os.walk(top)', FOLDERS),
    ('a folder that cannot be asked about is taken for none (B1)', CODE,
     '        os.lstat(top)\n    except FileNotFoundError:', '        os.lstat(top)\n    except OSError:', FOLDERS),
    ('a link in a folder is passed over (B2)', CODE,
     'if os.path.islink(path) or os.path.isjunction(path):', 'if False:', FOLDERS),
    ('only a link is seen, not a junction (B2)', CODE,
     'if os.path.islink(path) or os.path.isjunction(path):', 'if os.path.islink(path):', FOLDERS),
    ('a walk does not ask whether its own start is a link (B2, the recheck)', CODE,
     '    refuse_link(top)\n', '', FOLDERS),
    ('only the folders themselves are looked at, not those in them (B2, the recheck)', I + 'receiver.py',
     "for relative in ('src', *parts.GIVEN_FOLDERS):", 'for relative in ():', FOLDERS),
    ('a folder of a tree that cannot be looked at is taken for none (B2, the recheck)', S + 'tree_lock.py',
     '    except FileNotFoundError:\n        return folder\n', '    except OSError:\n        return folder\n', FOLDERS),
    ('the job gives an engine that cannot be read as a fault of its own (B1)', 'src/research/research_job.py',
     'except (Unreachable, OSError) as fault:', 'except Unreachable as fault:', FOLDERS),
    ('so does the approval (B1)', D + 'dev_tools.py',
     '    except OSError as fault:\n        say(f\'NOT FLAGGED', '    except KeyError as fault:\n        say(f\'NOT FLAGGED', FOLDERS),
    ('and a release\'s own check (B1)', I + 'release_check.py',
     '                status = os.lstat(path)\n            except OSError',
     '                status = os.lstat(path)\n            except KeyError', FOLDERS),
    ('an install does not look where the folders really are (B2)', I + 'receiver.py',
     '    check_replaced_folders(target.folder)\n', '', FOLDERS),
    ('nor a copy of software (B2)', I + 'copying.py',
     '        receiver.check_replaced_folders(target.folder)\n', '        pass\n', FOLDERS),
    ('a file named infrastructure is not seen to be in the way (B2)', I + 'receiver.py',
     "REPLACED_FOLDERS = ('src', parts.HOME, ", "REPLACED_FOLDERS = ('src', ", FOLDERS),
    ('nor src itself (B2)', I + 'receiver.py',
     "REPLACED_FOLDERS = ('src', parts.HOME, ", "REPLACED_FOLDERS = (parts.HOME, ", FOLDERS),
    ('the plan of a copy does not name the two folders (B4)', I + 'copying.py',
     "infrastructure\\\\shared, '\n                     'infrastructure\\\\backup, the root files",
     "'\n                     'the root files", FOLDERS),
    ('nor say that an old backup takes them away (B4)', I + 'copying.py',
     'if parts.missing_folders(staged) and parts.folder_files(target.folder):', 'if False:', FOLDERS),
    ('the test reads the owner\'s own files in DB (B3)', 'tests/test_research_infrastructure_folders.py',
     "for name in listed.files]", "for name in code_identity.files_of_folder(dev / 'DB')]", FOLDERS),
    ('the folders above the tree are judged too', CODE,
     "                  if not name.endswith(CACHE_ENDINGS)]", "                  if CACHE_FOLDER not in Path(current).parts]", FOLDERS),
    ('Python\'s caches are counted', CODE,
     '        folders[:] = [name for name in folders if name != CACHE_FOLDER]\n'
     '        found += [(Path(current) / name).relative_to(folder).as_posix() for name in names\n'
     '                  if not name.endswith(CACHE_ENDINGS)]',
     '        found += [(Path(current) / name).relative_to(folder).as_posix() for name in names]', FOLDERS),
    ('a release\'s check does not list the two folders', I + 'layout.py',
     "            'infrastructure_folders': parts.folder_files(tree_root),\n", '', FOLDERS),
    ('an install leaves a file they no longer have', I + 'planner.py', ' + parts.folder_files(target))', ')', FOLDERS),
    ('a copy brings src alone', I + 'copying.py', "for folder in ('src', *parts.GIVEN_FOLDERS):", "for folder in ('src',):", FOLDERS),
    ('a copy leaves the empty folder', I + 'copying.py', '        home.rmdir()\n', '        pass\n', FOLDERS),
    ('a copy takes away what lies beside the two', I + 'copying.py',
     'if home.is_dir() and not any(home.iterdir()):       # left empty by such a backup\n        home.rmdir()',
     'if home.is_dir() and not parts.folder_files(target):\n        shutil.rmtree(home)', FOLDERS),
    ('the plan of an install does not say that DB programs may not start', I + 'db_delivery.py',
     'delivery.notes + tuple(lines) + kept_programs(delivery, db_folder) + tuple(details)',
     'delivery.notes + tuple(lines) + tuple(details)', FOLDERS),
    ('nor that of a copy', I + 'db_delivery.py',
     'lines=delivery.notes + kept_programs(delivery, db_folder), box', 'lines=delivery.notes, box', FOLDERS),
    ('it says so where the tree has no DB', I + 'db_delivery.py',
     " or not (db_folder / 'system' / 'db_build.py').is_file():", ':', FOLDERS),
    ('a module that scores needs infrastructure', 'src/research/scoring.py', 'from research',
     'from infrastructure.shared import parts\nfrom research', FOLDERS),
    ('a file lies directly in infrastructure', 'infrastructure/__init__.py', None, '', FOLDERS),
    ('a module of one user lies in shared', S + 'lonely.py', None, 'VALUE = 1\n', FOLDERS),
    ('a module is called by its short name', 'DB/system/short_name.py', None, 'import shared.settings\n', FOLDERS),
    ('the installer is called by its long name', D + 'long_name.py', None, 'from infrastructure.installer import layout\n', FOLDERS),
    ('? stands for any run', S + 'name_patterns.py', "'?': '.'", "'?': '.*'", EXCLUDE),
    ('* does not stand for a line end', S + 'name_patterns.py', 're.IGNORECASE | re.DOTALL', 're.IGNORECASE', EXCLUDE),
    ('capitals count', S + 'name_patterns.py', 're.IGNORECASE | re.DOTALL', 're.DOTALL', EXCLUDE),
    ('a build goes by a record of no files', 'DB/system/db_software.py', "    if not project['files']:", '    if False:', BUILD),
    ('a build goes on with a record that cannot be read', 'DB/system/db_software.py',
     "        raise SoftwareRefused(f'{path}: the record of installed database software cannot be read ({damaged}). {REMEDY}')",
     '        return None', BUILD),
    ('a remark of the study E_68\'s program is changed', 'src/reporting/studies/E_068/study_e68.py', 'Which part', 'Which  part', 'study_E_068'),
    ('the study E_68 looks for its law in the tree before its own folder', 'src/reporting/studies/E_068/study_e68.py',
     "(STUDY_FOLDER, TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT)",
     "(TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT, STUDY_FOLDER)", 'study_E_068'),
)


def tests_notice(test: str) -> str:
    """The names of the tests of a file that fail now, for example 'test_a, test_b'; '' if none does."""
    done = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-p', f'test_research_{test}.py'], cwd=ROOT,
                          capture_output=True, env={**os.environ, 'PYTHONPATH': os.pathsep.join(('src', 'src/methods', 'tests')),
                                                    'OMP_NUM_THREADS': '1'})
    failing = re.findall(rb'^(?:FAIL|ERROR): (\w+)', done.stderr, re.MULTILINE)
    if failing or not done.returncode:
        return ', '.join(dict.fromkeys(name.decode() for name in failing))
    return 'the file does not load'


if len(sys.argv) > 2:                               # only the faults planted in files whose names hold this word
    FAULTS = [fault for fault in FAULTS if sys.argv[2] in fault[1]]
noticed = 0
for test in dict.fromkeys(fault[4] for fault in FAULTS):
    assert not tests_notice(test), f'test_research_{test}.py must pass before anything is planted'
for words, name, old, new, test in FAULTS:
    path = ROOT / name
    good = path.read_bytes() if path.exists() else None
    if old is None:
        assert good is None, name
        path.write_bytes(new.replace('\n', '\r\n').encode())
    else:
        text = good.decode().replace('\r\n', '\n')
        assert old in text, (name, old)
        path.write_bytes(text.replace(old, new, 1).replace('\n', '\r\n').encode())
    try:
        found = tests_notice(test)
    finally:
        path.write_bytes(good) if good is not None else path.unlink()
    noticed += bool(found)
    print(f'{"noticed    " if found else "NOT NOTICED"}  {words}' + (f'\n               by {found}' if found else ''), flush=True)
print(f'{noticed} of {len(FAULTS)} planted faults noticed')
