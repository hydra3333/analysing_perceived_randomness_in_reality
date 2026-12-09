"""Phase B's count of a tree's records (the consolidated operational test plan, RAT-159): what QA or PROD holds just
before its install, and the same just after, so that the install can be shown to have made the same number of
records again from the same accepted results.

What this file is for
    Phase B installs the RAT-158 build into DEV, QA and PROD. In DEV the proof that no science moved is direct
    (deploy/compare_science_with_backup.py, record by record). That tool is DEV's alone, so QA and PROD are checked
    by counts and records instead (the plan, phase B): this program, run once before `Install.bat <tree>` and once
    after it, keeps and compares, for each game:
      - the accepted results: the results file's SHA-256, its last draw, and the ledger's version (by the reader's
        own check of the ledger's last line, research.reader.accepted_last_line, which must accept the pair);
      - the engine the stored results were made with (results\\research\\INFRASTRUCTURE);
      - the number of method folders, of forecast lines and of score lines (every forecasts.jsonl and scores.jsonl
        under results\\research\\<game>\\variants), and the lines of each OV-1 series file (results\\research\\<game>
        \\ov1\\*.jsonl);
      - the methods' establishment and retirement flags (every IN_PLACE_SINCE and I_AM_RETIRED under src\\methods,
        by SHA-256).
    `compare` then requires: the accepted results the same (an install's job runs with --no-update); every count
    the same; the flags the same; the engine changed from the old one to the new one named. This is a check by
    counts and records, weaker than DEV's direct comparison, and is said to be so: it cannot see a record whose
    content changed while its count did not (the plan, phase B).
    It reads only (refusing while the tree's lock exists), writes only the one file named on its command line,
    which must lie outside the tree, and prints counts, draw numbers and SHA-256s only.

How it is run (by the owner, in DEV's folder, with DEV's own Python)
    .venv\\Scripts\\python.exe -I -B <repository>\\exchange\\CLAUDE_WEB_TOOLS\\phaseB\\tree_counts.py
        count <tree> <file to write>
    .venv\\Scripts\\python.exe -I -B <repository>\\exchange\\CLAUDE_WEB_TOOLS\\phaseB\\tree_counts.py
        compare <file before> <file after> <old engine fingerprint> <new engine fingerprint>
    Exit code: 0 COUNTED, or COUNTS: SAME; 1 COUNTS: NOT AS EXPECTED; 2 refused or a fault (its account printed).

Which part of the design it carries out
    exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md (RAT-159), phase B ("QA and PROD ... a check
    by counts and records"), with the reviewer's task-level point of decision log entry 857 (QA and PROD by their
    own expected counts).

Which of the project's own modules it uses
    research.reader (accepted_last_line, LedgerFault), from the software of DEV's folder it is run in (its src and
    src\\methods on the path), which is the RAT-158 build being installed.

What uses it
    exchange/Claude_PHASE_B_Owner_Steps_r0_20261209.md.
"""
from __future__ import annotations

import hashlib
import json
import sys
import traceback
from pathlib import Path

GAMES = ('POWERBALL', 'OZLOTTO')
FLAG_NAMES = ('IN_PLACE_SINCE', 'I_AM_RETIRED')


class Refused(Exception):
    """The program will not do what was asked (a lock, a pair not accepted, a file inside the tree): exit code 2."""


def sha256(data: bytes) -> str:
    """The SHA-256 of some bytes, in lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def line_count(path: Path) -> int:
    """The number of lines of a text file (its line ends counted)."""
    return path.read_bytes().count(b'\n')


def engine_of(tree: Path) -> str | None:
    """The engine fingerprint a tree's stored results were made with, from results\\research\\INFRASTRUCTURE."""
    path = tree / 'results' / 'research' / 'INFRASTRUCTURE'
    if not path.is_file():
        return None
    for line in path.read_text(encoding='ascii').splitlines():
        key, _, value = line.partition('=')
        if key.strip() == 'fingerprint':
            return value.strip()
    return None


def count(tree: Path, output: Path) -> int:
    """Keep in `output` what the module's docstring lists, for each game; print it; COUNTED."""
    tree, output = tree.resolve(), output.resolve()
    if (tree / 'records' / 'TREE.lock').exists():
        raise Refused(f'{tree} holds its lock (records\\TREE.lock): a command is running there, or one was ended '
                      'and left it. Nothing was counted.')
    if tree == output or tree in output.parents:
        raise Refused(f'{output} lies inside the tree; name a file outside it.')
    sys.path[:0] = [str(Path.cwd() / 'src'), str(Path.cwd() / 'src' / 'methods')]
    from research.reader import LedgerFault, accepted_last_line
    kept = {'tree': str(tree), 'engine': engine_of(tree), 'games': {}}
    flags = sorted(path for path in (tree / 'src' / 'methods').rglob('*') if path.name in FLAG_NAMES)
    kept['flags'] = {path.relative_to(tree).as_posix(): sha256(path.read_bytes()) for path in flags}
    print(f'{tree}: the engine of its stored results {kept["engine"]}; {len(flags)} establishment and retirement '
          f'flags, SHA-256 of their list {sha256(json.dumps(kept["flags"], sort_keys=True).encode("ascii"))}')
    for game in GAMES:
        master = (tree / 'source_data' / f'{game}_results_master.csv').read_bytes()
        ledger = (tree / 'source_data' / f'{game}_results_master_ledger.csv').read_bytes()
        try:
            last = accepted_last_line(ledger, master)
        except LedgerFault as fault:
            raise Refused(f'{game}: the pair is not accepted: {fault}') from None
        research = tree / 'results' / 'research' / game
        folders = [path for path in (research / 'variants').glob('*/*') if path.is_dir()]
        forecasts = sum(line_count(path / 'forecasts.jsonl') for path in folders
                        if (path / 'forecasts.jsonl').is_file())
        scores = sum(line_count(path / 'scores.jsonl') for path in folders if (path / 'scores.jsonl').is_file())
        ov1 = {path.name: line_count(path) for path in sorted((research / 'ov1').glob('*.jsonl'))}
        kept['games'][game] = {'results_sha256': sha256(master), 'last_draw': int(last['last_draw']),
                               'ledger_version': int(last['version']), 'method_folders': len(folders),
                               'forecast_lines': forecasts, 'score_lines': scores, 'ov1_lines': ov1}
        print(f'{game}: accepted results through draw {last["last_draw"]}, ledger version {last["version"]}, '
              f'SHA-256 {sha256(master)}; {len(folders)} method folders, {forecasts} forecast lines, {scores} score '
              f'lines; OV-1 lines ' + ', '.join(f'{name} {lines}' for name, lines in ov1.items()))
    output.write_text(json.dumps(kept, indent=1, sort_keys=True), encoding='ascii', newline='\r\n')
    print(f'COUNTED: {output}')
    return 0


def compare(before: Path, after: Path, old_engine: str, new_engine: str) -> int:
    """Compare two counts of one tree made before and after its install: COUNTS: SAME, or NOT AS EXPECTED."""
    one = json.loads(before.read_text(encoding='ascii'))
    two = json.loads(after.read_text(encoding='ascii'))
    wrong = []

    def check(name: str, held: bool) -> None:
        print(f'  {name}: {"yes" if held else "NO"}')
        if not held:
            wrong.append(name)

    print(f'{one["tree"]} before and {two["tree"]} after:')
    check('the same tree', one['tree'] == two['tree'])
    check(f'the engine was {old_engine[:12]}... before ({str(one["engine"])[:12]}...)', one['engine'] == old_engine)
    check(f'the engine is {new_engine[:12]}... after ({str(two["engine"])[:12]}...)', two['engine'] == new_engine)
    check(f'the establishment and retirement flags are the same ({len(one["flags"])} and {len(two["flags"])})',
          one['flags'] == two['flags'])
    for game in GAMES:
        a, b = one['games'][game], two['games'][game]
        for key, words in (('results_sha256', 'the accepted results file (SHA-256)'), ('last_draw', 'its last draw'),
                           ('ledger_version', 'its ledger version'), ('method_folders', 'the method folders'),
                           ('forecast_lines', 'the forecast lines'), ('score_lines', 'the score lines'),
                           ('ov1_lines', 'the OV-1 lines of each series')):
            check(f'{game}: {words}: {a[key]} and {b[key]}', a[key] == b[key])
    if wrong:
        print('COUNTS: NOT AS EXPECTED')
        return 1
    print('COUNTS: SAME (by counts and records; not a record-by-record comparison)')
    return 0


def main(arguments: list[str]) -> int:
    """Run count or compare; return 0, 1 or 2."""
    try:
        if len(arguments) == 3 and arguments[0] == 'count':
            return count(Path(arguments[1]), Path(arguments[2]))
        if len(arguments) == 5 and arguments[0] == 'compare':
            return compare(Path(arguments[1]), Path(arguments[2]), arguments[3], arguments[4])
        print('usage: tree_counts.py count <tree> <file> | compare <before> <after> <old engine> <new engine>')
        return 2
    except Refused as refusal:
        print(f'REFUSED: {refusal}')
        return 2
    except Exception:
        traceback.print_exc()
        print('A FAULT: nothing was changed in the tree')
        return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
