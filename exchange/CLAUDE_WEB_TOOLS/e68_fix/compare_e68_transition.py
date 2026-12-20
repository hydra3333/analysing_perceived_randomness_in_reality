"""RAT-190's transition comparison (decision log entry 1319;
doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md, sections 3 and 4), corrected for the reviewer's build
review (R190B-C01, C02): a tree's disputed E_68 report pairs, moved aside, against the pairs the new program has made
since in that tree. Read only: it changes nothing anywhere. An outside check for this transition, never a relaxation
of the study's continuity guard.

Usage (the owner, with DEV's Python, after Run_Studies.bat has made the new pairs; Claude gives the expected list from
the tree's folder listing and E68_STUDY_LOG.txt, shown before anything was moved):
    python -I -B compare_e68_transition.py <moved-aside folder> <the tree's results\\studies\\E_068> GAME:LAST ...
for example ... D:\\DELETE_ME\\E68_DEV_reports_before_RAT190 results\\studies\\E_068 POWERBALL:1596 OZLOTTO:1713

What it requires, each failure ending DIFFERENT with its reason (never a traceback):
- the moved-aside folder exists and holds exactly the expected pairs, each whole (its CSV and its TXT), and nothing
  else of the study's reports; at least one pair is expected;
- both games' new pairs exist in the tree, each whole, each CSV matching the digest its own TXT records;
- every moved-aside CSV matches the digest its own TXT records;
- for an expected pair whose last draw is the newest new pair's last draw (a same-range pair): its CSV byte for byte
  the new CSV, header and final CRLF included; its TXT byte for byte the new TXT but for the verified identity change
  (the `Study file study_e68.py SHA-256:` value, from the RAT-188 program's to the program in the tree, and the
  `Operational amendment:` line, from RAT-188's words to RAT-190's) and the two values RAT-190 allows (the results
  file's SHA-256, 64 lower-case hexadecimal digits, and the ledger version, a whole number from 1 without a leading
  zero), each at its place: RESOLVED;
- an expected pair with an earlier last draw can only be checked as a prefix (rows in order, one a draw from the
  game's first target to its last draw, each scored row equal to the new CSV's, then exactly one NEXT row at last +
  1 with every column, its law part equal to the new CSV's row for that draw): PREFIX ONLY, which is NOT resolved and
  gives no authority to delete it;
- the study log's last line says DONE for both games at the new pairs' last draws.
It prints counts only, never a value, and ends TRANSITION CHECK PASS (exit 0) only when every expected pair is
RESOLVED and every check holds; otherwise DIFFERENT and why (exit 1). An unresolved pair is kept (moved to
T:\\a_p_r_i_r_kept\\), never deleted.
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
DIGEST = re.compile(rb'\r\nCSV SHA-256: ([0-9a-f]{64})\r\n')
REPORT = re.compile(r'E68_STUDY_(POWERBALL|OZLOTTO)_to_([1-9][0-9]*)\.(csv|txt)')


class Different(Exception):
    """A check that did not hold: the comparison ends DIFFERENT with this reason."""


def report_pairs(folder: Path) -> dict:
    """The study's report pairs in a folder: {(game, last draw): (csv path, txt path)}. Raises Different if a report
    is without its partner."""
    found = {}
    for path in sorted(folder.iterdir()):
        match = REPORT.fullmatch(path.name)
        if match:
            found.setdefault((match.group(1), int(match.group(2))), set()).add(match.group(3))
    for key, kinds in found.items():
        if kinds != {'csv', 'txt'}:
            raise Different(f'{key[0]} to {key[1]} in {folder}: its CSV or its TXT is missing')
    return {key: (folder / f'E68_STUDY_{key[0]}_to_{key[1]}.csv', folder / f'E68_STUDY_{key[0]}_to_{key[1]}.txt')
            for key in found}


def check_digest(csv_path: Path, txt_path: Path) -> None:
    """The CSV's SHA-256 must be the one its own TXT records."""
    match = DIGEST.search(txt_path.read_bytes())
    if not match or match.group(1).decode('ascii') != hashlib.sha256(csv_path.read_bytes()).hexdigest():
        raise Different(f'{csv_path.name} does not match the digest its TXT records')


def csv_rows(data: bytes, name: str) -> tuple:
    """The header and rows of a study CSV; Different if it is not ASCII with every line ending CRLF."""
    if not data.isascii() or not data.endswith(b'\r\n'):
        raise Different(f'{name} is not ASCII or lacks its final CRLF')
    lines = data[:-2].split(b'\r\n')
    if any(b'\r' in line or b'\n' in line for line in lines):
        raise Different(f'{name} has a line that does not end CRLF')
    return lines[0], lines[1:]


def law_columns(header: bytes) -> list:
    """The positions of the law part: draw, earlier_draws and every crest's step, zc, zs, floor and capped."""
    names = header.decode('ascii').split(',')
    return [i for i, name in enumerate(names)
            if name in ('draw', 'earlier_draws') or re.fullmatch(r'crest\d+_(' + '|'.join(LAW_PARTS) + ')', name)]


def old_txt_expected(new_txt: bytes, program_sha: bytes, kept_txt: bytes):
    """The bytes the kept TXT must have: the new TXT with the identity change undone and the kept TXT's two
    results-file values put in their places, each checked for its form; None if anything is not as expected."""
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


def full_comparison(kept: tuple, new: tuple, program_sha: bytes) -> None:
    """A same-range pair: the CSVs equal byte for byte; the TXTs equal but for what RAT-190's transition allows."""
    if kept[0].read_bytes() != new[0].read_bytes():
        raise Different(f'{kept[0].name}: not byte for byte the new CSV')
    expected = old_txt_expected(new[1].read_bytes(), program_sha, kept[1].read_bytes())
    if expected is None or expected != kept[1].read_bytes():
        raise Different(f'{kept[1].name}: differs from the new TXT beyond what is allowed')


def prefix_comparison(kept_csv: Path, new_csv: Path, last: int) -> int:
    """An earlier pair: rows in order from the game's first target to `last`, each equal to the new CSV's, then one
    NEXT row at last + 1 with every column, its law part equal. Returns the rows compared. Raises Different."""
    header, rows = csv_rows(kept_csv.read_bytes(), kept_csv.name)
    new_header, new_rows = csv_rows(new_csv.read_bytes(), new_csv.name)
    if header != new_header:
        raise Different(f'{kept_csv.name}: its header differs')
    columns, width = law_columns(header), len(header.split(b','))
    by_draw = {int(row.split(b',', 1)[0]): row for row in new_rows}
    first = int(new_rows[0].split(b',', 1)[0])
    if [int(row.split(b',', 1)[0]) for row in rows] != list(range(first, last + 2)):
        raise Different(f'{kept_csv.name}: its rows are not one a draw, in order, from {first} to {last + 1}')
    for row in rows[:-1]:
        if row != by_draw.get(int(row.split(b',', 1)[0])):
            raise Different(f'{kept_csv.name}: a scored row differs from the new CSV\'s')
    nexts = [row for row in rows if row.split(b',')[1:2] == [b'NEXT']]
    final = rows[-1].split(b',')
    if len(nexts) != 1 or final[1] != b'NEXT' or len(final) != width:
        raise Different(f'{kept_csv.name}: not exactly one whole NEXT row, last')
    ours = by_draw.get(last + 1, b'').split(b',')
    if len(ours) != width or [final[i] for i in columns] != [ours[i] for i in columns]:
        raise Different(f'{kept_csv.name}: its NEXT law for draw {last + 1} differs from the new CSV\'s row')
    return len(rows)


def compare(moved: Path, folder: Path, expected: list) -> list:
    """Every check of the module's text. Returns the lines of the result; raises Different on the first failure."""
    if not expected:
        raise Different('no expected pair was given (GAME:LAST ...)')
    if not moved.is_dir():
        raise Different(f'the moved-aside folder {moved} does not exist')
    if not folder.is_dir():
        raise Different(f'the study folder {folder} does not exist')
    kept, new = report_pairs(moved), report_pairs(folder)
    print(f'moved aside: {sorted(f"{g}:{n}" for g, n in kept)}; expected: {sorted(f"{g}:{n}" for g, n in expected)}')
    if sorted(kept) != sorted(expected):
        raise Different('the moved-aside pairs are not exactly the expected ones')
    program = folder.resolve().parents[2] / 'src' / 'reporting' / 'studies' / 'E_068' / 'study_e68.py'
    if not program.is_file():
        raise Different(f'the program {program} is not there')
    program_sha = hashlib.sha256(program.read_bytes()).hexdigest().encode('ascii')
    print(f'the program in the tree: SHA-256 {program_sha[:12].decode()}...')
    newest = {}
    for game in GAMES:
        lasts = sorted(last for g, last in new if g == game)
        if not lasts:
            raise Different(f'no new {game} pair in the tree')
        newest[game] = lasts[-1]
        check_digest(*new[(game, newest[game])])
    unresolved, lines = [], []
    for game, last in sorted(expected):
        pair = kept[(game, last)]
        check_digest(*pair)
        reference = new[(game, newest[game])]
        if last == newest[game]:
            full_comparison(pair, reference, program_sha)
            lines.append(f'{game} to {last}: RESOLVED (CSV byte for byte; TXT but for the identity change and the two '
                         f'values)')
        else:
            rows = prefix_comparison(pair[0], reference[0], last)
            lines.append(f'{game} to {last}: PREFIX ONLY ({rows} rows agree with {game} to {newest[game]}): NOT '
                         f'resolved; keep it')
            unresolved.append(f'{game} to {last}')
    log = folder / 'E68_STUDY_LOG.txt'
    last_line = log.read_bytes().decode('ascii', 'replace').splitlines()[-1] if log.is_file() else ''
    for game in GAMES:
        if f'{game} to {newest[game]}: DONE' not in last_line:
            raise Different(f'the study log\'s last line does not say {game} to {newest[game]}: DONE')
    lines.append('the study log\'s last line: DONE for both games')
    if unresolved:
        raise Different('not resolved: ' + ', '.join(unresolved) + ' (' + '; '.join(lines) + ')')
    return lines


def main(arguments) -> int:
    """Run the comparison and print the result. Returns the exit code."""
    if len(arguments) < 2:
        print('DIFFERENT: give the moved-aside folder, the study folder and the expected pairs (GAME:LAST ...)')
        return 1
    try:
        expected = []
        for word in arguments[2:]:
            game, _, last = word.partition(':')
            if game not in GAMES or not re.fullmatch(r'[1-9][0-9]*', last):
                raise Different(f'{word!r} is not GAME:LAST (POWERBALL or OZLOTTO, then a draw)')
            expected.append((game, int(last)))
        lines = compare(Path(arguments[0]), Path(arguments[1]), expected)
    except Different as reason:
        print(f'DIFFERENT: {reason}')
        return 1
    except OSError as fault:
        print(f'DIFFERENT: a file could not be read: {fault}')
        return 1
    except (ValueError, IndexError) as fault:
        print(f'DIFFERENT: a report is not in the form the study writes ({type(fault).__name__}: {fault})')
        return 1
    for line in lines:
        print(line)
    print('TRANSITION CHECK PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
