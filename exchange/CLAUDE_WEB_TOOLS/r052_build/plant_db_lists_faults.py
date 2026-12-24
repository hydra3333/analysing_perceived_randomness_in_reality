"""R-052 stage 4, slice 1: plant faults in the reader of the two lists and show that its tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies deploy/db_lists.py to a
    temporary folder, changes one rule of it at a time, runs tests/test_research_db_lists.py against the changed
    copy, and prints whether the tests failed, as they must. The reader in the repository is never changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md, section 3.2.
Which of the project's own modules it uses
    none: it runs the test module as a separate program.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B <this file>
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
READER = DEV / 'deploy' / 'db_lists.py'
TEST = 'tests/test_research_db_lists.py'
# Each planted fault: what rule it breaks, the reader's own words, and what they are changed to.
FAULTS = [
    ('a folder that cannot be listed is left out without a word', 'os.walk(place, onerror=_fail)', 'os.walk(place)'),
    ('a file that cannot be looked at is passed over', '    except OSError as fault:\n        return None, (f\'not every',
     '    except ZeroDivisionError as fault:\n        return None, (f\'not every'),
    ("a list that cannot be looked at is read as absent", '    except FileNotFoundError:\n        if mine:',
     '    except OSError:\n        if mine:'),
    ("a folder in a list's place is read as a list", '    if file_form.is_link(place) or not stat.S_ISREG(kind):',
     '    if file_form.is_link(place):'),
    ("a link in a list's place is followed", '        kind = os.lstat(place).st_mode\n    except FileNotFoundError:\n'
     '        if mine:\n            return Reading(list_name, False, (), (), ())\n'
     "        return Reading(list_name, False, (), (), (_fault(list_name, None, None, f'the list is not in {db_folder}'),))\n"
     "    except OSError as fault:\n"
     "        return Reading(list_name, True, (), (), (_fault(list_name, None, None, f'it cannot be looked at ({fault})'),))\n"
     '    if file_form.is_link(place) or not stat.S_ISREG(kind):',
     '        kind = os.stat(place).st_mode\n    except OSError:\n        return Reading(list_name, False, (), (), ())\n'
     '    if not stat.S_ISREG(kind):'),
    ('a database under a listed folder is carried',
     '    return name.lower().endswith(DATABASE_ENDINGS + CACHE_ENDINGS + UNFINISHED_ENDINGS)',
     '    return False'),
    ('an entry may climb out of the DB folder',
     "        if part == '..':",
     "        if part == '..never':"),
    ('a wildcard is allowed',
     "    if '*' in path or '?' in path:",
     '    if False:'),
    ('an absolute path is allowed',
     "    if path.startswith('/') or (len(path) > 1 and path[1] == ':'):",
     '    if False:'),
    ("the owner's list overlapping the project's is not noticed",
     '    return inner_path == outer_path or (outer.kind == FOLDER and inner_path.startswith(out'
      "er_path + '/'))",
     '    return False'),
    ("an overlap with a folder of the project's is not noticed",
     '    return inner_path == outer_path or (outer.kind == FOLDER and inner_path.startswith(out'
      "er_path + '/'))",
     '    return inner_path == outer_path'),
    ("the project's list absent is read as a selection of none",
     '        if mine:\n'
      '            return Reading',
     '        if True:\n'
      '            return Reading'),
    ('an entry again in another case is accepted',
     '        if path.lower() in seen:',
     '        if False:'),
    ('an entry through a link is followed',
     '    if file_form.is_link(db_folder):\n'
      "        return ''\n",
     '    return None\n'),
    ('a link inside a listed folder is followed',
     '            if file_form.is_link(Path(current) / name):',
     '            if False:'),
    ('a list at fault still resolves its sound entries',
     '    if faults:\n'
      '        return Reading(list_name, True, tuple(entries), (), tuple(faults))',
     '    if False:\n'
      '        return None'),
    ("the project's list may begin with the signature",
     '(text.startswith(SIGNATURE) and not mine)',
     '(text.startswith(SIGNATURE) and False)'),
    ('a named file that is not there is accepted',
     '        if not place.is_file():\n'
      "            return None, 'no such file is in the DB folder'",
     '        if False:\n'
      "            return None, ''"),
    ('a named folder that is not there is accepted',
     '    if not place.is_dir():\n'
      "        return None, 'no such folder is in the DB folder'",
     '    if not place.is_dir():\n'
      '        return [], None'),
    ('a line under no section is taken as a file',
     '        if kind is None:\n'
      "            faults.append(_fault(list_name, line_number, written, f'it stands",
     '        if kind is None:\n'
      '            kind = FILE\n'
      '        if False:\n'
      "            faults.append(_fault(list_name, line_number, written, f'it stands"),
    ('the list need not name itself', "ALWAYS_THE_PROJECTS = (PROJECT_LIST, ", 'ALWAYS_THE_PROJECTS = ('),
    ('the list need not cover the flag', ", 'system/I_AM_INSTALLABLE')", ',)'),
    ("the owner's list must cover them too", '    if not mine:\n        faults +=', '    if True:\n        faults +='),
    ('two names that differ in case are one file', '            elif not os.path.samefile(db_folder / other, db_folder / path):',
     '            elif False:'),
    ('a file named twice is in the set twice', 'files += [] if path in files else [path]', 'files += [path]'),
    ('a fault does not say what to do',
     "    return f'{where}: {why}. {WHAT_TO_DO}'",
     "    return f'{where}: {why}.'"),
]


def main() -> int:
    """Plant each fault and print whether the tests caught it. Returns 0 if every one was caught, else 1."""
    source = READER.read_bytes().decode('utf-8').replace('\r\n', '\n')
    results = []
    for words, old, new in FAULTS:
        if source.count(old) != 1:
            print(f'  NOT PLANTED  {words}: the words to change are not in the reader exactly once')
            results.append(False)
            continue
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / 'db_lists.py').write_bytes(source.replace(old, new).replace('\n', '\r\n').encode('utf-8'))
            environment = dict(os.environ, PYTHONPATH=os.pathsep.join([folder, 'deploy']))
            run = subprocess.run([sys.executable, '-B', '-m', 'unittest', TEST], cwd=DEV, env=environment,
                                 capture_output=True, text=True)
        caught = run.returncode != 0 and ('FAILED' in run.stderr)
        results.append(caught)
        print(f'  {"caught" if caught else "NOT CAUGHT"}  {words}')
    clean = subprocess.run([sys.executable, '-B', '-m', 'unittest', TEST], cwd=DEV, capture_output=True, text=True,
                           env=dict(os.environ, PYTHONPATH='deploy'))
    last = clean.stderr.strip().splitlines()[-1]
    print(f'  the reader as it is: {last} ({clean.stderr.strip().splitlines()[-3]})')
    passed = all(results) and last == 'OK'
    print('PLANTED FAULTS - END - ' + ('every fault caught' if passed else 'NOT every fault caught'))
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())
