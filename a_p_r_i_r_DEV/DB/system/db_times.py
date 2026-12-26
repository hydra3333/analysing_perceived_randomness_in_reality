"""The times a database command shows: when it started, when it ended, how long it took, and how far it has come.

What this file is for
    The owner asked for these on 25 December 2026, in R-052's trial (decision log, entries 1445 to 1447): a build of
    some minutes said nothing while it worked, and looked frozen. A build shows the start, the end and the elapsed
    time of the whole command, of each game and of each of its stages, and now and then how far a long stage has
    come; DB_QUERY shows the whole run's and each statement's; DB_SAVE the whole run's; DB_PYTHON the script's.
    Every line is sent to the screen at once.
    A date and time is this PC's local time, YYYY-MM-DD HH:MM:SS.mmm. An elapsed time is ddd hh:mm:ss.mmm (days,
    hours, minutes, seconds, thousandths), measured by a clock that only runs forward, so that it is right even if
    the PC's own clock is put right meanwhile. They are for his information only: nothing is ordered or chosen by
    them, and none goes into a database, a CSV file or saved work.

Which part of the specification it carries out
    The owner's request and his yes (decision log, entries 1446 and 1447);
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, command 1.

Which of the project's own modules it uses
    None.

What uses it
    db_build.py, db_query.py, db_save.py, db_python.py, and the tests.
"""
from __future__ import annotations

import time
from datetime import datetime

# How long a stage works without a word before it says how far it has come, in seconds.
QUIET_SECONDS = 20


def date_and_time() -> str:
    """This PC's local date and time to the millisecond, for example '2026-12-25 15:22:03.643'."""
    return datetime.now().isoformat(sep=' ', timespec='milliseconds')


def elapsed(seconds: float) -> str:
    """A length of time as ddd hh:mm:ss.mmm: elapsed(431.412) is '000 00:07:11.412'."""
    whole, thousandths = divmod(round(seconds * 1000), 1000)
    minutes, second = divmod(whole, 60)
    hours, minute = divmod(minutes, 60)
    days, hour = divmod(hours, 24)
    return f'{days:03d} {hour:02d}:{minute:02d}:{second:02d}.{thousandths:03d}'


class Clock:
    """One run, or one part of a run, timed from the moment this is made. started: its date and time."""

    def __init__(self) -> None:
        self.started, self.began = date_and_time(), time.monotonic()

    def so_far(self) -> str:
        """The time since the start, as elapsed gives it."""
        return elapsed(time.monotonic() - self.began)

    def words(self) -> str:
        """The start, the end (now) and the time between, in one line."""
        return f'Started {self.started}; ended {date_and_time()}; elapsed {self.so_far()}.'


class Stages:
    """The stages of one long piece of work: each said on the screen as it starts and as it ends, and kept for the
    report. name: whose work it is, for example 'POWERBALL'.  stages: every stage's words, in order."""

    def __init__(self, name: str, stages: tuple) -> None:
        self.name, self.stages, self.whole = name, stages, Clock()
        self.done = []                      # (the stage's words, started, ended, elapsed) of each stage ended
        self.now = self.clock = self.spoke = None

    def begin(self, stage: str) -> None:
        """A stage starts, and the one before it, if any, has ended. Nothing if it is the stage already begun."""
        if stage == self.now:
            return
        self.end()
        self.now, self.clock, self.spoke = stage, Clock(), time.monotonic()
        print(f'{self.name}: {self.stages.index(stage) + 1} of {len(self.stages)}, {stage}: started '
              f'{self.clock.started}', flush=True)

    def far(self, words: str) -> None:
        """How far the stage has come, for example '40 of 106 methods': said only if QUIET_SECONDS have passed since
        its last word."""
        if time.monotonic() - self.spoke >= QUIET_SECONDS:
            print(f'    {words}; {self.clock.so_far()} so far', flush=True)
            self.spoke = time.monotonic()

    def end(self) -> None:
        """The stage begun last has ended. Nothing if none is under way."""
        if self.now is None:
            return
        ended, took = date_and_time(), self.clock.so_far()
        self.done.append((self.now, self.clock.started, ended, took))
        print(f'    ended {ended}; elapsed {took}', flush=True)
        self.now = None

    def table(self) -> list:
        """The report's lines: every stage ended, then the whole."""
        rows = [('stage', 'started', 'ended', 'elapsed'), *self.done,
                ('the whole', self.whole.started, date_and_time(), self.whole.so_far())]
        width = max(len(row[0]) for row in rows)
        return ['THE TIMES (by this PC\'s clock, for information only)'] + [
            f'  {stage:<{width}}  {started:<23}  {ended:<23}  {took}' for stage, started, ended, took in rows]
