"""Phase C's checks (the consolidated operational test plan, RAT-159): the owner's real first fill and real catch-up
in the two throwaway trees TASK_T047 made; the catch-up tree checked before, and both trees checked after.

What this file is for
    In phase C the owner runs the results updater himself, once in each of A4's two trees under
    D:\\DELETE_ME\\a_p_r_i_r\\T047\\: a FIRST FILL in C_empty\\c_DEV (no results; the updater fetches each game from its
    first draw) and a CATCH-UP in C_behind\\c_DEV (each game's real accepted results cut before 1 June 2026, with a
    one-line test ledger; the updater fetches from the last accepted draw). This program reads only and writes
    nothing anywhere. It prints counts, draw numbers, dates and SHA-256s only, never a draw's drawn numbers.
    - `preflight <C_behind tree>`, before either real run: each game's cut results file and test ledger in C_behind
      are byte for byte what TASK_T047 step 59 wrote (their full SHA-256s, CUT below; REPORT_T047).
    - `after <C_empty tree> <C_behind tree> <PROD tree>`, after both runs, for each game:
      - each of the three results files is a whole file of the game (the reader's own check_results_bytes: ASCII,
        the game's header, draws upward by one from the game's first draw, so no gap and no repeat); the two new
        files end every line with CRLF;
      - each of the three pairs is accepted by the check of the ledger's last line the new build uses
        (research.reader.accepted_last_line);
      - the first fill's ledger is one line: version 1, INIT, adding every draw of the file, no backup, the
        updater's note for a clean first fill (0 date warnings), its grab file there with the SHA-256 the ledger
        records and, being the same draws, byte for byte the results file;
      - the catch-up's ledger is TASK_T047's test line unchanged (the header and that line as written then, by
        their SHA-256) and then one line: version 2, UPDATE, adding the draws from the cut's last + 1 to the end
        (their count right), the updater's note for a clean catch-up, its backup the cut itself and its grab file
        there, each with the SHA-256 the ledger records;
      - the catch-up's results file begins with the cut, byte for byte;
      - the two new results files are the same, byte for byte (the same draws fetched on the same day: every line,
        so the order, the dates and every other field of each draw, agree);
      - over the draws both hold (from the game's first to the lower of the two last draws, which the whole-file
        check above makes certain), PROD's lines are the first fill's, byte for byte; and, if PROD's last draw is
        the first fill's, the two files are the same.
    Ledgers are not compared with each other or with PROD's as wholes: each records its own history of how its
    results were obtained, so they differ by design (the reviewer's direction for phase C). This is a check of the
    stated evidence of two runs, not an independent audit of the science or of every field of every draw (the
    updater checks each draw itself when it writes, and reads the pair back).

How it is run (by the owner, in a plain Command Prompt window, with the real DEV tree's Python as the interpreter
only)
    "<DEV>\\.venv\\Scripts\\python.exe" -I -B "<repository>\\exchange\\CLAUDE_WEB_TOOLS\\phaseC\\phase_c_check.py"
        preflight <C_behind tree>
    "<DEV>\\.venv\\Scripts\\python.exe" -I -B "<repository>\\exchange\\CLAUDE_WEB_TOOLS\\phaseC\\phase_c_check.py"
        after <C_empty tree> <C_behind tree> <PROD tree>
    Exit code: 0 PASS; 1 NOT AS EXPECTED; 2 a fault or a wrong command line (its account printed).

Which part of the design it carries out
    exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md (RAT-159), phase C, with the reviewer's
    phase C directions (exchange/ChatGPT_TASK_T047_Report_Review_v0_1_20261209.md and
    exchange/ChatGPT_PHASE_C_Owner_Steps_r0_Review_v0_1_20261209.md: C-B01, C-B02, C-C01); RAT-157 section 2.4 (the
    first fill's ledger line) and update_game (the catch-up's UPDATE line).

Which of the project's own modules it uses
    research.reader (accepted_last_line, check_results_bytes, LedgerFault, ResultsRefused) and _common.game_profiles
    (get_profile), from the copy of the software in C_empty, which TASK_T047 showed to be DEV's commit 14bfffff by
    its four fingerprints (`after` only; `preflight` uses none).

What uses it
    exchange/Claude_PHASE_C_Owner_Steps_r1_20261209.md.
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
# The notes the updater writes on a clean run (first_fill and update_game in src/updater/results_updater.py).
FIRST_FILL_NOTE = 'first fill from the official source; no earlier results to compare; 0 date warnings'
CATCH_UP_NOTE = '1 overlapping draws matched; 0 date warnings'


class Checks:
    """The checks of one run: each printed as it is made; those that did not hold are kept in .wrong."""

    def __init__(self) -> None:
        self.wrong: list[str] = []

    def check(self, game: str, name: str, held: bool) -> bool:
        """Print one check of a game, for example "POWERBALL:   the first fill's ledger is one line: yes"; return
        whether it held."""
        print(f'{game}:   {name}: {"yes" if held else "NO"}')
        if not held:
            self.wrong.append(f'{game}: {name}')
        return held


def sha256(data: bytes) -> str:
    """The SHA-256 of some bytes, in lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def file_sha(path: Path | None) -> str | None:
    """The SHA-256 of a file, or None if no path is given or the file is not there."""
    return sha256(path.read_bytes()) if path is not None and path.is_file() else None


def ledger_rows(raw: bytes) -> list[dict]:
    """The lines of a ledger after its header, as dictionaries keyed by the header's names."""
    return list(csv.DictReader(io.StringIO(raw.decode('ascii'), newline='')))


def records(raw: bytes) -> list[bytes]:
    """The lines of a results file after its header, without their line ends; used only on a file that
    check_results_bytes has accepted, so that the line at index i is the game's first draw + i."""
    return [line.rstrip(b'\r') for line in raw.split(b'\n')[1:] if line]


def all_crlf(raw: bytes) -> bool:
    """True if every line of the bytes ends with CRLF and nothing follows the last line end."""
    return raw.endswith(b'\r\n') and raw.count(b'\n') == raw.count(b'\r\n')


def kept_file(tree: Path, folder: str, name: str) -> Path | None:
    """The file a ledger line names in source_data\\<folder>, or None if the line names none."""
    return tree / 'source_data' / folder / name if name else None


def preflight(behind: Path) -> int:
    """Before either real run: C_behind's two pairs are byte for byte what TASK_T047 step 59 wrote."""
    checks = Checks()
    for game in GAMES:
        for kind, name in (('master', RESULTS_NAME), ('ledger', LEDGER_NAME)):
            path = behind / 'source_data' / name.format(game=game)
            found = file_sha(path)
            print(f'{game}: {path}: SHA-256 {found}')
            checks.check(game, f'the {"cut results file" if kind == "master" else "test ledger"} is TASK_T047\'s, '
                               f'byte for byte (SHA-256 {CUT[game][kind + "_sha256"]})',
                         found == CUT[game][kind + '_sha256'])
    return verdict(checks, 'PREFLIGHT')


def files_sound(game: str, trees: dict, reader, first_draw: int, checks: Checks) -> dict | None:
    """Each tree's results file whole, the two new ones CRLF, and each pair accepted; returns each tree's (results,
    ledger) bytes, or None if any check failed (the later checks of the game are then not made)."""
    raw, sound = {}, True
    for label, tree in trees.items():
        master = (tree / 'source_data' / RESULTS_NAME.format(game=game)).read_bytes()
        ledger = (tree / 'source_data' / LEDGER_NAME.format(game=game)).read_bytes()
        raw[label] = (master, ledger)
        try:
            last_on_file = reader.check_results_bytes(master, game, f'{label} {game}')
        except reader.ResultsRefused as fault:
            print(f'{game}: {label}: {fault}')
            last_on_file = None
        sound &= checks.check(game, f'the {label} results file is a whole file of the game (its header; draws upward '
                                    f'by one from {first_draw}, no gap, no repeat)', last_on_file is not None)
        if label != 'PROD':
            sound &= checks.check(game, f'the {label} results file ends every line with CRLF', all_crlf(master))
        try:
            last = reader.accepted_last_line(ledger, master)
            print(f'{game}: {label} ({tree}): draws {last["first_draw"]} to {last["last_draw"]}, '
                  f'{last["draw_count"]} draws, ledger version {last["version"]}, results SHA-256 {sha256(master)}')
            accepted = last_on_file is not None and int(last['last_draw']) == last_on_file
        except reader.LedgerFault as fault:
            print(f'{game}: {label}: its pair is not accepted: {fault}')
            accepted = False
        sound &= checks.check(game, f'the {label} pair is accepted by the check of the ledger\'s last line', accepted)
    if not sound:
        print(f'{game}: the remaining checks of this game are not made (a file above is not accepted)')
        return None
    return raw


def check_first_fill(game: str, tree: Path, master: bytes, ledger: bytes, first_draw: int, checks: Checks) -> int:
    """The first fill's ledger and grab; returns its last draw."""
    lines = records(master)
    last_draw = first_draw + len(lines) - 1
    rows = ledger_rows(ledger)
    print(f'{game}: the first fill\'s ledger: {len(rows)} line(s): '
          + '; '.join(f'version {row["version"]} {row["action"]}' for row in rows))
    if checks.check(game, 'the first fill\'s ledger is one line', len(rows) == 1):
        row = rows[0]
        checks.check(game, f'that line is version 1, INIT, adding draws {first_draw} to {last_draw} ({len(lines)} '
                           f'draws), with no backup',
                     row['version'] == '1' and row['action'] == 'INIT' and row['first_draw'] == str(first_draw)
                     and row['last_draw'] == str(last_draw) and row['draw_count'] == str(len(lines))
                     and row['added_count'] == str(len(lines)) and row['added_first'] == str(first_draw)
                     and row['added_last'] == str(last_draw) and not row['backup_file']
                     and not row['backup_sha256'] and bool(row['tool_sha256']))
        checks.check(game, f'its note is the updater\'s for a clean first fill ("{FIRST_FILL_NOTE}")',
                     row['note'] == FIRST_FILL_NOTE)
        checks.check(game, 'its grab file is there with the SHA-256 the ledger records, the same bytes as the results '
                           'file', file_sha(kept_file(tree, 'grabs', row['grab_file'])) == row['grab_sha256']
                     == sha256(master))
    return last_draw


def check_catch_up(game: str, tree: Path, master: bytes, ledger: bytes, first_draw: int, checks: Checks) -> int:
    """The catch-up's ledger, backup, grab and kept cut; returns its last draw."""
    lines = records(master)
    last_draw = first_draw + len(lines) - 1
    rows = ledger_rows(ledger)
    cut = CUT[game]
    print(f'{game}: the catch-up\'s ledger: {len(rows)} line(s): '
          + '; '.join(f'version {row["version"]} {row["action"]}' for row in rows))
    if checks.check(game, 'the catch-up\'s ledger is two lines', len(rows) == 2):
        test, update = rows
        header_and_test = b'\r\n'.join(ledger.split(b'\r\n')[:2]) + b'\r\n'
        checks.check(game, 'its first line is TASK_T047\'s test line, unchanged (the header and that line as written '
                           'then, by their SHA-256)',
                     sha256(header_and_test) == cut['ledger_sha256'] and test['note'] == TEST_NOTE
                     and test['master_sha256'] == cut['master_sha256'])
        added = last_draw - cut['last_draw']
        checks.check(game, f'its second line is version 2, UPDATE, adding draws {cut["last_draw"] + 1} to {last_draw} '
                           f'({added} draws)',
                     update['version'] == '2' and update['action'] == 'UPDATE'
                     and update['first_draw'] == str(first_draw) and update['last_draw'] == str(last_draw)
                     and update['draw_count'] == str(len(lines)) and update['added_count'] == str(added)
                     and update['added_first'] == str(cut['last_draw'] + 1) and update['added_last'] == str(last_draw)
                     and bool(update['tool_sha256']))
        checks.check(game, f'its note is the updater\'s for a clean catch-up ("{CATCH_UP_NOTE}")',
                     update['note'] == CATCH_UP_NOTE)
        checks.check(game, 'its backup is the cut itself, with the SHA-256 the ledger records',
                     file_sha(kept_file(tree, 'backups', update['backup_file'])) == update['backup_sha256']
                     == cut['master_sha256'])
        checks.check(game, 'its grab file is there with the SHA-256 the ledger records',
                     bool(update['grab_sha256'])
                     and file_sha(kept_file(tree, 'grabs', update['grab_file'])) == update['grab_sha256'])
    kept = 1 + cut['last_draw'] - first_draw + 1
    prefix = b'\r\n'.join(master.split(b'\r\n')[:kept]) + b'\r\n'
    checks.check(game, 'the catch-up\'s results file begins with the cut, byte for byte',
                 sha256(prefix) == cut['master_sha256'])
    return last_draw


def check_game(game: str, trees: dict, reader, first_draw: int, checks: Checks) -> None:
    """Every check of one game after both runs (the module's docstring lists them)."""
    raw = files_sound(game, trees, reader, first_draw, checks)
    if raw is None:
        return
    fill_master, catch_master, prod_master = raw['first fill'][0], raw['catch-up'][0], raw['PROD'][0]
    fill_last = check_first_fill(game, trees['first fill'], fill_master, raw['first fill'][1], first_draw, checks)
    catch_last = check_catch_up(game, trees['catch-up'], catch_master, raw['catch-up'][1], first_draw, checks)
    checks.check(game, f'the first fill\'s and the catch-up\'s results files are the same, byte for byte (draws '
                       f'{first_draw} to {fill_last} and {first_draw} to {catch_last})', fill_master == catch_master)
    fill_lines, prod_lines = records(fill_master), records(prod_master)
    prod_last = first_draw + len(prod_lines) - 1
    common = min(len(fill_lines), len(prod_lines))
    differing = [first_draw + index for index in range(common) if fill_lines[index] != prod_lines[index]]
    print(f'{game}: PROD holds draws {first_draw} to {prod_last}; the first fill {first_draw} to {fill_last}; {common} '
          f'draws in common, {len(differing)} of them with a different line'
          + (f' (the first: {differing[:5]})' if differing else ''))
    checks.check(game, 'over every draw both hold, PROD\'s lines are the first fill\'s, byte for byte',
                 common > 0 and not differing)
    if prod_last == fill_last:
        checks.check(game, 'PROD\'s last draw is the first fill\'s, and the two results files are the same, byte for '
                           'byte', prod_master == fill_master)
    else:
        print(f'{game}: PROD\'s last draw ({prod_last}) is not the first fill\'s ({fill_last}): the whole files are '
              f'not compared (they cover different draws); the draws in common above are')


def after(empty: Path, behind: Path, prod: Path) -> int:
    """After both runs: every check of check_game, for both games."""
    sys.path[:0] = [str(empty / 'src'), str(empty / 'src' / 'methods')]
    from research import reader
    from _common.game_profiles import get_profile
    checks = Checks()
    trees = {'first fill': empty, 'catch-up': behind, 'PROD': prod}
    for game in GAMES:
        check_game(game, trees, reader, get_profile(game).first_draw, checks)
    return verdict(checks, 'PHASE C CHECK')


def verdict(checks: Checks, name: str) -> int:
    """Print the verdict line, for example "PHASE C CHECK: PASS", and return the exit code."""
    if checks.wrong:
        print('not as expected: ' + '; '.join(checks.wrong))
        print(f'{name}: NOT AS EXPECTED')
        return 1
    print(f'{name}: PASS')
    return 0


def main(arguments: list[str]) -> int:
    """Run preflight or after; return 0 PASS, 1 NOT AS EXPECTED, 2 a fault or a wrong command line."""
    try:
        if len(arguments) == 2 and arguments[0] == 'preflight':
            return preflight(Path(arguments[1]))
        if len(arguments) == 4 and arguments[0] == 'after':
            return after(Path(arguments[1]), Path(arguments[2]), Path(arguments[3]))
        print('usage: phase_c_check.py preflight <C_behind tree> | after <C_empty tree> <C_behind tree> <PROD tree>')
        return 2
    except Exception:
        traceback.print_exc()
        print('PHASE C: a fault (above); nothing was written')
        return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
