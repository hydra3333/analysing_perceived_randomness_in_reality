"""R-052 stage 4, slice 6: planted faults in the delivery of the database facility's files, each caught by a test.

What this file is for
    A test that passes proves little unless it would fail on a fault. This copies DEV's software and the tests into a
    temporary folder, plants one fault at a time in the installer's or DEV's code there, runs the delivery's tests,
    and says which test caught it. Nothing of the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6 (each rule has a test with a planted fault).
Which of the project's own modules it uses
    none directly: it runs tests/test_research_db_delivery.py on the copy.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B -u <this file> [words ...]
    (with words, only the faults whose own words or module hold one of them)
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
TEST = 'tests/test_research_db_delivery.py'
DELIVERY, RECEIVER, COPYING, CHECK = (f'installer/{name}.py' for name in ('db_delivery', 'receiver', 'copying',
                                                                         'release_check'))
PLANNER, RELEASE, TOOLS, LISTS = ('installer/planner.py', 'deploy/release_tools.py', 'deploy/dev_tools.py',
                                  'deploy/db_lists.py')
FAULTS = [
    # the approval
    ('ALL approves DB too', TOOLS, '        if DATABASE in names and', '        if (DATABASE in names or ALL_METHODS in names) and'),
    ('the flag is in its own fingerprint', DELIVERY, 'digests.items() if path != layout.DB_FLAG})', 'digests.items()})'),
    ("the project's list at fault is flagged all the same", TOOLS, '    return project.sound', '    return True'),
    ("the owner's list at fault is not said at the approval", TOOLS, 'if owner.sound else', 'if True else'),
    # the release
    ('an unapproved DB is sent', RELEASE, '{\'fingerprint\': fingerprint}) == method_flags.FLAGGED',
     '{\'fingerprint\': fingerprint}) != 0'),
    ('an unapproved DB is not said', RELEASE, 'said = [] if approved else', 'said = [] if True else'),
    ('a list at fault does not stop the release', RELEASE, 'refusals(dev) + list(database.faults)', 'refusals(dev)'),
    ("the owner's faults are passed over", RELEASE, 'in project.faults + owner.faults]', 'in project.faults]'),
    ("the project's faults are passed over", RELEASE, 'in project.faults + owner.faults]', 'in owner.faults]'),
    ('the DB files are listed and not put in', RELEASE,
     "    members.update({f'{layout.TREE_FOLDER}/{path}': dev / path for path in db_delivery.release_files(database.part)})\n",
     ''),
    ('a changed DB file passes the release\'s check', DELIVERY, 'if sha256_of_file(folder / path) != digest:', 'if False:'),
    ('the set\'s fingerprint is not checked', DELIVERY, "    if fingerprint != part[PROJECT]['fingerprint']:", '    if False:'),
    ('the approval is not checked in the release', DELIVERY, 'return None if state == method_flags.FLAGGED else',
     'return None if True else'),
    ('the form of the DB part is not checked', CHECK, '    if problem:\n        problems.append', '    if False:\n        problems.append'),
    ('the DB files are not expected in the release', CHECK,
     "    names |= {f'{layout.TREE_FOLDER}/{name}' for name in db_delivery.release_files(document['database'])}\n", ''),
    ("the two sets may name one path", DELIVERY, "files_problem(owner['files'], project['files'])", "files_problem(owner['files'])"),
    # the plan
    ('a file no record names is not replaced', DELIVERY, "        writes.append(path)\n",
     "        if there and before is None:\n            continue\n        writes.append(path)\n"),
    ('an unnamed file is replaced without a mark', DELIVERY, "does not name the file there)' if before is None",
     "does not name the file there)' if False"),
    ('a local edit is replaced without a mark', DELIVERY, "since it was installed)' if now != installed", "since it was installed)' if False"),
    ('what is already there is written again', DELIVERY, '        if now == digest:', '        if False:'),
    ('absence is read as removal', DELIVERY, '    if delivery.project is None or not before:\n        return removals, lines',
     '    if not before:\n        return removals, lines'),
    ("a file the project no longer supplies stays", DELIVERY, '            removals.append(path)\n', ''),
    ('a path that passed to him is removed', DELIVERY, '    kept = keys | {key_of', '    kept = set() | {key_of'),
    ('a skipped path is removed', DELIVERY, '{key_of(path) for path in delivery.skipped}', 'set()'),
    # the answers to the review of slice 6 (S6-1 to S6-3)
    ('a file that differs goes on a doubtful record\'s word', DELIVERY, '    whole = fingerprint_of(before) == section[\'fingerprint\']',
     '    whole = True'),
    ('a doubtful record removes nothing at all', DELIVERY, 'and not whole and now != before[path]:', 'and not whole:'),
    ('an edited file no longer supplied always stays', DELIVERY, 'and not whole and now != before[path]:', 'and now != before[path]:'),
    ('a name given twice in the record is taken', DELIVERY, ', object_pairs_hook=each_name_once)', ')'),
    ('only the very same path passes to him', DELIVERY,
     "    return one == other or one.startswith(other + '/') or other.startswith(one + '/')", '    return one == other'),
    ('a file is not seen to need a folder where one was named', DELIVERY, "one.startswith(other + '/') or ", ''),
    ('a folder named is not seen where a file arrives', DELIVERY, " or other.startswith(one + '/')", ''),
    ('a record that would not read back is written', DELIVERY, '    elif record_problem(wanted):', '    elif False:'),
    ('a path that gave way is not said', DELIVERY, 'for path in sorted(taken) if key_of(path) not in keys]', 'for path in ()]'),
    ('a set without its approval is of the form', DELIVERY, "    if layout.DB_FLAG not in project['files']:", '    if False:'),
    ('going back to an older DB is not said', DELIVERY, "if (layout.time_in_name(held) or '') > (layout.time_in_name(arrives) or held):",
     'if False:'),
    ('every install is said to go back', DELIVERY, "if (layout.time_in_name(held) or '') > (layout.time_in_name(arrives) or held):",
     'if held:'),
    ("the project's list need not cover itself or its flag", LISTS, '    if not mine:\n        faults +=', '    if False:\n        faults +='),
    ('a path stays in both sections', DELIVERY, "                                                        if path not in taken}}",
     '                                                        }}'),
    ('a release without the set drops the section', DELIVERY, '    if delivery.project is None and record and record[PROJECT]:', '    if False:'),
    ('a broken set is not said', DELIVERY, "until it is put right by {REMEDY}.',) if taken else ())", "until it is put right by {REMEDY}.',) if False else ())"),
    ('a change of owner is not said', DELIVERY, '        if before not in (None, whose):', '        if False:'),
    ('a change of the names alone is no work', DELIVERY, 'return bool(self.writes or self.removals or self.record_changes)',
     'return bool(self.writes or self.removals)'),
    ('a name no longer sent is not said', DELIVERY, "for path in sorted(dropped)]", 'for path in ()]'),
    ('a damaged record is left as it is', DELIVERY, 'wanted != record or (damaged is not None and wanted is not None)', 'wanted != record and damaged is None'),
    ('an ordinary release leaves a record', DELIVERY, 'if record is None and damaged is None and not arriving:', 'if False:'),
    ('a folder in a file\'s way is not seen', DELIVERY, '        if deep == len(parts) and folder:', '        if False:'),
    ('a link on the way is followed', DELIVERY, 'if deep < len(parts) and (link or not folder):', 'if deep < len(parts) and not link and not folder:'),
    ('a file where a folder must be is not seen', DELIVERY, 'if deep < len(parts) and (link or not folder):', 'if deep < len(parts) and link:'),
    ('a plan with a problem is carried out', RECEIVER, '    if plan.problems:', '    if False:'),
    ("the DB plan is not looked at again under the lock", RECEIVER, '                or now.plan.database != shown.plan.database):', '                or False):'),
    ('the DB plan is not shown', PLANNER, ' + list(plan.database.lines) + list(plan.database.box)', ''),
    ('a DB change needs no backup', PLANNER, 'return self.software or self.database.anything', 'return self.software'),
    # carrying it out
    ('the DB files are not put in place', PLANNER, '    db_delivery.apply_plan(plan.database, target)\n', ''),
    ('the DB files are not verified', DELIVERY, "             if what_lies_at(db_folder, path)[1] != digest]", '             if False]'),
    ('the record is written before the files are verified', RECEIVER, '    if wrong:\n        raise Failed(f\'after the change', '    if False:\n        raise Failed(f\'after the change'),
    ('the record is not written', RECEIVER, '        db_delivery.write_record(target, plan.record)', '        pass'),
    ('a fixed temporary name is used', DELIVERY,
     "    handle, unfinished = tempfile.mkstemp(prefix=target.name + '.', suffix=UNFINISHED_SUFFIX, dir=target.parent)\n",
     "    unfinished = f'{target}{UNFINISHED_SUFFIX}'\n    handle = os.open(unfinished, os.O_CREAT | os.O_WRONLY | os.O_TRUNC)\n"),
    ('a failed write leaves its temporary file', DELIVERY, '        os.unlink(unfinished)\n', ''),
    # the record
    ('a path that climbs out is accepted', DELIVERY, "        if part == '..':", "        if part == '...':"),
    ('a database may be named', DELIVERY, "if path.lower().endswith(DATABASE_ENDINGS) else None", 'if False else None'),
    ('names are compared with regard to case', DELIVERY, '    return path.lower()\n', '    return path\n'),
    ('a path may be in both sections of a record', DELIVERY,
     "if record[PROJECT] is not None and files_problem(record[PROJECT]['files'], record[OWNER]['files']):", 'if False:'),
    ('a file may be a folder of another', DELIVERY, 'if folders & set(keys) else None', 'if False else None'),
    ('a section is not looked at', DELIVERY, '        if problem:\n            return f\'its section', '        if False:\n            return f\'its section'),
    # a copy
    ('a changed project set is carried', DELIVERY, "                 if digest != project['files'][path]]", '                 if digest is None]'),
    ('a project set with a file missing is carried', DELIVERY, "                 if digest != project['files'][path]]", '                 if digest is not None and digest != project[\'files\'][path]]'),
    ('an incomplete project set is carried', DELIVERY, "        if fingerprint_of(project['files']) != project['fingerprint']:", '        if False:'),
    ('one file missing holds back all of his', DELIVERY, "    there = {path: digest for path, digest in his.items() if digest is not None}",
     '    there = {} if skipped else his'),
    ('a skipped file is still named', DELIVERY, "    there = {path: digest for path, digest in his.items() if digest is not None}",
     "    there = {path: digest or record[OWNER]['files'][path] for path, digest in his.items()}"),
    ('a skipped file is not said', DELIVERY, '    if skipped:\n        unlike.append', '    if False:\n        unlike.append'),
    ("the release's digest is written against edited bytes", DELIVERY, "'copied_from_backup': zip_name, 'files': there}", "'copied_from_backup': zip_name, 'files': {path: record[OWNER]['files'][path] for path in there}}"),
    ("the backup's name is not in his section", DELIVERY, "{**record[OWNER], 'copied_from_backup': zip_name, 'files'", "{**record[OWNER], 'files'"),
    ("the backup's name is not in the project's section", DELIVERY, "            project = {**project, 'copied_from_backup': zip_name}", '            pass'),
    ('an edited file is not said', DELIVERY, "if there[path] != record[OWNER]['files'][path])),", 'if False)),'),
    ('everything else is said to be copied when the set was left out', DELIVERY, ' and not delivery.withheld:\n        said', ':\n        said'),
    ('a damaged record of the backup is taken for none', DELIVERY, '    if why:\n        return Delivery', '    if False:\n        return Delivery'),
    ('a backup without a record says nothing of a tree that has DB software', DELIVERY, "if held else ())", 'if False else ())'),
    ('the box is not said at the end of a copy', COPYING, '    for line in now.database.lines + now.database.box:', '    for line in ():'),
    ('a copy of data brings DB', COPYING, '    database = db_delivery.DatabasePlan()\n    if scope in (SOFTWARE, BOTH):', '    database = db_delivery.DatabasePlan()\n    if True:'),
    ('an older DB needs no word before the hand-over', COPYING, "            lines += check_older_database(db_delivery.delivery_of_backup(staged, Path(zip_path).name), target, older)\n", ''),
    ('an older DB needs no word', COPYING, "    if delivery.project is None or not (record or {}).get(db_delivery.PROJECT):", '    if True:'),
    ('the DB files of a copy are not put in place', COPYING, '            db_delivery.apply_plan(now.database, target.folder)\n', ''),
    ('the record of a copy is not written', COPYING, '            receiver.finish_database(now.database, target.folder)\n', ''),
    ('the plan of a copy is not compared under the lock', COPYING, '        if now != shown:', '        if now.target != shown.target:'),
]


def run_tests(tree: Path) -> tuple:
    """Run the delivery's tests in the copy. Returns (exit code, the names of the tests that failed, the last line)."""
    run = subprocess.run([sys.executable, '-B', '-m', 'unittest', TEST], cwd=tree, capture_output=True, encoding='utf-8',
                         errors='replace', env=PATHS)
    failed = sorted(set(re.findall(r'^(?:FAIL|ERROR): (test_\w+)', run.stderr, re.MULTILINE)))
    return run.returncode, failed, run.stderr.strip().splitlines()[-1]


def main() -> int:
    """Plant each fault and print whether the tests caught it. Returns 0 if every one was caught, else 1."""
    only, results = sys.argv[1:] or [''], []
    with tempfile.TemporaryDirectory() as folder:
        tree = Path(folder)
        shutil.copytree(DEV, tree / 'tree', ignore=shutil.ignore_patterns('__pycache__', '.venv', 'results', 'source_data',
                                                                           'records', 'transitory_data', '*.sqlite'))
        tree = tree / 'tree'
        code, _, last = run_tests(tree)
        print(f'  the copy as it is: {last}')
        if code != 0:
            print('PLANTED FAULTS - END - STOP: the tests do not pass before any fault is planted')
            return 1
        for words, module, old, new in [fault for fault in FAULTS if any(word in fault[0] + fault[1] for word in only)]:
            path = tree / module
            kept = path.read_bytes()
            text = kept.decode('utf-8').replace('\r\n', '\n')
            if text.count(old) != 1:
                print(f'  NOT PLANTED  {words}: the words to change are in the module {text.count(old)} times')
                results.append(False)
                continue
            path.write_bytes(text.replace(old, new).replace('\n', '\r\n').encode('utf-8'))
            code, failed, _ = run_tests(tree)
            path.write_bytes(kept)
            results.append(code != 0 and bool(failed))
            print(f'  {"caught" if results[-1] else "NOT CAUGHT"}  {words}')
            for test in failed:
                print(f'              by {test}'[:120])
    print(f'PLANTED FAULTS - END - {sum(results)} of {len(results)} caught'
          + ('' if all(results) else '; NOT every fault was caught'))
    return 0 if all(results) else 1


# The folders the tests import from, inside the copy.
PATHS = {'PYTHONPATH': 'src:src/methods:tests:deploy:DB/system:.', 'PATH': '/usr/bin:/bin'}

if __name__ == '__main__':
    sys.exit(main())
