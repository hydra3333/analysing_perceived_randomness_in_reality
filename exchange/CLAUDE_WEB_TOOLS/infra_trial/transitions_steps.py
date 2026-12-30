LONG_HISTORY = 160
print('A: today\'s DEV, its own backup, a pull that brings the move, its job, and the SAME proof')
dev = make_dev(OLD, 'a_DEV')
for real in ('E_001', 'E_012', 'E_029', 'E_061'):              # some real methods too
    shutil.copytree(OLD / 'src/methods' / real, dev / 'src/methods' / real, ignore=shutil.ignore_patterns('__pycache__'))
for game in ('POWERBALL', 'OZLOTTO'):                           # a longer history here, so that the real methods have targets
    fx.write_results(dev, game, fx.get_profile(game).first_draw + LONG_HISTORY)
def git(*words):
    code, said = run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'core.autocrlf=false', *words], cwd=dev)
    assert code == 0, said
    return said
(dev / '.gitignore').write_text('__pycache__/\n.venv/\nresults/\nrecords/\nsource_data/\ntransitory_data/\nENVIRONMENT.ini\n')
git('init', '-q'), git('add', '-A'), git('commit', '-qm', 'before')
run([python(dev), '-I', '-c', f'import sys; sys.path[:0] = [{str(dev)!r}, {str(dev / "src")!r}, {str(dev / "deploy")!r}]; import installer.receiver, db_lists, research.backup'])
code, said = job(dev)
check('today\'s DEV runs its job', code == 0, tail(said))
code, said = command(dev, 'backup')
check('it makes its backup', code == 0, tail(said))
proof = newest_backup(dev)
moved = make_dev(NEW, 'a2_DEV')
for path in git('ls-files').split('\n'):
    if path and not path.startswith('src/methods/E_') and path != '.gitignore':
        (dev / path).unlink()
for path in sorted(moved.rglob('*')):
    relative = path.relative_to(moved)
    if path.is_file() and relative.parts[0] not in ('.venv', 'ENVIRONMENT.ini', 'transitory_data') and not relative.as_posix().startswith('src/methods/E_'):
        (dev / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dev / relative)
git('add', '-A'), git('commit', '-qm', 'after'), git('checkout', '-q', 'HEAD~1'), git('checkout', '-q', '-')
left = sorted(path.relative_to(dev).as_posix() for path in dev.rglob('__pycache__') if path.relative_to(dev).as_posix().split('/')[0] in ('deploy', 'installer'))
print(f'  SEEN: left behind by the pull (Python\'s own caches, which Git does not touch): {", ".join(left) or "nothing"}')
code, said = job(dev)
check('after the pull its job runs', code == 0, tail(said))
check('it calculated everything again once', 'written: ' in said and not re.search(r'written: 0 forecasts', said), tail(said))
code, said = run([python(dev), '-I', '-B', '-u', dev / 'infrastructure/deploy/compare_science_with_backup.py', proof], cwd=dev)
check('the project\'s own proof says SAME', code == 0 and 'SAME' in said, tail(said, 10))
print('  ' + tail(said, 2))
for game in ('POWERBALL', 'OZLOTTO'):
    made = {f'{p.parent.parent.name}/{p.parent.name}': len(p.read_bytes().splitlines()) - 1
            for p in sorted((dev / 'results/research' / game / 'variants').rglob('forecasts.jsonl'))}
    print(f'  {game}: forecasts of each method compared: {made}')

print('SETTING UP: today\'s software makes its release, a QA, a PROD with work, and the PROD\'s backup')
old_dev = make_dev(OLD, 'old_DEV')
old_release = release_of(old_dev)
old_qa = new_tree(old_release, 'b_QA')
draws(old_qa)
code, said = job(old_qa)
check('today\'s QA runs its job', code == 0, tail(said))
old_prod = new_tree(old_release, 'old_PROD')
draws(old_prod)
code, said = job(old_prod)
check('today\'s PROD runs its job', code == 0, tail(said))
code, said = command(old_prod, 'backup')
check('today\'s PROD makes a backup', code == 0, tail(said))
old_backup = newest_backup(old_prod)
for name in ('c_QA', 'h_QA', 'e_QA', 'f_QA'):
    shutil.copytree(old_qa, ROOT / name, symlinks=True)
    give_environment(ROOT / name, 'QA')
before = science(old_qa)
print(f'  ({len(before)} files of results)')

print('MAKING: the moved software makes its releases')
new_dev = make_dev(NEW, 'new_DEV')
no_db = release_of(new_dev, ('ALL', 'INFRA'))
new_release = release_of(new_dev)
names = [path.relative_to(new_release).as_posix() for path in new_release.rglob('*') if path.is_file()]
check('the release holds shared and backup in its tree, the installer at its top, and no deploy',
      any(n.startswith('tree/infrastructure/shared/') for n in names) and any(n.startswith('tree/infrastructure/backup/') for n in names)
      and any(n.startswith('installer/') for n in names) and not any('deploy' in n for n in names)
      and not any(n.startswith('tree/infrastructure/installer') for n in names))
code, said = start(new_release, 'Install_Release.py', '--check')
check('Install_Release --check passes it', code == 0, tail(said))

print('B: today\'s QA, the new release with DB')
code, said = start(new_release, 'Install_Release.py', old_qa, '--show')
check('--show plans it and changes nothing', code == 0 and old_layout(old_qa), tail(said))
code, said = start(new_release, 'Install_Release.py', old_qa)
check('it installs and its job completes', code == 0, tail(said))
check('the tree has the new layout, nothing old left', new_layout(old_qa))
check('its record keeps the same form, the same four parts and nothing more', set(record(old_qa)) == {'format', 'release',
      'copied_from_backup', 'parts', 'methods'} and record(old_qa)['format'] == 'INSTALLED-1' and
      set(record(old_qa)['parts']) == {'engine', 'updater', 'reporting', 'launchers'})
check('every forecast and score is the same, its time of making apart', science(old_qa) == before,
      str([n for n in set(before) | set(science(old_qa)) if before.get(n) != science(old_qa).get(n)][:4]))
good, said = db_starts(old_qa)
check('its DB programs start', good, tail(said))
code, said = job(old_qa)
check('the next job writes no forecast and no score in either game', code == 0 and work_of(said) == NOTHING, tail(said, 12))
kept = said

print('C: today\'s QA, the new release without DB')
tree = ROOT / 'c_QA'
_, kept_plan = start(no_db, 'Install_Release.py', tree, '--show')
code, said = start(no_db, 'Install_Release.py', tree)
check('it installs and its job completes', code == 0, tail(said))
good, said = db_starts(tree)
check('the plan said beforehand that its DB programs may not start', 'may not start' in kept_plan, kept_plan[-600:])
print(f'  SEEN: its old DB programs {"start" if good else "do not start: " + tail(said, 1)}')
code, said = start(new_release, 'Install_Release.py', tree)
check('the release with DB then puts it right', code == 0 and db_starts(tree)[0], tail(said))

print('D: an empty folder, the new release')
fresh = new_tree(new_release, 'd_QA')
check('it has the new layout', new_layout(fresh))
draws(fresh)
code, said = job(fresh)
check('its job runs, with the same forecasts and scores as today\'s software made', code == 0 and science(fresh) == before, tail(said))

print('E: a QA of the new layout, the software and data of today\'s PROD, from its old backup')
tree = ROOT / 'e_QA'
code, said = start(new_release, 'Install_Release.py', tree)
check('(first it is given the new layout)', code == 0 and new_layout(tree), tail(said))
whole = contents(tree)
code, said = start(new_release, 'Copy_From_Backup.py', old_backup, tree, 'both')
check('without --older it is refused, and not a file of the tree changed', code == 2 and whole == contents(tree) and 'older' in said, tail(said))
code, said = start(new_release, 'Copy_From_Backup.py', old_backup, tree, 'both', '--older')
check('with --older the copy completes and its job runs', code == 0, tail(said))
check('the tree goes back whole to the old layout', old_layout(tree), str(sorted(p.name for p in tree.iterdir())))
check('its results are the PROD\'s', science(tree) == science(old_prod))
good, said = db_starts(tree)
check('its DB programs start', good, tail(said))
code, said = start(new_release, 'Install_Release.py', tree)
check('the new release then brings it forward again', code == 0 and new_layout(tree), tail(said))

print('F: a PROD of the new layout; its backup into a QA of the old')
code, said = start(new_release, 'Install_Release.py', old_prod)
check('PROD is brought forward', code == 0 and new_layout(old_prod), tail(said))
code, said = command(old_prod, 'backup')
check('it makes a backup', code == 0, tail(said))
new_backup = newest_backup(old_prod)
with zipfile.ZipFile(new_backup) as archive:
    check('the backup holds the two folders', any('infrastructure/shared/settings.py' in n for n in archive.namelist()))
tree = ROOT / 'f_QA'
code, said = start(new_release, 'Copy_From_Backup.py', new_backup, tree, 'software')
check('its software goes into an old QA, whose job runs', code == 0 and new_layout(tree), tail(said))

tree = ROOT / 'fb_QA'
shutil.copytree(ROOT / 'c_QA', tree, symlinks=True)
give_environment(tree, 'QA')
code, said = start(new_release, 'Copy_From_Backup.py', new_backup, tree, 'both')
check('and both software and data into a QA of the new', code == 0 and new_layout(tree) and science(tree) == before, tail(said))
empty = ROOT / 'fe_PROD'
empty.mkdir()
code, said = start(new_release, 'Copy_From_Backup.py', new_backup, empty, 'both')
give_environment(empty, 'PROD')
code, said = start(new_release, 'Copy_From_Backup.py', new_backup, empty, 'both')
check('and both into an empty PROD folder, through its pause', code == 0 and new_layout(empty) and science(empty) == before, tail(said))

print('J: today\'s OWN copier (from its unpacked release) given the backup of a PROD of the new layout (the reviewer\'s J5-1)')
for scope in ('software', 'both'):
    for words in ((), ('--older',)):
        tree = ROOT / f'j_{scope}{len(words)}_QA'
        shutil.copytree(ROOT / 'h_QA', tree, symlinks=True)
        give_environment(tree, 'QA')
        whole = {p: p.read_bytes() for p in tree.rglob('*') if p.is_file() and '.venv' not in p.parts}
        code, said = start(old_release, 'Copy_From_Backup.py', new_backup, tree, scope, *words)
        check(f'{scope} {" ".join(words)}: refused, and not a file of the tree changed', code == 2 and 'launchers differ' in said and
              whole == {p: p.read_bytes() for p in tree.rglob('*') if p.is_file() and '.venv' not in p.parts}, tail(said))
tree = ROOT / 'j_old_QA'
shutil.copytree(ROOT / 'h_QA', tree, symlinks=True)
give_environment(tree, 'QA')
code, said = start(old_release, 'Copy_From_Backup.py', old_backup, tree, 'software')
check('today\'s copier still takes today\'s own backup', code == 0 and old_layout(tree), tail(said))
print('   and the new copier given a new backup that is damaged')
def damaged(name, change):
    path = ROOT / 'backups/old_PROD' / new_backup.name.replace('PROD_', 'PROD_', 1).replace('on_demand', name)
    with zipfile.ZipFile(new_backup) as whole, zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as less:
        for item in whole.namelist():
            data = change(item, whole.read(item))
            if data is not None:
                less.writestr(item, data)
    return path
for name, change in (('without_both_folders', lambda n, d: None if 'infrastructure/' in n else d),
                     ('without_one_folder', lambda n, d: None if 'infrastructure/backup/' in n else d),
                     ('one_file_changed', lambda n, d: d + b'#' if n.endswith('shared/settings.py') else d),
                     ('one_file_missing', lambda n, d: None if n.endswith('shared/tree_lock.py') else d)):
    tree = ROOT / 'f_QA'
    whole = contents(tree)
    code, said = start(new_release, 'Copy_From_Backup.py', damaged(name, change), tree, 'software', '--older')
    check(f'{name}: refused, and not a file of the tree changed', code == 2 and whole == contents(tree) and 'infrastructure' in said, tail(said))
print('   and copies that bring no DB, to trees that have it: does the plan say so?')
def no_db(source, title):
    path = source.with_name(source.name.replace('on_demand', title))
    with zipfile.ZipFile(source) as all_of_it, zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as less:
        for item in all_of_it.namelist():
            if '/DB/' not in item and not item.startswith('DB/') and 'INSTALLED_DB' not in item:
                less.writestr(item, all_of_it.read(item))
    return path
for title, source, into in (('a new backup without DB, into today\'s QA', new_backup, 'h_QA'), ('an old backup without DB, into a QA of the new layout', old_backup, 'fb_QA')):
    code, said = start(new_release, 'Copy_From_Backup.py', no_db(source, 'without_db_' + into[:2].strip('_')), ROOT / into, 'software', '--older', '--show')
    check(f'{title}: the plan says its DB programs may not start', code == 0 and 'may not start' in said, tail(said, 12))

import hashlib as _h
from infrastructure.shared import parts as _parts
plain = _h.sha256(''.join(f'{n}\t{_h.sha256((old_prod / n).read_bytes()).hexdigest()}\n' for n in sorted(_parts.LAUNCHER_FILES)).encode()).hexdigest()
def as_without_the_cure(name, data):
    if name.endswith('records/INSTALLED.json'):
        held = json.loads(data)
        held['parts']['launchers'] = plain
        return json.dumps(held, indent=1).replace('\n', '\r\n').encode() + b'\r\n'
    return data
tree = ROOT / 'j_plain_QA'
shutil.copytree(ROOT / 'h_QA', tree, symlinks=True)
give_environment(tree, 'QA')
code, said = start(old_release, 'Copy_From_Backup.py', damaged('without_the_cure', as_without_the_cure), tree, 'software')
check('without the cure (the launchers\' fingerprint as it is today) today\'s copier says COPY COMPLETED and the tree cannot start: J5-1 is real',
      'COPY COMPLETED' in said and 'No module named' in said and not (tree / 'infrastructure').exists(), tail(said))

print('G: a DEV of the new layout, the data of today\'s PROD from its old backup')
code, said = start(new_release, 'Copy_From_Backup.py', old_backup, new_dev, 'data')
check('the copy completes and its job runs', code == 0, tail(said))
check('its results are the PROD\'s', science(new_dev) == before)

print('H: an install, and a copy, that stop half way')
CUT = '''import runpy, sys
sys.argv = {argv!r}
sys.path[:0] = {path!r}
from installer import planner
real, left = planner.copy_file, [{count}]
def cut(*given):
    left[0] -= 1
    if left[0] < 0:
        raise OSError("planted: the disk went away")
    return real(*given)
planner.copy_file = cut
runpy.run_path(sys.argv[0], run_name="__main__")
'''
def cut_short(release, program, tree, count, *words):
    path = [str(release), str(release / 'tree/src'), str(release / 'tree/src/methods'), str(release / 'tree')]
    argv = [str(release / program), '--stage-2', *map(str, words)]
    return run([python(tree), '-I', '-B', '-u', '-c', CUT.format(argv=argv, path=path, count=count)], cwd=release)
for count in (0, 3, 10, 20, 26):
    tree = ROOT / f'h{count}_QA'
    shutil.copytree(ROOT / 'h_QA', tree, symlinks=True)
    give_environment(tree, 'QA')
    code, said = cut_short(new_release, 'Install_Release.py', tree, count, tree)
    lock = tree / 'records/TREE.lock'
    stopped = code not in (0, 2, 6) and 'THE TREE\'S LOCK IS KEPT' in said and lock.is_file()
    refused, words = job(tree)
    told = "a trace" if "Traceback" in words else "plain words"
    lock.unlink(missing_ok=True)
    again, words = start(new_release, 'Install_Release.py', tree)
    check(f'an install stopped after {count} files keeps the lock, its job does not run ({told}), and the same command finishes it',
          stopped and refused != 0 and again == 0 and new_layout(tree) and science(tree) == before, tail(said) + ' // ' + tail(words))
STAGE_ONE = '''import runpy, subprocess, sys
sys.path[:0] = {path!r}
real = subprocess.Popen
def handed(command, *more, **words):
    if "--stage-2" in command:
        at = command.index("-u") + 1
        cut = {cut!r}.replace("ARGV", repr(command[at:]))
        command = command[:at] + ["-c", cut]
    return real(command, *more, **words)
subprocess.Popen = handed
sys.argv = {argv!r}
runpy.run_path(sys.argv[0], run_name="__main__")
'''
for count in (0, 1, 20, 40, 70):
    tree = ROOT / f'k{count}_QA'
    shutil.copytree(ROOT / 'd_QA', tree, symlinks=True)
    give_environment(tree, 'QA')
    path = [str(new_release), str(new_release / 'tree/src'), str(new_release / 'tree/src/methods'), str(new_release / 'tree')]
    cut = CUT.replace('{argv!r}', 'ARGV').format(path=path, count=count)
    argv = [str(new_release / 'Copy_From_Backup.py'), str(old_backup), str(tree), 'both', '--older']
    code, said = run([sys.executable, '-I', '-B', '-u', '-c', STAGE_ONE.format(path=path, cut=cut, argv=argv)], cwd=new_release)
    lock = tree / 'records/TREE.lock'
    stopped = 'THE TREE\'S LOCK IS KEPT' in said and lock.is_file()
    refused, words = job(tree)
    told = "a trace" if "Traceback" in words else "plain words"
    lock.unlink(missing_ok=True)
    again, words = start(new_release, 'Copy_From_Backup.py', old_backup, tree, 'both', '--older')
    if not count:           # src has just been taken away whole and nothing has been put back (so it is in today's software too)
        print(f'  SEEN: a copy stopped at the one moment when src is gone: the lock is kept; the same command then ends with {again}: '
              + next((line for line in words.split('\n') if 'REFUSED' in line), '')[:330].replace(str(ROOT), ''))
        continue
    check(f'a copy of an old backup stopped after {count} files keeps the lock, the job does not run ({told}), and the same command finishes it',
          stopped and refused != 0 and again == 0 and old_layout(tree) and science(tree) == before, tail(said) + ' // ' + tail(words))
print('I: an older release on a tree of the new layout')
tree = ROOT / 'f_QA'
code, said = start(old_release, 'Install_Release.py', tree)
check('today\'s own installer refuses, without --older', code == 2 and new_layout(tree) and 'older' in said, tail(said))
code, said = start(old_release, 'Install_Release.py', tree, '--older')
print(f'  SEEN: with --older it ends with {code}; the tree has {"shared\\\\settings" if (tree / "infrastructure/shared/settings.py").exists() else "no shared"} left and '
      f'{"src\\\\research\\\\settings.py" if (tree / "src/research/settings.py").exists() else "no old settings.py"}')
check('its job runs', job(tree)[0] == 0)
print('  SEEN: ' + ('it now has the old software, and the two folders lie there unused' if (tree / 'infrastructure/shared').exists() else 'no folder is left'))
code, said = start(new_release, 'Install_Release.py', tree)
check('the new release brings it forward again', code == 0 and new_layout(tree), tail(said))

print('THE TWO FINGERPRINTS')
with open(new_dev / 'infrastructure/shared/settings.py', 'ab') as file:
    file.write(b'# one line more\r\n')
stamp = written_at(new_dev)
code, said = job(new_dev)
check('a change in infrastructure\\shared: DEV says it wrote 0 forecasts and 0 scores in both games, and no such file was written',
      code == 0 and work_of(said) == NOTHING and written_at(new_dev) == stamp, tail(said))
print(f'  ({len(stamp)} forecast and score files watched)')
with open(fresh / 'infrastructure/shared/settings.py', 'ab') as file:
    file.write(b'# one line more\r\n')
code, said = job(fresh)
check('the same change in a QA stops it', code != 0 and 'infrastructure\\shared' in said, tail(said))
code, said = start(release_of(new_dev), 'Install_Release.py', fresh)
(fresh / 'infrastructure/shared/extra.py').write_bytes(b'')
check('so does a file added there', job(fresh)[0] != 0)
(fresh / 'infrastructure/shared/extra.py').unlink()
(fresh / 'infrastructure/backup/backup_exclude.py').unlink()
code, said = job(fresh)
check('so does a file missing there', code != 0, tail(said))
print('  SEEN: with a file missing its words are: ' + tail(said, 1)[:200])
code, said = start(release_of(new_dev), 'Install_Release.py', fresh)
check('until a release of it is installed', code == 0 and job(fresh)[0] == 0, tail(said))
with open(new_dev / 'src/research/scoring.py', 'ab') as file:
    file.write(b'# one line more\r\n')
earlier = (new_dev / 'results/research/INFRASTRUCTURE').read_bytes()
stamp = written_at(new_dev)
code, said = job(new_dev)
now = written_at(new_dev)
check('a change in the engine: DEV says it wrote forecasts and scores in both games, every such file was written, and the results are the same',
      code == 0 and (new_dev / 'results/research/INFRASTRUCTURE').read_bytes() != earlier and science(new_dev) == before
      and set(work_of(said)) == set(BOTH) and all(min(pair) > 0 for pair in work_of(said).values())
      and set(now) == set(stamp) and all(now[path] != stamp[path] for path in stamp), str(work_of(said)) + tail(said, 12))
print(f'  (written: {work_of(said)})')
code, said = job(new_dev)
check('and the job after it writes nothing', code == 0 and work_of(said) == NOTHING and written_at(new_dev) == now, tail(said))

print('A LATER RELEASE THAT CHANGES INFRASTRUCTURE ALONE, AND DROPS A FILE OF IT')
target = ROOT / 'd_QA'
code, said = start(release_of(new_dev), 'Install_Release.py', target)
assert code == 0, said
(new_dev / 'infrastructure/shared/one_more.py').write_bytes(b'"""A file more."""\r\n')
code, said = start(release_of(new_dev), 'Install_Release.py', target)
check('a file more arrives', code == 0 and (target / 'infrastructure/shared/one_more.py').is_file(), tail(said))
(new_dev / 'infrastructure/shared/one_more.py').unlink()
stamp = written_at(target)
code, said = start(release_of(new_dev), 'Install_Release.py', target)
check('and a file less goes, and nothing is calculated again', code == 0 and not (target / 'infrastructure/shared/one_more.py').exists() and
      work_of(said) == NOTHING and written_at(target) == stamp, tail(said))

print('SOMETHING ELSE CALLED infrastructure IN A TREE (the reviewer\'s P2)')
for name, text in (('infrastructure/__init__.py', ''), ('infrastructure.py', 'VALUE = 1\n')):
    (target / name).write_text(text)
    code, said = job(target)
    print(f'  SEEN: {name} in a QA: the job ends with {code}: {tail(said, 1)[:200]}')
    (target / name).unlink()

print('A FILE OF THE OWNER\'S WITH THE NAME OF ONE OF THE FOLDERS')
for name in ('shared', 'backup'):
    his = target / 'DB/his'
    his.mkdir(exist_ok=True)
    (his / f'{name}.py').write_text('VALUE = 7\n')
    (his / 'script.py').write_text(f'import {name}\nprint("his own", {name}.VALUE)\nimport db_session\nprint("and the helper")\n')
    code, said = run([python(target), '-I', '-B', '-u', target / 'DB/system/db_python.py', his / 'script.py'], cwd=target)
    check(f'his script beside his own {name}.py, run by DB_PYTHON, gets his own and the helper too', code == 0 and 'his own 7' in said, tail(said))
    (his / f'{name}.py').unlink()

print(f'\n{sum(results)} of {len(results)} checks PASS')
(ROOT / 'kept_job.txt').write_text(kept)
