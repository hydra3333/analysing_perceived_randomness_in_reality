"""R-052 stage 2, the count: for which draws does a tree hold ranking CSVs, and how large are they?

What this file is for
    A read-only count, run by the project owner in one tree. For each game and each of the three kinds of ranking
    CSV it says which draws have a file, which draws that should have one do not, and the total size. It also gives
    the sizes of the other stored results, for the estimate of the database's size.
    What it reads: each game's REPORT_INVENTORY.json, and the names and sizes of files under results/research/<game>.
    What it never opens: the accepted results, a forecast, a score, an OV-1 series, a CSV, a workbook. So it prints
    no draw's result and no figure of any method. It writes nothing: it prints, and that is all.
    What it cannot say, and says so: whether a CSV is current or sound (that needs the files' contents and the
    loader's own checks). A file that is present is only that.

Which part of the project it carries out
    exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md section 5; the roadmap's stage 2.

Which of the project's own modules it uses
    none: the standard library only, so that nothing of the tree is run. The file names and the inventory's form are
    those of a_p_r_i_r_DEV/src/reporting (ranking_reports.py, method_reports.py, hit_rates.py, inventory.py);
    test_count_ranking_csvs.py checks the names against those modules.

What uses it
    the project owner, by hand:  python -I -B count_ranking_csvs.py <the tree's folder>
"""
import json
import os
import re
import sys
from pathlib import Path

GAMES = ('POWERBALL', 'OZLOTTO')
# Where a tree keeps a game's results, its reports and its ranking files, and the lock a working command holds.
RESEARCH_FOLDER = Path('results') / 'research'
REPORTS_FOLDER, RANKINGS_FOLDER = 'reports', 'rankings'
LOCK_FILE = Path('records') / 'TREE.lock'
INVENTORY_NAME, INVENTORY_FORMAT = 'REPORT_INVENTORY.json', 'REPORT_INVENTORY_V1'
# The three kinds of ranking CSV, by the ending of the name after rank_<game>_d<draw>, and the workbook.
CSV_KINDS = {'.csv': 'tracks (TOP and WORST)', '_methods.csv': 'whole methods', '_hit_rates.csv': 'hit rates'}
WORKBOOK_ENDING = '.xlsx'
# A ranking file from the rankings folder: the draw's folder, then the name, whose draw must be the folder's.
RANKING_FILE = re.compile(r'd(\d{5,})/rank_(POWERBALL|OZLOTTO)_d(\d{5,})(.+)\Z')
# The other stored results, whose sizes are given: the heading, and the files' names or folder.
LIST_NAMES = {'forecasts.jsonl': 'forecast lists', 'scores.jsonl': 'score lists'}
VARIANTS_FOLDER, SERIES_FOLDER = 'variants', 'ov1'
# How many runs of draws are printed before the rest are only counted, so that a line stays readable.
RUNS_SHOWN = 12
MEGABYTE = 1_000_000
EXIT_DONE, EXIT_INCOMPLETE, EXIT_REFUSED = 0, 1, 2


class CountFault(Exception):
    """Something that stops the count of one game, or of the whole tree; the message says what and where."""


def stop(fault: OSError) -> None:
    """Refuse a folder that cannot be listed: passed over in silence, its files would be miscounted as absent."""
    raise CountFault(f'{fault.filename} cannot be listed ({type(fault).__name__}: {fault}).')


def files_under(folder: Path) -> dict:
    """{path from the folder, with forward slashes: size in bytes} of every file under a folder; {} if it is absent.

    Only names and sizes are read. For example {'d01593/rank_POWERBALL_d01593.csv': 1204511}.
    Refuses (CountFault) a folder or a file that is there but cannot be looked at.
    """
    if not os.path.lexists(folder):
        return {}
    found = {}
    for parent, _, names in os.walk(folder, onerror=stop):
        for name in names:
            path = Path(parent) / name
            try:
                found[path.relative_to(folder).as_posix()] = path.stat().st_size
            except OSError as fault:
                raise CountFault(f'{path} cannot be looked at ({type(fault).__name__}: {fault}).') from None
    return found


def read_inventory(path: Path) -> dict | None:
    """A game's report inventory, or None if there is none.

    Returns {'held': set of draws, 'pending': set, 'reported_to': a draw or None, 'complete': bool, 'first_due': the
    earliest first target of any method, or None}. Refuses (CountFault) a file that is not an inventory.
    """
    try:
        document = json.loads(path.read_bytes().decode('utf-8'))
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as fault:
        raise CountFault(f'{path} cannot be read ({type(fault).__name__}: {fault}).') from None
    try:
        if document['format'] != INVENTORY_FORMAT:
            raise ValueError(f'its form is {document["format"]!r}, not {INVENTORY_FORMAT}')
        firsts = [method['first_target'] for method in document['made_from']['methods']
                  if method['first_target'] is not None]
        found = {'held': set(document['held']), 'pending': set(document['pending']),
                 'reported_to': document['reported_to'], 'complete': document['complete'],
                 'first_due': min(firsts) if firsts else None}
        numbers = [*found['held'], *found['pending'], *firsts]
        numbers += [] if found['reported_to'] is None else [found['reported_to']]
        if any(type(number) is not int for number in numbers) or type(found['complete']) is not bool:
            raise ValueError('a draw is not a whole number, or "complete" is not true or false')
    except (KeyError, TypeError, ValueError) as fault:
        raise CountFault(f'{path} is not an inventory this count can read ({type(fault).__name__}: {fault}).') from None
    return found


def sort_ranking_files(game_id: str, files: dict) -> tuple:
    """Sort a game's ranking files by kind.

    files: files_under() of the rankings folder.
    Returns (by_kind, texts, strays): by_kind {ending: {draw: size}} for the three CSVs and the workbook; texts, the
    sizes of the text reports; strays, the names that are none of these, for example ['d01593/notes.csv'].
    """
    by_kind = {ending: {} for ending in (*CSV_KINDS, WORKBOOK_ENDING)}
    texts, strays = [], []
    for name, size in files.items():
        match = RANKING_FILE.match(name)
        if match is None or match[1] != match[3] or match[2] != game_id:
            strays.append(name)
        elif match[4] in by_kind:
            by_kind[match[4]][int(match[1])] = size
        elif match[4].endswith('.txt'):
            texts.append(size)
        else:
            strays.append(name)
    return by_kind, texts, sorted(strays)


def draws_in_words(draws) -> str:
    """Some draws as runs, for example '1147 to 1160, 1165, 1170 to 1596'; 'none' for no draw."""
    runs = []
    for draw in sorted(draws):
        if runs and draw == runs[-1][1] + 1:
            runs[-1][1] = draw
        else:
            runs.append([draw, draw])
    words = [str(first) if first == last else f'{first} to {last}' for first, last in runs]
    shown = ', '.join(words[:RUNS_SHOWN])
    return (shown + (f', and {len(words) - RUNS_SHOWN} more runs' if len(words) > RUNS_SHOWN else '')) or 'none'


def size_in_words(sizes) -> str:
    """The number and total size of some files, for example '450 files, 512.3 MB'."""
    sizes = list(sizes)
    return f'{len(sizes):,} file{"" if len(sizes) == 1 else "s"}, {sum(sizes) / MEGABYTE:,.1f} MB'


def kind_lines(ending: str, by_draw: dict, due: set, held: set) -> list:
    """The lines for one kind of CSV: the files, their draws, and what is missing or empty."""
    lines = [f'  {CSV_KINDS[ending]} (rank_..._d<draw>{ending}): {size_in_words(by_draw.values())}',
             f'    draws with a file: {len(by_draw):,}: {draws_in_words(by_draw)}']
    if due:
        missing = due - set(by_draw)
        lines.append(f'    due, but no file: {len(missing):,}: {draws_in_words(missing)}')
        early = set(by_draw) - due
        if early:
            lines.append(f'    a file outside the draws due: {len(early):,}: {draws_in_words(early)}')
    unheld = held - set(by_draw)
    if unheld:
        lines.append(f'    held by the inventory, but no file: {len(unheld):,}: {draws_in_words(unheld)}')
    empty = {draw for draw, size in by_draw.items() if size == 0}
    if empty:
        lines.append(f'    EMPTY FILES: {len(empty):,}: {draws_in_words(empty)}')
    return lines


def count_game(tree_root: Path, game_id: str) -> list:
    """Every line of one game's count. Refuses (CountFault) what cannot be read; nothing is guessed."""
    folder = tree_root / RESEARCH_FOLDER / game_id
    if not folder.is_dir():
        raise CountFault(f'{folder} is not there: this tree holds no results of {game_id}.')
    noted = read_inventory(folder / REPORTS_FOLDER / INVENTORY_NAME)
    by_kind, texts, strays = sort_ranking_files(game_id, files_under(folder / REPORTS_FOLDER / RANKINGS_FOLDER))
    lines, due, held = [f'{game_id}'], set(), set()
    if noted is None:
        lines.append('  the report inventory: NOT THERE, so the draws due cannot be said')
    else:
        held = noted['held']
        if noted['first_due'] is not None and noted['reported_to'] is not None:
            due = set(range(noted['first_due'], noted['reported_to'] + 1))
        lines += [f'  the report inventory: draws held {len(held):,}: {draws_in_words(held)}',
                  f'    pending: {len(noted["pending"]):,}: {draws_in_words(noted["pending"])}',
                  f'    reported to draw {noted["reported_to"]}; every draw asked for (ALL): '
                  f'{"yes" if noted["complete"] else "no"}',
                  f'  draws due a report: {len(due):,}: {draws_in_words(due)}',
                  '    (from the earliest first target of any method to the draw last reported)']
    for ending in CSV_KINDS:
        lines += kind_lines(ending, by_kind[ending], due, held)
    workbooks, csvs = by_kind[WORKBOOK_ENDING], [set(by_kind[ending]) for ending in CSV_KINDS]
    lines += [f'  draws with all three CSVs: {len(set.intersection(*csvs)):,}; with none of them, but a workbook: '
              f'{draws_in_words(set(workbooks) - set.union(*csvs))}',
              f'  workbooks: {size_in_words(workbooks.values())}; text reports: {size_in_words(texts)}']
    if strays:
        lines.append(f'  other files in the rankings folder: {len(strays):,}, for example {strays[0]}')
    lists = files_under(folder / VARIANTS_FOLDER)
    for name, words in LIST_NAMES.items():
        lines.append(f'  {words}: {size_in_words(size for path, size in lists.items() if path.endswith("/" + name))}')
    lines.append(f'  OV-1 series: {size_in_words(files_under(folder / SERIES_FOLDER).values())}')
    return lines


def main(arguments: list) -> int:
    """Count one tree and print it. Returns 0 done, 1 a game could not be counted, 2 refused at the start."""
    if len(arguments) != 1:
        print('REFUSED: give the folder of one tree, for example  count_ranking_csvs.py "E:\\...\\a_p_r_i_r_DEV"')
        return EXIT_REFUSED
    tree_root = Path(arguments[0])
    print(f'R-052 COUNT - START - {tree_root} - reads names, sizes and each report inventory; writes nothing')
    if not (tree_root / RESEARCH_FOLDER).is_dir():
        print(f'REFUSED: {tree_root / RESEARCH_FOLDER} is not there. Give the folder of a tree that holds results.')
        return EXIT_REFUSED
    if os.path.lexists(tree_root / LOCK_FILE):
        print(f'REFUSED: a command is at work in this tree ({tree_root / LOCK_FILE} is there), so the files may be '
              f'changing. Run the count again when it has ended.')
        return EXIT_REFUSED
    failed = []
    for game_id in GAMES:
        print()
        try:
            print('\n'.join(count_game(tree_root, game_id)))
        except CountFault as fault:
            failed.append(game_id)
            print(f'{game_id}: NOT COUNTED: {fault}')
    print('\nNot checked here: whether any file is current or sound. A file that is present is only that.')
    print(f'R-052 COUNT - END - {"NOT COMPLETE: " + ", ".join(failed) if failed else "both games counted"}')
    return EXIT_INCOMPLETE if failed else EXIT_DONE


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
