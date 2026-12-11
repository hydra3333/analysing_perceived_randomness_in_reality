r"""deactivate_venv.bat's program: a placeholder (the integrated design, S1 section 1 and S6 section 4).

deactivate_venv.bat deactivates this tree's .venv in the window that calls it. Only the BAT itself can do that
in that window, so this program does nothing but say so; it is here because every BAT of a tree has a Python program
of its name beside it (the owner, decision log entries 945 and 946).
"""
import sys


def main() -> int:
    """Say what the BAT does. Returns 0."""
    print('deactivate_venv.bat deactivates this tree\'s .venv in the window that calls it; '
          'this program does nothing more.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
