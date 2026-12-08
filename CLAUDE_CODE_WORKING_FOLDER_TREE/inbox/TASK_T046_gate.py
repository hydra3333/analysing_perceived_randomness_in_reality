"""The program of TASK_T046: the checks around phase A1 and A2 of the consolidated operational test plan (RAT-159).

What this file is for
    TASK_T046 qualifies the RAT-157 build as corrected and accepted (RAT-158), with the wording-only commit of
    decision log entry 858 (DEV's last commit 1948f7b1), on the owner's Ryzen 9 3900X: A1, DEV's whole suite on
    Windows, timed; A2, the same science on a scratch copy of DEV's real data (a rebuild by the new engine at 10
    placed workers, compared with the science the old engine made, and the reports compared like for like). The
    runs themselves use TASK_T035's reviewed program, TASK_T042's reviewed program and REHEARSAL_HELPER unchanged;
    this program adds only the checks they do not make for this build:
    - the four full fingerprints of the software copied, against RAT-158's with entry 858 (FINGERPRINTS);
    - the gate between A1 and A2, which checks the kept outputs line by line (the repository's blobs and DEV's last
      commit, the fingerprints, the suite's total with nothing skipped, no lock);
    - each game's accepted results as the scratch tree holds them, before and after the rebuild, put to the
      tree's own check of the ledger's last line (research.reader.accepted_last_line: the one check that RAT-158
      shares between the reader and the updater): the results file's SHA-256 and size, the ledger's SHA-256, and
      the last line's version, first draw, last draw and count. A rebuild with --no-update must leave them all
      unchanged. This is that one check and the files' bytes, not the reader's whole reading of a results file
      (results_on_file: its pinned reading and its check of every line), which the seed, the job and the
      comparison make themselves (the reviewer's T46-C02).
    It prints counts, draw numbers that bound a range, versions and SHA-256s only: never a draw's drawn numbers, a
    forecast or a score. It writes only under D:\\DELETE_ME\\ (the files named on its command line; any account of
    a fault in gate_errors.txt in the working folder).

How it is run (TASK_T046.md gives each command in full; always <DEV's python.exe> -I -B TASK_T046_gate.py ...)
    identity <software copy>             the four full fingerprints of a scratch copy of DEV's software, by its own
                                         code (research.code_identity, deploy/tree_parts.py), against FINGERPRINTS
    gate-a <task folder>                 the gate between A1 and A2, from the kept outputs: repository.txt,
                                         identity.txt and suite.txt exactly as required, and no lock in any folder
                                         of the task folder
    results <tree> <file>                each game's accepted results in a scratch tree, put to the tree's own
                                         check of the ledger's last line, kept in <file>
    results <tree> <file> --against <earlier file>
                                         the same, then compared with what an earlier run kept: RESULTS: UNCHANGED
                                         or RESULTS: CHANGED
    Exit code: 0 PASS or done; 1 not as expected; 2 refused, or an unexpected fault (its account in
    gate_errors.txt in the working folder).

Which part of the design it carries out
    exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md (RAT-159) section 3, phase A, A1 and A2,
    with the reviewer's consensus of decision log entry 857; doc/Predictive_Randomness_Updater_Fill_And_Game_
    Definitions_Specification_v0_3.md (RAT-157) and its section 13 (RAT-158); under the runner's rulebook v0.10
    section 2A.

Which of the project's own modules it uses (all from the scratch copy, never from the real DEV tree)
    research.code_identity, deploy/tree_parts.py      `identity`
    research.reader (the scratch tree's)               `results`: accepted_last_line, LedgerFault
    REHEARSAL_HELPER (beside this file)                inside_scratch, Refused, SCRATCH_ROOT

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T046.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# What step 4 keeps in repository.txt (`git rev-parse` of these, in this order, then `git log --format=%H -1 --
# a_p_r_i_r_DEV`): the blobs as the reviewer passed them. This program's own blob is not written here (a file
# cannot hold its own hash): gate-a computes it from the bytes of the file that runs.
EXPECTED_BLOBS = (('a_p_r_i_r_DEV/src/research/reader.py', 'c5f6487a99cf2c0eb9e9ecf2a3bf7e697e67a875'),
                  ('a_p_r_i_r_DEV/src/updater', '418a236a7b1ae67382e14d7e443ed2b477d86d38'),
                  ('a_p_r_i_r_DEV/src/methods/_common/game_profiles.py',
                   '4c3c8eb6b4c02ca507a7c46c6b8c4d7a3e67ec3e'),
                  ('a_p_r_i_r_DEV/src/methods/_common/GAME_DEFINITIONS.json',
                   '08c48859ad559210847dcccab5c5901d1cdcef1b'),
                  ('a_p_r_i_r_DEV/src/research/research_job.py', 'e125309b2be07419a5c0392e7db7a57817e5291f'),
                  ('a_p_r_i_r_DEV/src/research_command.py', '50b56c2674d0d95b96785a8ca694290507dd2f7e'),
                  ('a_p_r_i_r_DEV/src/research/work_pool.py', '9e03b0a20dcb852bb9c364b5173b3bc55fe86808'),
                  ('a_p_r_i_r_DEV/src/reporting', '5d419d4a713d7d8e0f0e703e78f62f1b2805f4eb'),
                  ('a_p_r_i_r_DEV/src/research/ov1_numeric.py', '8706e015809c35ed889a70247ad2ac065a509d40'),
                  ('a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py',
                   '246a8a2db6214fffe3fa10a1793a21c3dc97e560'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py',
                   '9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py',
                   'cff66cf905ced8e8ecc011a8b870c1d39ef00b58'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py',
                   '40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T046_gate.py', None))
DEV_COMMIT = '1948f7b1f9e6438e325a95402ba969330086096e'     # RAT-158 with the wording-only commit (entry 858)

# The four full fingerprints of that software (entry 858).
FINGERPRINTS = {'engine': '0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160',
                'reporting': 'db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce',
                'updater': 'cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6',
                'launchers': 'f975c9a7b150444e795ac84ae59a253f66477c1d72c340c556c70558f8fdcfad'}

# The suite's whole total at 1948f7b1 (1249 ran in the cloud, where the four Windows-only tests were skipped; on
# the 3900X none may be skipped).
SUITE_TOTAL = 1253

# The games, and the names of their accepted results and ledgers in a tree's source_data.
GAMES = ('POWERBALL', 'OZLOTTO')
RESULTS_NAME = '{game}_results_master.csv'
LEDGER_NAME = '{game}_results_master_ledger.csv'


class NotAsExpected(Exception):
    """A check that did not hold: exit code 1."""


def git_blob(data: bytes) -> str:
    """The Git blob name of a file's bytes (the repository converts no line ending: .gitattributes `* -text`).
    For example git_blob(b'') is 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'."""
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def exactly_one(lines: list, pattern: str, problems: list, what: str) -> re.Match | None:
    """The one line of `lines` that matches the whole `pattern`; adds a problem named `what` to `problems` if none
    or more than one does, and returns None then."""
    found = [match for match in (re.fullmatch(pattern, line) for line in lines) if match]
    if len(found) != 1:
        problems.append(f'{what}: {len(found)} matching lines, not 1')
        return None
    return found[0]


def identity(software: Path) -> None:
    """Print the four full fingerprints of a scratch copy of DEV's software, computed by its own code, each
    against FINGERPRINTS, then IDENTITY: PASS. Raises NotAsExpected (IDENTITY: DIFFERENT) if any differs, and
    helper.Refused if the copy is not under D:\\DELETE_ME\\."""
    software = helper.inside_scratch(software)
    sys.path[:0] = [str(software / 'src'), str(software / 'src' / 'methods'), str(software / 'deploy')]
    from research import code_identity
    import tree_parts
    found = {'engine': code_identity.infrastructure_fingerprint(software),
             'reporting': code_identity.fingerprint_of_files(software, code_identity.reporting_files(software)),
             'updater': code_identity.fingerprint_of_files(software, code_identity.updater_files(software)),
             'launchers': tree_parts.launcher_fingerprint(software)}
    wrong = []
    for name in ('engine', 'reporting', 'updater', 'launchers'):
        same = found[name] == FINGERPRINTS[name]
        print(f'{name}: {found[name]} ({"as expected" if same else "NOT the expected " + FINGERPRINTS[name]})')
        if not same:
            wrong.append(name)
    if wrong:
        print('IDENTITY: DIFFERENT')
        raise NotAsExpected(f'fingerprints not as expected: {wrong}')
    print('IDENTITY: PASS')


def gate_a(task_folder: Path) -> None:
    """A1 passed, by machine, from the outputs kept in the task folder: repository.txt holds the blobs and DEV's
    last commit as reviewed (the last blob: this file's own bytes); identity.txt the four fingerprints as expected
    and IDENTITY: PASS; suite.txt exactly one summary of SUITE_TOTAL tests with none failed, in error or skipped,
    `Ran SUITE_TOTAL tests` and OK; no TREE.lock in any folder of the task folder. Prints GATE A: PASS, or each
    problem as NOT SHOWN and GATE A: FAIL (NotAsExpected)."""
    task_folder = helper.inside_scratch(task_folder)
    problems = []

    def kept(name: str) -> list:
        """The lines of a kept output, or [] and a problem if it is not there."""
        path = task_folder / name
        if not path.is_file():
            problems.append(f'{name}: not there')
            return []
        return path.read_text(encoding='utf-8', errors='replace').splitlines()

    lines = [line.strip() for line in kept('repository.txt') if line.strip()]
    want = [blob or git_blob(Path(__file__).read_bytes()) for _, blob in EXPECTED_BLOBS] + [DEV_COMMIT]
    wrong = [EXPECTED_BLOBS[index][0] if index < len(EXPECTED_BLOBS) else 'the last commit of a_p_r_i_r_DEV'
             for index, line in enumerate(want) if index >= len(lines) or lines[index] != line]
    print(f'repository.txt: {len(lines)} lines (want {len(want)}); not as reviewed: {wrong}')
    if len(lines) != len(want) or wrong:
        problems.append('repository.txt: the blobs or the commit are not as reviewed')
    lines = kept('identity.txt')
    before = len(problems)
    for name, value in FINGERPRINTS.items():
        exactly_one(lines, re.escape(f'{name}: {value} (as expected)'), problems, f'identity.txt {name}')
    exactly_one(lines, 'IDENTITY: PASS', problems, 'identity.txt IDENTITY: PASS')
    print(f'identity.txt: the four fingerprints as expected and IDENTITY: PASS: '
          f'{"yes" if len(problems) == before else "NO"}')
    suite = kept('suite.txt')
    totals = [line for line in suite if line.startswith('TESTS RUN ')]
    print(f'suite.txt: {totals}')
    exactly_one(suite, re.escape(f'TESTS RUN {SUITE_TOTAL}; FAILURES 0; ERRORS 0; SKIPPED 0'), problems,
                f'suite.txt TESTS RUN {SUITE_TOTAL} clean')
    if len(totals) != 1:
        problems.append(f'suite.txt: {len(totals)} TESTS RUN lines, not 1')
    exactly_one(suite, rf'Ran {SUITE_TOTAL} tests in [0-9.]+s', problems, f'suite.txt Ran {SUITE_TOTAL}')
    exactly_one(suite, 'OK', problems, 'suite.txt OK')
    bad = [line for line in suite if line.startswith(('SKIPPED:', 'FAIL:', 'ERROR:'))]
    if bad:
        problems.append(f'suite.txt: {len(bad)} SKIPPED, FAIL or ERROR lines')
    locks = sorted(str(path) for path in task_folder.rglob('TREE.lock'))
    print(f'locks in the task folder: {locks}')
    if locks:
        problems.append('a lock was left')
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('GATE A: FAIL')
        raise NotAsExpected('A1 did not pass')
    print('GATE A: PASS')


def accepted_results(tree: Path) -> dict:
    """{game: {...}} for each game's accepted results in a scratch tree, put to the tree's own check of the
    ledger's last line: results_sha256, results_bytes, ledger_sha256, version, first_draw, last_draw, draw_count
    (the last ledger line's text, which accepted_last_line has shown to name the results file). For example
    {'POWERBALL': {'results_sha256': 'e4f2...', 'results_bytes': 30214, 'ledger_sha256': '9a1c...', 'version': '12',
    'first_draw': '1144', 'last_draw': '1594', 'draw_count': '451'}, 'OZLOTTO': {...}}. Raises NotAsExpected if a
    file is missing or the check refuses the pair (its LedgerFault, as printed)."""
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods')]
    from research.reader import LedgerFault, accepted_last_line
    found = {}
    for game in GAMES:
        results = tree / 'source_data' / RESULTS_NAME.format(game=game)
        ledger = tree / 'source_data' / LEDGER_NAME.format(game=game)
        if not (results.is_file() and ledger.is_file()):
            raise NotAsExpected(f'{game}: the results file or its ledger is not in {tree / "source_data"}')
        results_raw, ledger_raw = results.read_bytes(), ledger.read_bytes()
        try:
            line = accepted_last_line(ledger_raw, results_raw)
        except LedgerFault as fault:
            raise NotAsExpected(f'{game}: the check of the ledger\'s last line refuses the pair: {ledger.name}: '
                                f'{fault}') from None
        found[game] = {'results_sha256': hashlib.sha256(results_raw).hexdigest(), 'results_bytes': len(results_raw),
                       'ledger_sha256': hashlib.sha256(ledger_raw).hexdigest(), 'version': line['version'],
                       'first_draw': line['first_draw'], 'last_draw': line['last_draw'],
                       'draw_count': line['draw_count']}
    return found


def results(tree: Path, output: Path, against: Path | None) -> None:
    """Keep each game's accepted results (accepted_results) in `output`, printing one line a game; with `against`,
    compare them with what an earlier run kept: RESULTS: UNCHANGED, or each difference and RESULTS: CHANGED
    (NotAsExpected). Prints RESULTS KEPT after the lines when there is nothing to compare."""
    tree, output = helper.inside_scratch(tree), helper.inside_scratch(output)
    found = accepted_results(tree)
    for game, held in found.items():
        print(f'{game}: results {held["results_sha256"]} ({held["results_bytes"]} bytes); ledger '
              f'{held["ledger_sha256"]}; the ledger\'s last line names this file (the shared check): version '
              f'{held["version"]}, draws {held["first_draw"]} to {held["last_draw"]}, {held["draw_count"]} draws')
    output.write_text(json.dumps(found, sort_keys=True) + '\n', encoding='utf-8')
    print(f'kept: {output}')
    if against is None:
        print('RESULTS KEPT')
        return
    earlier = json.loads(helper.inside_scratch(against).read_text(encoding='utf-8'))
    changed = [f'{game} {key}' for game in GAMES for key in sorted(found[game])
               if earlier.get(game, {}).get(key) != found[game][key]]
    print(f'against {against}: {len(changed)} differences {changed}')
    if changed:
        print('RESULTS: CHANGED')
        raise NotAsExpected('the accepted results or their ledgers changed')
    print('RESULTS: UNCHANGED')


def main(arguments) -> int:
    """Run one command; return its exit code (0 done or PASS; 1 not as expected; 2 refused or a fault)."""
    parser = argparse.ArgumentParser(prog='TASK_T046_gate.py')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('identity').add_argument('software', type=Path)
    commands.add_parser('gate-a').add_argument('task_folder', type=Path)
    command = commands.add_parser('results')
    command.add_argument('tree', type=Path)
    command.add_argument('file', type=Path)
    command.add_argument('--against', type=Path, default=None)
    given = parser.parse_args(arguments)
    try:
        if given.command == 'identity':
            identity(given.software)
        elif given.command == 'gate-a':
            gate_a(given.task_folder)
        else:
            results(given.tree, given.file, given.against)
    except NotAsExpected as reason:
        print(f'STOP: {reason}')
        return 1
    except helper.Refused as refusal:
        print(f'STOP: refused: {refusal}')
        return 2
    except Exception:
        with open('gate_errors.txt', 'a', encoding='utf-8') as stream:
            stream.write(traceback.format_exc())
        print('STOP: an unexpected fault: its account is in gate_errors.txt in the working folder')
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
