# Slice S1 corrections for the focused recheck (S1-C01 to S1-C05)

**From:** the Claude web chat. **For:** the reviewer's focused recheck of S1, then the project owner.
**Answers:** `exchange/ChatGPT_Multiprocessing_S1_Review_v0_1_20261204.md` (commit `b3d19e7`, CONDITIONAL PASS).
**Code:** `a_p_r_i_r_DEV/src/research/work_pool.py`, `src/research/settings.py`, `tests/test_research_work_pool.py`,
`tests/test_research_job.py`, in the commit that carries this note (decision log entry 666). Nothing in the living
system uses the pool yet. **Every finding is accepted.** No design change: everything below sits inside RAT-140 and
RAT-141.

## The shape of the change

`work_pool.py` was rewritten around one idea: **each worker is in exactly one state** (starting, idle, busy, acking,
stopping, gone), and **every wait of the parent is one `connection.wait` on every live worker's pipe and process
handle, with a one-second timeout**. A pipe is read only when that wait says something is there; the message is then
checked against what that worker owes in its state. So startup, sharing, draining, running and ending all go through
the same watched wait; there is no longer any bare blocking `recv` on a worker that might be dead.

## S1-C01 Startup and cleanup ownership

- Each `Worker` (process handle and both pipe ends) is registered **before** `start()`. The child end is closed by
  the parent right after a successful start; a never-started worker's ends are closed and it is never joined or
  terminated (`Worker.started` is "has a pid").
- Any failure while starting (an exception from `start()`, a bad greeting, a worker running other software) ends the
  started workers by force and is raised as **PoolFatal**, naming the worker and the reason. Ctrl+C during startup
  ends them by force and passes on as KeyboardInterrupt.
- `__exit__` forces only for PoolFatal or KeyboardInterrupt. **An unrelated parent exception gives the natural end**
  (STOP to each worker when idle, wait however long, exit codes checked).
- `_release` proves every started worker gone by `join()` and its exit code, closing handles only then. A worker
  that cannot be proved gone **keeps its handle** and is named in `WorkersNotGone` (a PoolFatal), raised after every
  other worker is dealt with; `self.workers` then holds exactly the unproved ones. S2 will not release the tree's
  lock on that exception (to be shown in S2's job code).
- `_force_end` deals with every worker even if one `terminate()` fails (it is said, the pipe is closed so that the
  worker ends of itself, and the join still proves it).
- Tests: start failure after worker 1 started; Ctrl+C just after worker 1 started; bad greeting; other software;
  a `terminate()` that fails; a `join()` that fails (handle kept).

## S1-C02 Every sentinel watched; every message checked

- Every started worker's sentinel is in every wait, idle or busy, in startup, sharing, draining, running and
  ending. A worker whose process has ended is PoolFatal **unless it was told to stop and exited 0**; an exit of 0
  before STOP, or any non-zero code after STOP, is PoolFatal. A ready reply is read first and then the sentinel is
  still checked, so a reply cannot hide a death.
- A pipe that closes or breaks while being read is no longer reported as a bare EOFError: the parent waits up to five
  seconds for the exit code (waiting only) and reports the worker's own reason (`EXIT_MEANINGS`: pipe closed, answer
  not picklable, unknown message) or "ended or was ended from outside".
- Messages are checked by shape, kind, arity and content: the greeting (pid an int, folder a str, the parent's own
  folder); an acknowledgement must be exactly ('shared' or 'dropped', the key sent); a reply must carry the number of
  the task that worker holds and a well-formed `Reply`. A message from a worker that owes nothing is PoolFatal.
- The worker also checks what it is sent and exits with code 4 on an unknown message; an answer it cannot pickle
  makes it exit with code 3 (pickling happens before any byte is written, so nothing is torn).
- Tests: death mid-task; an idle worker ending right after a good reply; ending unasked after greeting; a given-up
  task whose worker dies (caught in the next phase); a bad exit code after STOP; wrong task number; malformed reply;
  a reply that is not a `Reply`; a wrong acknowledgement key; an unpicklable answer.

## S1-C03 Ctrl+C

- The natural end **no longer ignores SIGINT**. The first Ctrl+C during it switches to the forced end; only from
  then on (inside `_force_end`, main thread only) are further Ctrl+C presses ignored, and the handler is restored
  after.
- Startup and sharing now use the watched, timed wait (S1-C02), so neither can block on a dead worker.
- Test: a parent-side error starts the natural end with a 30-second task in flight; a planted Ctrl+C in that wait
  ends both workers by force well within the time (checked by duration and exit codes).
- **What the cloud cannot prove, kept for the Windows gate:** a `recv` lasts as long as the worker takes to send
  one message, and a `send` to an idle worker as long as it takes to read it, so Ctrl+C during a very large transfer
  is acted on when that transfer ends. The gate below measures exactly that. If it proves too slow, the smallest
  correction I would propose is to cap the size of one message and send larger values in pieces; not before
  evidence.

## S1-C04 Bounded state and honest counters

- `discard` now holds **only tasks handed out and not answered** when a phase was given up; each number is removed
  when its reply is read and dropped. Unsent tasks of a given-up phase are simply forgotten. So `discard` never
  holds more than the number of workers.
- **One phase at a time:** a second `run` while one is active raises RuntimeError; `share`/`drop` during a phase
  likewise. The flag is cleared however the phase ends.
- `_drain` is gone; settling (`_settle_all`) uses the same checked wait, so a fault while draining is PoolFatal.
- The progress counter is now "**delivered**" (given to the caller), not "written".
- Tests: five given-up phases in a row (discard at most the worker count each time, empty after the next phase,
  correct answers after); a second phase refused while one is open.

## S1-C05 Tests and settings

- `workers` values longer than six digits are refused as SettingsRefused before `int()` (a 5,000-digit value is a
  test case).
- The one-processor default is tested with a mock (`worker_count` 1, and 2 refused).
- The guard exception in `test_research_job.py` is now the exact path `src/research/work_pool.py` of this tree, not a
  file name.
- The settings fixture writes CRLF explicitly.
- The two-worker test checks that **both** owned worker pids did work and neither is the parent.
- The large-payload test compares SHA-256 digests of the whole 40 MB replies.
- Read, restore and create compatibility: the `workers` line is optional and `same_places` ignores it (tests kept
  from S1); the trees' existing settings files have no such line and read as before.

## Results in the cloud

- `test_research_work_pool`: 34 tests OK, three runs in a row, no worker process left afterwards.
- The whole DEV suite: see entry 666 (run on this commit).

## The Windows qualification gate (before S2), as the review asks

Not marked from the cloud. I will write it as a section 2A task for the local runner, run on a scratch copy of DEV
under `D:\DELETE_ME\`, with the owner's word: the S1 tests on Windows, then a small script that drives `Workers`
through 40 MB both ways, a worker killed mid-message, a full pipe with a planted stop, a natural end with a large reply
outstanding, a partial start, progress during a long transfer, and two real Ctrl+C presses typed by the owner (the
runner may never press Ctrl+C itself, section 2A item 6, so that one step is his, in his own window). The task prints
timings and pass lines only.

## How the process went (short)

The review was exact and every finding was real; the biggest (C02) came from S1 reading pipes outside the watched
wait. Rebuilding around per-worker states made the other findings small. Nothing needed the owner.
