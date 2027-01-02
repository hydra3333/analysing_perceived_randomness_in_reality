"""PCF (R-062), step 7a, part 2: one fault after another is planted in a copy of DB/PCF, and the tests must notice each.

As part1_planted_faults.py, for the work of one draw, the database, the source of the draws and the command: each fault changes one place
of one file, and the tests named with it are run on the copy until the first that fails, whose name is printed. Nothing is changed in the
repository. In the cloud, with gcc.
Run from anywhere:   python3 -B part2_planted_faults.py"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEV = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
DRAW, BASE, SOURCE, RUN, CHECKS, VIEWS = ('pcf_draw.py', 'pcf_database.py', 'pcf_source.py', 'pcf_run.py', 'pcf_checks.sql',
                                          'pcf_definition.sql')
TESTS = {DRAW: 'test_pcf_d*.py', BASE: 'test_pcf_database.py', SOURCE: 'test_pcf_run.py', RUN: 'test_pcf_run.py',
         CHECKS: 'test_pcf_database.py', VIEWS: 'test_pcf_database.py'}
# (the file, what is there, what is put in its place, what that means)
FAULTS = (
    (DRAW, 'before = target - its.first\n', 'before = target - its.first + 1\n', 'the draw itself is among the draws before it'),
    (DRAW, 'earlier[board.name], combinations, saved)', 'earlier[boards[0].name], combinations, saved)',
     'the Powerball goes by the main numbers'),
    (DRAW, 'TOP: [order[:one.board.particles]', 'TOP: [order[1:one.board.particles + 1]', 'FREQUENCY leaves out the most drawn'),
    (DRAW, '-one.times[number], one.ranks[number]', '-one.times[number], number', "FREQUENCY's ties go by the number"),
    (DRAW, 'there = piece * PER_PIECE + np.arange(len(near)) <= far[:, None]', 'there = piece * PER_PIECE <= far[:, None]',
     'boxes beyond the end of the last flight are kept'),
    (DRAW, '<= far[:, None]\n', '< far[:, None]\n', 'the box where a flight ended is not kept'),
    (DRAW, 'self.radii[self.kind]', 'self.radii[self.kind * 0]', 'every recipe flies with the first circle'),
    (DRAW, 'if top + name in sets:', 'if False:', 'launches that are there already are given again'),
    (DRAW, 'enumerate(starts, 1)]', 'enumerate(starts[::-1], 1)]', 'the starts are told in the wrong order'),
    (DRAW, 'PER_DRAW + launch_name(its_recipe)))', 'PER_DRAW + its_recipe.way.id * PER_WAY))',
     "ANY's prediction is not tied to its seed's launches"),
    (BASE, "self.base.execute('ROLLBACK')", "self.base.execute('COMMIT')", 'a draw that was cut off is kept in part'),
    (BASE, 'for draw in range(self.facts[\'exp_first_marked\'], last + 2):', "for draw in range(self.facts['exp_first_marked'], last + 1):",
     'the next draw is not forecast'),
    (BASE, "balls[at] != [ball - 1]:", 'False:', 'a Powerball put right is not noticed'),
    (BASE, "drawn[draw] != source.history[rules.MAIN][at]", 'set(drawn[draw]) != set(source.history[rules.MAIN][at])',
     'another order of drawing is not noticed'),
    (BASE, 'if kept.get(draw, set()) != set(source.extra[draw - source.first])]', 'if False]', 'supplementaries put right are not noticed'),
    (BASE, 'return before not in (None, SCORING) or', 'return', 'another way of scoring is not noticed'),
    (BASE, "SELECT * FROM prize ORDER BY 1, 2').fetchall() != prizes(self.facts['exp_game'])", "SELECT 1').fetchall() == []",
     'the table of prizes is not held to the rules'),
    (BASE, 'set(mains[at - 1])', 'set(mains[at])', 'how many of the last draw were taken is counted at the draw itself'),
    (BASE, 'extra = int([ball - 1] == balls[at])', 'extra = int([ball - 1] == balls[at - 1])', 'the Powerball of the draw before counts'),
    (BASE, 'if one not in have]', 'if one not in self.recipes]', 'what is missing at an old draw is not seen'),
    (BASE, "runs[-1:] if check.name == OF_THE_NEWEST else runs", 'runs[-1:]', "an older unfinished run's work is not checked"),
    (BASE, "runs[-1:] if check.name == OF_THE_NEWEST else runs", 'runs', 'an old request is gone on with after the lists were changed'),
    (BASE, "'chance_bin': ' ON CONFLICT DO UPDATE", "'chance_bin': ' ON CONFLICT DO NOTHING' or ' ON CONFLICT DO UPDATE",
     "a later seed's bins are lost"),
    (BASE, "self.base.execute('PRAGMA locking_mode = EXCLUSIVE')", 'pass', 'the database is not held between draws'),
    (BASE, 'if self.unfinished():', 'if False:', 'a run stopped before its checks is taken for "nothing new"'),
    (SOURCE, 'if len(set(one_barrel)) < len(one_barrel) or not all(', 'if not all(', 'a number twice in a draw is taken'),
    (SOURCE, '1 <= one <= numbers for role', '1 <= one for role', 'a number that is not in the barrel is taken'),
    (SOURCE, 'more = [[ball + 1 for ball in one] for one in balls] if balls else self.extra', 'more = self.extra',
     'the fingerprint leaves the Powerballs out'),
    (SOURCE, 'held_to_the_numbers(game, found.path.name, rows, accepted)', 'pass', 'a number changed after the build is taken'),
    (SOURCE, "NUMBER = ('dnm_drw_number', 'dnm_role', 'dnm_drawn_order', 'dnm_number')",
     "NUMBER = ('dnm_drw_number', 'dnm_role', 'dnm_number', 'dnm_number')", 'numbers that changed places are taken'),
    (BASE, 'if its != (wanted or [SINGLE, *its[1:]]):', 'if False:', "a file under another one's name is taken"),
    (BASE, 'if odd:', 'if False:', 'a list that was not kept whole is not noticed'),
    (DRAW, 'if name in saved else starts', 'if False else starts', 'an old launch gets a new path when the last digit differs'),
    (RUN, 'if part not in parts:', 'if False:', 'a part of the lists that nobody knows is passed over'),
    (RUN, '{scored + again:,} tickets', '{scored:,} tickets', 'scores made again are not counted'),
    (RUN, 'and not book.unfinished():', ':', 'a fresh start that was stopped is left, and another begun'),
    (VIEWS, 'AND other.nbf_times > circle.times)', 'AND MAX(other.nbf_times, 1) > MAX(circle.times, 1))',
     'never drawn and drawn once share a rank'),
    (VIEWS, 'CHECK (pbx_near >= 0)', '', 'a distance below nought can be kept'),
    (RUN, 'if values.count(value) > 1:', 'if False:', 'a value twice in a list is taken'),
    (RUN, "why = 'a fresh seed has a database of its own'", 'why = None', 'a second fresh start goes on with the first seed'),
    (RUN, 'if any(faults.values()):', 'if False:', 'a run is finished though a check found something'),
    (RUN, "workers.share(pcf_draw.shared_name(game), book.shared(sources[game]))",
     "workers.share(pcf_draw.shared_name(game), book.shared(list(sources.values())[0]))", "a game is given the other's history"),
    (CHECKS, 'brl_numbers) ELSE 1.0 END - 1e-9);', 'brl_numbers) ELSE 1.0 END);',
     'an ending that only touches its circle passes the check'),
    (VIEWS, 'WHERE pbx_near < circle.radius - 1e-9;', 'WHERE pbx_near <= circle.radius;', 'v_met tells touches as meetings'),
)


def copy_of_dev(folder: Path) -> Path:
    """The files that the tests need, in a folder of their own."""
    for name in ('DB', 'src', 'infrastructure', 'tests'):
        shutil.copytree(DEV / name, folder / name, ignore=shutil.ignore_patterns('__pycache__', '*.so', '*.sqlite', '*.html', '*.csv'))
    for file in DEV.iterdir():
        if file.is_file():
            shutil.copy(file, folder)
    return folder


def tried(fault) -> tuple:
    """(whether the tests passed, the first that did not) with one fault planted."""
    with tempfile.TemporaryDirectory() as name:
        folder = copy_of_dev(Path(name) / 'copy_DEV')
        file, old, new, _ = fault
        path = folder / 'DB/PCF' / file
        text = path.read_bytes().decode('ascii').replace('\r\n', '\n')
        assert text.count(old) == 1, (file, old, text.count(old))
        path.write_text(text.replace(old, new))
        try:
            done = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-f', '-s', 'tests', '-p', TESTS[file]], cwd=folder,
                                  capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired:
            return False, 'no answer in five minutes'
        failed = re.search(r'^(?:FAIL|ERROR): (\w+)', done.stderr, re.M)
        return done.returncode == 0, failed[1] if failed else done.stderr[-300:]


def main() -> None:
    missed = 0
    with ThreadPoolExecutor(2) as several:
        for (file, _, _, what), (passed, test) in zip(FAULTS, several.map(tried, FAULTS)):
            missed += passed
            print(f'{"NOT NOTICED" if passed else "noticed"}: {file}: {what}' + ('' if passed else f'\n    {test}'), flush=True)
    print(f'{len(FAULTS)} faults planted, one at a time; {missed} not noticed')


if __name__ == '__main__':
    main()
