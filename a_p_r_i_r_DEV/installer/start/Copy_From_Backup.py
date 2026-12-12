r"""Copy_From_Backup.bat's program: it copies data, software or both from a backup into a tree, or checks a
backup (the integrated design, S7).

Copy_From_Backup.bat starts this file with this PC's own Python. It lies at the top of the unpacked release;
the release is the folder it lies in, never the current folder. It checks that the Python running is one the
installer supports, puts the release's own code (installer\ and tree\src) first on Python's import path, and
hands over to installer\start_programs.py, which checks the release whole before anything of a tree is read or
changed.
"""
import sys
from pathlib import Path

# The release: the folder this file lies in.
RELEASE = Path(__file__).resolve().parent
# The oldest Python the installer runs on (installer/release_check.py says the same).
MINIMUM_PYTHON = (3, 12)
# The exit code when nothing is done: that of every refusal.
EXIT_REFUSED = 2


def main() -> int:
    """Check the Python running, put the release's code first on the import path, and hand over. Returns the exit
    code."""
    if sys.version_info[:2] < MINIMUM_PYTHON:
        print('REFUSED: this program needs Python %d.%d or later; the Python running is %s. Install the Python the '
              'release names, then run it again. Nothing was touched. The steps of the whole operation: the '
              'manual, section 11.3.' % (MINIMUM_PYTHON + (sys.version.split()[0],)))
        return EXIT_REFUSED
    sys.path[:0] = [str(RELEASE), str(RELEASE / 'tree' / 'src'), str(RELEASE / 'tree' / 'src' / 'methods')]
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()               # UTF-8, CRLF named outright (the UTF-8 amendment, RAT-142, rule 8)
    from installer.start_programs import copy_main
    return copy_main(RELEASE, sys.argv[1:])


if __name__ == '__main__':
    sys.exit(main())
