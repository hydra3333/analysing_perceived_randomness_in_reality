"""Does the software installed today still read an installed record that has one more line in it? (joint turn 4, C01, T03)

It takes the installed record's reader and the installer's age check as they were in a given commit (the release of
28 December 2026), makes an invented PROD in a temporary folder, and gives it three records: today's; today's form with
one more line, "infrastructure_folders"; and a new form with five parts. For each it says whether the old reader reads it,
whether the old check finds the tree as recorded, and whether an OLDER release is still refused without --older.
Usage: python3 -B old_reader_new_record.py <commit>        (run at the top of the repository; writes nothing in it)
"""
import io
import json
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

commit = sys.argv[1]
with tempfile.TemporaryDirectory() as place:
    archive = subprocess.run(['git', 'archive', commit, 'a_p_r_i_r_DEV/src', 'a_p_r_i_r_DEV/installer'], capture_output=True,
                             check=True).stdout
    tarfile.open(fileobj=io.BytesIO(archive)).extractall(place, filter='data')
    old = Path(place) / 'a_p_r_i_r_DEV'
    sys.path[:0] = [str(old), str(old / 'src'), str(old / 'src' / 'methods')]
    from installer import receiver
    from research import installed_record
    print('the reader comes from', Path(installed_record.__file__).relative_to(place))
    tree = Path(place) / 'x_PROD'
    (tree / 'src' / 'research').mkdir(parents=True)
    (tree / 'records').mkdir()
    (tree / 'src' / 'research' / 'scoring.py').write_text('# invented\n')
    (tree / 'infrastructure' / 'shared').mkdir(parents=True)                # the new folder, which the old software ignores
    (tree / 'infrastructure' / 'shared' / 'settings.py').write_text('# invented\n')
    parts = installed_record.parts_now(tree)
    whole = {'format': 'INSTALLED-1', 'release': {'name': 'RELEASE_3900X_20270105_120000', 'time': 't'},
             'copied_from_backup': '', 'parts': parts, 'methods': {}}
    for words, record in (('today\'s record', whole),
                          ('today\'s form, one more line', {**whole, 'infrastructure_folders': 'a' * 64}),
                          ('a new form with five parts', {**whole, 'format': 'INSTALLED-2',
                                                         'parts': {**parts, 'infrastructure': 'a' * 64}})):
        (tree / installed_record.RECORD).write_text(json.dumps(record, indent=1).replace('\n', '\r\n') + '\r\n', newline='')
        try:
            held = installed_record.read_record(tree)
            read, same = 'read', 'as recorded' if not installed_record.differences(tree, held) else 'DIFFERS'
        except installed_record.SoftwareDiffers:
            held, read, same = None, 'CANNOT BE READ', '-'
        try:
            receiver.check_older(held, 'RELEASE_3900X_20261228_182022', False, 'release')
            age = 'an older release is LET THROUGH without a word'
        except receiver.Refused:
            age = 'an older release is refused without --older'
        print(f'{words}: {read}; the tree is {same}; {age}')
