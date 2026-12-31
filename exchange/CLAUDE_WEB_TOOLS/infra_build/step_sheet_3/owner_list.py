"""The owner's DB_INSTALL_OWNER.ini as his diff of 31 December 2026 (17:41) shows it, read by the release's own reader.
Usage: python3 -I -B owner_list.py <a_p_r_i_r_DEV> <a throwaway folder that holds a copy of its DB>   (only that copy is written)"""
import sys
from pathlib import Path

dev, scratch = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
for place in ('src/methods', 'src', 'infrastructure/deploy', 'infrastructure/shared', ''):
    sys.path.insert(0, str(dev / place))
from infrastructure.deploy import db_lists                                          # noqa: E402

project = (scratch / 'DB' / db_lists.PROJECT_LIST).read_bytes().decode()
empty = (dev / 'DB' / db_lists.OWNER_LIST).read_bytes().decode().replace('; No wildcards. A database', '; A database')
as_sent = empty[:empty.index('[Folders]')] + project[project.index('[Folders]'):]      # his added lines are the project's own list
for name, text in (('as his diff shows it', as_sent), ('the sixteen lines taken out', empty)):
    (scratch / 'DB' / db_lists.OWNER_LIST).write_bytes(text.encode())
    theirs, his = db_lists.read_both(scratch)
    print(f'===== {name}: project files {len(theirs.files)}, faults {len(theirs.faults)};'
          f' his files {len(his.files)}, faults {len(his.faults)}')
    for fault in his.faults:
        print('  ', fault)
