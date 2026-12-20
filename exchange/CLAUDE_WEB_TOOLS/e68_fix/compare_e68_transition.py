"""RAT-190's transition comparison (decision log entry 1319;
doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md, sections 3 and 4): a tree's superseded E_68 report
pairs, moved aside, against the pairs the new program has made since in that tree. Read only: it changes nothing
anywhere. An outside check for this transition, never a relaxation of the study's continuity guard.

Usage (the owner, with DEV's Python, after Run_Studies.bat has made the new pairs):
    python -I -B compare_e68_transition.py <folder of the moved-aside pairs> <the tree's results\\studies\\E_068>

For each game, the newest new CSV is the reference. Every moved-aside pair must be whole (its CSV and its TXT), and:
- its CSV: the same header, ASCII, every line ending CRLF; every scored line (PAST or FORWARD) equal to the
  reference's line for that draw, byte for byte; exactly one NEXT line, its law part (draw, earlier_draws and each
  crest's step, zc, zs, floor and capped) equal to the reference's line for that draw, NEXT again or since scored;
- its TXT, when its last draw is the reference's: byte for byte the new TXT of that name, but for the verified
  identity change (the `Study file study_e68.py SHA-256:` value, from the RAT-188 program's to the program in the tree,
  and the `Operational amendment:` line, from RAT-188's words to RAT-190's) and the two values RAT-190 allows (the
  results file's SHA-256, 64 lower-case hexadecimal digits, and the ledger version, a whole number from 1 without a
  leading zero), each at its place.
The study log's last line must say DONE for both games at the reference's last draws. It prints counts only, never a
value, and ends TRANSITION CHECK PASS (exit 0) or DIFFERENT and why (exit 1).
"""
import hashlib
import re
import sys
from pathlib import Path

GAMES = ('POWERBALL', 'OZLOTTO')
LAW_PARTS = ('step', 'zc', 'zs', 'floor', 'capped')
# The RAT-188 program's SHA-256 (reviewed, FINAL PASS 76ec2d91) and the two amendment lines, old and new.
OLD_PROGRAM_SHA256 = b'ed44fcfd15c59a2531a713ea07c0da2c2cf58b9937dae91524cea11c4f9ad1ce'
OLD_AMENDMENT = b'Operational amendment: RAT-188 (decision log entry 1304), ' \
                b'exchange/E68_In_PROD_Joint_Recommendation_20261220.md\r\n'
NEW_AMENDMENT = b'Operational amendment: RAT-188 (decision log entry 1304) and RAT-190 (decision log entry 1319)\r\n'
PROGRAM_LABEL = b'Study file study_e68.py SHA-256: '
SHA_LABEL = b'\r\nResults file SHA-256: '
VERSION_LABEL = b'\r\nResults file ledger version and draws: '


def csv_lines(path: Path):
    """The header and lines of a study CSV; ValueError if it is not ASCII with every line ending CRLF."""
    data = path.read_bytes()
    if not data.isascii() or not data.endswith(b'\r\n'):
        raise ValueError(f'{path.name} is not ASCII or lacks its final CRLF')
    lines = data[:-2].split(b'\r\n')
    if any(b'\r' in line or b'\n' in line for line in lines):
        raise ValueError(f'{path.name} has a line that does not end CRLF')
    return lines[0], lines[1:]


def law_columns(header: bytes) -> list:
    """The positions of the law part: draw, earlier_draws and every crest's step, zc, zs, floor and capped."""
    names = header.decode('ascii').split(',')
    return [i for i, name in enumerate(names)
            if name in ('draw', 'earlier_draws') or re.fullmatch(r'crest\d+_(' + '|'.join(LAW_PARTS) + ')', name)]


def last_of(path: Path) -> int:
    """The last draw a report's name gives, for example 1596 for E68_STUDY_POWERBALL_to_1596.csv."""
    return int(path.stem.rsplit('_to_', 1)[1])


def old_txt_expected(new_txt: bytes, program_sha: bytes, kept_txt: bytes):
    """The bytes the kept TXT must have: the new TXT with the identity change undone and the kept TXT's two
    results-file values put in their places, each checked for its form; None if the new TXT is not as expected or
    a value is not in its form."""
    if new_txt.count(NEW_AMENDMENT) != 1 or new_txt.count(PROGRAM_LABEL + program_sha) != 1:
        return None
    text = new_txt.replace(NEW_AMENDMENT, OLD_AMENDMENT).replace(PROGRAM_LABEL + program_sha,
                                                                 PROGRAM_LABEL + OLD_PROGRAM_SHA256)
    if text.count(SHA_LABEL) != 1 or text.count(VERSION_LABEL) != 1:
        return None
    sha_at = text.index(SHA_LABEL) + len(SHA_LABEL)
    version_at = text.index(VERSION_LABEL) + len(VERSION_LABEL)
    version_end = text.find(b'; ', version_at)
    old_sha = kept_txt[sha_at:sha_at + 64]
    if len(old_sha) != 64 or any(byte not in b'0123456789abcdef' for byte in old_sha):
        return None
    if kept_txt[sha_at + 64:version_at] != text[sha_at + 64:version_at]:
        return None
    match = re.match(rb'[1-9][0-9]*', kept_txt[version_at:])
    if not match:
        return None
    return text[:sha_at] + old_sha + text[sha_at + 64:version_at] + match.group(0) + text[version_end:]


def compare_game(game: str, kept: Path, new: Path, program_sha: bytes) -> tuple:
    """Compare every moved-aside pair of one game with the new pairs; returns (faults, the reference's last draw)."""
    new_csvs = sorted(new.glob(f'E68_STUDY_{game}_to_*.csv'), key=last_of)
    kept_csvs = sorted(kept.glob(f'E68_STUDY_{game}_to_*.csv'), key=last_of)
    kept_txts = sorted(kept.glob(f'E68_STUDY_{game}_to_*.txt'), key=last_of)
    print(f'{game}: moved-aside pairs {[p.stem for p in kept_csvs]}; new CSVs {[p.name for p in new_csvs]}')
    if not new_csvs:
        return [f'{game}: no new CSV in the tree'], None
    if [p.stem for p in kept_csvs] != [p.stem for p in kept_txts]:
        return [f'{game}: a moved-aside CSV or TXT is without its partner'], None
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
        scored = equal = nexts = 0
        for line in kept_lines:
            parts = line.split(b',')
            draw = int(parts[0])
            ours = by_draw.get(draw)
            if ours is None:
                faults.append(f'{path.name}: the new report has no line for draw {draw}')
                continue
            if parts[1] == b'NEXT':
                nexts += 1
                ours_parts = ours.split(b',')
                same = [parts[i] for i in columns] == [ours_parts[i] for i in columns]
                print(f'  {path.name}: NEXT law for draw {draw}: {"same" if same else "DIFFERENT"} '
                      f'(that draw is {ours_parts[1].decode("ascii")} in the new report)')
                if not same:
                    faults.append(f'{path.name}: the NEXT law for draw {draw} differs')
            else:
                scored += 1
                equal += line == ours
        print(f'  {path.name}: {len(kept_lines)} lines; scored {scored}, equal byte for byte {equal}; '
              f'NEXT lines {nexts}')
        if equal != scored:
            faults.append(f'{path.name}: {scored - equal} scored lines differ')
        if nexts != 1:
            faults.append(f'{path.name}: {nexts} NEXT lines, not one')
        if last_of(path) == last_of(reference):
            new_txt = reference.with_suffix('.txt').read_bytes()
            kept_txt = path.with_suffix('.txt').read_bytes()
            expected = old_txt_expected(new_txt, program_sha, kept_txt)
            same = expected is not None and expected == kept_txt
            print(f'  {path.with_suffix(".txt").name}: against the new TXT, but for the identity change and the two '
                  f'values: {"same" if same else "DIFFERENT"}')
            if not same:
                faults.append(f'{path.with_suffix(".txt").name}: differs from the new TXT beyond what is allowed')
    return faults, last_of(reference)


def main(arguments) -> int:
    """Compare both games and print the result. Returns the exit code."""
    kept, new = Path(arguments[0]), Path(arguments[1])
    program = new.resolve().parents[2] / 'src' / 'reporting' / 'studies' / 'E_068' / 'study_e68.py'
    program_sha = hashlib.sha256(program.read_bytes()).hexdigest().encode('ascii')
    print(f'the program in the tree: {program} (SHA-256 {program_sha[:12].decode()}...)')
    faults, lasts = [], {}
    for game in GAMES:
        game_faults, lasts[game] = compare_game(game, kept, new, program_sha)
        faults += game_faults
    log = new / 'E68_STUDY_LOG.txt'
    last_line = log.read_bytes().decode('ascii', 'replace').splitlines()[-1] if log.is_file() else ''
    print(f'the study log\'s last line: {last_line}')
    for game in GAMES:
        if lasts[game] is not None and f'{game} to {lasts[game]}: DONE' not in last_line:
            faults.append(f'the log\'s last line does not say {game} to {lasts[game]}: DONE')
    if faults:
        for fault in faults:
            print(f'DIFFERENT: {fault}')
        return 1
    print('TRANSITION CHECK PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
