"""DB_PYTHON: run one of the owner's own Python scripts with the tree's Python and the supplied helper at hand.

What this file is for
    DB_PYTHON.bat my_script.py [its own words ...] starts this file with the tree's own Python, and this runs the
    script as if Python had been given it directly: its name and its words are in sys.argv, and its exit code is
    passed back. The one difference is what it can import. The supplied modules come first (db_session, the helper
    that gives a script a ready connection), and the script's own folder comes last, so that a file of his with the
    name of a supplied module, or of one of Python's own, cannot take its place.
    It shows when the script started, when it ended and the time elapsed (the owner's request of 26 December 2026,
    decision log entry 1475), however the script ends. These lines go to the error stream, so that they are on the
    screen even when what the script prints is sent to a file, and never in that file.
    It opens no database and looks at nothing in the script: what the script does is the owner's.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, command 5.

Which of the project's own modules it uses
    db_build                              IMPORT_FOLDERS: the folders the supplied modules lie in
    infrastructure.shared.command_times   the start, the end and the elapsed time of the script
    research.windows_text                 set_up_standard_streams

What uses it
    DB/DB_PYTHON.bat and the tests.
"""
from __future__ import annotations

import os
import runpy
import sys
from pathlib import Path

SYSTEM_FOLDER = Path(__file__).resolve().parent
if str(SYSTEM_FOLDER) not in sys.path:
    sys.path.insert(0, str(SYSTEM_FOLDER))

import db_build                                             # noqa: E402
from infrastructure.shared import command_times  # noqa: E402

USAGE = 'DB_PYTHON.bat my_script.py [its own words ...]'
EXIT_REFUSED = 2


def main(words: list) -> int:
    """Run the script. words: what follows DB_PYTHON.bat: the script, then its own words.
    Returns 0 when the script ends by itself, or 2 if there is no such script; a script's own sys.exit and its
    faults pass through, as they would without this file."""
    script = Path(os.path.abspath(words[0])) if words else None
    if script is None or not script.is_file():
        print(f'REFUSED: {f"there is no file {script}" if words else "no script was given"}. Usage: {USAGE}')
        return EXIT_REFUSED
    supplied = [str(folder) for folder in db_build.IMPORT_FOLDERS]
    sys.path[:] = supplied + [folder for folder in sys.path if folder not in supplied] + [str(script.parent)]
    sys.argv = [str(script), *words[1:]]
    clock = command_times.Clock()
    print(f'DB_PYTHON - START - {script.name}\nStarted {clock.started}.', file=sys.stderr, flush=True)
    try:
        runpy.run_path(str(script), run_name='__main__')
    finally:
        sys.stdout.flush()
        print(f'{clock.words()}\nDB_PYTHON - END - {script.name}', file=sys.stderr, flush=True)
    return 0


if __name__ == '__main__':
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
