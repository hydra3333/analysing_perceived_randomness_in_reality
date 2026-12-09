"""Phase B's count of a tree's records (the consolidated operational test plan, RAT-159), r1: what a tree holds just
before its install, just after it, and after its normal run, so that each step can be shown to have done what it
should to the tree's records, and nothing else.

What this file is for
    Phase B installs the RAT-158 build into DEV, QA and PROD. In DEV the proof that no science moved is direct
    (deploy/compare_science_with_backup.py, record by record). That tool is DEV's alone, so QA and PROD are checked
    by counts and records instead (the plan, phase B); DEV is counted too, for its ledgers and roster. Four commands:
      count <tree> <file>      keeps in <file> (outside the tree), and prints:
          - the four fingerprints of the software actually in the tree (research.code_identity's engine, updater
            and reporting fingerprints and deploy.tree_parts' launcher fingerprint: the project's own functions),
            and the engine its stored results were made with (code_identity.stored_fingerprint);
          - the methods the tree holds (src\\methods\\<family>\\<variant> with a VARIANT.json) and its
            establishment and retirement flags (every IN_PLACE_SINCE and I_AM_RETIRED, by SHA-256);
          - for each game: the results file and the ledger, each by SHA-256; the results checked whole by
            research.reader.check_results_bytes, and the ledger's last line by reader.accepted_last_line (its
            version and action); for each method folder of results\\research\\<game>\\variants, its forecast and
            score records (the lines of forecasts.jsonl and scores.jsonl, header lines left out); for each OV-1
            series (results\\research\\<game>\\ov1\\*.jsonl), its records and its first and last draw; and the
            report files held (results\\research\\<game>\\reports, by name) and REPORT_SETTINGS.ini (by SHA-256);
          - and refuses (exit 2) a roster or series that is not whole: each game's method folders must be the
            tree's methods, each with both files; the exploratory series must run from the draw after the game's
            first to the last draw on file; the prevailing series, if it has records, must run upward by one to
            the last draw on file.
      install <before> <after> requires of an install (or of DEV's rebuild): the engine of the stored results the
          old one before and the new one after; the four fingerprints after those of the RAT-158 build; the flags,
          the methods and every game's results file, ledger, last draw and version unchanged (the job ran with
          --no-update); every method's forecast and score records and every OV-1 series' records, first and last
          draw unchanged. Prints COUNTS: SAME, or COUNTS: NOT AS EXPECTED.
      run <before> <after> requires of a tree's normal run: the software, flags and methods unchanged; for each
          game, k new draws (k of 0 or more): the ledger one version on, its action UPDATE (k above 0) or
          NO_CHANGE (k of 0); the results file unchanged if k is 0; every method's forecast and score records k
          more; the exploratory series k more and ending at the last draw; the prevailing series, if it had
          records, k more and ending at the last draw. Where a game's last draw is that of phase C's first fill
          (POWERBALL 1594, OZLOTTO 1712) its results file must be phase C's byte for byte (entry 883); at another
          last draw that line says LOOK, and the result is LOOK (to be looked at; not a pass). Prints NORMAL RUN:
          AS EXPECTED, NOT AS EXPECTED, or LOOK.
      reports <one> <two> prints, for two counts of trees at the same last draws, the report files each holds and
          the names in one only, and the two REPORT_SETTINGS.ini: an observation, never a pass or a failure.
    This is a check by counts and records, weaker than DEV's direct comparison, and is said to be so: it cannot
    see a record whose content changed while its count did not (the plan, phase B).
    It reads only (refusing while the tree's lock exists), writes only the one file named on its command line,
    which must lie outside the tree, and prints counts, draw numbers, names and SHA-256s only.

How it is run (by the owner, in DEV's folder, with DEV's own Python)
    .venv\\Scripts\\python.exe -I -B ..\\exchange\\CLAUDE_WEB_TOOLS\\phaseB\\tree_counts.py count <tree> <file>
    ... install <before> <after>  |  ... run <before> <after>  |  ... reports <one> <two>
    Exit code: 0 COUNTED, COUNTS: SAME, NORMAL RUN: AS EXPECTED, or the reports observation; 1 NOT AS EXPECTED or
    LOOK; 2 refused or a fault (its account printed).

Which part of the design it carries out
    exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md (RAT-159), phase B, with the reviewer's
    points of decision log entry 857 and of the review of phase B r0 (B-B02, B-C01, B-C02).

Which of the project's own modules it uses
    research.reader (check_results_bytes, accepted_last_line), research.code_identity (the fingerprints),
    deploy.tree_parts (launcher_fingerprint) and _common.game_profiles (each game's first draw), from the software
    of DEV's folder it is run in (its src, src\\methods and deploy on the path): the RAT-158 build being installed.

What uses it
    exchange/Claude_PHASE_B_Owner_Steps_r1_20261209.md.
"""
from __future__ import annotations

import hashlib
import json
import sys
import traceback
from pathlib import Path

GAMES = ('POWERBALL', 'OZLOTTO')
FLAG_NAMES = ('IN_PLACE_SINCE', 'I_AM_RETIRED')
SERIES = ('exploratory', 'prevailing')
PARTS = ('engine', 'updater', 'reporting', 'launchers')
# The build of 7 December 2026 (afde996c), which QA and PROD run before phase B.
OLD = {'engine': 'dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7',
       'updater': '69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c',
       'reporting': 'db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce',
       'launchers': 'ffc68b25e2b8f6ce2ab3748b86db9ebf73d773bc919544c0004178f5ab1ccc5f'}
# The RAT-158 build (14bfffff), which phase B installs.
NEW = {'engine': '0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160',
       'updater': 'cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6',
       'reporting': 'db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce',
       'launchers': '107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626'}
# Phase C's first fill from the official source (entry 883): the results file at these last draws.
PHASE_C = {'POWERBALL': (1594, '7664ffc3561577f03049da68d3ac27c08ef01bb0c9fd40d66b515bb041286643'),
           'OZLOTTO': (1712, '268404ab18755ca356b78880553e4de851474246686c7b2990dec72dcbbaa1ca')}


class Refused(Exception):
    """The program will not do what was asked (a lock, a pair not accepted, a roster or series not whole, a file
    inside the tree): exit code 2."""


def sha256(data: bytes) -> str:
    """The SHA-256 of some bytes, in lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def records_of(path: Path) -> list:
    """The record lines of a research list (its header lines left out); [] if the file does not exist."""
    if not path.is_file():
        return []
    return [line for line in path.read_bytes().splitlines() if line.strip() and b'"line":"HEADER"' not in line]


def series_of(path: Path) -> list:
    """An OV-1 series: [its records, its first draw, its last draw] (None and None if it has no record)."""
    draws = [json.loads(line)['content']['draw'] for line in records_of(path)]
    for one, two in zip(draws, draws[1:]):
        if two != one + 1:
            raise Refused(f'{path}: draw {two} follows draw {one}; the series does not run upward by one.')
    return [len(draws), draws[0] if draws else None, draws[-1] if draws else None]


def methods_of(tree: Path) -> list:
    """The methods a tree holds, as '<family>/<variant>', in order."""
    return sorted(path.parent.relative_to(tree / 'src' / 'methods').as_posix()
                  for path in (tree / 'src' / 'methods').glob('*/*/VARIANT.json')
                  if not path.parent.parent.name.startswith('_'))


def count(tree: Path, output: Path) -> int:
    """Keep in `output` what the module's docstring lists; print a summary of it; COUNTED."""
    tree, output = tree.resolve(), output.resolve()
    if (tree / 'records' / 'TREE.lock').exists():
        raise Refused(f'{tree} holds its lock (records\\TREE.lock): a command is running there, or one was ended '
                      'and left it. Nothing was counted.')
    if tree == output or tree in output.parents:
        raise Refused(f'{output} lies inside the tree; name a file outside it.')
    if output.exists():
        raise Refused(f'{output} exists already; it is kept as it is. Name a new file.')
    here = Path.cwd()
    sys.path[:0] = [str(here / 'src'), str(here / 'src' / 'methods'), str(here / 'deploy')]
    from _common.game_profiles import get_profile
    from research import code_identity
    from research.reader import LedgerFault, ResultsRefused, accepted_last_line, check_results_bytes
    from tree_parts import launcher_fingerprint
    actual = {'engine': code_identity.infrastructure_fingerprint(tree),
              'updater': code_identity.updater_fingerprint(tree),
              'reporting': code_identity.reporting_fingerprint(tree), 'launchers': launcher_fingerprint(tree)}
    flags = sorted(path for path in (tree / 'src' / 'methods').rglob('*') if path.name in FLAG_NAMES)
    settings = tree / 'REPORT_SETTINGS.ini'
    kept = {'tree': str(tree), 'stored_engine': code_identity.stored_fingerprint(tree), 'software': actual,
            'flags': {path.relative_to(tree).as_posix(): sha256(path.read_bytes()) for path in flags},
            'methods': methods_of(tree),
            'report_settings': sha256(settings.read_bytes()) if settings.is_file() else None, 'games': {}}
    print(f'{tree}:')
    print(f'  the engine of its stored results: {kept["stored_engine"]}')
    for part in PARTS:
        print(f'  the {part} in the tree: {actual[part]}')
    print(f'  methods: {len(kept["methods"])} (SHA-256 of their list '
          f'{sha256(json.dumps(kept["methods"]).encode("ascii"))[:12]}...); establishment and retirement flags: '
          f'{len(flags)} (SHA-256 of their list '
          f'{sha256(json.dumps(kept["flags"], sort_keys=True).encode("ascii"))[:12]}...); REPORT_SETTINGS.ini: '
          f'{kept["report_settings"] or "none"}')
    for game in GAMES:
        master = (tree / 'source_data' / f'{game}_results_master.csv').read_bytes()
        ledger = (tree / 'source_data' / f'{game}_results_master_ledger.csv').read_bytes()
        try:
            last_draw = check_results_bytes(master, game, f'{game}_results_master.csv')
            last = accepted_last_line(ledger, master)
        except (LedgerFault, ResultsRefused) as fault:
            raise Refused(f'{game}: the results are not accepted: {fault}') from None
        research = tree / 'results' / 'research' / game
        folders = sorted(path for path in (research / 'variants').glob('*/*') if path.is_dir())
        names = [path.relative_to(research / 'variants').as_posix() for path in folders]
        if names != kept['methods']:
            raise Refused(f'{game}: its method folders are not the tree\'s methods ({len(names)} folders, '
                          f'{len(kept["methods"])} methods).')
        lines = {}
        for name, folder in zip(names, folders):
            if not ((folder / 'forecasts.jsonl').is_file() and (folder / 'scores.jsonl').is_file()):
                raise Refused(f'{game}: {name} lacks forecasts.jsonl or scores.jsonl.')
            lines[name] = [len(records_of(folder / 'forecasts.jsonl')), len(records_of(folder / 'scores.jsonl'))]
        series = {which: series_of(research / 'ov1' / f'{which}.jsonl') for which in SERIES}
        first = get_profile(game).first_draw
        if series['exploratory'] != [last_draw - first, first + 1, last_draw]:
            raise Refused(f'{game}: the exploratory series {series["exploratory"]} is not draws {first + 1} to '
                          f'{last_draw}.')
        if series['prevailing'][0] and series['prevailing'][2] != last_draw:
            raise Refused(f'{game}: the prevailing series ends at draw {series["prevailing"][2]}, not {last_draw}.')
        reports = sorted(path.relative_to(research / 'reports').as_posix()
                         for path in (research / 'reports').rglob('*') if path.is_file())
        kept['games'][game] = {'results_sha256': sha256(master), 'ledger_sha256': sha256(ledger),
                               'last_draw': last_draw, 'ledger_version': int(last['version']),
                               'ledger_action': last['action'], 'lines': lines, 'series': series,
                               'reports': reports}
        print(f'{game}: accepted results through draw {last_draw}, SHA-256 {sha256(master)}; ledger version '
              f'{last["version"]} ({last["action"]}), SHA-256 {sha256(ledger)}')
        print(f'{game}: {len(names)} method folders (the tree\'s methods), {sum(a for a, _ in lines.values())} '
              f'forecast records, {sum(b for _, b in lines.values())} score records; OV-1 exploratory '
              f'{series["exploratory"][0]} records (draws {series["exploratory"][1]} to {series["exploratory"][2]}),'
              f' prevailing {series["prevailing"][0]} records' + (f' (draws {series["prevailing"][1]} to '
                                                                  f'{series["prevailing"][2]})'
                                                                  if series['prevailing'][0] else '')
              + f'; {len(reports)} report files held')
    output.write_text(json.dumps(kept, indent=1, sort_keys=True), encoding='ascii', newline='\r\n')
    print(f'COUNTED: {output}')
    return 0


class Checks:
    """Prints each check as ': yes' or ': NO', and remembers the failures and the lines to be looked at."""

    def __init__(self):
        self.wrong, self.look = [], []

    def __call__(self, name: str, held: bool) -> None:
        print(f'  {name}: {"yes" if held else "NO"}')
        if not held:
            self.wrong.append(name)

    def to_look_at(self, name: str) -> None:
        print(f'  {name}: LOOK')
        self.look.append(name)


def load(path: Path) -> dict:
    """A count kept by `count`."""
    return json.loads(path.read_text(encoding='ascii'))


def same_software_and_methods(check: Checks, one: dict, two: dict) -> None:
    """The checks an install and a normal run share: the tree, the flags and the methods unchanged."""
    check('the same tree', one['tree'] == two['tree'])
    check(f'the establishment and retirement flags unchanged ({len(one["flags"])} and {len(two["flags"])})',
          one['flags'] == two['flags'])
    check(f'the methods unchanged ({len(one["methods"])} and {len(two["methods"])})',
          one['methods'] == two['methods'])
    for part in PARTS:
        check(f'the {part} in the tree after: the RAT-158 build\'s ({two["software"][part][:12]}...)',
              two['software'][part] == NEW[part])


def install(before: Path, after: Path) -> int:
    """Compare a tree's counts before and after its install (or DEV's rebuild): COUNTS: SAME or NOT AS EXPECTED."""
    one, two = load(before), load(after)
    check = Checks()
    print(f'{one["tree"]}, before and after:')
    same_software_and_methods(check, one, two)
    check(f'the engine of the stored results before is the old one ({str(one["stored_engine"])[:12]}...)',
          one['stored_engine'] == OLD['engine'])
    check(f'the engine of the stored results after is the new one ({str(two["stored_engine"])[:12]}...)',
          two['stored_engine'] == NEW['engine'])
    for game in GAMES:
        a, b = one['games'][game], two['games'][game]
        for key, words in (('results_sha256', 'the results file (SHA-256)'), ('ledger_sha256', 'the ledger (SHA-256)'),
                           ('last_draw', 'the last draw'), ('ledger_version', 'the ledger version')):
            check(f'{game}: {words} unchanged ({a[key]})', a[key] == b[key])
        changed = sorted(name for name in a['lines'] if a['lines'][name] != b['lines'].get(name))
        check(f'{game}: every method\'s forecast and score records unchanged ({len(a["lines"])} methods; '
              f'{sum(x for x, _ in a["lines"].values())} and {sum(y for _, y in a["lines"].values())} records'
              + (f'; changed: {", ".join(changed[:5])}' if changed else '') + ')', not changed)
        for which in SERIES:
            check(f'{game}: the OV-1 {which} series unchanged (records, first, last: {a["series"][which]} and '
                  f'{b["series"][which]})', a['series'][which] == b['series'][which])
        print(f'  {game}: report files held: {len(a["reports"])} before and {len(b["reports"])} after '
              f'(an observation)')
    if check.wrong:
        print('COUNTS: NOT AS EXPECTED')
        return 1
    print('COUNTS: SAME (by counts and records; not a record-by-record comparison)')
    return 0


def run(before: Path, after: Path) -> int:
    """Compare a tree's counts before and after its normal run: NORMAL RUN: AS EXPECTED, NOT AS EXPECTED or LOOK."""
    one, two = load(before), load(after)
    check = Checks()
    print(f'{one["tree"]}, before and after its normal run:')
    same_software_and_methods(check, one, two)
    check(f'the engine of the stored results unchanged, the new one ({str(two["stored_engine"])[:12]}...)',
          one['stored_engine'] == two['stored_engine'] == NEW['engine'])
    for game in GAMES:
        a, b = one['games'][game], two['games'][game]
        k = b['last_draw'] - a['last_draw']
        print(f'  {game}: draws {a["last_draw"]} before and {b["last_draw"]} after: {k} new')
        check(f'{game}: no draw lost', k >= 0)
        check(f'{game}: the ledger one version on ({a["ledger_version"]} and {b["ledger_version"]})',
              b['ledger_version'] == a['ledger_version'] + 1)
        action = 'UPDATE' if k > 0 else 'NO_CHANGE'
        check(f'{game}: the ledger\'s last action {action} ({b["ledger_action"]})', b['ledger_action'] == action)
        if k == 0:
            check(f'{game}: the results file unchanged', a['results_sha256'] == b['results_sha256'])
        horizon, expected = PHASE_C[game]
        if b['last_draw'] == horizon:
            check(f'{game}: the results file is phase C\'s first fill through draw {horizon} ({expected[:12]}...)',
                  b['results_sha256'] == expected)
        else:
            check.to_look_at(f'{game}: last draw {b["last_draw"]}, not phase C\'s {horizon}: the results file '
                             f'{b["results_sha256"][:12]}... is not compared with phase C\'s')
        wrong = sorted(name for name in a['lines'] if [x + k for x in a['lines'][name]] != b['lines'].get(name))
        check(f'{game}: every method\'s forecast and score records {k} more'
              + (f' (not so: {", ".join(wrong[:5])})' if wrong else ''), not wrong)
        ex_a, ex_b = a['series']['exploratory'], b['series']['exploratory']
        check(f'{game}: the OV-1 exploratory series {k} more, ending at draw {b["last_draw"]} ({ex_a} and {ex_b})',
              ex_b[0] == ex_a[0] + k and ex_b[2] == b['last_draw'])
        pr_a, pr_b = a['series']['prevailing'], b['series']['prevailing']
        if pr_a[0]:
            check(f'{game}: the OV-1 prevailing series {k} more, ending at draw {b["last_draw"]} ({pr_a} and '
                  f'{pr_b})', pr_b[0] == pr_a[0] + k and pr_b[2] == b['last_draw'])
        else:
            print(f'  {game}: the OV-1 prevailing series had no record before; after: {pr_b} (an observation)')
    if check.wrong:
        print('NORMAL RUN: NOT AS EXPECTED')
        return 1
    if check.look:
        print('NORMAL RUN: LOOK (every check held, but the lines marked LOOK are to be looked at; not a pass)')
        return 1
    print('NORMAL RUN: AS EXPECTED (by counts and records)')
    return 0


def reports(first: Path, second: Path) -> int:
    """Print what two counts' report files and report settings show side by side: an observation only."""
    one, two = load(first), load(second)
    print(f'Reports held: {one["tree"]} (one) and {two["tree"]} (two):')
    print(f'  REPORT_SETTINGS.ini: one {one["report_settings"] or "none"}; two {two["report_settings"] or "none"}')
    for game in GAMES:
        a, b = one['games'][game], two['games'][game]
        only_a, only_b = sorted(set(a['reports']) - set(b['reports'])), sorted(set(b['reports']) - set(a['reports']))
        print(f'  {game}: last draws {a["last_draw"]} and {b["last_draw"]}; report files {len(a["reports"])} and '
              f'{len(b["reports"])}; in one only {len(only_a)}, in two only {len(only_b)}')
        for name in only_a[:20]:
            print(f'    one only: {name}')
        for name in only_b[:20]:
            print(f'    two only: {name}')
    print('REPORTS COMPARED (an observation, not a pass or a failure)')
    return 0


def main(arguments: list[str]) -> int:
    """Run one command; return 0, 1 or 2."""
    try:
        if len(arguments) == 3 and arguments[0] == 'count':
            return count(Path(arguments[1]), Path(arguments[2]))
        commands = {'install': install, 'run': run, 'reports': reports}
        if len(arguments) == 3 and arguments[0] in commands:
            return commands[arguments[0]](Path(arguments[1]), Path(arguments[2]))
        print('usage: tree_counts.py count <tree> <file> | install <before> <after> | run <before> <after> | '
              'reports <one> <two>')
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
