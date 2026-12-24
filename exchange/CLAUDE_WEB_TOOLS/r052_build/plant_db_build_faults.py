"""R-052 stage 4, slice 3: plant faults in the build of a database (the software of a tree, whether it fits, the
writer, and the command), and show that their tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read
    (DEV's src, deploy, DB and the test files) to a temporary folder, changes one rule of one of the four modules
    there at a time, runs tests/test_research_db_build.py in the copy, and prints whether the tests failed, as they
    must, and which of them did. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of the Model and Loader design v0.8, sections
    4.5 and 7.1 to 7.3, and of the Delivery design v0.8, sections 4 and 7 (RAT-193).
Which of the project's own modules it uses
    none: it runs the test module as a separate program.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B <this file>
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
TESTS = ('tests/test_research_db_build.py', 'tests/test_research_db_definitions.py', 'tests/research_fixtures.py')
BUILD, WRITER, SOFTWARE, FIT = (f'DB/system/db_{name}.py' for name in ('build', 'writer', 'software', 'fit'))
# Each planted fault: what it breaks, the module, the module's own words (written once in it), what they become.
FAULTS = [
    ("a file another made at the last moment is cleaned up as this build's own", 'DB/system/db_build.py',
     "            try:\n                db_writer.claim(wanted)\n",
     "            working = wanted\n            try:\n                db_writer.claim(wanted)\n"),
    ("a bad file's neighbours go with it", 'DB/system/db_build.py',
     '                examined[draw, kind] = (False, None, fault)\n                continue',
     '                examined[draw, kind] = (False, None, fault)\n                break'),
    ('a build writes over a file under its working name',
     WRITER,
     "    with open(path, 'xb'):",
     "    with open(path, 'wb'):"),
    ("double-quoted strings are accepted in the project's SQL",
     WRITER,
     '        database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)\n',
     ''),
    ('the journal is left on while loading',
     WRITER,
     "        database.execute('PRAGMA journal_mode = OFF')\n",
     ''),
    ('a field the table lacks is dropped silently',
     WRITER,
     '        if not known.issuperset(row):',
     '        if False:'),
    ('a row SQLite refuses is passed over',
     WRITER,
     '        raise BuildFailed(f\'{table}: SQLite refused a row: "{fault}".\') from None',
     '        return 0'),
    ("a view's field is given the type SQLite reports for it (none)",
     WRITER,
     "                'dic_type': entry.view_type if entry.origin == db_dictionary.VIEW_ORIGIN else kind_of_value"
     ',',
     "                'dic_type': kind_of_value or 'TEXT',"),
    ('nothing to say is stored as empty text',
     WRITER,
     "'dic_meaning': entry.meaning, 'dic_unit': entry.unit or None,",
     "'dic_meaning': entry.meaning, 'dic_unit': entry.unit,"),
    ('a field with no entry is passed over',
     WRITER,
     "                missing.append(f'{name}.{field}')\n",
     ''),
    ('a broken reference is not looked for',
     WRITER,
     '    if broken:',
     '    if False:'),
    ('a check that cannot be run is taken as passed',
     WRITER,
     '            found.append(f\'the check {check.name} could not be run: SQLite says "{fault}".\')\n',
     ''),
    ("a check's rows at fault are not a finding",
     WRITER,
     '        if finding.rows:',
     '        if False:'),
    ("the closed file's build row is not confirmed",
     WRITER,
     '        if mark != APPLICATION_ID or held != version or builds != [(stamp, version)]:',
     '        if mark != APPLICATION_ID or held != version:'),
    ("the closed file's version is not confirmed",
     WRITER,
     '        if mark != APPLICATION_ID or held != version or builds != [(stamp, version)]:',
     '        if mark != APPLICATION_ID or builds != [(stamp, version)]:'),
    ('the closed file is not checked by SQLite again',
     WRITER,
     '        found = sqlite_findings(database)\n        mark = database',
     '        found = []\n        mark = database'),
    ('a database is named over one that is there',
     WRITER,
     '        os.link(working, final)\n        os.unlink(working)',
     '        os.replace(working, final)'),
    ('the approval flag is part of its own fingerprint',
     SOFTWARE,
     '    files = tuple(path for path in reading.files if path != FLAG)',
     '    files = tuple(reading.files)'),
    ("DEV's list at fault is read as far as it goes",
     SOFTWARE,
     '    if not reading.sound:',
     '    if False:'),
    ("an installed file's bytes are not compared",
     SOFTWARE,
     '        elif sha256_of(place) != digest:',
     '        elif False:'),
    ('an installed file that is missing is passed over',
     SOFTWARE,
     '        if not place.is_file():',
     '        if False:'),
    ("the record's own fingerprint is not held against its files",
     SOFTWARE,
     "    if fingerprint_of(counted) != project['fingerprint']:",
     '    if False:'),
    ('a record with no project set is taken for an empty one',
     SOFTWARE,
     '        if project is None:',
     "        if project is None:\n            return {'files': {}, 'fingerprint': fingerprint_of({}), 'release':"
     " {'name': ''}}\n        if False:"),
    ("a QA tree builds with DEV's working files",
     SOFTWARE,
     "    return in_dev(tree_root, tools_root) if role == 'DEV' else installed(tree_root)",
     '    return in_dev(tree_root, tools_root)'),
    ('a field the definition lacks is not a misfit',
     FIT,
     '            if lacking:',
     '            if False:'),
    ('a field no longer given is not a misfit',
     FIT,
     '            if extra:',
     '            if False:'),
    ('a field of another type is not a misfit',
     FIT,
     '            if other:',
     '            if False:'),
    ('a reviewed function that fails is taken to fit',
     FIT,
     "        except Exception as fault:\n            found.append(f'{game_id}: the reviewed code for {name} fail"
     'ed',
     "        except Exception as fault:\n            str(f'{game_id}: the reviewed code for {name} failed"),
    ('a reviewed answer that differs is taken to fit',
     FIT,
     'for what, answer, known in trials_of() if answer != known]',
     'for what, answer, known in trials_of() if False]'),
    ('the build goes on when the software does not fit',
     BUILD,
     '    if found:\n        raise Failed([(NO_FIT, words) for words in found])',
     '    if False:\n        raise Failed([(NO_FIT, words) for words in found])'),
    ('a game that is not accepted is built',
     BUILD,
     '        if not acceptance.accepted:',
     '        if False:'),
    ("the checks' findings do not fail the build",
     BUILD,
     '    if found:\n        raise Failed([(CHECK_FAILED, words) for words in found])',
     '    if False:\n        raise Failed([(CHECK_FAILED, words) for words in found])'),
    ('the working file of a failed build is left behind',
     BUILD,
     '        if working is not None and os.path.lexists(working):\n            os.unlink(working)',
     '        pass'),
    ('a failed build leaves no report',
     BUILD,
     '    return Outcome(game_id, False, stamp, None, write_report(path, lines), lines)',
     '    return Outcome(game_id, False, stamp, None, None, lines)'),
    ('a failure is reported as built',
     BUILD,
     '    done = all(outcome.built for outcome in outcomes)',
     '    done = True'),
    ('a report is written over one of the same name',
     BUILD,
     "        with open(path, 'xb') as file:",
     "        with open(path, 'wb') as file:"),
    ('the report is written with bare line feeds',
     BUILD,
     "            file.write(text_bytes('\\n'.join(lines) + '\\n'))",
     "            file.write(('\\n'.join(lines) + '\\n').encode('utf-8'))"),
    ("the Python running is not checked to be the tree's own",
     BUILD,
     '    if os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(settings.venv_di'
     'r)):',
     '    if False:'),
    ("a build runs without the tree's lock",
     BUILD,
     '        with tree_lock(settings.tree_root, LOCK_PURPOSE, when):',
     '        if True:'),
    ("a QA's installed software is not checked",
     BUILD,
     "        if settings.role != 'DEV':",
     '        if False:'),
    ("the job's free text is stored as the report-only note",
     BUILD,
     "           'bld_report_only_failure': (REPORT_ONLY_NOTE if any(text.startswith('Set aside') for text\n     "
     '                                                          in acceptance.shown) else None)}',
     "           'bld_report_only_failure': ' '.join(acceptance.shown) or None}"),
    ("the database software's release is not recorded",
     BUILD,
     "'bld_database_release': software.release,",
     "'bld_database_release': None,"),
    ("the tree's release is not recorded",
     BUILD,
     "    release = (None if settings.role == 'DEV'",
     '    release = (None if True'),
    ("the build row's stamp is not the one in the file's name",
     BUILD,
     "'bld_loader_version': LOADER_VERSION, 'bld_stamp': stamp,",
     "'bld_loader_version': LOADER_VERSION, 'bld_stamp': stamp[:-3] + '000',"),
    ('the job log is not listed among the files read',
     BUILD,
     '                                      (log_path, JOB_LOG_FILE, log_bytes))]',
     '                                      )]'),
    ("a report's lines are not wrapped",
     BUILD,
     '    return wrapped(lines)\n\n\ndef failure_lines',
     '    return lines\n\n\ndef failure_lines'),
    ('Ctrl+C leaves a traceback and no plain word',
     BUILD,
     '    except KeyboardInterrupt:',
     '    except ZeroDivisionError:'),
    ('a word that is no game is taken for BOTH',
     BUILD,
     '    if len(words) == 1 and words[0] in GAMES + (BOTH,):',
     '    if len(words) == 1:'),
    ('E not known is not said',
     BUILD,
     "                          if row.get('var_established_drw_number') is None]",
     '                          if False]'),
]


def run_tests(tree: Path) -> tuple:
    """Run the test module in the copy. Returns (exit code, the names of the tests that failed, the last line)."""
    run = subprocess.run([sys.executable, '-B', '-m', 'unittest', TESTS[0]], cwd=tree, capture_output=True,
                         encoding='utf-8', errors='replace')
    failed = sorted(set(re.findall(r'^(?:FAIL|ERROR): (test_\w+)', run.stderr, re.MULTILINE)))
    return run.returncode, failed, run.stderr.strip().splitlines()[-1]


def main() -> int:
    """Plant each fault and print whether the tests caught it. Returns 0 if every one was caught, else 1."""
    results = []
    with tempfile.TemporaryDirectory() as folder:
        tree = Path(folder)
        for name in ('src', 'deploy', 'DB'):
            shutil.copytree(DEV / name, tree / name, ignore=shutil.ignore_patterns('__pycache__', '*.sqlite'))
        (tree / 'tests').mkdir()
        for name in TESTS:
            shutil.copy2(DEV / name, tree / name)
        code, failed, last = run_tests(tree)
        print(f'  the copy as it is: {last}')
        if code != 0:
            print('PLANTED FAULTS - END - STOP: the tests do not pass before any fault is planted')
            return 1
        only = sys.argv[1:] or ['']     # with words, only the faults whose own words hold one of them
        for words, module, old, new in [fault for fault in FAULTS if any(word in fault[0] for word in only)]:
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


if __name__ == '__main__':
    sys.exit(main())
