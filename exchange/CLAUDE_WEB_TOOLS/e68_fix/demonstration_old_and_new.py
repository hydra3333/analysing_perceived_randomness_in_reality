"""RAT-190's demonstration (paper section 4), on invented fixture trees only: the RAT-188 program and the RAT-190
program each make their own reports, a NO_CHANGE ledger line is added as the updater adds it, and each runs again;
their CSVs are compared; then the transition comparison is tried on the RAT-188 program's pairs, once as they are
and once with one byte changed. Nothing real is read; nothing outside the throwaway folder is written.

Usage: python demonstration_old_and_new.py <repository> <the RAT-188 a_p_r_i_r_DEV/src, extracted> <throwaway folder>
"""
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    """Run the demonstration and print what each step gave."""
    repository, old_src, folder = (Path(argument).resolve() for argument in sys.argv[1:4])
    dev = repository / 'a_p_r_i_r_DEV'
    sys.path[:0] = [str(dev / 'tests'), str(dev / 'src'), str(dev / 'src' / 'methods')]
    import research_fixtures as fixtures
    from research.reader import sound_last_line
    from updater.results_updater import ledger_line
    programs = {'RAT-188': old_src / 'reporting' / 'studies' / 'E_068',
                'RAT-190': dev / 'src' / 'reporting' / 'studies' / 'E_068'}
    oz_last = fixtures.get_profile('OZLOTTO').first_draw + 110
    lasts = {'POWERBALL': 1255, 'OZLOTTO': oz_last}
    folder.mkdir()
    trees = {}
    for name in programs:
        trees[name] = fixtures.make_tree(folder / name.replace('-', ''), 'DEV')
        for game, last in lasts.items():
            fixtures.write_results(trees[name], game, last, version=4)

    def run(program, tree):
        done = subprocess.run([sys.executable, '-I', '-B', '-c',
                               'import sys; sys.path.insert(0, sys.argv[1]); import study_e68; '
                               'sys.exit(study_e68.main(["BOTH"], sys.argv[2]))', str(programs[program]), str(tree)],
                              capture_output=True, text=True, cwd=str(folder))
        log = (tree / 'results' / 'studies' / 'E_068' / 'E68_STUDY_LOG.txt').read_text().splitlines()[-1]
        print(f'  {program} program: exit {done.returncode}; log: {log.split(" | ", 3)[-1]}')
        return done.returncode

    def no_change(tree):
        for game in lasts:
            ledger = tree / 'source_data' / f'{game}_results_master_ledger.csv'
            last = sound_last_line(ledger.read_bytes())
            row = dict(last, version=int(last['version']) + 1, utc='2026-12-20T04:29:26+00:00', action='NO_CHANGE',
                       added_count=0, added_first='', added_last='', backup_file='', backup_sha256='',
                       note='overlapping draws matched')
            ledger.write_bytes(ledger.read_bytes() + ledger_line(row))

    print('1. Each program makes its own reports (results at ledger version 4):')
    codes = [run(name, trees[name]) for name in programs]
    print('2. A NO_CHANGE line added to both games\' ledgers (version 5), and each program runs again:')
    for name in programs:
        no_change(trees[name])
    codes += [run(name, trees[name]) for name in programs]
    print('3. The two programs\' CSVs, byte for byte:')
    same_csvs = True
    for game, last in lasts.items():
        name = f'E68_STUDY_{game}_to_{last}.csv'
        same = ((trees['RAT-188'] / 'results' / 'studies' / 'E_068' / name).read_bytes() ==
                (trees['RAT-190'] / 'results' / 'studies' / 'E_068' / name).read_bytes())
        same_csvs &= same
        print(f'  {name}: {"identical" if same else "DIFFERENT"}')
    print('4. The transition on the RAT-188 program\'s tree: its pairs moved aside, the RAT-190 program run there:')
    old_tree = trees['RAT-188']
    out = old_tree / 'results' / 'studies' / 'E_068'
    moved = folder / 'moved_aside'
    moved.mkdir()
    for path in sorted(out.glob('E68_STUDY_*_to_*.*')):
        shutil.move(str(path), str(moved / path.name))
    place = old_tree / 'src' / 'reporting' / 'studies' / 'E_068'
    place.mkdir(parents=True)
    shutil.copyfile(programs['RAT-190'] / 'study_e68.py', place / 'study_e68.py')
    codes.append(run('RAT-190', old_tree))
    tool = repository / 'exchange' / 'CLAUDE_WEB_TOOLS' / 'e68_fix' / 'compare_e68_transition.py'
    compare = [sys.executable, '-I', '-B', str(tool), str(moved), str(out)]
    first = subprocess.run(compare, capture_output=True, text=True)
    print('  the transition comparison, as the pairs are:')
    print(''.join(f'    {line}\n' for line in first.stdout.splitlines()), end='')
    txt = moved / f'E68_STUDY_POWERBALL_to_{lasts["POWERBALL"]}.txt'
    original = txt.read_bytes()
    txt.write_bytes(original.replace(b'Mixture: final', b'Mixture:  final', 1))
    second = subprocess.run(compare, capture_output=True, text=True)
    txt.write_bytes(original)
    print('  the transition comparison, with one byte of a moved-aside TXT changed:')
    print(''.join(f'    {line}\n' for line in second.stdout.splitlines() if 'DIFFERENT' in line), end='')
    expected = (codes == [0, 0, 3, 0, 0] and same_csvs and first.returncode == 0 and second.returncode == 1)
    print('DEMONSTRATION AS EXPECTED' if expected else f'NOT AS EXPECTED: codes {codes}, CSVs {same_csvs}, '
          f'comparisons {first.returncode} {second.returncode}')


if __name__ == '__main__':
    main()
