"""R-052 stage 2, the count: for which draws does a tree hold ranking CSVs, and how large are they?

What this file is for
    A read-only count, run by the project owner in one tree. For each game and each of the three kinds of ranking
    CSV it says which draws have a file, compares them with what the report inventory notes, and gives the total
    size. It also gives the sizes of the other stored results, as source volumes.
    What it reads: each game's REPORT_INVENTORY.json, and the names and sizes of files under results/research/<game>.
    What it never opens: the accepted results, a forecast, a score, an OV-1 series, a CSV, a workbook. So it prints
    no draw's result and no figure of any method. It contains no write to disk: it prints, and that is all.
    What it cannot say, and says so: which draws qualified for a report (that rests on the scores, which it does
    not open), whether CSVs were switched on, and whether a CSV is current or sound. A file that is present is only
    that, and a file that is absent is an observation, not an instruction to run anything.
    It expects an ordinary local tree: it refuses a link or a junction rather than follow or skip it.

Which part of the project it carries out
    exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md section 5; the roadmap's stage 2.

Which of the project's own modules it uses
    none: the standard library only, so that nothing of the tree is run. The file names and the inventory's form are
    those of a_p_r_i_r_DEV/src/reporting (ranking_reports.py, method_reports.py, hit_rates.py, inventory.py);
    test_count_ranking_csvs.py checks the names against those modules.

What uses it
    the project owner, by hand:  python -I -B -S count_ranking_csvs.py <the tree's folder>
"""
import json
import os
import re
import stat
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
# A draw's folder in the rankings folder, as the reports name it: d and the draw in ASCII digits, five at least.
DRAW_FOLDER = re.compile(r'd([0-9]{5,})\Z')
# The other stored results, whose sizes are given: the heading, and the files' names or folder.
LIST_NAMES = {'forecasts.jsonl': 'forecast lists', 'scores.jsonl': 'score lists'}
VARIANTS_FOLDER, SERIES_FOLDER = 'variants', 'ov1'
# How many runs of draws are printed before the rest are only counted, so that a line stays readable; how many
# unrecognised names are shown.
RUNS_SHOWN, STRAYS_SHOWN = 12, 5
# A comparison span longer than this is taken as a damaged inventory and refused. The games draw once a week, so
# this is nearly two centuries; it only keeps a damaged number from being walked through.
MOST_DRAWS_IN_SPAN = 10_000
MEGABYTE = 1_000_000
EXIT_DONE, EXIT_INCOMPLETE, EXIT_REFUSED = 0, 1, 2


class CountFault(Exception):
    """Something that stops the count of one game, or of the whole tree; the message says what and where."""


def redirected(status) -> bool:
    """Whether a path's own status (taken without following it) shows a link, a Windows junction or another
    reparse point: something that stands for a path elsewhere. For example True for a symbolic link."""
    return stat.S_ISLNK(status.st_mode) or bool(
        getattr(status, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def look_at(path: Path):
    """A path's own status, without following it; None only if nothing is there.

    Refuses (CountFault) a path that cannot be looked at (the disk, permissions): that is never taken as absent.
    Refuses a link or a junction: this count does not follow one and does not pass one over.
    """
    try:
        status = os.lstat(path)
    except FileNotFoundError:
        return None
    except OSError as fault:
        raise CountFault(f'{path} cannot be looked at ({type(fault).__name__}: {fault}).') from None
    if redirected(status):
        raise CountFault(f'{path} is a link or a junction, not an ordinary file or folder. This count does not '
                         f'follow one.')
    return status


def folder_there(path: Path) -> bool:
    """True for an ordinary folder, False if nothing is there. Refuses (CountFault) anything else."""
    status = look_at(path)
    if status is None:
        return False
    if not stat.S_ISDIR(status.st_mode):
        raise CountFault(f'{path} is there but is not a folder.')
    return True


def files_under(folder: Path) -> dict:
    """{path from the folder, with forward slashes: size in bytes} of every file under a folder; {} if it is absent.

    Only names and sizes are read, and nothing is followed. For example {'d01593/rank_POWERBALL_d01593.csv': 1204511}.
    Refuses (CountFault) a folder that cannot be listed, a link or a junction, and what is neither file nor folder.
    """
    if not folder_there(folder):
        return {}
    found, waiting = {}, [folder]
    while waiting:
        here = waiting.pop()
        try:
            with os.scandir(here) as entries:
                listed = [(entry.name, entry.stat(follow_symlinks=False)) for entry in entries]
        except OSError as fault:
            raise CountFault(f'{here} cannot be listed ({type(fault).__name__}: {fault}).') from None
        for name, status in listed:
            path = here / name
            if redirected(status):
                raise CountFault(f'{path} is a link or a junction, not an ordinary file or folder. This count does '
                                 f'not follow one.')
            if stat.S_ISDIR(status.st_mode):
                waiting.append(path)
            elif stat.S_ISREG(status.st_mode):
                found[path.relative_to(folder).as_posix()] = status.st_size
            else:
                raise CountFault(f'{path} is neither an ordinary file nor a folder.')
    return found


def draws_noted(document: dict, key: str) -> set:
    """One of the inventory's lists of draws, as a set. Refuses (ValueError) what is not a list of whole numbers,
    each once: checked before the set is made, so that nothing is lost in making it."""
    value = document[key]
    if type(value) is not list or any(type(draw) is not int for draw in value) or len(set(value)) != len(value):
        raise ValueError(f'"{key}" is not a list of whole draw numbers, each once')
    return set(value)


def read_inventory(path: Path) -> dict | None:
    """What this count uses of a game's report inventory, or None if there is none.

    Returns {'held': set of draws, 'pending': set, 'reported_to': a draw or None, 'complete': bool, 'first_target':
    the earliest first target of any method, or None}. Only these fields are checked.
    Refuses (CountFault) a file that is not an ordinary file, cannot be read, or is not such an inventory.
    """
    status = look_at(path)
    if status is None:
        return None
    if not stat.S_ISREG(status.st_mode):
        raise CountFault(f'{path} is there but is not an ordinary file.')
    try:
        with open(path, 'rb') as stream:
            document = json.loads(stream.read().decode('utf-8'))
        if type(document) is not dict or document.get('format') != INVENTORY_FORMAT:
            raise ValueError(f'it is not of the form {INVENTORY_FORMAT}')
        methods = document['made_from']['methods']
        if type(methods) is not list or any(type(method) is not dict for method in methods):
            raise ValueError('"methods" is not a list of methods')
        firsts = [method['first_target'] for method in methods if method['first_target'] is not None]
        reported_to, complete = document['reported_to'], document['complete']
        if any(type(first) is not int for first in firsts) or type(complete) is not bool or (
                reported_to is not None and type(reported_to) is not int):
            raise ValueError('a first target or "reported_to" is not a whole number, or "complete" is not true or '
                             'false')
        return {'held': draws_noted(document, 'held'), 'pending': draws_noted(document, 'pending'),
                'reported_to': reported_to, 'complete': complete, 'first_target': min(firsts) if firsts else None}
    except OSError as fault:
        raise CountFault(f'{path} cannot be read ({type(fault).__name__}: {fault}).') from None
    except (KeyError, TypeError, ValueError) as fault:
        raise CountFault(f'{path} is not an inventory this count can read ({type(fault).__name__}: {fault}).') from None


def comparison_span(noted: dict) -> tuple:
    """The span the files are compared with: the earliest first target of any method, through reported_to.

    It is a comparison only. It does not say which draws qualified for a report or should have a CSV.
    Returns ((first, last), None), for example ((1147, 1596), None); or (None, why it is unavailable).
    Refuses (CountFault) a span too long to be a game's, which a damaged inventory would give.
    """
    first, last = noted['first_target'], noted['reported_to']
    if first is None:
        return None, 'no method has a first target noted'
    if last is None:
        return None, 'the inventory notes no reported_to'
    if first > last:
        return None, f'the earliest first target, {first}, is after reported_to, {last}'
    if last - first + 1 > MOST_DRAWS_IN_SPAN:
        raise CountFault(f'the inventory gives a span of {last - first + 1:,} draws ({first} through {last}), more '
                         f'than any game has: it is taken as damaged.')
    return (first, last), None


def sort_ranking_files(game_id: str, files: dict) -> tuple:
    """Sort a game's ranking files by kind. Only a name spelt exactly as the reports spell it is recognised.

    files: files_under() of the rankings folder.
    Returns (by_kind, texts, strays): by_kind {ending: {draw: size}} for the three CSVs and the workbook; texts, the
    sizes of the text reports; strays, every other name, for example ['d001593/rank_POWERBALL_d001593.csv'].
    Since one spelling alone is recognised, two names can never stand for the same draw and kind.
    """
    by_kind = {ending: {} for ending in (*CSV_KINDS, WORKBOOK_ENDING)}
    texts, strays = [], []
    for name, size in files.items():
        folder, _, file_name = name.partition('/')
        match = DRAW_FOLDER.match(folder)
        draw = int(match[1]) if match else None
        start = None if draw is None else f'rank_{game_id}_d{draw:05d}'
        if draw is None or folder != f'd{draw:05d}' or not file_name.startswith(start):
            strays.append(name)
            continue
        ending = file_name[len(start):]
        if ending in by_kind:
            by_kind[ending][draw] = size
        elif ending.startswith('_') and ending.endswith('.txt') and '/' not in ending:
            texts.append(size)
        else:
            strays.append(name)
    return by_kind, texts, sorted(strays)


def draws_in_words(draws) -> str:
    """Some draws as runs, for example '1147 to 1160, 1165, 1170 to 1596'; 'none' for no draw. A list too long to
    show whole says so."""
    runs = []
    for draw in sorted(draws):
        if runs and draw == runs[-1][1] + 1:
            runs[-1][1] = draw
        else:
            runs.append([draw, draw])
    words = [str(first) if first == last else f'{first} to {last}' for first, last in runs]
    if len(words) > RUNS_SHOWN:
        return (', '.join(words[:RUNS_SHOWN])
                + f' (THIS LIST IS CUT SHORT: {len(words) - RUNS_SHOWN} more runs of draws are not shown)')
    return ', '.join(words) or 'none'


def size_in_words(sizes) -> str:
    """The number and total size of some files, for example '450 files, 512.3 MB'."""
    sizes = list(sizes)
    return f'{len(sizes):,} file{"" if len(sizes) == 1 else "s"}, {sum(sizes) / MEGABYTE:,.1f} MB'


def kind_lines(ending: str, by_draw: dict, span, held) -> list:
    """The lines for one kind of CSV.

    by_draw: {draw: size} of its files.  span: (first, last) of the comparison span, or None.  held: the draws the
    inventory holds, or None if there is no inventory.
    """
    lines = [f'  {CSV_KINDS[ending]} (rank_..._d<draw>{ending}): {size_in_words(by_draw.values())}',
             f'    draws with a file: {len(by_draw):,}: {draws_in_words(by_draw)}']
    if span is not None:
        first, last = span
        absent = [draw for draw in range(first, last + 1) if draw not in by_draw]
        outside = [draw for draw in by_draw if not first <= draw <= last]
        lines.append(f'    in the comparison span, no file: {len(absent):,}: {draws_in_words(absent)}')
        if outside:
            lines.append(f'    a file outside the comparison span: {len(outside):,}: {draws_in_words(outside)}')
    if held is not None:
        unheld = held - set(by_draw)
        lines.append(f'    held by the inventory, no file: {len(unheld):,}: {draws_in_words(unheld)}')
    empty = [draw for draw, size in by_draw.items() if size == 0]
    if empty:
        lines.append(f'    EMPTY FILES: {len(empty):,}: {draws_in_words(empty)}')
    return lines


def inventory_lines(noted: dict | None) -> tuple:
    """(the lines about the inventory, the comparison span or None, the draws held or None)."""
    if noted is None:
        return ['  the report inventory: NOT THERE; nothing is compared with it'], None, None
    span, why = comparison_span(noted)
    held, pending = noted['held'], noted['pending']
    lines = [f'  the report inventory: draws held {len(held):,}: {draws_in_words(held)}',
             f'    draws pending {len(pending):,}: {draws_in_words(pending)}',
             f'    reported_to: {noted["reported_to"]}; its "complete" flag: '
             f'{"true" if noted["complete"] else "false"}',
             '  comparison span only (the earliest first target of any method, through reported_to): '
             + (f'UNAVAILABLE: {why}' if span is None else f'{span[0]} through {span[1]}, {span[1] - span[0] + 1:,} '
                                                           f'draws'),
             '    (it does not say which draws qualified for a report, or which CSVs should exist)']
    return lines, span, held


def count_game(tree_root: Path, game_id: str) -> list:
    """Every line of one game's count. Refuses (CountFault) what cannot be read; nothing is guessed."""
    folder = tree_root / RESEARCH_FOLDER / game_id
    if not folder_there(folder):
        raise CountFault(f'{folder} is not there: this tree holds no results of {game_id}.')
    reports = folder / REPORTS_FOLDER
    noted = read_inventory(reports / INVENTORY_NAME) if folder_there(reports) else None
    by_kind, texts, strays = sort_ranking_files(game_id, files_under(reports / RANKINGS_FOLDER))
    inventory, span, held = inventory_lines(noted)
    lines = [game_id, *inventory]
    for ending in CSV_KINDS:
        lines += kind_lines(ending, by_kind[ending], span, held)
    with_any = set().union(*(by_kind[ending] for ending in CSV_KINDS))
    with_all = set.intersection(*(set(by_kind[ending]) for ending in CSV_KINDS))
    whole = [draw for draw in with_all if all(by_kind[ending][draw] > 0 for ending in CSV_KINDS)]
    workbooks = by_kind[WORKBOOK_ENDING]
    lines += [f'  draws with all three CSVs present and not empty: {len(whole):,}',
              '  draws held by the inventory with all three CSVs present and not empty (presence only): '
              + ('unknown (no inventory)' if held is None else f'{len(held & set(whole)):,} of {len(held):,}'),
              f'  draws with a workbook and none of the three CSVs: {draws_in_words(set(workbooks) - with_any)}',
              f'  workbooks: {size_in_words(workbooks.values())}; text reports: {size_in_words(texts)}']
    if strays:
        lines.append(f'  NAMES NOT RECOGNISED in the rankings folder (not counted above): {len(strays):,}: '
                     + ', '.join(strays[:STRAYS_SHOWN]) + (' ...' if len(strays) > STRAYS_SHOWN else ''))
    lists = files_under(folder / VARIANTS_FOLDER)
    for name, words in LIST_NAMES.items():
        lines.append(f'  {words}: {size_in_words(size for path, size in lists.items() if path.endswith("/" + name))}')
    lines += [f'  OV-1 folder, every file in it: {size_in_words(files_under(folder / SERIES_FOLDER).values())}',
              '    (the lists are those of every variant with stored results, whether or not it would be loaded)']
    return lines


def lock_refusal(tree_root: Path) -> str | None:
    """Why the count must not start, or None: a command's lock is there, or it cannot be told whether one is."""
    path = tree_root / LOCK_FILE
    try:
        os.lstat(path)
    except FileNotFoundError:
        return None
    except OSError as fault:
        return (f'it cannot be told whether a command is at work in this tree: {path} cannot be looked at '
                f'({type(fault).__name__}: {fault}).')
    return (f'a command is at work in this tree ({path} is there), so the files may be changing. Run the count '
            f'again when it has ended.')


def main(arguments: list) -> int:
    """Count one tree and print it. Returns 0 done, 1 a game could not be counted, 2 refused at the start."""
    if len(arguments) != 1:
        print('REFUSED: give the folder of one tree, for example  count_ranking_csvs.py "E:\\...\\a_p_r_i_r_DEV"')
        return EXIT_REFUSED
    tree_root = Path(arguments[0])
    print(f'R-052 COUNT - START - {tree_root} - reads names, sizes and each report inventory; writes nothing')
    try:
        for folder in (tree_root, tree_root / RESEARCH_FOLDER.parent, tree_root / RESEARCH_FOLDER):
            if not folder_there(folder):
                raise CountFault(f'{folder} is not there. Give the folder of a tree that holds results.')
    except CountFault as fault:
        print(f'REFUSED: {fault}')
        return EXIT_REFUSED
    refusal = lock_refusal(tree_root)
    if refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_REFUSED
    failed = []
    for game_id in GAMES:
        print()
        try:
            print('\n'.join(count_game(tree_root, game_id)))
        except CountFault as fault:
            failed.append(game_id)
            print(f'{game_id}: NOT COUNTED: {fault}')
    print('\nNot checked here: the actual scored endpoints, the CSV settings, and whether any file is current or '
          'valid.')
    print('A file that is present is only that. An absent file is an observation, not an instruction to run '
          'anything.')
    print('The sizes are those of the source files: they give neither row counts nor the size of a database or of '
          'its memory.')
    print('If any command was started in this tree while the count ran, discard this count and run it again.')
    print(f'R-052 COUNT - END - {"NOT COMPLETE: " + ", ".join(failed) if failed else "both games counted"}')
    return EXIT_INCOMPLETE if failed else EXIT_DONE


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
