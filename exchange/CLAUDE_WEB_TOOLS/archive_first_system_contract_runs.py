r"""Archive, then delete, the retired first system's bulk records (decision log entry 792).

Run by the project owner himself, never by an AI or the local runner, when no job is running:

    <python> -I -B archive_first_system_contract_runs.py [<repository folder> [<ZIP folder>]]

What it does, in order, stopping at the first problem:
1. Lists the files to archive, all under the repository's top-level results\real\ and all ignored by Git:
   development\contract_runs\, holdout\contract_runs\, and every attempts.jsonl under development\wf_batches\ and
   holdout\wf_batches\. Checks with `git ls-files` that Git tracks none of them.
2. Writes them into a new ZIP at maximum Deflate compression (level 9, which Windows Explorer opens), never over an
   existing file; reads every file back from it and compares its SHA-256
   with the file on disk, then gives the ZIP its final name.
3. Asks you to type DELETE. Only then deletes exactly the files it archived, and the folders they leave empty.
Nothing else is touched: the 52 tracked files under results\ stay.
"""
import hashlib
import os
import subprocess
import sys
import zipfile

REPO = sys.argv[1] if len(sys.argv) > 1 else r'E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality'
DEST = sys.argv[2] if len(sys.argv) > 2 else r'E:\SOFTWARE-Win11\powerball'
ZIP_NAME = 'first_system_contract_runs_20261207.zip'
FOLDERS = [('results', 'real', 'development', 'contract_runs'), ('results', 'real', 'holdout', 'contract_runs')]
BATCHES = [('results', 'real', 'development', 'wf_batches'), ('results', 'real', 'holdout', 'wf_batches')]


def stop(why):
    print('STOP: ' + why)
    sys.exit(1)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def list_files():
    files = []
    for parts in FOLDERS:
        top = os.path.join(REPO, *parts)
        if not os.path.isdir(top):
            print('not present (nothing to do): ' + top)
            continue
        for root, dirs, names in os.walk(top):
            files += [os.path.join(root, n) for n in names]
    for parts in BATCHES:
        top = os.path.join(REPO, *parts)
        for root, dirs, names in os.walk(top):
            files += [os.path.join(root, n) for n in names if n == 'attempts.jsonl']
    for f in files:
        if os.path.islink(f) or not os.path.isfile(f):
            stop('not an ordinary file: ' + f)
    return sorted(files)


def check_untracked(files):
    rel = [os.path.relpath(f, REPO).replace(os.sep, '/') for f in files]
    tracked = set()
    for i in range(0, len(rel), 200):
        out = subprocess.run(['git', '-C', REPO, 'ls-files', '--'] + rel[i:i + 200],
                             capture_output=True, text=True)
        if out.returncode != 0:
            stop('git ls-files failed: ' + out.stderr.strip())
        tracked |= set(x for x in out.stdout.splitlines() if x)
    if tracked:
        stop('Git tracks %d of these files, for example %s' % (len(tracked), sorted(tracked)[0]))


def main():
    if not os.path.isdir(os.path.join(REPO, '.git')):
        stop('not the repository folder: ' + REPO)
    final = os.path.join(DEST, ZIP_NAME)
    partial = final + '.partial'
    for p in (final, partial):
        if os.path.exists(p):
            stop('already exists, not overwritten: ' + p)
    files = list_files()
    if not files:
        stop('no files found to archive')
    check_untracked(files)
    total = sum(os.path.getsize(f) for f in files)
    print('files to archive: %d, %d bytes; Git tracks none of them' % (len(files), total))

    hashes = {}
    with zipfile.ZipFile(partial, 'x', zipfile.ZIP_DEFLATED, allowZip64=True, compresslevel=9) as z:
        for f in files:
            with open(f, 'rb') as h:
                data = h.read()
            name = os.path.relpath(f, REPO).replace(os.sep, '/')
            hashes[name] = sha256(data)
            z.writestr(zipfile.ZipInfo.from_file(f, name), data, zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(partial) as z:
        if z.testzip() is not None:
            stop('the ZIP failed its own check: ' + partial)
        names = z.namelist()
        if sorted(names) != sorted(hashes) or len(names) != len(set(names)):
            stop('the ZIP does not list exactly the files archived')
        for name in names:
            if sha256(z.read(name)) != hashes[name]:
                stop('read back differently: ' + name)
    os.replace(partial, final)
    print('ZIP written and read back, every file the same: %s (%d bytes)' % (final, os.path.getsize(final)))

    answer = input('Type DELETE to delete the %d archived files (anything else keeps them): ' % len(files))
    if answer.strip() != 'DELETE':
        print('NOT DELETED: the files and the ZIP are both kept.')
        return
    for f in files:
        name = os.path.relpath(f, REPO).replace(os.sep, '/')
        with open(f, 'rb') as h:
            if sha256(h.read()) != hashes[name]:
                stop('changed since it was archived, not deleted: ' + f)
        os.remove(f)
    emptied = 0
    for parts in FOLDERS:
        top = os.path.join(REPO, *parts)
        for root, dirs, names in os.walk(top, topdown=False):
            os.rmdir(root)
            emptied += 1
    print('DELETED: %d files and %d folders. The ZIP is %s' % (len(files), emptied, final))


if __name__ == '__main__':
    main()
