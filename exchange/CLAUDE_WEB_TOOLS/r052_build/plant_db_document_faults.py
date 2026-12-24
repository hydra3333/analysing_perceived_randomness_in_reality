"""R-052 stage 4, slice 7: planted faults in the documents' tool and in the guide, each caught by a test.

What this file is for
    A test that passes proves little unless it would fail on a fault. This copies DEV's software and the tests into a
    temporary folder, plants one fault at a time there, runs the documents' tests, and says which test caught it. For a
    fault in the tool the documents are first written again by the faulty tool, so that it is the test of what they say,
    and not only "the documents differ", that must catch it. Nothing of the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6 (each rule has a test with a planted fault).
Which of the project's own modules it uses
    none directly: it runs deploy/db_documents.py and tests/test_research_db_documents.py on the copy.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B -u <this file> [words ...]
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
TEST = 'tests/test_research_db_documents.py'
TOOL, GUIDE, LIST = 'deploy/db_documents.py', 'DB/DB_README.md', 'DB/DB_INSTALL_PROJECT.ini'
REPORT, DICTIONARY = 'DB/DB_FIELD_REPORT_OZLOTTO.md', 'DB/system/dictionary_POWERBALL.txt'
FAULTS = [
    # the documents against their sources
    ('a document edited by hand', REPORT, '### `ticket_result`', '### `ticket_results`'),
    ('the dictionary changed and the documents not', DICTIONARY, 'the game this database is of', 'the game of this database'),
    # what the documents say
    ('a parent that may be missing is drawn as exactly one', TOOL, "set(child) <= never_empty,", 'True,'),
    ('every parent is drawn as optional', TOOL, "set(child) <= never_empty,", 'False,'),
    ('a table of one row is drawn as many', TOOL, 'thing.single_row or any(', 'any('),
    ('a child that is one at most is drawn as many', TOOL, 'any(set(key) <= set(child) for key in thing.unique_keys)', 'False'),
    ('every reference is called identifying', TOOL, 'bool(thing.unique_keys) and set(child) <= set(thing.unique_keys[0])', 'True'),
    ('the two ends are given in another order', TOOL, '[pair[2] for pair in sorted(pairs)]', '[pair[2] for pair in sorted(pairs, reverse=True)]'),
    ('the references are not numbered in the order written', TOOL, 'for identity in sorted(found, reverse=True):', 'for identity in sorted(found):'),
    ('a reference is left out of the lists', TOOL, 'for reference in model.references if reference.child in names]:',
     'for reference in model.references[1:] if reference.child in names]:'),
    ('a line lacks its second pair of fields', TOOL, 'reference.parent_fields, reference.child_fields))])',
     'reference.parent_fields[:1], reference.child_fields))])'),
    ('the overview loses what the hubs are parents of', TOOL, 'for hub in hubs]', 'for hub in hubs[1:]]'),
    ('a part joined only to other groups is put with those that stand alone', TOOL,
     'if len(part) == 1 and part[0] not in children]', 'if len(part) == 1]'),
    ('tables joined inside a group are drawn apart', TOOL, 'if reference.child in names and reference.parent in names:', 'if False:'),
    ('a view\'s key lacks a field', TOOL, "(('vtm_drw_number', 'vtm_var_identity', 'vtm_type', 'vtm_mea_id')",
     "(('vtm_drw_number', 'vtm_var_identity', 'vtm_mea_id')"),
    ('a view is said to read what it does not', TOOL, "('ticket_result', 'barrel'),", "('ticket_result', 'division'),"),
    ('the build is said to check a reference that is not there', TOOL, "('scoring', 'ticket_result'): 'exactly two", "('forecast', 'ticket_result'): 'exactly two"),
    ('a join is told of a field that is not there', TOOL, 'tkr_division = dvn_number', 'tkr_division = dvn_id'),
    ('a departure is told of a field that is not there', TOOL, "(('var_family', 'var_name'),", "(('var_family', 'var_words_not_there'),"),
    ('the departures are left out', TOOL, 'in REPEATED_ON_PURPOSE]', 'in REPEATED_ON_PURPOSE[1:]]'),
    ('a table does not say who refers to it', TOOL, 'if used else []', 'if False else []'),
    ('a measure does not say what it measures', TOOL, "if hasattr(item, 'meaning') else '')", "if False else '')"),
    ('what empty means is left out of the patterns', TOOL, "entry_words(entry, bool(entry.null_means),\n", "entry_words(entry, bool(entry.null_means) and 0,\n"),
    ('a field of a view is left out', TOOL, '[field_line(model, thing, item) for item in thing.fields])',
     '[field_line(model, thing, item) for item in thing.fields[:-1 if thing.kind == \'view\' else None]])'),
    ('the fields only the wide tables have include a tall one', TOOL, 'if name not in read and not place]', 'if not place]'),
    # the command
    ('CHECK writes', TOOL, '        if word == WRITE:', '        if True:'),
    ('WRITE writes every document again', TOOL, '                for name in names:', '                for name in made:'),
    ('CHECK ends as if all were right', TOOL, '    return 1 if names else 0', '    return 0'),
    ('a document that is not there passes', TOOL, "            if not (tree_root / DB_FOLDER / name).is_file()\n            or ",
     "            if (tree_root / DB_FOLDER / name).is_file()\n            and "),
    ('a refusal is a failure of the program', TOOL, 'except (ValueError, sqlite3.Error) as fault:', 'except sqlite3.Error as fault:'),
    # the guide
    ('the guide names a field that is not there', GUIDE, 'SELECT mea_id, mea_title FROM measure', 'SELECT mea_id, mea_name FROM measure'),
    ('the guide\'s words name a field that is not there', GUIDE, '`fnm_frozen_place` is a number\'s place', '`fnm_frozen_rank` is a number\'s place'),
    ('the guide says a wrong thing of SQLite\'s form', GUIDE, "'draw ' || 1596 AS joined", "'draw ' || AS joined"),
    ('the guide loses the warning of paper A, N3(a)', GUIDE, 'That is not proof of where the file came from.', ''),
    ('the guide loses the cure\'s last step', GUIDE, '**then build a new database.**', 'then look again.'),
    ('a part of the guide is not listed', GUIDE, '9. Questions "as at draw D"\n10. ', '10. '),
    ('the guide names an example that is not there', GUIDE, 'examples\\01_missing_history.sql\nDB_PYTHON', 'examples\\01_missing.sql\nDB_PYTHON'),
]


def main() -> int:
    """Plant each fault in a copy and print the tests that caught it. Returns 0 if every one was caught, else 1."""
    words, missed = sys.argv[1:], []
    chosen = [fault for fault in FAULTS if not words or any(word in fault[0] or word in fault[1] for word in words)]
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / 'dev'
        shutil.copytree(DEV, copy, ignore=shutil.ignore_patterns('__pycache__', '.venv', 'results', 'source_data', '*.sqlite'))
        for name, path, old, new in chosen:
            place = copy / path
            before = {file: file.read_bytes() for file in [place, *(copy / 'DB').glob('*.md')]}
            text = before[place].decode('utf-8').replace('\r\n', '\n')
            if text.count(old) != 1:
                print(f'  NOT PLANTED  {name}: its words are there {text.count(old)} times')
                missed.append(name)
                continue
            place.write_bytes(text.replace(old, new).replace('\n', '\r\n').encode('utf-8'))
            if path == TOOL:
                subprocess.run([sys.executable, '-I', '-B', TOOL, 'WRITE'], cwd=copy, capture_output=True)
            done = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-p', Path(TEST).name],
                                  cwd=copy, capture_output=True, text=True)
            caught = sorted(set(re.findall(r'^(?:FAIL|ERROR): (\w+)', done.stderr, re.M)))
            print(f'  {"caught" if caught else "NOT CAUGHT"}  {name}')
            for test in caught[:4]:
                print(f'              by {test[:105]}')
            missed += [] if caught else [name]
            for file, data in before.items():
                file.write_bytes(data)
        clean = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-p', Path(TEST).name],
                               cwd=copy, capture_output=True, text=True)
        print(f'  the copy as it is: {clean.stderr.strip().splitlines()[-1]}')
    print(f'PLANTED FAULTS - END - {len(chosen) - len(missed)} of {len(chosen)} caught'
          + (': NOT ' + '; '.join(missed) if missed else ''))
    return 1 if missed or clean.returncode else 0


if __name__ == '__main__':
    sys.exit(main())
