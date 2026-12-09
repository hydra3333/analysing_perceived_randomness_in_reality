"""Phase C's check (the consolidated operational test plan, RAT-159): what the owner's real first fill and real
catch-up left in the two throwaway trees TASK_T047 made, compared with each other and with PROD's accepted results.

What this file is for
    In phase C the owner runs the results updater himself, once in each of A4's two trees under
    D:\\DELETE_ME\\a_p_r_i_r\\T047\\: a FIRST FILL in C_empty\\c_DEV (no results; the updater fetches each game from its
    first draw) and a CATCH-UP in C_behind\\c_DEV (each game's real accepted results cut before 1 June 2026, with a
    one-line test ledger; the updater fetches from the last accepted draw). This program then shows, for each game,
    reading only:
    - each tree's pair (results file and ledger), and PROD's, is accepted by the check of the ledger's last line
      that the new build uses (research.reader.accepted_last_line, of C_empty's own copy of the software);
    - the first fill's ledger is one INIT line of version 1 that covers the whole file, written by the updater;
    - the catch-up's ledger is the test INIT line exactly as TASK_T047 wrote it (its results file the cut, by its
      SHA-256) and then one UPDATE line of version 2 that adds the draws after the cut, whose backup is the cut
      itself (by its SHA-256) and whose grab and backup files are there;
    - the catch-up's results file begins with the cut, byte for byte;
    - the two trees' results files are the same, byte for byte (the same draws fetched on the same day: every line,
      so the order, the dates and every other field of each draw, agree);
    - over the draws both hold, PROD's results file has the same lines as the first fill's, byte for byte; and, if
      PROD's last draw is the first fill's, the two files are the same.
    Ledgers are not compared with each other or with PROD's as a whole: each records its own history of how its
    results were obtained, so they differ by design (the reviewer's direction for phase C).
    It prints counts, draw numbers, dates and SHA-256s only: never a draw's drawn numbers. It writes nothing.

How it is run (by the owner, in a plain Command Prompt window, with the real DEV tree's Python as the interpreter
only)
    "<DEV>\\.venv\\Scripts\\python.exe" -I -B "<repository>\\exchange\\CLAUDE_WEB_TOOLS\\phaseC\\phase_c_check.py"
        <C_empty tree> <C_behind tree> <PROD tree>
    Exit code: 0 PHASE C CHECK: PASS; 1 PHASE C CHECK: NOT AS EXPECTED; 2 a fault (its account printed).

Which part of the design it carries out
    exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md (RAT-159), phase C, with the reviewer's
    phase C direction in exchange/ChatGPT_TASK_T047_Report_Review_v0_1_20261209.md; RAT-157 section 2.4 (the first
    fill's ledger line) and update_game (the catch-up's UPDATE line).

Which of the project's own modules it uses
    research.reader (accepted_last_line, LEDGER_COLUMNS) and _common.game_profiles (get_profile), both from
    C_empty's own copy of the software, which TASK_T047 showed to be DEV's commit 14bfffff by its four fingerprints.

What uses it
    exchange/Claude_PHASE_C_Owner_Steps_r0_20261209.md.
"""
from __future__ import annotations

import csv
import hashlib
import io
import sys
import traceback
from pathlib import Path

GAMES = ('POWERBALL', 'OZLOTTO')
RESULTS_NAME = '{game}_results_master.csv'
LEDGER_NAME = '{game}_results_master_ledger.csv'

# What TASK_T047 step 59 wrote into C_behind (REPORT_T047): each game's cut results file and its test ledger.
CUT = {'POWERBALL': {'last_draw': 1567, 'master_sha256':
                     '0ab708c6857bbf7dd3aaff81c6e8b5099af0b3d6911f119011b6683d7ec9e1d7',
                     'ledger_sha256': '2a685144e2505a41f1ef44e932a732ec3041262d99cb5b484ed90da7920cd3eb'},
       'OZLOTTO': {'last_draw': 1684, 'master_sha256':
                   'e2a044e009d0082a71c2f9b09062bff88722cf9c93964785108200aae3301fa0',
                   'ledger_sha256': '8113bd4746a7598c31d9769948ccbc358ae49db834f09cdf9d59845fd3292d1c'}}
TEST_NOTE = 'MADE BY TASK_T047 FOR THE CATCH-UP TEST OF PHASE C; NOT WRITTEN BY THE RESULTS UPDATER'
FIRST_FILL_NOTE_START = 'first fill from the official source'


def sha256(data: bytes) -> str:
    """The SHA-256 of some bytes, in lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def ledger_rows(raw: bytes) -> list[dict]:
    """The lines of a ledger after its header, as dictionaries keyed by the header's names."""
    return list(csv.DictReader(io.StringIO(raw.decode('ascii'), newline='')))


def lines_by_draw(raw: bytes) -> dict[int, bytes]:
    """Each line of a results file (CRLF lines under a header) by its draw number."""
    return {int(line.split(b',')[0]): line for line in raw.split(b'\r\n')[1:] if line}


def check_game(game: str, empty: Path, behind: Path, prod: Path, accepted_last_line, first_draw: int) -> list[str]:
    """Make every check of one game; print what each found; return the checks that did not hold."""
    wrong = []

    def check(name: str, held: bool) -> None:
        print(f'{game}:   {name}: {"yes" if held else "NO"}')
        if not held:
            wrong.append(f'{game}: {name}')

    raw = {}
    for label, tree in (('first fill', empty), ('catch-up', behind), ('PROD', prod)):
        master = (tree / 'source_data' / RESULTS_NAME.format(game=game)).read_bytes()
        ledger = (tree / 'source_data' / LEDGER_NAME.format(game=game)).read_bytes()
        raw[label] = (master, ledger)
        try:
            last = accepted_last_line(ledger, master)
            print(f'{game}: {label} ({tree}): draws {last["first_draw"]} to {last["last_draw"]}, {last["draw_count"]} '
                  f'draws, ledger version {last["version"]}, results SHA-256 {sha256(master)}')
            accepted = True
        except ValueError as fault:
            print(f'{game}: {label} ({tree}): its pair is NOT accepted: {fault}')
            accepted = False
        check(f'the {label} pair is accepted by the check of the ledger\'s last line', accepted)
    if wrong:
        return wrong

    fill_master, fill_ledger = raw['first fill']
    fill = ledger_rows(fill_ledger)
    fill_draws = lines_by_draw(fill_master)
    print(f'{game}: the first fill\'s ledger: {len(fill)} line(s): '
          + '; '.join(f'version {row["version"]} {row["action"]}' for row in fill))
    check('the first fill\'s ledger is one line', len(fill) == 1)
    if len(fill) == 1:
        row = fill[0]
        check('that line is version 1, INIT, from the game\'s first draw, covering the whole file, written by the '
              'updater (a grab and the tool named; its note a first fill\'s)',
              row['version'] == '1' and row['action'] == 'INIT' and row['first_draw'] == str(first_draw)
              and row['last_draw'] == str(max(fill_draws)) and row['draw_count'] == str(len(fill_draws))
              and row['added_count'] == row['draw_count'] and bool(row['grab_file']) and bool(row['tool_sha256'])
              and row['note'].startswith(FIRST_FILL_NOTE_START))
        check('the first fill\'s grab file is there',
              bool(row['grab_file']) and (empty / 'source_data' / 'grabs' / row['grab_file']).is_file())

    catch_master, catch_ledger = raw['catch-up']
    catch = ledger_rows(catch_ledger)
    cut = CUT[game]
    print(f'{game}: the catch-up\'s ledger: {len(catch)} line(s): '
          + '; '.join(f'version {row["version"]} {row["action"]}' for row in catch))
    check('the catch-up\'s ledger is two lines', len(catch) == 2)
    if len(catch) == 2:
        test, update = catch
        header_and_test = b'\r\n'.join(catch_ledger.split(b'\r\n')[:2]) + b'\r\n'
        check('its first line is TASK_T047\'s test line, unchanged (the ledger as written then, by its SHA-256)',
              sha256(header_and_test) == cut['ledger_sha256'] and test['note'] == TEST_NOTE
              and test['master_sha256'] == cut['master_sha256'])
        catch_draws = lines_by_draw(catch_master)
        check(f'its second line is version 2, UPDATE, adding the draws from {cut["last_draw"] + 1} to the last, '
              f'written by the updater',
              update['version'] == '2' and update['action'] == 'UPDATE' and update['first_draw'] == str(first_draw)
              and update['added_first'] == str(cut['last_draw'] + 1)
              and update['added_last'] == update['last_draw'] == str(max(catch_draws))
              and update['draw_count'] == str(len(catch_draws)) and bool(update['tool_sha256']))
        backup = behind / 'source_data' / 'backups' / update['backup_file'] if update['backup_file'] else None
        check('its backup is the cut itself (by its SHA-256), and the file is there',
              backup is not None and backup.is_file() and sha256(backup.read_bytes()) == cut['master_sha256']
              == update['backup_sha256'])
        check('its grab file is there',
              bool(update['grab_file']) and (behind / 'source_data' / 'grabs' / update['grab_file']).is_file())
        prefix = b'\r\n'.join(catch_master.split(b'\r\n')[:1 + cut['last_draw'] - first_draw + 1]) + b'\r\n'
        check('the catch-up\'s results file begins with the cut, byte for byte', sha256(prefix) == cut['master_sha256'])
        print(f'{game}: the catch-up added draws {cut["last_draw"] + 1} to {max(catch_draws)} '
              f'({max(catch_draws) - cut["last_draw"]} draws)')

    check('the first fill\'s and the catch-up\'s results files are the same, byte for byte',
          fill_master == catch_master)
    prod_master = raw['PROD'][0]
    prod_draws = lines_by_draw(prod_master)
    common = sorted(set(fill_draws) & set(prod_draws))
    differing = [number for number in common if fill_draws[number] != prod_draws[number]]
    print(f'{game}: PROD holds draws {min(prod_draws)} to {max(prod_draws)}; the first fill {min(fill_draws)} to '
          f'{max(fill_draws)}; {len(common)} draws in common, {len(differing)} of them with a different line'
          + (f' (the first: {differing[:5]})' if differing else ''))
    check('over every draw both hold, PROD\'s lines are the first fill\'s, byte for byte',
          bool(common) and not differing and common == list(range(min(common), max(common) + 1)))
    if max(prod_draws) == max(fill_draws):
        check('PROD\'s last draw is the first fill\'s, and the two results files are the same, byte for byte',
              prod_master == fill_master)
    else:
        print(f'{game}: PROD\'s last draw ({max(prod_draws)}) is not the first fill\'s ({max(fill_draws)}): the whole '
              f'files are not compared (they cover different draws); the draws in common above are')
    return wrong


def main(arguments: list[str]) -> int:
    """Check both games; return 0 PASS, 1 NOT AS EXPECTED, 2 a fault."""
    if len(arguments) != 3:
        print('usage: phase_c_check.py <C_empty tree> <C_behind tree> <PROD tree>')
        return 2
    empty, behind, prod = (Path(argument) for argument in arguments)
    try:
        sys.path[:0] = [str(empty / 'src'), str(empty / 'src' / 'methods')]
        from research.reader import accepted_last_line
        from _common.game_profiles import get_profile
        wrong = []
        for game in GAMES:
            wrong += check_game(game, empty, behind, prod, accepted_last_line, get_profile(game).first_draw)
    except Exception:
        traceback.print_exc()
        print('PHASE C CHECK: a fault (above); nothing was written')
        return 2
    if wrong:
        print('not as expected: ' + '; '.join(wrong))
        print('PHASE C CHECK: NOT AS EXPECTED')
        return 1
    print('PHASE C CHECK: PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
