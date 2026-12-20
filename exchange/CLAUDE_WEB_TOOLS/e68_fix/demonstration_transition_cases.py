"""RAT-190's transition comparison, corrected for the build review (R190B-C01, C02), tried on invented fixture trees
in every case the reviewer named: the positive controls (both games; one game), the damaged-TXT control, a reordered
scored row (with the TXT's digest left alone, and with it made to match), a missing scored row, a changed non-law
field on NEXT, an empty and a non-existent moved folder, a missing expected pair, a disputed older pair with no
same-range reference, and malformed input. Each case starts from a fresh copy of a tree whose pairs the RAT-188
program made (ledger version 4) and then refused after a NO_CHANGE line (version 5), as in DEV. Nothing real is read.

Usage: python demonstration_transition_cases.py <repository> <the RAT-188 a_p_r_i_r_DEV/src, extracted> <throwaway>
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    """Run every case and print what each gave; DEMONSTRATION AS EXPECTED if each ended as it should."""
    repository, old_src, folder = (Path(argument).resolve() for argument in sys.argv[1:4])
    dev = repository / 'a_p_r_i_r_DEV'
    sys.path[:0] = [str(dev / 'tests'), str(dev / 'src'), str(dev / 'src' / 'methods')]
    import research_fixtures as fixtures
    from research.reader import sound_last_line
    from updater.results_updater import ledger_line
    programs = {'old': old_src / 'reporting' / 'studies' / 'E_068',
                'new': dev / 'src' / 'reporting' / 'studies' / 'E_068'}
    tool = repository / 'exchange' / 'CLAUDE_WEB_TOOLS' / 'e68_fix' / 'compare_e68_transition.py'
    oz = fixtures.get_profile('OZLOTTO').first_draw + 110
    folder.mkdir()

    def run(program, tree):
        return subprocess.run([sys.executable, '-I', '-B', '-c', 'import sys; sys.path.insert(0, sys.argv[1]); '
                               'import study_e68; sys.exit(study_e68.main(["BOTH"], sys.argv[2]))',
                               str(programs[program]), str(tree)], capture_output=True, text=True).returncode

    def no_change(tree):
        for game in ('POWERBALL', 'OZLOTTO'):
            ledger = tree / 'source_data' / f'{game}_results_master_ledger.csv'
            last = sound_last_line(ledger.read_bytes())
            row = dict(last, version=int(last['version']) + 1, action='NO_CHANGE', added_count=0, added_first='',
                       added_last='', backup_file='', backup_sha256='', note='overlapping draws matched')
            ledger.write_bytes(ledger.read_bytes() + ledger_line(row))

    def base(name, powerball_last):
        tree = fixtures.make_tree(folder / 'bases' / name, 'DEV')
        fixtures.write_results(tree, 'POWERBALL', powerball_last, version=4)
        fixtures.write_results(tree, 'OZLOTTO', oz, version=4)
        assert run('old', tree) == 0
        no_change(tree)
        assert run('old', tree) == 3
        place = tree / 'src' / 'reporting' / 'studies' / 'E_068'
        place.mkdir(parents=True)
        shutil.copyfile(programs['new'] / 'study_e68.py', place / 'study_e68.py')
        return tree

    bases = {'same': base('same', 1255), 'older': base('older', 1254)}
    results = []

    def case(name, base_name, move, delete=(), damage=None, results_to=None, moved_name='moved', expected=(),
             wanted=0):
        tree = folder / 'cases' / name.replace(' ', '_').replace(',', '') / 'tree_DEV'
        shutil.copytree(bases[base_name], tree)
        out = tree / 'results' / 'studies' / 'E_068'
        moved = tree.parent / 'moved'
        moved.mkdir()
        for game in move:
            for path in out.glob(f'E68_STUDY_{game}_to_*.*'):
                shutil.move(str(path), str(moved / path.name))
        for game in delete:
            for path in out.glob(f'E68_STUDY_{game}_to_*.*'):
                path.unlink()
        if results_to:
            fixtures.write_results(tree, 'POWERBALL', results_to, version=6)
        assert run('new', tree) == 0, name
        if damage:
            damage(moved)
        target = tree.parent / moved_name
        if moved_name == 'empty':
            target.mkdir()
        done = subprocess.run([sys.executable, '-I', '-B', str(tool), str(target), str(out), *expected],
                              capture_output=True, text=True)
        verdict = done.stdout.strip().splitlines()[-1]
        ok = done.returncode == wanted and 'Traceback' not in done.stdout + done.stderr
        results.append(ok)
        print(f'{name}: exit {done.returncode} (expected {wanted}): {"as expected" if ok else "NOT AS EXPECTED"}')
        print(f'    {verdict}')

    def rewrite_csv(moved, game, change, fix_digest):
        csv = next(moved.glob(f'E68_STUDY_{game}_to_*.csv'))
        data = csv.read_bytes()
        changed = change(data)
        csv.write_bytes(changed)
        if fix_digest:
            txt = csv.with_suffix('.txt')
            txt.write_bytes(txt.read_bytes().replace(hashlib.sha256(data).hexdigest().encode(),
                                                     hashlib.sha256(changed).hexdigest().encode()))

    def swap_scored(data):
        lines = data.split(b'\r\n')
        lines[1], lines[2] = lines[2], lines[1]
        return b'\r\n'.join(lines)

    def drop_scored(data):
        lines = data.split(b'\r\n')
        del lines[2]
        return b'\r\n'.join(lines)

    def fill_next_factor(data):
        lines = data.split(b'\r\n')
        fields = lines[-2].split(b',')
        header = lines[0].split(b',')
        fields[header.index(b'crest1_factor')] = b'1'
        lines[-2] = b','.join(fields)
        return b'\r\n'.join(lines)

    both = ('POWERBALL:1255', f'OZLOTTO:{oz}')
    print(f'Bases: pairs made by the RAT-188 program at ledger version 4, refused by it after NO_CHANGE (version 5).')
    case('positive control, both games', 'same', ('POWERBALL', 'OZLOTTO'), expected=both, wanted=0)
    case('positive control, one game moved (the other deleted as undisputed)', 'same', ('POWERBALL',),
         delete=('OZLOTTO',), expected=('POWERBALL:1255',), wanted=0)
    case('damaged TXT control (a summary byte)', 'same', ('POWERBALL', 'OZLOTTO'), expected=both, wanted=1,
         damage=lambda m: (lambda t: t.write_bytes(t.read_bytes().replace(b'Mixture: final', b'Mixture:  final', 1)))(
             m / 'E68_STUDY_POWERBALL_to_1255.txt'))
    case('reordered scored rows, the TXT left alone', 'same', ('POWERBALL', 'OZLOTTO'), expected=both, wanted=1,
         damage=lambda m: rewrite_csv(m, 'POWERBALL', swap_scored, False))
    case('reordered scored rows, the TXT digest made to match', 'same', ('POWERBALL', 'OZLOTTO'), expected=both,
         wanted=1, damage=lambda m: rewrite_csv(m, 'POWERBALL', swap_scored, True))
    case('a missing scored row, the digest made to match', 'same', ('POWERBALL', 'OZLOTTO'), expected=both,
         wanted=1, damage=lambda m: rewrite_csv(m, 'POWERBALL', drop_scored, True))
    case('a non-law field filled on NEXT, the digest made to match', 'same', ('POWERBALL', 'OZLOTTO'),
         expected=both, wanted=1, damage=lambda m: rewrite_csv(m, 'POWERBALL', fill_next_factor, True))
    case('an empty moved folder', 'same', ('POWERBALL', 'OZLOTTO'), moved_name='empty', expected=both, wanted=1)
    case('a moved folder that does not exist', 'same', ('POWERBALL', 'OZLOTTO'), moved_name='no_such_folder',
         expected=both, wanted=1)
    case('a missing expected pair (only Powerball moved, both expected)', 'same', ('POWERBALL',),
         delete=('OZLOTTO',), expected=both, wanted=1)
    case('a disputed older pair with no same-range reference', 'older', ('POWERBALL',), delete=('OZLOTTO',),
         results_to=1255, expected=('POWERBALL:1254',), wanted=1)
    case('malformed input (a word that is not GAME:LAST)', 'same', ('POWERBALL', 'OZLOTTO'),
         expected=('POWERBALL:x',), wanted=1)
    print('DEMONSTRATION AS EXPECTED' if all(results) else 'NOT AS EXPECTED')


if __name__ == '__main__':
    main()
