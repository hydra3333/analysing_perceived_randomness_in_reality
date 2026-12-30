r"""Install_Release.bat's program: it installs this release into a tree, or checks the release (the
integrated design, S7).

Install_Release.bat starts this file with this PC's own Python. It lies at the top of the unpacked release;
the release is the folder it lies in, never the current folder. It puts the release's own code (installer\, tree\src
and tree\ itself, for its infrastructure\) first on Python's import path and hands over to
installer\start_programs.py, which checks the release whole before anything of a tree is read or changed.
"""
import sys
from pathlib import Path

# The release: the folder this file lies in.
RELEASE = Path(__file__).resolve().parent


def main() -> int:
    """Put the release's code first on the import path, and hand over. Returns the exit code. (No Python version is
    checked: the owner chooses it, RAT-170.)"""
    sys.path[:0] = [str(RELEASE), str(RELEASE / 'tree' / 'src'), str(RELEASE / 'tree' / 'src' / 'methods'),
                    str(RELEASE / 'tree')]
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()               # UTF-8, CRLF named outright (the UTF-8 amendment, RAT-142, rule 8)
    from installer.start_programs import install_main, with_times
    return with_times(RELEASE, 'Install_Release', sys.argv[1:], lambda: install_main(RELEASE, sys.argv[1:]))


if __name__ == '__main__':
    sys.exit(main())
