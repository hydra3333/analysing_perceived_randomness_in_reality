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
    Each worker is a spawned process with one two-way pipe, both kept by the parent (Worker). A worker holds at
    most one task. The parent waits on every pipe and every process handle together, with a timeout, so that a
    progress line can be printed while a long task runs; it reads a pipe only when the wait says something is
    there, and a read lasts only while the worker is sending. A task is sent only to a worker that is waiting to
    read. A worker ends by itself when its pipe closes, when it is told to stop, or when a write finds the pipe
    broken. Every failure of the mechanism itself (a worker that dies, cannot start, runs other software, or
    replies out of turn) is PoolFatal, which no ordinary "except Exception" scope can catch.

Which of the project's own modules it uses
    none (it imports the package "research" only to report its folder)

What uses it
    Nothing yet. Its tests: tests/test_research_work_pool.py.
"""
from __future__ import annotations

import importlib
import multiprocessing
import os
import signal
import time
import traceback
from collections import deque
from dataclasses import dataclass
from multiprocessing import connection
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator

DEFAULT_WORKERS = 2               # the owner's default (RAT-140, 7.1)
MOST_WORKERS = 30                 # Windows waits on at most 64 handles at once; each worker has two
OUTSTANDING_PER_WORKER = 4        # tasks handed out or answered but not yet consumed, per worker (1.7)
WAIT_SECONDS = 1.0                # the longest single wait, so that progress and Ctrl+C are seen promptly
PROGRESS_SECONDS = 60.0           # a progress line once a minute while a phase runs (6.8)
LONG_TASK_SECONDS = 15 * 60.0     # one line for a task in flight this long; nothing is ever ended for it


class PoolFatal(BaseException):
    """A failure of the worker mechanism itself: a worker died, could not start, runs other software, or replied
    out of turn. Derived from BaseException so that no per-variant, per-game, per-draw or reporting scope that
    catches Exception can take it for an ordinary failure: it stops the whole job (design 6.2)."""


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
    """A worker's whole life: say who it is, then answer tasks one at a time until told to stop or the pipe
    closes. It writes no file, prints nothing and starts no process."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)          # the first statement: only the parent acts on Ctrl+C
    try:
        pipe.send(('hello', os.getpid(), _research_folder()))
        while True:
            message = pipe.recv()
            kind = message[0]
            if kind == 'stop':
                return
            if kind == 'share':
                _SHARED[message[1]] = message[2]
                pipe.send(('shared', message[1]))
            elif kind == 'drop':
                _SHARED.pop(message[1], None)
                pipe.send(('dropped', message[1]))
            elif kind == 'task':
                number, task = message[1], message[2]
                pipe.send(('reply', number, _call(task)))
            else:
                return                                    # a message this worker does not know: end quietly
    except (EOFError, OSError):
        return                                            # the pipe closed or broke: write nothing more and end
    finally:
        pipe.close()


# ---------------------------------------------------------------------------------------------- the parent side

class Worker:
    """One worker process and the parent's end of its pipe."""

    def __init__(self, index: int, process, pipe):
        self.index = index
        self.process = process
        self.pipe = pipe
        self.busy = None              # (task number, Task, time handed out) while it holds a task
        self.waiting_for = None       # 'shared' or 'dropped' while it owes an acknowledgement
        self.long_said = False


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
    """A job's own workers: started on entering the "with" block, gone when it is left.

    count: the number of workers; 1 starts none and runs every task in the parent.  say: where progress lines go
    (a function taking one line); None prints nothing.  progress_seconds, long_task_seconds: the progress times.
    Use: with Workers(2, say=print) as workers: for task, reply in workers.run(tasks, 'POWERBALL forecasts'): ...
    """

    def __init__(self, count: int, say: Callable[[str], None] | None = None,
                 progress_seconds: float = PROGRESS_SECONDS, long_task_seconds: float = LONG_TASK_SECONDS):
        reason = check_workers(count)
        if reason:
            raise ValueError(f'work_pool: {count} workers: {reason}.')
        self.count = count
        self.say = say or (lambda line: None)
        self.progress_seconds = progress_seconds
        self.long_task_seconds = long_task_seconds
        self.workers: list[Worker] = []
        self.inline = count == 1
        self.next_number = 0
        self.discard: set = set()      # task numbers whose replies are to be read and dropped
        self.shared_keys: set = set()
        self.stopping = False

    # ------------------------------------------------------------------ starting and ending

    def __enter__(self) -> 'Workers':
        if self.inline:
            return self
        context = multiprocessing.get_context('spawn')
        own = _research_folder()
        try:
            for index in range(self.count):
                parent_end, child_end = context.Pipe(duplex=True)
                process = context.Process(target=_worker_main, args=(child_end,), name=f'worker {index + 1}',
                                          daemon=False)
                try:
                    process.start()
                finally:
                    child_end.close()                     # the parent never keeps the worker's end
                self.workers.append(Worker(index + 1, process, parent_end))
            for worker in self.workers:
                message = self._receive(worker, 'starting')
                if message[0] != 'hello':
                    raise PoolFatal(f'worker {worker.index} did not say who it is when it started.')
                if message[2] != own:
                    raise PoolFatal(f'worker {worker.index} runs the software in {message[2]}, not this tree\'s '
                                    f'{own}.')
        except BaseException:
            self._end(by_force=True)
            raise
        return self

    def __exit__(self, kind, error, trace) -> bool:
        if self.inline:
            for key in list(self.shared_keys):
                _SHARED.pop(key, None)
            self.shared_keys.clear()
            return False
        by_force = kind is not None and (issubclass(kind, PoolFatal) or issubclass(kind, KeyboardInterrupt))
        self._end(by_force=by_force)
        return False

    def _end(self, by_force: bool) -> None:
        """End every worker and prove it has gone (design 6.4). By force only on a failure of the mechanism or
        the owner's stop (RAT-141); otherwise each worker is told to stop and ends by itself, however long its
        task takes. A second Ctrl+C meanwhile is ignored."""
        self.stopping = True
        previous = signal.signal(signal.SIGINT, signal.SIG_IGN)
        try:
            if by_force:
                for worker in self.workers:
                    if worker.process.is_alive():
                        worker.process.terminate()        # only processes this job started (RAT-141)
            else:
                self._stop_naturally()
            for worker in self.workers:
                worker.process.join()
                if worker.process.exitcode is None:      # cannot happen after join(); kept as the proof
                    raise PoolFatal(f'worker {worker.index} has not ended.')
                try:
                    worker.pipe.close()
                except OSError:
                    pass
        finally:
            signal.signal(signal.SIGINT, previous)
            self.workers = []

    def _stop_naturally(self) -> None:
        """Tell each worker to stop as soon as it is waiting to read; meanwhile read and drop whatever it sends,
        so that a worker in the middle of a large reply is never left blocked (design 1.9)."""
        waiting = {worker.index: worker for worker in self.workers}
        last_line = time.monotonic()
        while waiting:
            for worker in list(waiting.values()):
                if worker.busy is None and worker.waiting_for is None:
                    try:
                        worker.pipe.send(('stop',))
                    except OSError:
                        pass                              # it has gone already
                    del waiting[worker.index]
            if not waiting:
                break
            objects = [w.pipe for w in waiting.values()] + [w.process.sentinel for w in waiting.values()]
            ready = connection.wait(objects, timeout=WAIT_SECONDS)
            for worker in list(waiting.values()):
                if worker.process.sentinel in ready and not worker.process.is_alive() and worker.pipe not in ready:
                    del waiting[worker.index]             # it ended by itself; join() below proves it
                elif worker.pipe in ready:
                    try:
                        message = worker.pipe.recv()
                    except (EOFError, OSError):
                        del waiting[worker.index]
                        continue
                    self._settle(worker, message)
            if time.monotonic() - last_line >= self.progress_seconds:
                last_line = time.monotonic()
                busy = ', '.join(f'worker {w.index} ({w.busy[1].label or w.busy[1].function})'
                                 for w in waiting.values() if w.busy)
                self.say(f'Waiting for the workers to finish their tasks before the job ends: {busy or "none"}.')

    def _settle(self, worker: Worker, message) -> None:
        """Mark what a message read during stopping or draining answers; its content is dropped."""
        if message[0] == 'reply' and worker.busy and message[1] == worker.busy[0]:
            worker.busy = None
        elif message[0] in ('shared', 'dropped') and worker.waiting_for == message[0]:
            worker.waiting_for = None

    # ------------------------------------------------------------------ sharing values with every worker

    def share(self, key: str, value: Any) -> None:
        """Give every worker (or, at one worker, the parent) a value under key, for tasks to read with
        shared(key). Waits for every worker to be free; replaces an earlier value under the same key."""
        self.shared_keys.add(key)
        if self.inline:
            _SHARED[key] = value
            return
        self._drain()
        self._broadcast(('share', key, value), 'shared')

    def drop(self, key: str) -> None:
        """Forget the value under key in every worker."""
        self.shared_keys.discard(key)
        if self.inline:
            _SHARED.pop(key, None)
            return
        self._drain()
        self._broadcast(('drop', key), 'dropped')

    def _broadcast(self, message, answer: str) -> None:
        for worker in self.workers:
            self._send(worker, message)
            worker.waiting_for = answer
        for worker in self.workers:
            reply = self._receive(worker, f'acknowledging "{message[1]}"')
            if reply[0] != answer or reply[1] != message[1]:
                raise PoolFatal(f'worker {worker.index} answered out of turn while values were being shared.')
            worker.waiting_for = None

    def _drain(self) -> None:
        """Read and drop the replies of tasks a phase gave up, until every worker is free."""
        while any(worker.busy for worker in self.workers):
            busy = [worker for worker in self.workers if worker.busy]
            self._wait(busy, 'finishing tasks given up')

    # ------------------------------------------------------------------ the one way to run tasks

    def run(self, tasks: Iterable[Task], phase: str,
            exact_total: int | None = None) -> Iterator[tuple[Task, Reply]]:
        """Yield (task, reply) for each task, strictly in the order of tasks, while later tasks are calculated
        ahead. Tasks are taken from the iterable lazily, at most OUTSTANDING_PER_WORKER x count ahead of the one
        being consumed, and more are handed out after each one is consumed (design 1.7). Closing the generator
        early stops the hand-out; replies of tasks already handed out are read and dropped before the next run.

        phase: what progress lines call this phase, for example 'POWERBALL forecasts'.  exact_total: the number
        of tasks, if it is exact; it is shown in progress lines only then (design 6.8).
        """
        if self.inline:
            for task in tasks:
                yield task, _call(task)
            return
        self._drain()
        source = iter(tasks)
        bound = OUTSTANDING_PER_WORKER * self.count
        queue: deque = deque()                 # [number, task, reply or None], in order
        answers: dict = {}
        exhausted = False
        calculated = written = 0
        started = last_line = time.monotonic()
        try:
            while True:
                while not exhausted and len(queue) < bound:
                    try:
                        task = next(source)
                    except StopIteration:
                        exhausted = True
                        break
                    queue.append([self._number(), task])
                self._hand_out(queue, answers)
                if not queue:
                    return
                head_number, head_task = queue[0]
                if head_number in answers:
                    queue.popleft()
                    written += 1
                    yield head_task, answers.pop(head_number)
                    continue
                busy = [worker for worker in self.workers if worker.busy]
                for number, reply in self._wait(busy, phase):
                    answers[number] = reply
                    calculated += 1
                now = time.monotonic()
                if now - last_line >= self.progress_seconds:
                    last_line = now
                    self._progress(phase, calculated, written, exact_total, now - started)
        finally:
            for number, _ in queue:
                if number not in answers:
                    self.discard.add(number)

    def _number(self) -> int:
        self.next_number += 1
        return self.next_number

    def _hand_out(self, queue: deque, answers: dict) -> None:
        """Give the earliest unhanded tasks of the queue to the workers that are free."""
        handed = {worker.busy[0] for worker in self.workers if worker.busy}
        free = [worker for worker in self.workers if worker.busy is None and worker.waiting_for is None]
        for number, task in queue:
            if not free:
                return
            if number in handed or number in answers:
                continue
            worker = free.pop(0)
            self._send(worker, ('task', number, task))
            worker.busy = (number, task, time.monotonic())
            worker.long_said = False

    def _wait(self, busy: list, phase: str) -> list:
        """Wait (at most WAIT_SECONDS) for replies from busy workers; return [(number, Reply)] of those wanted.
        A worker that dies, or replies out of turn, is PoolFatal."""
        if not busy:
            return []
        objects = [worker.pipe for worker in busy] + [worker.process.sentinel for worker in busy]
        ready = connection.wait(objects, timeout=WAIT_SECONDS)
        got = []
        for worker in busy:
            if worker.pipe in ready:
                message = self._receive(worker, phase)
                if message[0] != 'reply' or message[1] != worker.busy[0]:
                    raise PoolFatal(f'worker {worker.index} sent an answer that is not for the task it holds '
                                    f'({phase}).')
                number = worker.busy[0]
                worker.busy = None
                if number in self.discard:
                    self.discard.discard(number)
                else:
                    got.append((number, message[2]))
            elif worker.process.sentinel in ready:
                raise PoolFatal(f'worker {worker.index} ended while it held a task ({phase}: '
                                f'{worker.busy[1].label or worker.busy[1].function}); exit code '
                                f'{worker.process.exitcode}.')
        now = time.monotonic()
        for worker in busy:
            if worker.busy and not worker.long_said and now - worker.busy[2] >= self.long_task_seconds:
                worker.long_said = True
                self.say(f'{phase}: {worker.busy[1].label or worker.busy[1].function} has been with worker '
                         f'{worker.index} for {int((now - worker.busy[2]) // 60)} minutes. It is still running; '
                         f'nothing is ever stopped for being slow. Ctrl+C stops the job safely.')
        return got

    def _progress(self, phase: str, calculated: int, written: int, total: int | None, elapsed: float) -> None:
        now = time.monotonic()
        flight = '; '.join(f'{worker.busy[1].label or worker.busy[1].function} {int(now - worker.busy[2])} s '
                           f'since handed out' for worker in self.workers if worker.busy)
        of = f' of {total}' if total is not None else ''
        self.say(f'{phase}: {calculated} calculated, {written}{of} written; in flight: {flight or "none"}; '
                 f'{int(elapsed)} s so far.')

    def _send(self, worker: Worker, message) -> None:
        try:
            worker.pipe.send(message)
        except OSError as error:
            raise PoolFatal(f'worker {worker.index} could not be given its work ({error}).') from None

    def _receive(self, worker: Worker, what: str):
        try:
            return worker.pipe.recv()
        except (EOFError, OSError) as error:
            raise PoolFatal(f'worker {worker.index} ended or broke its pipe while {what} '
                            f'({type(error).__name__}); exit code {worker.process.exitcode}.') from None
