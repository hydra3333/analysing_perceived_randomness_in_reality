"""A job's own worker processes: the shared mechanism of the multiprocessing design (slice S1).

What this file is for
    A research or reporting job may hand pure calculations to a few worker processes that it starts itself, and
    take the answers back in the order a one-process job would have produced them. The parent alone writes every
    file; a worker only calculates and replies. With one worker no process is started at all: the same function
    is called in the parent, so there is one implementation and that path is the reference for every equality
    test. Nothing in the living system uses this file yet (slice S1); the later slices do.

Which part of the design it carries out
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140) sections 1.1 to 1.9 and 6.2 to 6.8, and
    the hard rule as amended by RAT-141: a job may end only the worker processes it started itself in that run,
    and only when one of them has failed or the owner has asked the job to stop; it knows them by the process
    objects it created, and it waits until they have gone before anything else happens.

How it works
    Each worker is a spawned process with one two-way pipe, owned by the parent from before it is started. A
    worker is in one state at a time: starting (owes its greeting), idle, busy (holds one task), acking (owes the
    acknowledgement of a shared value), stopping (told to stop; owes the acknowledgement that it is stopping),
    stopped (acknowledged; may now end, with exit code 0) or gone. Every wait of the parent is on all the
    pipes and all the process handles at once, with a timeout, so that a progress line can be printed and Ctrl+C
    seen while a long task runs. A pipe is read only when the wait says something is there; each message is
    checked against what that worker owes, and anything else is PoolFatal. A worker that ends before it has
    acknowledged a stop, or ends with a non-zero exit code, is PoolFatal, whether it was busy or idle. A message is
    pickled before any byte of it is sent: a task or shared value that cannot be pickled is the caller's ordinary
    error, not a failure of a worker, and the workers then end naturally. A task is sent
    only to an idle worker. The workers are ended by message and waited for, however long a task takes, unless a
    worker has failed or the owner has pressed Ctrl+C: only then are they ended by force (RAT-141). Every end is
    proved by join() and an exit code; a worker that cannot be proved gone keeps its handle and is reported
    (WorkersNotGone), so that no lock is released on its account.

    Worker spreading (RAT-154, doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md section 4.2).
    When the job gives a plan, every worker is placed once, after all of them have greeted and before anything is
    sent to any (_place_all, with research/processor_layout.py): its handle's process ID is compared with the one
    recorded at its start, and only then is its allowed-processor mask set and read back. Placement can only move
    a worker; it never changes what a worker computes or the order of the answers. A failure to read or set is said
    and the job runs unplaced or partly placed. A handle whose process ID is a different number (a contradiction:
    not expected, since Python takes the handle and the ID from one CreateProcess call) marks that worker SUSPECT
    under the deferred-interrupt guard, latches the tree's lock as kept through the job's on_unproved (before
    anything else can happen), and is PoolFatal. A suspect worker's handle is then never used again: no is_alive,
    terminate, join, exit-code read or close through it (_force_end, _release); Ctrl+C is ignored from then on in
    this process, so that no later interrupt can come between the latch and the lock; only the parent's own pipe end is
    closed, so that a genuine worker reads the end of its pipe and ends by itself. Every other worker is ended and
    proved as always, and the suspect stays unproved, so WorkersNotGone follows: the job ends with exit 5 and the
    lock kept, whatever Ctrl+C comes after. No call of the project ever goes through the suspect's handle, but
    Python's own exit handler may still poll and join it (never terminate it: the workers are not daemonic) when
    the job's interpreter exits, so the job's process may not end promptly; nothing here claims it will. Because
    Ctrl+C is ignored from the contradiction on, no Ctrl+C typed by the owner can interrupt the clean-up that
    follows: only an exception raised by code itself could, and the project raises none there (the tests plant one
    to show that the lock and exit 5 still hold, not that the clean-up ran). Ctrl+Break is not handled by Python:
    it ends the whole process at once, leaving the lock file in place, as for a killed command.

What a reading of this file must not assume (the gates of S1, on Windows, before S2 relies on it)
    A read lasts as long as the worker takes to send its message; a send to an idle worker lasts as long as it
    takes to read it. Large messages in both directions, a worker that dies in the middle of a message, a full
    pipe with the owner stopping, Ctrl+C twice and progress during a long transfer are proved on Windows, not
    assumed from the tests in the cloud. "In flight" ages are times since a task was handed out, not measured
    starts. At one worker the parent cannot see inside a task until it returns.

Which of the project's own modules it uses
    research.processor_layout   identity, place, Placed and its verdicts: worker spreading (RAT-154)
    (it also imports the package "research" to report its folder)

What uses it
    research/research_job.py and reporting/report_job.py (their workers), and the tests:
    tests/test_research_work_pool.py, tests/test_research_worker_placement.py and the job workers' tests.
"""
from __future__ import annotations

import importlib
import multiprocessing
import os
import signal
import sys
import threading
import time
import traceback
from collections import deque
from dataclasses import dataclass
from multiprocessing import connection
from multiprocessing.reduction import ForkingPickler
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator

from research import processor_layout

DEFAULT_WORKERS = 2               # the owner's default (RAT-140, 7.1)
MOST_WORKERS = 30                 # Windows waits on at most 64 handles at once; each worker has two
OUTSTANDING_PER_WORKER = 4        # tasks taken but not yet delivered, per worker (1.7)
WAIT_SECONDS = 1.0                # the longest single wait, so that progress and Ctrl+C are seen promptly
PROGRESS_SECONDS = 60.0           # a progress line once a minute while a phase runs (6.8)
LONG_TASK_SECONDS = 15 * 60.0     # one line for a task in flight this long; nothing is ever ended for it

EXIT_PIPE_CLOSED = 2              # a worker's exit codes when it ends of its own accord, other than by "stop"
EXIT_REPLY_NOT_SENDABLE = 3
EXIT_UNKNOWN_MESSAGE = 4
EXIT_MEANINGS = {EXIT_PIPE_CLOSED: 'its pipe closed or broke',
                 EXIT_REPLY_NOT_SENDABLE: 'its answer could not be passed back (not picklable)',
                 EXIT_UNKNOWN_MESSAGE: 'it was sent a message it does not know'}


class PoolFatal(BaseException):
    """A failure of the worker mechanism itself: a worker died, ended unasked, could not start, runs other
    software, or sent a message it did not owe. Derived from BaseException so that no per-variant, per-game,
    per-draw or reporting scope that catches Exception can take it for an ordinary failure: it stops the whole
    job (design 6.2)."""


class WorkersNotGone(PoolFatal):
    """A worker could not be proved to have ended. Its handle is kept and named; whoever holds a lock for the job
    must not release it on this account (design 6.4)."""


@dataclass(frozen=True)
class Task:
    """One pure calculation: the function named by its module and name, called with these arguments.

    module: the dotted module name, for example 'research.ov1_ledger'.  function: its name in that module.
    args: a tuple of picklable values.  label: what the progress line calls it, for example 'E_041 draw 1300'.
    """
    module: str
    function: str
    args: tuple = ()
    label: str = ''


@dataclass(frozen=True)
class Reply:
    """The answer to one Task: its value, or the ordinary failure it raised, described.

    ok: True if the function returned.  value: what it returned (None on failure).  error_type, error_text,
    error_trace: the exception's class name, its text and its traceback text, on failure.
    """
    ok: bool
    value: Any = None
    error_type: str = ''
    error_text: str = ''
    error_trace: str = ''


def _good_reply(reply) -> bool:
    """True if a message's third part is a well-formed Reply."""
    if not (isinstance(reply, Reply) and isinstance(reply.ok, bool)
            and all(isinstance(text, str) for text in (reply.error_type, reply.error_text, reply.error_trace))):
        return False
    if reply.ok:
        return reply.error_type == reply.error_text == reply.error_trace == ''
    return reply.value is None and reply.error_type != ''


def _is(message, kind: str, arity: int) -> bool:
    """True if message is a tuple of exactly arity parts whose first is kind."""
    return type(message) is tuple and len(message) == arity and type(message[0]) is str and message[0] == kind


# ---------------------------------------------------------------------------------------------- the worker side

_SHARED: dict = {}                 # values the parent has shared with this process, by key (inline: the parent's)


def shared(key: str) -> Any:
    """The value the parent shared under key (Workers.share), in a worker or in the parent at one worker.
    Refuses (KeyError) a key that was not shared or has been dropped."""
    if key not in _SHARED:
        raise KeyError(f'work_pool: nothing is shared under "{key}"')
    return _SHARED[key]


def _call(task: Task) -> Reply:
    """Run one task in this process and describe the outcome. Only ordinary exceptions are described; anything
    else (KeyboardInterrupt, SystemExit) passes on."""
    try:
        function = getattr(importlib.import_module(task.module), task.function)
        return Reply(True, function(*task.args))
    except Exception as error:
        return Reply(False, None, type(error).__name__, str(error), traceback.format_exc())


def _research_folder() -> str:
    """The folder of the package "research" this process imported: the tree whose software it runs."""
    import research
    return str(Path(research.__file__).resolve().parent)


def _worker_main(pipe) -> None:
    """A worker's whole life: greet, then answer one message at a time until told to stop. It writes no file,
    prints nothing and starts no process. Ending of its own accord, it exits with a code of EXIT_MEANINGS."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)          # the first statement: only the parent acts on Ctrl+C
    code = 0
    try:
        pipe.send(('hello', os.getpid(), _research_folder()))
        while True:
            message = pipe.recv()
            if _is(message, 'stop', 1):
                pipe.send(('stopping',))
                break
            if _is(message, 'share', 3) and type(message[1]) is str:
                _SHARED[message[1]] = message[2]
                answer = ('shared', message[1])
            elif _is(message, 'drop', 2) and type(message[1]) is str:
                _SHARED.pop(message[1], None)
                answer = ('dropped', message[1])
            elif _is(message, 'task', 3) and type(message[1]) is int and isinstance(message[2], Task):
                answer = ('reply', message[1], _call(message[2]))
            else:
                code = EXIT_UNKNOWN_MESSAGE
                break
            try:
                pipe.send(answer)
            except OSError:
                code = EXIT_PIPE_CLOSED
                break
            except Exception:
                code = EXIT_REPLY_NOT_SENDABLE              # pickled before any byte is written: nothing torn
                break
    except (EOFError, OSError):
        code = EXIT_PIPE_CLOSED
    finally:
        pipe.close()
    if code:
        sys.exit(code)


def _start_process(process) -> None:
    """Start one worker process (kept apart so that the tests can plant a start that fails)."""
    process.start()


class _DeferredInterrupt:
    """While a worker is being started and registered, a Ctrl+C is noted, not acted on, so that it cannot land
    inside the start (before the process has a pid the parent can see); on leaving, a noted Ctrl+C is raised as
    KeyboardInterrupt. Main thread only, where Python allows a handler."""

    def __enter__(self):
        self.pressed = False
        self.previous = None
        self.leave_quiet = False          # set only for a contradicted worker handle (RAT-154): Ctrl+C then stays off
        if threading.current_thread() is threading.main_thread():
            self.previous = signal.signal(signal.SIGINT, self._note)
        return self

    def _note(self, number, frame) -> None:
        self.pressed = True

    def __exit__(self, kind, error, trace) -> bool:
        if self.previous is not None:
            signal.signal(signal.SIGINT, signal.SIG_IGN if self.leave_quiet else self.previous)
        if self.pressed and not (kind is not None and issubclass(kind, KeyboardInterrupt)):
            raise KeyboardInterrupt        # the owner's stop wins over anything else that happened meanwhile
        return False


def _quiet_interrupts():
    """Ignore Ctrl+C from here on (only in the main thread, where Python allows it); returns what to restore."""
    if threading.current_thread() is threading.main_thread():
        return signal.signal(signal.SIGINT, signal.SIG_IGN)
    return None


def _restore_interrupts(previous) -> None:
    if previous is not None:
        signal.signal(signal.SIGINT, previous)


# ---------------------------------------------------------------------------------------------- the parent side

class Worker:
    """One worker process, owned from before it is started: its handle, both ends of its pipe until the child's
    end is closed, its state, and the task or acknowledgement it owes."""

    def __init__(self, index: int, process, pipe, child_end):
        self.index = index
        self.process = process
        self.pipe = pipe
        self.child_end = child_end
        self.state = 'new'            # new, starting, idle, busy, acking, stopping, stopped, gone
        self.busy = None              # (task number, Task, time handed out) while busy
        self.ack = None               # ('shared' or 'dropped', key) while acking
        self.long_said = False
        self.exitcode = None
        self.suspect = ''             # set only when its handle names another process (RAT-154): never used again

    @property
    def started(self) -> bool:
        return self.process.pid is not None


def usable_processors() -> int:
    """The processors this process may use (at least 1)."""
    count = os.process_cpu_count() if hasattr(os, 'process_cpu_count') else os.cpu_count()
    return max(1, count or 1)


def default_workers() -> int:
    """The number of workers when the settings file names none: two, or one on a PC with a single usable
    processor (design 7.1)."""
    return min(DEFAULT_WORKERS, usable_processors())


def check_workers(count: int) -> str:
    """'' if count is an acceptable number of workers on this PC, else the reason it is not."""
    most = min(usable_processors(), MOST_WORKERS)
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        return 'it must be a whole number of at least 1'
    if count > most:
        return (f'this PC allows at most {most} (its usable processors, and never more than {MOST_WORKERS}, because '
                f'Windows can wait on at most 64 handles at once)')
    return ''


class Workers:
    """A job's own workers: started on entering the "with" block, proved gone when it is left.

    count: the number of workers; 1 starts none and runs every task in the parent.  say: where progress lines go
    (a function taking one line); None prints nothing.  progress_seconds, long_task_seconds: the progress times.
    Use: with Workers(2, say=print) as workers: for task, reply in workers.run(tasks, 'POWERBALL forecasts'): ...
    Only one run may be active at a time; a phase that stops early must close its run (closing the generator).
    ended: after the block, [(worker number, exit code)] of every worker started; a worker never started is not
    listed.
    placement: the job's processor_layout.Plan, or None (nothing is placed and nothing is recorded, as before).
    record: the job's own list, filled with one processor_layout.Placed for each worker as placement deals with it
    (so that a start that fails part way leaves what happened). on_unproved: called with the words of a
    contradicted handle, under the deferred-interrupt guard, before anything else happens (the job latches its lock
    as kept and its ending as exit 5); unproved: those words, once set.
    """

    def __init__(self, count: int, say: Callable[[str], None] | None = None,
                 progress_seconds: float = PROGRESS_SECONDS, long_task_seconds: float = LONG_TASK_SECONDS,
                 _target: Callable | None = None, placement=None, record: list | None = None,
                 on_unproved: Callable[[str], None] | None = None):
        reason = check_workers(count)
        if reason:
            raise ValueError(f'work_pool: {count} workers: {reason}.')
        self.count = count
        self._say = say or (lambda line: None)
        self.progress_seconds = progress_seconds
        self.long_task_seconds = long_task_seconds
        self.target = _target or _worker_main        # the tests plant misbehaving workers here
        self.inline = count == 1
        self.workers: list[Worker] = []
        self.ended: list = []
        self.next_number = 0
        self.discard: set = set()      # numbers of tasks handed out and given up: their replies are dropped
        self.shared_keys: set = set()
        self.own_folder = ''
        self.active = False
        self.placement = placement
        self.record = record if record is not None else []
        if placement is not None and not self.inline:         # one entry for every planned worker, not yet reached
            self.record[:] = [processor_layout.Placed(index, None, placement.masks[index - 1])
                              for index in range(1, count + 1)]
        self.on_unproved = on_unproved
        self.unproved = ''
        self.placement_complete = False

    def say(self, line: str) -> None:
        """Give a progress or diagnostic line to the caller's output. A failure to show it (for example a closed
        output pipe) is ignored: no line is ever allowed to interrupt watching, ending or proving the workers."""
        try:
            self._say(line)
        except Exception:
            pass

    # ------------------------------------------------------------------ starting

    def __enter__(self) -> 'Workers':
        if self.inline:
            return self
        context = multiprocessing.get_context('spawn')
        try:
            self.own_folder = _research_folder()
            for index in range(1, self.count + 1):
                parent_end, child_end = context.Pipe(duplex=True)
                process = context.Process(target=self.target, args=(child_end,), name=f'worker {index}',
                                          daemon=False)
                worker = Worker(index, process, parent_end, child_end)
                self.workers.append(worker)                 # owned before it is started
                with _DeferredInterrupt():                  # a Ctrl+C here is acted on once it is registered
                    _start_process(process)
                    worker.state = 'starting'
                    if self.placement is not None:          # its process ID, known now that it has started
                        self.record[index - 1].pid = process.pid
                    child_end.close()                       # the parent never keeps the worker's end
                    worker.child_end = None
            self._settle_all('starting the workers')
            self._place_all()                               # before anything is sent to any worker (RAT-154)
        except (KeyboardInterrupt, PoolFatal):
            self._force_end()
            raise
        except OSError as error:                            # the system could not give a pipe or a process
            self._force_end()
            raise PoolFatal(f'the workers could not be started: {type(error).__name__}: {error}') from error
        except Exception:                                   # the caller's or the program's own fault: no force
            self._end_naturally()
            raise
        return self

    # ------------------------------------------------------------------ placing (RAT-154)

    def _calls(self):
        """The Windows calls placement uses (kept apart so that the tests can plant their own)."""
        return processor_layout.windows_calls()

    def _place_all(self) -> None:
        """Place every worker by the job's plan, once, after every greeting and before the first message (see the
        header, "Worker spreading"). Each worker's identity reading and placement run under the deferred-interrupt
        guard, so that a Ctrl+C cannot fall between reading an identity and acting on it. Only OSError and ctypes'
        argument errors of the calls are caught (in processor_layout, at the call); any other fault of this code
        leaves by __enter__'s ordinary path (the workers ended naturally), and a contradicted handle is PoolFatal
        after the latch."""
        if self.placement is None:
            return
        entries = self.record
        if not self.placement.placed:
            for entry in entries:
                entry.verdict, entry.why = processor_layout.NOT_PLACED, f'as planned: {self.placement.why}'
            self.placement_complete = True
            return
        calls = self._calls()
        for worker, entry in zip(self.workers, entries):
            with _DeferredInterrupt() as guard:
                if calls is None:
                    entry.verdict, entry.why = processor_layout.NOT_PLACED, 'no Windows calls on this system'
                    continue
                if not processor_layout.identity(calls, worker.process.sentinel, entry):
                    if entry.handle_pid is not None:            # an affirmative contradiction
                        guard.leave_quiet = True
                        self._contradiction(worker, entry)
                    continue
                processor_layout.place(calls, worker.process.sentinel, entry)
        self.placement_complete = True

    def _contradiction(self, worker: Worker, entry) -> None:
        """A worker's handle names another process: mark it suspect, latch the job's ending through on_unproved
        (a failure there is said, never allowed to divert the ending), and raise PoolFatal. Called under the
        deferred-interrupt guard, which then leaves Ctrl+C ignored (in the main thread) for the rest of this
        process: no later interrupt can come between this latch and the tree's lock (RAT-154 section 4.2, the
        reviewer's R40-B01). Makes no call through the suspect's handle."""
        words = (f'worker {worker.index}\'s process handle names process {entry.handle_pid}, not the worker recorded '
                 f'at its start and greeted as process {entry.pid}')
        worker.suspect = words
        entry.verdict, entry.why = processor_layout.NOT_PLACED, 'its process handle names another process'
        self.unproved = words
        if self.on_unproved is not None:
            try:
                self.on_unproved(words)
            except Exception as error:
                self.say(f'Keeping the tree\'s lock for a contradicted worker handle failed ({type(error).__name__}: '
                         f'{error}); the job still ends with the lock kept.')
        raise PoolFatal(f'{words}. Nothing was placed, sent or ended through that handle.')

    # ------------------------------------------------------------------ ending

    def __exit__(self, kind, error, trace) -> bool:
        if self.inline:
            for key in list(self.shared_keys):
                _SHARED.pop(key, None)
            self.shared_keys.clear()
            return False
        if kind is not None and issubclass(kind, (PoolFatal, KeyboardInterrupt)):
            self._force_end()
        else:
            self._end_naturally()
        return False

    def _end_naturally(self) -> None:
        """Tell each worker to stop as soon as it is idle, reading and dropping whatever it still sends, and wait
        for each to end, however long its task takes (design 1.9, 6.4). Ctrl+C here is the owner asking to stop:
        the workers are then ended by force. A worker that fails here is PoolFatal, also by force."""
        try:
            self.discard.update(worker.busy[0] for worker in self.workers if worker.busy)
            last_line = time.monotonic()
            while any(worker.started and worker.state != 'gone' for worker in self.workers):
                for worker in self.workers:
                    if worker.state == 'idle':
                        self._send(worker, ('stop',), 'being told to stop')
                        worker.state = 'stopping'
                self._poll('ending the workers')
                if time.monotonic() - last_line >= self.progress_seconds:
                    last_line = time.monotonic()
                    waiting = ', '.join(f'worker {w.index} ({self._name(w)})' for w in self.workers if w.busy)
                    self.say(f'Waiting for the workers to finish before the job ends: {waiting or "ending"}.')
        except (KeyboardInterrupt, PoolFatal):
            self._force_end()
            raise
        except Exception as error:      # only this file's own code runs here: its failure is the mechanism's
            self._force_end()
            raise PoolFatal(f'ending the workers failed: {type(error).__name__}: {error}') from error
        self._release()

    def _force_end(self) -> None:
        """End every started worker by force (RAT-141: only on a worker's failure or the owner's stop), close every
        pipe, and prove each gone by join() and its exit code. Ctrl+C is ignored meanwhile. Every worker is dealt
        with even if one step fails; a worker that cannot be proved gone keeps its handle (WorkersNotGone)."""
        previous = _quiet_interrupts()
        try:
            for worker in self.workers:
                if worker.started and worker.state != 'gone' and not worker.suspect:   # never through a suspect
                    try:
                        if worker.process.is_alive():
                            worker.process.terminate()       # only processes this job started (RAT-141)
                    except Exception as error:
                        self.say(f'worker {worker.index}: ending it by force failed ({type(error).__name__}: '
                                 f'{error}); its pipe is closed so that it ends by itself.')
            for worker in self.workers:
                for end in (worker.pipe, worker.child_end):
                    if end is not None:
                        try:
                            end.close()
                        except OSError:
                            pass
            self._release()
        finally:
            _restore_interrupts(previous)

    def _release(self) -> None:
        """Prove every started worker gone by join() and its exit code, close its pipe and process handle, and
        forget it. A worker not proved gone is kept, and WorkersNotGone is raised after every other is dealt
        with."""
        kept = []
        for worker in self.workers:
            if not worker.started:
                for end in (worker.pipe, worker.child_end):
                    if end is not None:
                        try:
                            end.close()
                        except OSError:
                            pass
                continue
            if worker.suspect:                          # its handle is not proved to be the worker's: unproved
                kept.append(worker)
                continue
            try:
                worker.process.join()
                worker.exitcode = worker.process.exitcode
            except Exception as error:
                self.say(f'worker {worker.index}: waiting for it to end failed ({type(error).__name__}: {error}).')
            if worker.exitcode is None:
                kept.append(worker)
                continue
            worker.state = 'gone'
            self.ended.append((worker.index, worker.exitcode))
            try:
                worker.pipe.close()
                worker.process.close()
            except (OSError, ValueError):
                pass
        self.workers = kept
        if kept:
            raise WorkersNotGone('these workers could not be proved to have ended: '
                                 + ', '.join(f'worker {w.index} (process {w.process.pid})'
                                             + (f' ({w.suspect})' if w.suspect else '') for w in kept)
                                 + '. Check Task Manager before anything else is started in this tree.')

    # ------------------------------------------------------------------ the one wait

    def _poll(self, phase: str) -> list:
        """Wait (at most WAIT_SECONDS) on every live worker's pipe and process handle; read and check what has
        come; return [(task number, Reply)] of the replies wanted. Every worker is watched, idle or busy: one
        that has ended unasked, or with a non-zero code, or that sent what it did not owe, is PoolFatal."""
        live = [worker for worker in self.workers if worker.started and worker.state != 'gone']
        if not live:
            return []
        try:
            objects = [worker.pipe for worker in live if worker.state != 'stopped']
            objects += [worker.process.sentinel for worker in live]
            ready = connection.wait(objects, timeout=WAIT_SECONDS)
        except Exception as error:
            raise PoolFatal(f'waiting on the workers failed ({phase}: {type(error).__name__}: {error}).') from None
        got = []
        for worker in live:
            if worker.state != 'stopped' and worker.pipe in ready:
                got += self._take(worker, self._receive(worker, phase), phase)
        for worker in live:
            if worker.state != 'gone' and not worker.process.is_alive():
                got += self._last_words(worker, phase)
                self._ended(worker, phase)
        self._note_long_tasks(phase)
        return got

    def _last_words(self, worker: Worker, phase: str) -> list:
        """A worker's process has ended, perhaps after the wait's snapshot: read, checked as always, whatever it
        sent before it ended and the parent has not read yet (its acknowledgement of a stop, above all), so that a
        normal stop is never taken for a death. The process has ended, so nothing more can come: this reads only
        what is already in the pipe, then stops at its end."""
        got = []
        while worker.state not in ('stopped', 'gone'):
            try:
                pending = worker.pipe.poll(0)
            except Exception:
                break                           # nothing more can be read: the exit code decides
            if not pending:
                break
            got += self._take(worker, self._receive(worker, phase), phase)
        return got

    def _take(self, worker: Worker, message, phase: str) -> list:
        """Check one message against what its worker owes, and act on it."""
        if worker.state == 'starting':
            if not (_is(message, 'hello', 3) and type(message[1]) is int and message[1] == worker.process.pid
                    and type(message[2]) is str):
                raise PoolFatal(f'worker {worker.index} did not greet as a worker does ({phase}).')
            if message[2] != self.own_folder:
                raise PoolFatal(f'worker {worker.index} runs the software in {message[2]}, not this tree\'s '
                                f'{self.own_folder}.')
            worker.state = 'idle'
            return []
        if worker.state == 'acking':
            if not (_is(message, worker.ack[0], 2) and type(message[1]) is str and message[1] == worker.ack[1]):
                raise PoolFatal(f'worker {worker.index} did not acknowledge "{worker.ack[1]}" as it should '
                                f'({phase}).')
            worker.state, worker.ack = 'idle', None
            return []
        if worker.state == 'busy':
            if not (_is(message, 'reply', 3) and type(message[1]) is int and message[1] == worker.busy[0]
                    and _good_reply(message[2])):
                raise PoolFatal(f'worker {worker.index} sent something that is not the answer to its task '
                                f'({phase}: {self._name(worker)}).')
            number = worker.busy[0]
            worker.state, worker.busy = 'idle', None
            if number in self.discard:
                self.discard.discard(number)
                return []
            return [(number, message[2])]
        if worker.state == 'stopping':
            if not _is(message, 'stopping', 1):
                raise PoolFatal(f'worker {worker.index} did not acknowledge its stop ({phase}).')
            worker.state = 'stopped'
            return []
        raise PoolFatal(f'worker {worker.index} sent a message when none was due ({phase}).')

    def _ended(self, worker: Worker, phase: str) -> None:
        """A worker's process has ended: as asked (told to stop, exit code 0), or a failure."""
        code = worker.process.exitcode
        if worker.state == 'gone':
            return
        if worker.state == 'stopped' and code == 0:
            worker.state = 'gone'
            return
        meaning = EXIT_MEANINGS.get(code, 'it ended or was ended from outside')
        held = f' while it held {self._name(worker)}' if worker.busy else ' while idle'
        unasked = {'stopped': '', 'stopping': ' before acknowledging its stop'}.get(worker.state,
                                                                                    ' without being told to stop')
        raise PoolFatal(f'worker {worker.index} ended{unasked}{held} ({phase}); exit code {code}: {meaning}.')

    def _settle_all(self, phase: str) -> None:
        """Wait until no worker owes a greeting, an acknowledgement or an answer (answers are dropped here)."""
        last_line = time.monotonic()
        while any(worker.state in ('starting', 'acking', 'busy') for worker in self.workers):
            self._poll(phase)
            if time.monotonic() - last_line >= self.progress_seconds:
                last_line = time.monotonic()
                self.say(f'{phase}: still waiting for '
                         + ', '.join(f'worker {w.index} ({w.state})' for w in self.workers
                                     if w.state in ('starting', 'acking', 'busy')) + '.')

    def _note_long_tasks(self, phase: str) -> None:
        now = time.monotonic()
        for worker in self.workers:
            if worker.busy and not worker.long_said and now - worker.busy[2] >= self.long_task_seconds:
                worker.long_said = True
                self.say(f'{phase}: {self._name(worker)} has been with worker {worker.index} for '
                         f'{int((now - worker.busy[2]) // 60)} minutes since it was handed out. It is still '
                         f'running; nothing is ever stopped for being slow. Ctrl+C stops the job safely.')

    @staticmethod
    def _name(worker: Worker) -> str:
        task = worker.busy[1] if worker.busy else None
        return (task.label or task.function) if task else 'nothing'

    @staticmethod
    def _pickled(message):
        """The bytes of a message, made before any is sent. A value that cannot be pickled raises the ordinary
        error it raises (the caller's fault, not a worker's): nothing has been sent, no worker's state changes."""
        return ForkingPickler.dumps(message)

    def _send(self, worker: Worker, message, what: str, data=None) -> None:
        data = self._pickled(message) if data is None else data
        try:
            worker.pipe.send_bytes(data)
        except Exception as error:
            raise PoolFatal(f'worker {worker.index} could not be sent its message while {what} '
                            f'({type(error).__name__}: {error}).') from None

    def _receive(self, worker: Worker, phase: str):
        """Read one message the wait said is there. A pipe that closed or broke means the worker has ended or is
        ending: wait a few seconds for its exit code (waiting only; nothing is ended here) so that the failure
        can be told as it was."""
        try:
            return worker.pipe.recv()
        except Exception as error:
            reason = type(error).__name__
        try:
            worker.process.join(timeout=5)
        except Exception:
            pass
        if worker.process.exitcode is not None:
            self._ended(worker, phase)
        raise PoolFatal(f'worker {worker.index}: its message could not be read ({phase}: {reason}); it has not '
                        f'ended.')

    # ------------------------------------------------------------------ sharing values with every worker

    def share(self, key: str, value: Any) -> None:
        """Give every worker (or, at one worker, the parent) a value under key, for tasks to read with
        shared(key). Waits for every worker to be free first; replaces an earlier value under the same key."""
        self._sharing(('share', key, value), ('shared', key))
        self.shared_keys.add(key)
        if self.inline:
            _SHARED[key] = value

    def drop(self, key: str) -> None:
        """Forget the value under key in every worker."""
        self._sharing(('drop', key), ('dropped', key))
        self.shared_keys.discard(key)
        if self.inline:
            _SHARED.pop(key, None)

    def _sharing(self, message, answer) -> None:
        if self.active:
            raise RuntimeError('work_pool: values cannot be shared while a phase is running.')
        if self.inline:
            return
        data = self._pickled(message)
        self._settle_all('finishing tasks given up')
        for worker in self.workers:
            self._send(worker, message, f'sharing "{message[1]}"', data)
            worker.state, worker.ack = 'acking', answer
        self._settle_all(f'sharing "{message[1]}"')

    # ------------------------------------------------------------------ the one way to run tasks

    def run(self, tasks: Iterable[Task], phase: str,
            exact_total: int | None = None) -> Iterator[tuple[Task, Reply]]:
        """Yield (task, reply) for each task, strictly in the order of tasks, while later tasks are calculated
        ahead. Tasks are taken from the iterable lazily, at most OUTSTANDING_PER_WORKER x count ahead of the one
        delivered, and more are handed out after each one is delivered (design 1.7). Only one run may be active;
        a phase that stops early closes its generator, and the replies of tasks already handed out are then read
        and dropped before anything else is sent to those workers.

        phase: what progress lines call this phase, for example 'POWERBALL forecasts'.  exact_total: the number
        of tasks, if it is exact; it is shown in progress lines only then (design 6.8). "Delivered" in a progress
        line means given to the caller, not that the caller wrote anything.
        """
        if self.active:
            raise RuntimeError('work_pool: a phase is already running; close it before starting another.')
        self.active = True
        try:
            if self.inline:
                for task in tasks:
                    yield task, _call(task)
                return
            self._settle_all('finishing tasks given up')
            source = iter(tasks)
            bound = OUTSTANDING_PER_WORKER * self.count
            queue: deque = deque()             # (number, task), in order
            answers: dict = {}
            exhausted = False
            calculated = delivered = 0
            started = last_line = time.monotonic()
            try:
                while True:
                    while not exhausted and len(queue) < bound:
                        try:
                            task = next(source)
                        except StopIteration:
                            exhausted = True
                            break
                        self.next_number += 1
                        queue.append((self.next_number, task))
                    self._hand_out(queue, answers)
                    now = time.monotonic()
                    if now - last_line >= self.progress_seconds:
                        last_line = now
                        self._progress(phase, calculated, delivered, exact_total, now - started)
                    if not queue:
                        return
                    head_number, head_task = queue[0]
                    if head_number in answers:
                        queue.popleft()
                        delivered += 1
                        yield head_task, answers.pop(head_number)
                        continue
                    for number, reply in self._poll(phase):
                        answers[number] = reply
                        calculated += 1
            finally:
                handed = {worker.busy[0] for worker in self.workers if worker.busy}
                self.discard.update(number for number, _ in queue if number in handed)
        finally:
            self.active = False

    def _hand_out(self, queue: deque, answers: dict) -> None:
        """Give the earliest tasks of the queue not yet handed out to the workers that are idle."""
        handed = {worker.busy[0] for worker in self.workers if worker.busy}
        idle = [worker for worker in self.workers if worker.state == 'idle']
        for number, task in queue:
            if not idle:
                return
            if number in handed or number in answers:
                continue
            worker = idle.pop(0)
            self._send(worker, ('task', number, task), f'being handed {task.label or task.function}')
            worker.state, worker.busy, worker.long_said = 'busy', (number, task, time.monotonic()), False

    def _progress(self, phase: str, calculated: int, delivered: int, total: int | None, elapsed: float) -> None:
        now = time.monotonic()
        flight = '; '.join(f'{self._name(worker)} {int(now - worker.busy[2])} s since handed out'
                           for worker in self.workers if worker.busy)
        of = f' of {total}' if total is not None else ''
        self.say(f'{phase}: {calculated} calculated, {delivered}{of} delivered; in flight: {flight or "none"}; '
                 f'{int(elapsed)} s so far.')
