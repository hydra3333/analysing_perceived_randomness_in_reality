"""Gate 3 of RAT-188 (decision log entry 1308): compare DEV's E_68 reports kept from before the move with the
reports the moved code has made since. Read only: it changes nothing anywhere.

Usage (the owner, with DEV's Python):
    python -I -B compare_kept_with_new.py <folder of the kept reports> <DEV's results\\studies\\E_068 folder>

For each game, the newest new CSV (the highest "_to_<n>") is the reference. Every kept CSV of that game must:
- have the same header, be ASCII, and end every line with CRLF;
- for every scored line (PAST or FORWARD), equal the new CSV's line for the same draw, byte for byte;
- for its NEXT line, have the same law part (the draw, earlier_draws and every crest's step, zc, zs, floor and
  capped) as the new CSV's line for that draw, whether that line is now NEXT again or has since been scored.
It also prints the study log's last line (the study's own outcome, apart from any research job's exit code).
Prints counts only, never a value. Ends GATE 3 COMPARISON PASS (exit 0), or DIFFERENT and why (exit 1).
"""
import re
import sys
from pathlib import Path

GAMES = ('POWERBALL', 'OZLOTTO')
LAW_PARTS = ('step', 'zc', 'zs', 'floor', 'capped')


def csv_lines(path: Path):
    """The header and lines of a study CSV, or raise ValueError if it is not ASCII with CRLF line ends."""
    data = path.read_bytes()
    if not data.isascii() or not data.endswith(b'\r\n'):
        raise ValueError(f'{path.name} is not ASCII or lacks its final CRLF')
    lines = data[:-2].split(b'\r\n')
    if any(b'\r' in line or b'\n' in line for line in lines):
        raise ValueError(f'{path.name} has a line that does not end CRLF')
    return lines[0], lines[1:]


def law_columns(header: bytes) -> list:
    """The positions of the law part: draw, earlier_draws, and every crest's step, zc, zs, floor and capped."""
    names = header.decode('ascii').split(',')
    return [i for i, name in enumerate(names)
            if name in ('draw', 'earlier_draws') or re.fullmatch(r'crest\d+_(' + '|'.join(LAW_PARTS) + ')', name)]


def last_of(path: Path) -> int:
    """The last draw a report's name gives, for example 1596 for E68_STUDY_POWERBALL_to_1596.csv."""
    return int(path.stem.rsplit('_to_', 1)[1])


def compare_game(game: str, kept: Path, new: Path) -> list:
    """Compare every kept CSV of one game with the newest new one; return the faults found (empty if none)."""
    new_csvs = sorted(new.glob(f'E68_STUDY_{game}_to_*.csv'), key=last_of)
    kept_csvs = sorted(kept.glob(f'E68_STUDY_{game}_to_*.csv'), key=last_of)
    print(f'{game}: kept CSVs {[p.name for p in kept_csvs]}; new CSVs {[p.name for p in new_csvs]}')
    if not new_csvs or not kept_csvs:
        return [f'{game}: a kept or a new CSV is missing']
    for path in kept_csvs:
        if not path.with_suffix('.txt').is_file():
            return [f'{game}: {path.name} has no TXT beside it']
    reference = new_csvs[-1]
    header, lines = csv_lines(reference)
    columns = law_columns(header)
    by_draw = {int(line.split(b',', 1)[0]): line for line in lines}
    print(f'  reference {reference.name}: {len(lines)} lines; law part {len(columns)} columns')
    faults = []
    for path in kept_csvs:
        kept_header, kept_lines = csv_lines(path)
        if kept_header != header:
            faults.append(f'{path.name}: its header differs')
            continue
        scored = equal = 0
        for line in kept_lines:
            parts = line.split(b',')
            draw = int(parts[0])
            ours = by_draw.get(draw)
            if ours is None:
                faults.append(f'{path.name}: the new report has no line for draw {draw}')
                continue
            if parts[1] == b'NEXT':
                ours_parts = ours.split(b',')
                now = ours_parts[1].decode('ascii')
                same = [parts[i] for i in columns] == [ours_parts[i] for i in columns]
                print(f'  {path.name}: NEXT law for draw {draw}: {"same" if same else "DIFFERENT"} '
                      f'(that draw is {now} in the new report)')
                if not same:
                    faults.append(f'{path.name}: the NEXT law for draw {draw} differs')
            else:
                scored += 1
                equal += line == ours
        print(f'  {path.name}: {len(kept_lines)} lines; scored {scored}, equal byte for byte {equal}')
        if equal != scored:
            faults.append(f'{path.name}: {scored - equal} scored lines differ')
    return faults


def main(arguments) -> int:
    """Compare both games and print the result. Returns the exit code."""
    kept, new = Path(arguments[0]), Path(arguments[1])
    faults = []
    for game in GAMES:
        faults += compare_game(game, kept, new)
    log = new / 'E68_STUDY_LOG.txt'
    if log.is_file():
        print(f'the study log\'s last line: {log.read_bytes().decode("ascii", "replace").splitlines()[-1]}')
    if faults:
        for fault in faults:
            print(f'DIFFERENT: {fault}')
        return 1
    print('GATE 3 COMPARISON PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
