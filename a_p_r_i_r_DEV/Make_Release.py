r"""Make_Release.bat's program: one release ZIP of DEV's approved software (S7 section 1).

Make_Installable.bat starts this file with the tree's own Python. It hands over, with what the owner typed, to
deploy\dev_command.py, which makes the start of the command (the integrated design, S1 section 2) and then the
command's own work. The tree is the folder this file lies in, never the current folder. If that program cannot be
read, this says so in one plain line and returns 2 (S1 section 1; the owner's rule that every BAT has a Python
program of its name beside it, decision log entries 945 and 946).
"""
import sys
from pathlib import Path

# The tree: the folder this file lies in.
TREE = Path(__file__).resolve().parent
# The program this hands over to, and the word that names the command to it.
PROGRAM, WORD = TREE / 'deploy' / 'dev_command.py', 'make_release'
# The exit code when that program cannot be read: that of every refusal at the start of a command.
EXIT_NOT_LOADED = 2


def main() -> int:
    """Run the program, as if it had been started itself with the command's word and what the owner typed.
    Returns 2 if it cannot be read; otherwise the program ends the process with its own exit code."""
    try:
        code = compile(PROGRAM.read_bytes(), str(PROGRAM), 'exec')
    except (OSError, SyntaxError, ValueError) as fault:
        print(f'REFUSED: {PROGRAM} cannot be read ({type(fault).__name__}). The software of this tree is not whole: '
              f'install the release again (in DEV: take the software from Git again).')
        return EXIT_NOT_LOADED
    sys.argv = [str(PROGRAM), WORD] + sys.argv[1:]
    exec(code, {'__name__': '__main__', '__file__': str(PROGRAM)})
    return 0


if __name__ == '__main__':
    sys.exit(main())
