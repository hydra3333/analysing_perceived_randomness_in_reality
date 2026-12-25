"""The fingerprint of the project's database software of a DEV folder, as Make_Installable.bat DB works it out.

usage (from a_p_r_i_r_DEV): python3 -B <this file> <a DEV folder> [<another> ...]     for example: . for DEV itself
Prints each folder, how many files the project's list names, and the fingerprint. It reads; it writes nothing.
"""
import sys
from pathlib import Path
sys.path[:0] = ['src', 'src/methods', 'deploy', 'installer', '.']
import db_lists                             # noqa: E402
from installer import db_delivery           # noqa: E402
for dev in sys.argv[1:]:
    project, _ = db_lists.read_both(Path(dev))
    digests = db_lists.digests_of(Path(dev), project)
    print(dev, len(digests), db_delivery.fingerprint_of(digests))
