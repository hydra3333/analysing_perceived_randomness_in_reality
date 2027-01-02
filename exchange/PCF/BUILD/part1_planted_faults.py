"""PCF (R-062), step 7a, part 1: one fault after another is planted in a copy of DB/PCF, and the tests must notice each.

Each fault changes one place of one file. The tests of that file are run on the copy, stopping at the first that fails; its name is
printed. A fault that no test notices is a gap in the tests. First the tests are run on the copy as it is, and must all pass.
Nothing is changed in the repository. In the cloud, with gcc.
Run from anywhere:   python3 -B part1_planted_faults.py"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEV = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
RULES, PATH, FLIGHT, C = 'pcf_rules.py', 'pcf_path.py', 'pcf_flight.py', 'pcf_flight.c'
TESTS = {RULES: 'test_pcf_rules.py', PATH: 'test_pcf_path.py', FLIGHT: 'test_pcf_flight.py', C: 'test_pcf_flight.py'}
# (the file, what is there, what is put in its place, what that means)
FAULTS = (
    (RULES, 'return 0 if 2 * abs(shortest) == size else shortest', 'return shortest', 'a move just half way round counts as one'),
    (RULES, 'shortest = (end - start + size // 2) % size - size // 2', 'shortest = end - start', 'a move does not go round the board'),
    (RULES, 'RECENT_DRAWS, HALF_AFTER = 25, 3', 'RECENT_DRAWS, HALF_AFTER = 24, 3', 'RECENT counts 24 draws'),
    (RULES, 'RECENT_DRAWS, HALF_AFTER = 25, 3', 'RECENT_DRAWS, HALF_AFTER = 25, 4', 'a move counts half of the one four later'),
    (RULES, 'place = order if self.last_place[number] is None', 'place = 0 if self.last_place[number] is None',
     'a number never drawn takes the first exit place'),
    (RULES, 'if draw < self.draws - 1]', 'if draw < self.draws - 2]', 'the newest move is left out'),
    (RULES, 'own = self.own_moves(number) if way.vector == SAME_NUMBER else []', 'own = []', 'a number never goes by its own moves'),
    (RULES, 'down, across = 0.0 - down, 0.0 - across', 'down, across = -down, -across', 'nought gets a minus sign when reversed'),
    (RULES, 'NO_MOVE = 1e-12', 'NO_MOVE = 1.02e-12', 'the limit of no direction is a little too wide'),
    (RULES, 'NO_MOVE = 1e-12', 'NO_MOVE = 0.98e-12', 'the limit of no direction is a little too narrow'),
    (RULES, 'max(times, 1) / expected', 'times / expected', 'a number never drawn has no circle'),
    (RULES, 'self.board.particles * self.draws /', 'self.board.particles * (self.draws - 1) /', 'one draw too few is counted'),
    (RULES, 'np.floor(DEGREES * np.asarray(values))', 'np.round(DEGREES * np.asarray(values))', 'directions are rounded'),
    (RULES, '(degree + 0.5) * pi / 180', 'degree * pi / 180', 'directions at the edge of each degree'),
    (RULES, 'atan2(self.down, self.across) + launch - 1', 'atan2(self.down, self.across) - launch + 1', 'turned anticlockwise'),
    (RULES, 'generator.advance(BLOCK * first_row)', 'generator.advance(first_row)', 'a batch begins at the wrong row'),
    (RULES, 'DROPPED_BITS, STEP = 11, 2.0 ** -53', 'DROPPED_BITS, STEP = 12, 2.0 ** -52', 'one bit fewer of each random number'),
    (RULES, '(sign * counts[number], self.ranks[number])', '(sign * counts[number], number)', 'equal counts go by the number'),
    (RULES, 'counts, sign = self.times_recent if length == RECENT else self.times, -1', 'counts, sign = self.times, -1',
     'RECENT counts all draws'),
    (RULES, 'NOT_USED if (start, vector) == (LAST_DRAW, ANY) else length', 'length', 'LAST_DRAW with ANY is there twice'),
    (RULES, 'percentage / 100', 'percentage / 10', 'a share ten times too wide'),
    (RULES, '6560B48692D3DAF2', '6560B48692D3DAF3', 'one character of a seed is another'),
    (RULES, "|seed|{pulse}'", "|seed'", 'all seeds have the same random numbers'),
    (PATH, 'keep = (near < reach) & (millionths > begin * MILLION)', 'keep = (near < reach) & (millionths >= begin * MILLION)',
     'the start itself is met at the launch, and a box at a seam twice'),
    (PATH, '(millionths > begin * MILLION)', '((millionths > begin * MILLION) | (part == 0) & (along > 0))',
     'ahead begins at any distance'),
    (PATH, 'THROUGH, EDGE = 1e-9, 1e-9', 'THROUGH, EDGE = 1e-9, 0.0', 'there is no limit at the edge, in Python'),
    (PATH, '(millionths <= end * MILLION)', '(millionths < end * MILLION)', 'a box just at the end of a piece is lost'),
    (PATH, '(near < reach)', '(near <= reach)', 'a box at the very edge is kept'),
    (PATH, 'THROUGH, EDGE = 1e-9,', 'THROUGH, EDGE = 0.9e-9,', 'the limit of "through the centre" is too narrow'),
    (PATH, 'THROUGH, EDGE = 1e-9,', 'THROUGH, EDGE = 1.1e-9,', 'the limit of "through the centre" is too wide'),
    (PATH, 'along * MILLION + 0.5', 'along * MILLION', 'distances are cut off and not rounded'),
    (PATH, 'np.lexsort((col, row, self.ranks[number],', 'np.lexsort((col, row, number,', 'ties on a path go by the number'),
    (PATH, 'np.lexsort((col, row, self.ranks[number],', 'np.lexsort((col, -row, self.ranks[number],',
     'two images of a number the wrong way round'),
    (PATH, '(number >= board.numbers)', '(number > board.numbers)', 'the first empty box of Oz Lotto catches'),
    (PATH, 'PIECE * part, min(PIECE * (part + 1), LIMIT)', 'PIECE * part, PIECE * (part + 1)', 'a launch goes 1,008 boxes'),
    (PATH, 'heading.launched(launch + 1)', 'heading', 'a later launch is not turned'),
    (PATH, 'np.where(near < THROUGH, 0.0, near)', 'near', 'nothing counts as through the centre'),
    (FLIGHT, 'self.random.more()', 'self.random.more(); self.used[:] = 0', 'the random numbers begin again after a block'),
    (FLIGHT, 'piece >= pcf_path.PIECES', 'piece > pcf_path.PIECES', 'a flight goes on into the launch after the last'),
    (C, '#define EDGE 1e-9', '#define EDGE 0.0', 'there is no limit at the edge, in C'),
    (C, '#define EDGE 1e-9', '#define EDGE 1e-6', 'the limit at the edge is too wide, in C'),
    (C, 'w->passed[run] = 1;', 'w->passed[run] = 1; w->used[run]++;', 'a taken circle uses a random number'),
    (C, '            taken[caught] = 1;\n', '', 'a number that has caught is not taken'),
    (C, '(chance == 1 ? BINS - 1 : (int64_t) (10 * chance))', '((int64_t) (9.999 * chance))', 'a centre is counted with the last tenth'),
    (C, '(flight >= w->particles)', '(flight > w->particles)', 'the first flight for WORST is counted with TOP'),
    (C, 'launches > 1', 'launches > 2', 'a second launch is not counted'),
    (C, '            w->passed[run] = 0;\n', '', 'every later flight is said to have passed a taken circle'),
    (C, '            w->at_piece[run] = 0;\n', '', 'a flight begins where the one before it ended'),
    (C, 'number = w->number[place] + heading * width;', 'number = w->number[place];', 'all directions have the numbers of the first'),
    (C, 'w->random + w->row[run] * w->columns', 'w->random', 'all repeats use the first row of random numbers'),
)


def copy_of_dev(folder: Path) -> Path:
    """The files that the tests need, in a folder of their own."""
    for name in ('DB/PCF', 'DB/AV', 'src/evaluation'):
        shutil.copytree(DEV / name, folder / name, ignore=shutil.ignore_patterns('__pycache__', '*.so'))
    (folder / 'tests').mkdir()
    for file in (*(DEV / 'tests' / test for test in set(TESTS.values())), DEV / 'tests/pcf_fixtures.py'):
        shutil.copy(file, folder / 'tests')
    return folder


def tried(fault) -> tuple:
    """(whether the tests passed, the first that did not, what it said last) with one fault planted; None: none is."""
    with tempfile.TemporaryDirectory() as name:
        folder, pattern = copy_of_dev(Path(name)), 'test_pcf_*.py'
        if fault:
            file, old, new, _ = fault
            pattern, path = TESTS[file], folder / 'DB/PCF' / file
            text = path.read_bytes().decode('ascii').replace('\r\n', '\n')
            assert text.count(old) == 1, (old, text.count(old))
            path.write_text(text.replace(old, new))
        try:
            done = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-f', '-s', 'tests', '-p', pattern], cwd=folder,
                                  capture_output=True, text=True, timeout=180)
        except subprocess.TimeoutExpired:
            return False, 'no answer in three minutes', ''
        failed = re.search(r'^(?:FAIL|ERROR): (\w+)', done.stderr, re.M)
        return done.returncode == 0, failed and failed[1], done.stderr.strip().split('\n')[-1]


def main() -> None:
    passed, _, said = tried(None)
    print(f'without a fault: {said}')
    assert passed
    missed = 0
    with ThreadPoolExecutor(2) as several:
        for (file, _, _, what), (passed, test, _) in zip(FAULTS, several.map(tried, FAULTS)):
            missed += passed
            print(f'{"NOT NOTICED" if passed else "noticed"}: {file}: {what}' + ('' if passed else f'\n    {test}'), flush=True)
    print(f'{len(FAULTS)} faults planted, one at a time; {missed} not noticed')


if __name__ == '__main__':
    main()
