"""How much memory PCF's programs use, looked at now and then: a check that he can switch off.

What this file is for
    CHECK_MEMORY in the [DIAGNOSTICS] part of PCF_LISTS.ini. If it is TRUE, each worker looks at its own memory after
    every draw and sends the figure back with the draw, and the main program looks at its own after every draw and while
    it makes the report. At the end one line for each of them says what it had at first, at the last, and the most that
    was seen. A leak would show as a last figure far above the first one in a long run.
    It looks between the pieces of work, never inside a flight, and it changes nothing that is forecast, scored or kept:
    no database holds it, and the same draws give the same tickets with it and without. What is between two looks is not
    seen, so the most that was seen can be less than the most there was. If the system does not tell the figure, it says
    so and the run goes on.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, sections 5 and 13 (asked for by the owner on 2 January 2027, RAT-209).

Which of the project's own modules it uses
    research.work_pool    Task

What uses it
    pcf_run.py and the tests; pcf_report.py is given its look().
"""
from __future__ import annotations

import ctypes
import importlib
import os
import sys
from pathlib import Path

import pcf_source                                                       # noqa: F401  (it sets the import path)
from research.work_pool import Task

MB = 1e6
# Where Linux says how many pages a process holds: all of them, those in memory, and of these the shared ones.
PAGES = Path('/proc/self/statm')


class Counters(ctypes.Structure):
    """What Windows tells about a process's memory: PROCESS_MEMORY_COUNTERS, in Microsoft's order and names.
    PagefileUsage is what the process has asked for itself alone, wherever it lies (Windows 7 and before say 0)."""
    _fields_ = [('cb', ctypes.c_uint32), ('PageFaultCount', ctypes.c_uint32),
                *((name, ctypes.c_size_t) for name in (
                    'PeakWorkingSetSize', 'WorkingSetSize', 'QuotaPeakPagedPoolUsage', 'QuotaPagedPoolUsage',
                    'QuotaPeakNonPagedPoolUsage', 'QuotaNonPagedPoolUsage', 'PagefileUsage', 'PeakPagefileUsage'))]


def own_memory() -> int | None:
    """The bytes that this process has for itself alone: on Windows what it has asked for (the "commit size" of the Task
    Manager), on Linux what it holds and shares with no other. None where the system does not tell."""
    try:
        if sys.platform != 'win32':
            _, held, shared, *_ = map(int, PAGES.read_text('ascii').split())
            return (held - shared) * os.sysconf('SC_PAGE_SIZE')
        kernel, its = ctypes.WinDLL('kernel32'), Counters(cb=ctypes.sizeof(Counters))
        kernel.GetCurrentProcess.restype = ctypes.c_void_p
        kernel.K32GetProcessMemoryInfo.argtypes = ctypes.c_void_p, ctypes.POINTER(Counters), ctypes.c_uint32
        kernel.K32GetProcessMemoryInfo(kernel.GetCurrentProcess(), ctypes.byref(its), its.cb)
        return its.PagefileUsage or None                                    # it stays 0 where the call fails
    except (OSError, ValueError, AttributeError):
        return None


def with_memory(module: str, function: str, args: tuple) -> tuple:
    """One task of a worker, and then a look: (what the function gave, this process's number, its memory). module,
    function, args: as in the work pool's Task. What the function refuses passes through."""
    return getattr(importlib.import_module(module), function)(*args), os.getpid(), own_memory()


class Memory:
    """The looks of one run. wanted: whether he wants them; if not, nothing is looked at and nothing is said.
    seen: {a process's number: [its memory at each look]}, in bytes."""

    def __init__(self, wanted: bool) -> None:
        self.wanted, self.seen = wanted, {}
        self.look()

    def look(self) -> None:
        """Look at the main program's own memory."""
        if self.wanted:
            self.seen.setdefault(os.getpid(), []).append(own_memory())

    def task(self, module: str, function: str, args: tuple, label: str) -> Task:
        """A task for the work pool, with a look after it if wanted."""
        return Task(__name__, with_memory.__name__, (module, function, args), label) if self.wanted else Task(
            module, function, args, label)

    def taken(self, value):
        """What the function of such a task gave, out of the worker's reply; the look that came with it is kept."""
        if not self.wanted:
            return value
        value, process, size = value
        self.seen.setdefault(process, []).append(size)
        return value

    def lines(self) -> list:
        """What is said at the end, a line for each process; nothing if it is not wanted."""
        if not self.wanted:
            return []
        found = ['Memory in MB, looked at between the pieces of work (CHECK_MEMORY in PCF_LISTS.ini):']
        for process, sizes in self.seen.items():
            name = f'  {"this program" if process == os.getpid() else "a worker"}, process {process}: '
            known = [size / MB for size in sizes if size is not None]
            found.append(name + (f'{known[0]:,.0f} at first, {known[-1]:,.0f} at the last, {max(known):,.0f} at the '
                                 f'most; {len(known):,} looks.' if known else 'the system does not tell it.'))
        return [*found, '  A high figure alone is no fault; one that goes on growing from draw to draw may be. Tell '
                        'Claude.']
