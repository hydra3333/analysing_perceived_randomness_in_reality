"""R-052 stage 4, slice 5: plant faults in the tools that work in a results database, and show that their tests
catch each one: finding a database, how it stands against its tree, the connection and saving back, DB_QUERY,
DB_SAVE, DB_OPEN and DB_PYTHON.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read (DEV's
    src, deploy, DB and the test files) to a temporary folder, changes one rule of one module there at a time, runs
    that module's tests in the copy, and prints whether the tests failed, as they must, and which of them did.
    Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of the Delivery and Working design v0.8, section 4,
    and of the Model and Loader design v0.8, sections 7.4 and 8.
Which of the project's own modules it uses
    none: it runs each test module as a separate program.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B <this file> [a word of a module's name]
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
SYSTEM = 'DB/system/'
# Each module, and the test module that must catch a fault in it.
TESTS = {'db_find.py': 'tests/test_research_db_session.py', 'db_status.py': 'tests/test_research_db_session.py',
         'db_software.py': 'tests/test_research_db_session.py', 'db_writer.py': 'tests/test_research_db_session.py',
         'db_session.py': 'tests/test_research_db_session.py',
         'db_query.py': 'tests/test_research_db_query.py', 'db_save.py': 'tests/test_research_db_save.py',
         'db_open.py': 'tests/test_research_db_open.py', 'db_python.py': 'tests/test_research_db_open.py'}
# Each planted fault, by module: what it breaks, the module's own words (written once in it), and what they become.
FAULTS = {
    'db_find.py': [
        ('the latest is by the draw, not by the stamp',
         '        _, draw, path = candidates[-1]', '        _, draw, path = max(candidates, key=lambda item: item[1])'),
        ('a name that only begins as a built one is a candidate',
         'form = BUILT_FORM.fullmatch(path.name)', 'form = BUILT_FORM.match(path.name)'),
        ('a file of another game is a candidate', 'if form and form[1] == game_id and path.is_file():',
         'if form and path.is_file():'),
        ('a folder is a candidate', 'form[1] == game_id and path.is_file():', 'form[1] == game_id:'),
        ('files in subfolders are candidates', 'for path in Path(db_folder).iterdir():',
         "for path in Path(db_folder).rglob('*'):"),
        ('a database through a later draw is not said', 'if furthest > draw else None)', 'if False else None)'),
        ('a game with no database is passed over', '        if not candidates:\n            raise DatabaseRefused(',
         '        if not candidates and game_id == "POWERBALL":\n            raise DatabaseRefused('),
        ('the word is taken only in capitals', '    game_id = word.upper()', '    game_id = word'),
        ('a file in DB goes before one in his own folder',
         'path.name == word and not path.is_file() and (Path', 'path.name == word and (Path'),
        ('a file without the mark is taken', '        if mark != db_writer.APPLICATION_ID:', '        if False:'),
        ('a build row that is gone is not noticed', '    if len(rows) != 1:', '    if len(rows) > 1:'),
        ('a file whose inside says another game is taken',
         "    if found.game_id is not None and facts['bld_gam_id'] != found.game_id:", '    if False:'),
    ],
    'db_status.py': [
        ('a marker that differs is said to match', 'MATCHES if same else DIFFERS, None', 'MATCHES, None'),
        ('missing evidence is called a match',
         "found.append((name, NOT_CHECKED, f'the evidence in this tree cannot be read: {fault}'))",
         'found.append((name, MATCHES, None))'),
        ('a busy tree is compared all the same', ' if os.path.lexists(lock) else None', ' if False else None'),
        ('an inventory the database never held is said to differ',
         "        if name == 'report inventory' and facts", "        if name == 'no such thing' and facts"),
        ("the results' version is not compared", "('bld_rsv_version', 'bld_results_sha256'), results_now",
         "('bld_results_sha256',), lambda settings, facts: results_now(settings, facts)[1]"),
        ('the reason for "not checked" is not said', "(f' ({why})' if why else '')", "''"),
        ('the later draw is not said at the opening', 'lines + ([found.later] if found.later else [])', 'lines'),
        ("the build's own stamp is not said", '''f'  built {facts["bld_stamp"]} in''', "f'  built in"),
        ('the reporting part is compared with the engine', 'import reporting_fingerprint\n    return reporting_finger',
         'import infrastructure_fingerprint\n    return infrastructure_finger'),
    ],
    'db_software.py': [
        ("a QA's record is believed without looking at the files",
         '    return fingerprint_of({path: sha256_of(db_folder / path) for path in paths})',
         "    return read_record(tree_root)['fingerprint']"),
        ('a missing file of the installed set is passed over', '    if missing:\n', '    if missing and False:\n'),
    ],
    'db_session.py': [
        ('foreign keys are left off', "database.execute('PRAGMA foreign_keys = ON')",
         "database.execute('PRAGMA foreign_keys = OFF')"),
        ('recursive triggers are left off', "database.execute('PRAGMA recursive_triggers = ON')",
         "database.execute('PRAGMA recursive_triggers = OFF')"),
        ('a copy in memory has not the settings', '        switch_on(in_memory)\n', ''),
        ('opening makes a file that is not there', '"ro" if readonly else "rw"', '"ro" if readonly else "rwc"'),
        ('read-only is not asked of SQLite', '"ro" if readonly else "rw"', '"rw" if readonly else "rw"'),
        ('a read-only copy in memory can be changed', "            in_memory.execute('PRAGMA query_only = ON')",
         '            pass'),
        ('a database at the limit is refused', '    if size * whole > ram * share:', '    if size * whole >= ram * share:'),
        ('the limit is the whole of the RAM', '    if size * whole > ram * share:', '    if size > ram:'),
        ('RAM that cannot be read is no bar', "    if ram is None:\n        raise DatabaseRefused('this PC",
         "    if ram is None:\n        return ''\n        raise DatabaseRefused('this PC"),
        ('which figure of RAM was used is not said',
         "ram, words = usable_ram(), 'the RAM Windows reports as usable (it does not give the installed RAM)'",
         "ram, words = usable_ram(), 'the installed RAM'"),
        ('a changed original is replaced', '        if may_replace(database.signs, signs_of(original)):', '        if True:'),
        ('the change count is not looked at', "'count': int.from_bytes(header[CHANGE_COUNTER], 'big'),", "'count': 0,"),
        ('a companion file is not looked at', "f'{path}{ending}')]}", "f'{path}{ending}') and False]}"),
        ('WAL mode and a companion there from the start are passed over',
         "before == now and now['versions'] == ORDINARY and not now['companions'])", 'before == now)'),
        ('a copy of a WAL file is left in that mode', "        copy.execute('PRAGMA journal_mode = DELETE')",
         "        copy.execute('PRAGMA journal_mode')"),
        ('a copy that is not sound is put in place', '        if said != [db_writer.SOUND] or', '        if False and'),
        ('a save that is made is not noted before it is announced', '                database.saved = original       # said',
         '                pass       # said'),
        ("a new file's save is not noted before it is announced", '        database.saved = path\n    say(f', '    say(f'),
        ('a copy being saved has an ending that a release would take',
         "SAVING_NAME = 'DB_{game}_SAVING_{stamp}.sqlite'", "SAVING_NAME = 'DB_{game}_SAVING_{stamp}.saving'"),
        ("a new database is put beside another's companion file", '    if database and not db_writer.is_free(path):',
         '    if False:'),
        ('a working file is left behind',
         "            Path(f'{working}{ending}').unlink(missing_ok=True)", '            pass'),
        ('an original held open loses the work', "            except OSError as fault:            # held open",
         "            except ZeroDivisionError as fault:            # held open"),
        ('a second save of a session goes elsewhere', '        database.signs = signs_of(original)\n', ''),
        ('save_as writes over a file', '    refuse_name(path, database=True)\n    with sound_copy(database, path) as working:\n'
         '        db_writer.name_it(working, path)',
         '    with sound_copy(database, path) as working:\n        os.replace(working, path)'),
        ('uncommitted work is saved as if it were kept', '    if database.in_transaction:', '    if False:'),
        ('a read-only database is saved', '    if database.readonly:', '    if False:'),
        ('that the original was not replaced is not said',
         "f'  {original.name} was NOT replaced and is as it was: {why}.'", "''"),
        ('nothing is said at an opening', '            say(line)\n        if memory:', '            pass\n        if memory:'),
    ],
    'db_writer.py': [
        ("a companion of another's is no bar to a name", "for ending in ('',) + COMPANIONS)", "for ending in ('',))"),
        ("another's file is made one's own", "    with open(path, 'xb'):\n        pass", "    with open(path, 'wb'):\n        pass"),
    ],
    'db_query.py': [
        ('a transaction of its own is allowed',
         "REFUSED_ACTIONS = {sqlite3.SQLITE_TRANSACTION: 'begins, commits or rolls back a transaction',",
         'REFUSED_ACTIONS = {'),
        ('a savepoint is allowed', "                   sqlite3.SQLITE_SAVEPOINT: 'sets, releases or rolls back to a "
         "savepoint',\n", ''),
        ('an attach is allowed', "                   sqlite3.SQLITE_ATTACH: 'attaches another database (or is a "
         "VACUUM)',\n", ''),
        ('a fixed setting is passed over', 'and second is not None and first.lower() in self.fixed:', 'and False:'),
        ('the way out of --readonly in memory is open', '((READONLY_SETTING,) if readonly else ())', '()'),
        ('a fault keeps what went before it', "            database.execute('ROLLBACK')",
         "            database.execute('COMMIT')"),
        ('a broken reference is not looked for', '    if broken is not None:', '    if False:'),
        ('a view the file makes is not tried', '        if name.lower() not in views_made:', '        if True:'),
        ('every view is tried', '        if name.lower() not in views_made:', '        if False:'),
        ('a view that lasts for the connection alone is taken for one of the file',
         'if action == sqlite3.SQLITE_CREATE_VIEW:',
         'if action in (sqlite3.SQLITE_CREATE_VIEW, sqlite3.SQLITE_CREATE_TEMP_VIEW):'),
        ('a temporary object stands in for the view tried', "SELECT * FROM main.{quoted_name(name)} LIMIT 0",
         'SELECT * FROM {quoted_name(name)} LIMIT 0'),
        ('after the commit it is said that nothing was kept', '        if self.stage == RUNNING:', '        if True:'),
        ('a commit that cannot be told of is said to be undone',
         "database before you run the file again: its changes may be there.' if not self.in_memory else",
         "database before you run the file again: its changes may be there.' if False else"),
        ('that the file must not be run again is not said', '                 if self.changed else', '                 if False else'),
        ('a CSV is closed after the commit', '            csv_file.close()                # whatever',
         '            pass                # whatever'),
        ('a change in memory is said to be kept on the disk', "                'below.' if progress.in_memory else",
         "                'below.' if False else"),
        ('an ending after the commit has the exit code of nothing kept',
         'return EXIT_FAILED if progress.words() == NOTHING_KEPT else EXIT_PART', 'return EXIT_FAILED'),
        ('a finished save is said to be unfinished', '                if database.saved is not None:',
         '                if False:'),
        ('a companion beside the name to save as is met only after the run',
         'db_session.refuse_name(save_path, database=True)', 'db_session.refuse_name(save_path)'),
        ('a semicolon ends a statement wherever it stands',
         'while end != -1 and not sqlite3.complete_statement(text[begins:end + 1]):', 'while False:'),
        ('the line of a statement is not counted', "        line += text.count('\\n', begins, end)\n", ''),
        ('a NUL character is let through', "    if '\\0' in text:", '    if False:'),
        ('an earlier file that is no CSV is replaced',
         'if os.path.lexists(path) and not (path.is_file() and path.name.lower().endswith(CSV_ENDING)):', 'if False:'),
        ('the database under another name is written over', '        if same_file(path, other):',
         '        if path == other:'),
        ('--csv takes the first of two answers', '                elif answers == 1:', '                elif answers:'),
        ('--csv with no answer is accepted', '    if csv_file is not None and answers == 0:', '    if False:'),
        ('the CSV gets its name though nothing was kept',
         '            working.unlink(missing_ok=True)', '            os.replace(working, path)'),
        ('NULL and an empty text look the same in a CSV', "    if value is None:\n        return ''\n    if isinstance",
         "    if value is None:\n        return '\"\"'\n    if isinstance"),
        ('numbers are quoted in a CSV', 'if isinstance(value, str) else repr(value)', "if True else ''"),
        ('an answer without its name is not said to be so', '            print(line)\n        return EXIT_PART\n    print(f\'SAVED',
         '            print(line)\n        return EXIT_DONE\n    print(f\'SAVED'),
        ('only the first part of a long answer is printed',
         'rows = answer.fetchmany(ROWS_AT_A_TIME) if rows else rows', 'rows = []'),
        ('--save without --memory is accepted', '    if saves and not asked.memory:', '    if False:'),
        ('--save with --readonly is accepted', '    if saves and asked.readonly:', '    if False:'),
        ('work not kept is not said', '        elif progress.changed:', '        elif False:'),
        ('memory is saved after an error',
         "    except QueryFailed as failure:\n",
         "    except QueryFailed as failure:\n        if asked.memory:\n            keep_from_memory(database, asked, "
         "save_path, progress)\n"),
        ('a save that failed is said to be done',
         "            print(line)\n        return EXIT_PART\n    return EXIT_DONE",
         "            print(line)\n    return EXIT_DONE"),
        ('Ctrl+C is taken for a fault of the statement',
         "getattr(fault, 'sqlite_errorcode', None) == sqlite3.SQLITE_INTERRUPT", 'False'),
    ],
    'db_save.py': [
        ('the rows go in after the triggers', """        for kind, name, sql in his:
            if kind == 'table':
                write(ended(sql))""", '        for kind, name, sql in his:\n            write(ended(sql))'),
        ('rows cannot come before the rows they refer to',
         "        write('PRAGMA defer_foreign_keys = ON;')        # so", "        write('')        # so"),
        ('a quote in a text is not doubled', """text.replace("'", "''")""", 'text'),
        ('a line end in a text is written as it is', '    if CONTROL_CHARACTER.search(text) is None:', '    if True:'),
        ('a backslash beside an escape is not doubled', "quoted.replace('\\\\', '\\\\\\\\')", 'quoted'),
        ('a text that ends at a NUL is cut there', "    if '\\0' in text:\n        return f\"CAST",
         "    if False:\n        return f\"CAST"),
        ('a text is told from a blob no more', "    if isinstance(value, RawText):\n        return text_literal(value)\n",
         ''),
        ('infinity is written as Python writes it',
         "    if value in (float('inf'), float('-inf')):\n        return INFINITY if value > 0 else f'-{INFINITY}'\n",
         "    if value in (float('inf'), float('-inf')):\n        return 'NULL'\n"),
        ('a decimal is cut to fifteen places', 'DECIMAL_FORMS = (repr,', "DECIMAL_FORMS = ('{:.15g}'.format,"),
        ('a decimal that reads back as another is passed over',
         "        if database.execute(f'SELECT {written(value)} = ?', (value,)).fetchone()[0]:", '        if True:'),
        ('generated fields are written as if they were his',
         "for row in database.execute(f'PRAGMA table_xinfo({quoted_name(table)})') if row[6] == 0]",
         "for row in database.execute(f'PRAGMA table_xinfo({quoted_name(table)})')]"),
        ('the rows are in whatever order an index gives', "(f' ORDER BY {number}' if number else '')", "''"),
        ('a field named rowid is taken for the row number',
         'if name not in taken and not without_rowid), None)', 'if not without_rowid), None)'),
        ('the last number used is not carried', """            for statement in next_number_statements(database, name):
                write(statement)
""", ''),
        ("an object that ends in a comment loses its semicolon in it",
         "    return f'{sql};' if sqlite3.complete_statement(f'{sql};') else f'{sql}\\r\\n;'", "    return f'{sql};'"),
        ("the build's own objects are taken for his", '    his = [row for row in objects_of(database) if row[:2] not in '
         'supplied]', '    his = objects_of(database)'),
        ("a trigger of his with a supplied table's name is lost without a word",
         'if row[:2] not in supplied]', 'if row[1] not in {name for _, name in supplied}]'),
        ('an empty table that only an index makes possible is refused', '               and filled & {name.lower(), *parents}]',
         '               ]'),
        ("the other table's rows are passed over", 'filled & {name.lower(), *parents}]', 'filled & {name.lower()}]'),
        ('a reference with no key behind it is taken for one that has an index', '    if keyless:', '    if False:'),
        ('a reference that rests on a separate index is written as if it could be loaded', '    if leaning:', '    if False:'),
        ('every reference is taken to rest on a separate index', '        if there and wanted not in [key, *own]:',
         '        if there:'),
        ('a reference to a table with no key of its own is passed over', '        if there and wanted not in [key, *own]:',
         '        if key and wanted not in [key, *own]:'),
        ("another's working file is removed", "        file = open(working, 'xb')",
         "        working.unlink(missing_ok=True)\n        file = open(working, 'xb')"),
        ('a virtual table is written as if it could be carried', '    if virtual:', '    if False:'),
        ("SQLite's own tables of a virtual one are in the schema", "if row[2] == 'shadow'}", 'if False}'),
        ('nothing of his is no bar', '    if not his:', '    if False:'),
        ('what is not carried is not said', '    says.append(NOT_CARRIED)\n', ''),
        ('what is history is not said', "    if names['table']:\n        says", "    if False:\n        says"),
        ('a file is written over', '    db_session.refuse_name(path)\n    working = path',
         '    path.unlink(missing_ok=True)\n    working = path'),
        ('a second database is written over', '    db_session.refuse_name(path, database=True)\n    with db_session.sound_copy',
         '    path.unlink(missing_ok=True)\n    with db_session.sound_copy'),
        ('a working file is left', '    finally:\n        working.unlink(missing_ok=True)', '    finally:\n        pass'),
        ("the schema lacks the facility's mark", "for setting in ('application_id', 'user_version'):",
         "for setting in ('user_version',):"),
        ("a table's name is taken only as spelt", 'name = ? COLLATE "\n                             "NOCASE"',
         'name = ? "'),
    ],
    'db_open.py': [
        ('a shell found on the PATH is started', "    running = subprocess.Popen([str(shell), '-init'",
         "    running = subprocess.Popen([shell.name, '-init'"),
        ('the start-up file is not given', "'-init', str(START_UP), str(database_path)]", 'str(database_path)]'),
        ('a shell that is not there is not noticed', '    if not shell.is_file():', '    if False:'),
        ('a program that does not answer is taken for the shell', '    if answer.returncode != 0 or not words:',
         "    words = words or ['?']\n    if False:"),
        ('a Ctrl+C ends the command and leaves the shell', '        except KeyboardInterrupt:\n            continue',
         '        except KeyboardInterrupt:\n            return 1'),
        ("the shell's exit code is lost", '    return code\n', '    return 0\n'),
        ('the version is not shown', "{shell_version(shell)} in the shell", '{bool(shell_version(shell))} in the shell'),
    ],
    'db_python.py': [
        ("his folder comes before the supplied modules and Python's own",
         'sys.path[:] = supplied + [folder for folder in sys.path if folder not in supplied] + [str(script.parent)]',
         'sys.path[:] = [str(script.parent)] + supplied + [folder for folder in sys.path if folder not in supplied]'),
        ('his own modules are not found', ' + [str(script.parent)]', ''),
        ("his script's words are not given", '    sys.argv = [str(script), *words[1:]]\n', ''),
        ('the script is not the main program', ", run_name='__main__')", ')'),
        ('a script that is not there is not noticed', '    if script is None or not script.is_file():',
         '    if script is None:'),
    ],
}


def run_tests(tree: Path, test: str) -> tuple:
    """Run one test module in the copy. Returns (exit code, the names of the tests that failed, the last line)."""
    try:
        run = subprocess.run([sys.executable, '-B', '-m', 'unittest', test], cwd=tree, capture_output=True,
                             encoding='utf-8', errors='replace', timeout=120)
    except subprocess.TimeoutExpired:
        return 1, ['(the tests did not end within two minutes)'], ''
    failed = sorted(set(re.findall(r'^(?:FAIL|ERROR): (\w+)', run.stderr, re.MULTILINE)))
    return run.returncode, failed, run.stderr.strip().splitlines()[-1]


def main() -> int:
    """Plant each fault and print whether the tests caught it. Returns 0 if every one was caught, else 1."""
    results, word = [], sys.argv[1] if len(sys.argv) > 1 else ''
    with tempfile.TemporaryDirectory() as folder:
        tree = Path(folder)
        for name in ('src', 'deploy', 'DB'):
            shutil.copytree(DEV / name, tree / name, ignore=shutil.ignore_patterns('__pycache__', '*.sqlite'))
        (tree / 'tests').mkdir()
        for path in (*(DEV / 'tests').glob('test_research_db_*.py'), DEV / 'tests/db_fixtures.py',
                     DEV / 'tests/research_fixtures.py'):
            shutil.copy2(path, tree / 'tests' / path.name)
        modules = [name for name in FAULTS if word in name]
        for test in sorted({TESTS[name] for name in modules}):
            code, failed, last = run_tests(tree, test)
            print(f'  the copy as it is, {test}: {last}')
            if code != 0:
                print(f'PLANTED FAULTS - END - STOP: the tests do not pass before any fault is planted ({failed})')
                return 1
        for name in modules:
            path = tree / SYSTEM / name
            kept = path.read_bytes()
            text = kept.decode('utf-8').replace('\r\n', '\n')
            print(f'\n  {name}')
            for words, old, new in FAULTS[name]:
                if text.count(old) != 1:
                    print(f'  NOT PLANTED  {words}: the words to change are in the module {text.count(old)} times')
                    results.append(False)
                    continue
                path.write_bytes(text.replace(old, new).replace('\n', '\r\n').encode('utf-8'))
                code, failed, _ = run_tests(tree, TESTS[name])
                path.write_bytes(kept)
                failed = [test for test in failed if 'in_their_form' not in test]       # the form is no rule of these
                results.append(code != 0 and bool(failed))
                print(f'  {"caught" if results[-1] else "NOT CAUGHT"}  {words}')
                for test in failed:
                    print(f'              by {test}'[:120])
    print(f'PLANTED FAULTS - END - {sum(results)} of {len(results)} caught'
          + ('' if all(results) else '; NOT every fault was caught'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
