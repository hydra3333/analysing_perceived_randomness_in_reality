"""S6-R2: part 6 of r052_trial.py (the guard on work in memory) with the RAM known, usable only, and unknown.

usage (from a_p_r_i_r_DEV, PYTHONPATH=src:src/methods:DB/system:.): python3 -B <this file>
The RAM figures are invented; no database is opened and no tree is used. For control, the part as it was before S6-R2
(an unknown RAM taken as 0) is tried too: it must find itself wrong where the RAM is unknown, and only there.
"""
import sys
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import db_session                           # noqa: E402
import r052_trial                           # noqa: E402

RAM = 32 * 1024 ** 3


class Heard:
    """A Trial that prints and writes no report."""

    def __init__(self):
        self.wrong, self.checks = [], 0

    def say(self, text: str) -> None:
        print('   ', text)

    def check(self, words: str, so) -> bool:
        self.checks += 1
        self.say(f'{"yes" if so else "NO "}  {words}')
        self.wrong += [] if so else [words]
        return bool(so)


def as_it_was(trial) -> None:
    """The three cases of part 6 before S6-R2."""
    limit = (db_session.installed_ram() or db_session.usable_ram() or 0) * 3 // 4
    for words, asked, allowed in (('below', limit - 1, True), ('at', limit, True), ('above', limit + 1, False)):
        try:
            db_session.size_check(asked)
            passed = True
        except db_session.DatabaseRefused:
            passed = False
        trial.check(f'{words} the limit', passed == allowed)


def main() -> int:
    faults = 0
    for words, installed, usable, checks, old_wrong in (('installed RAM known', RAM, RAM, 3, 0),
                                                        ('only usable RAM known', None, RAM, 3, 0),
                                                        ('neither known', None, None, 1, 2)):
        with mock.patch.object(db_session, 'installed_ram', lambda: installed), \
                mock.patch.object(db_session, 'usable_ram', lambda: usable):
            for name, part, wanted in (('now', r052_trial.check_the_size_check, (checks, 0)),
                                       ('as it was', as_it_was, (3, old_wrong))):
                print(f'{words}, {name}:')
                trial = Heard()
                part(trial)
                good = (trial.checks, len(trial.wrong)) == wanted
                faults += not good
                print(f'  {"as expected" if good else "NOT AS EXPECTED"}: {trial.checks} checks, {len(trial.wrong)} wrong')
    print('ALL AS EXPECTED' if not faults else f'{faults} NOT AS EXPECTED')
    return 1 if faults else 0


sys.exit(main())
