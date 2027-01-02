"""Invented things for the tests of PCF (DB/PCF): histories, and the C file built in the cloud.

On his PC the tests fly with the real pcf_flight.dll. In the cloud, on Linux, there is none: there the same source is
built with gcc, beside it, under a name that Git leaves out. A test that flies is skipped, and says so, where neither is to
be had: before step 7b there is no DLL.

What uses it
    tests/test_pcf_rules.py, tests/test_pcf_path.py and tests/test_pcf_flight.py.
"""
import os
import shutil
import subprocess
import sys
import unittest
from dataclasses import replace
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'DB/AV', 'DB/PCF', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import av_games                                             # noqa: E402  (after the path lines above)
import av_invented                                          # noqa: E402
import pcf_flight                                           # noqa: E402
import pcf_rules as rules                                   # noqa: E402

SOURCE = REPOSITORY_ROOT / 'DB' / 'PCF' / 'pcf_flight.c'
# How the cloud builds it: ordinary C, no fast mathematics, no joined multiply and add, every warning a fault.
BUILD = ('gcc', '-std=c11', '-O2', '-Wall', '-Wextra', '-Wpedantic', '-Werror', '-ffp-contract=off', '-shared', '-fPIC')


def flight_is_there() -> bool:
    """Whether the tests can fly. On Linux the file is built first if there is none or if its source is newer."""
    file = pcf_flight.FILE
    if os.name != 'nt' and shutil.which(BUILD[0]) and (not file.is_file() or file.stat().st_mtime < SOURCE.stat().st_mtime):
        made = file.with_suffix(f'.{os.getpid()}.so')
        subprocess.run([*BUILD, '-o', str(made), str(SOURCE)], check=True)
        made.replace(file)
    return file.is_file()


needs_flight = unittest.skipUnless(flight_is_there(), f'{pcf_flight.FILE.name} is not there: step 7b builds it')


def draws(game: str, history: int, many: int = None) -> dict:
    """An invented fair history: {the barrel's name: its draws, each its numbers from 0 in the order they came out}.
    history: its number.  many: how many draws; all of the game's if not said."""
    facts = av_games.GAMES[game]
    if many is not None:
        facts = replace(facts, last=facts.first + many - 1)
    mains, _ = av_invented.history(facts, history)
    found = {rules.MAIN: [[number - 1 for number in draw] for draw in mains]}
    if game == rules.POWERBALL:
        names = (f'INVENTED POWERBALLS|{history}|{at}' for at in range(len(mains)))
        found[rules.POWERBALL_BARREL] = [[int(20 * rules.random_block(name, 0, 1)[0, 0])] for name in names]
    return found


def before(board: rules.Board, game: str, earlier, target: int) -> rules.Before:
    """What is known of a board before a target, from its earlier draws."""
    return rules.Before(board, earlier, rules.tie_ranks(game, board, target))
