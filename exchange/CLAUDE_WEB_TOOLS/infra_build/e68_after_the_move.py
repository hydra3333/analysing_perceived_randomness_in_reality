"""What the move does to the study E_68, and what puts it right (RAT-202; on invented draws, in a throwaway folder).

A report of the study names the SHA-256 of its program, study_e68.py, and the study goes on only from a report of the same
program (its README, "CONTINUITY UNCERTAIN"). RAT-202 changed that program's import lines. This shows, in one invented tree:
the reports made by the program of before the move; what the program of after it says to them, with the same draws and with
one more; and that, once they are moved aside, it makes the same reports and goes on.
Usage: python3 -B e68_after_the_move.py <a_p_r_i_r_DEV of before> <a_p_r_i_r_DEV of now> <a new throwaway folder>
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

BEFORE, NOW, ROOT = (Path(word).resolve() for word in sys.argv[1:4])
TREE = ROOT / 'x_DEV'
STUDY, ASIDE = TREE / 'results/studies/E_068', TREE / 'results/studies/E_068_before_RAT_202'
PROGRAM_LINE = re.compile(rb'Study file study_e68\.py SHA-256: [0-9a-f]{64}')
OURS = ('results', 'source_data', 'backups', 'ENVIRONMENT.ini')
faults = []


def take_software(source: Path) -> None:
    """Put a DEV's software in the tree, and leave the tree's own data, reports and settings as they are."""
    for path in list(TREE.iterdir()):
        if path.name not in OURS:
            shutil.rmtree(path) if path.is_dir() else path.unlink()
    for path in source.iterdir():
        if path.name not in OURS and path.name != '.venv':
            shutil.copytree(path, TREE / path.name) if path.is_dir() else shutil.copy2(path, TREE / path.name)


def invent(draws: int) -> None:
    """Write invented results of so many draws for both games, by the tree's own fixtures."""
    code = ('import sys; from pathlib import Path; t = Path(sys.argv[1]); '
            'sys.path[:0] = [str(t), str(t / "src"), str(t / "src/methods"), str(t / "tests")]; import research_fixtures as fx; '
            'from _common.game_profiles import get_profile\n'
            'for g in ("POWERBALL", "OZLOTTO"): fx.write_results(t, g, get_profile(g).first_draw + int(sys.argv[2]) - 1)')
    subprocess.run([sys.executable, '-I', '-B', '-c', code, str(TREE), str(draws)], check=True)


def study(title: str, code: int, *words) -> None:
    """Run the study, print its lines about each game's state, and check its exit code and that both games say each word."""
    done = subprocess.run([sys.executable, '-I', '-B', str(TREE / 'src/reporting/studies/E_068/study_e68.py')],
                          capture_output=True, text=True, cwd=ROOT)
    said = [line for line in (done.stdout + done.stderr).splitlines() if re.match(r'(POWERBALL|OZLOTTO): (?!walking)', line)]
    print(f'{title}\n' + '\n'.join(f'    {line[:230]}' for line in said) + f'\n    exit code {done.returncode}')
    if done.returncode != code or any(sum(word in line for line in said) != 2 for word in words):
        faults.append(title)


def reports(folder: Path) -> dict:
    """The study's reports in a folder: their bytes, the line that names the program made alike."""
    return {path.name: PROGRAM_LINE.sub(b'(the program)', path.read_bytes()) for path in sorted(folder.glob('E68_STUDY_*_to_*'))}


def main() -> int:
    """The steps, in the order an owner would meet them. Returns the exit code."""
    TREE.mkdir(parents=True)
    (TREE / 'ENVIRONMENT.ini').write_bytes(
        f'[environment]\r\nrole = DEV\r\nbackup_root = {ROOT / "backups"}\r\npc = X\r\nworkers = 2\r\n'.encode())
    take_software(BEFORE)
    invent(110)
    study('1. The program of before the move, 110 draws: it makes its reports', 0, 'DONE')
    earlier = reports(STUDY)
    take_software(NOW)
    study('2. The program of now, the same draws: refused, the reports kept', 3, 'REFUSED', 'exists with other bytes')
    invent(111)
    study('3. The program of now, one draw more: it does not go on', 3, 'CONTINUITY UNCERTAIN', 'study_e68.py SHA-256')
    ASIDE.mkdir()
    for path in STUDY.glob('E68_STUDY_*_to_*'):
        path.rename(ASIDE / path.name)
    invent(110)
    study('4. The earlier reports moved aside, the same draws: it makes them again', 0, 'DONE')
    same = len(earlier) == 4 and reports(STUDY) == earlier and reports(ASIDE) == earlier
    csv_same = all((STUDY / name).read_bytes() == (ASIDE / name).read_bytes() for name in earlier if name.endswith('.csv'))
    print(f'    both CSVs byte for byte the earlier ones: {csv_same}; the TXTs too, but for the line that names the program: {same}')
    if not (same and csv_same):
        faults.append('4, the reports')
    study('5. Once more: left as they are', 0, 'LEFT AS IS')
    invent(111)
    study('6. One draw more: it goes on from its own report', 0, 'DONE')
    print('\nPASS' if not faults else f'\nNOT AS EXPECTED: {faults}')
    return 1 if faults else 0


sys.exit(main())
