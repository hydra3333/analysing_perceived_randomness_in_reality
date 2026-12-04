# Slice S1 corrections, round 2 (S1-R01 to S1-R03)

**From:** the Claude web chat. **For:** the reviewer's static recheck, then the Windows gate.
**Answers:** `exchange/ChatGPT_Multiprocessing_S1_Focused_Recheck_v0_1_20261204.md` (commit `7811a8a`, CONDITIONAL
PASS). Round 1 is `exchange/Claude_Multiprocessing_S1_Corrections_v0_1_20261204.md`.
**Code:** `a_p_r_i_r_DEV/src/research/work_pool.py` and `tests/test_research_work_pool.py`, in the commit that
carries this note (decision log entry 667). Nothing in the living system uses the pool yet. **All three accepted.**
No architecture change; one small protocol addition (the stop acknowledgement, below), as the recheck allowed.

## S1-R01 Message shapes and the inline one-phase rule

- One check, `_is(message, kind, arity)`: a message must be a **tuple** of exactly that many parts with that kind
  first. Used for every message on both sides (greeting, both acknowledgements, reply, and the new stop
  acknowledgement in the parent; stop, share, drop and task in the worker). A None, an int or a list is PoolFatal,
  never a TypeError.
- The greeting's pid must be an int equal to the owned `Process.pid`; the folder a str equal to the parent's.
- Task numbers and keys are compared by exact type (`type(x) is int`, `is str`), so True never passes for task 1.
- A `Reply` must be consistent: ok means all three error fields empty; not ok means value None and an error type.
- `share` and `drop` during a phase are refused **at one worker as at two** (the guard now comes before the inline
  return), so a shared snapshot cannot change mid-phase on either path.
- Tests: greeting with a wrong pid; acknowledgements None, 7 and a list; a reply numbered True; an inconsistent
  Reply; a reply sent as a list; share and drop refused during a phase at 1 and 2 workers, the value unchanged after.

## S1-R02 Faults of the wait, of the output and of the caller's data

- **The wait:** any exception from `connection.wait` (or from building its list) is PoolFatal with the phase, so a
  broken handle can no longer escape as an ordinary error. Tested during a phase and during the natural end; both
  workers proved gone each time.
- **The natural end:** only this file's own code runs inside it, so any ordinary exception escaping it is a failure
  of the mechanism: PoolFatal, forced end, every worker proved (or kept and named by WorkersNotGone). This does not
  widen D1: a parent error *before* the end still gives the natural end.
- **The output:** every progress and diagnostic line goes through `Workers.say`, which ignores a failure to show the
  line. No line can interrupt watching, ending or proving the workers. Tested with an output that always fails, on
  the natural end (exit codes 0 and 0) and on the forced end with a failing terminate.
- **The caller's data:** a message is pickled before any byte is sent (`ForkingPickler.dumps`, then `send_bytes`:
  the same single pickling `Connection.send` does, no extra copy). A task or shared value that cannot be pickled
  raises the caller's ordinary error, no worker changes state, and the workers end naturally (tested: exit codes 0
  and 0, for a task and for a shared value). A shared value is pickled once for all workers. A failure while the
  bytes are being sent is still PoolFatal.
- **Startup:** an OSError (no pipe or process to be had) is PoolFatal with a forced end of the started workers; any
  other exception is the program's own fault and the started workers end naturally (tested: worker 1 ends with
  code 0 when the second start raises a program error).
- **Known difference, stated:** at one worker nothing is pickled, so an unpicklable task works inline and fails at
  two. S2's equality tests run every method at both counts, which shows any such case.

## S1-R03 The startup race, the stop race and the lock

- **Ctrl+C inside a start:** each worker's start and registration run with Ctrl+C *noted, not acted on*
  (`_DeferredInterrupt`, main thread); on leaving, a noted Ctrl+C is raised and the forced end follows with the
  worker owned. The owner's stop wins over anything else that happened meanwhile. Tested with a real SIGINT raised
  in the parent before and after the start returns: worker 1 proved gone each time. The Windows gate still checks
  the real spawn.
- **A clean exit mistaken for a stop:** a worker now answers STOP with ('stopping',) and only then exits. The parent
  accepts exit code 0 only from a worker that has acknowledged (state "stopped"); an exit before the acknowledgement
  is PoolFatal ("before acknowledging its stop"), whatever the code. STOP is still sent only to an idle worker, so
  every reply has been read first. Tested with a worker that exits 0 on STOP without acknowledging.
- **The lock:** S1 shows only that `WorkersNotGone` reaches an outer context as itself and is not caught as an
  ordinary failure (a lock-like test). The real integration is S2's gate, as the recheck says: S2's review must show
  that neither the job's own lock nor an install's or copy's outer lock is released, no backup is made and no job is
  marked complete while a worker's exit is unproved, and that no PoolFatal handler erases the distinction. I will
  propose the smallest mechanism at that point; no lock redesign and no manual process ending.

## Results in the cloud

`test_research_work_pool`: 41 tests OK, three runs, no worker process left. The whole DEV suite: entry 667.

## The Windows gate (unchanged in purpose; the recheck's items added)

On a scratch copy of DEV under `D:\DELETE_ME\`, by the local runner, with the owner's word: the pool tests on
Windows; 40 MB both ways; a worker ended mid-message; a full pipe with a stop; a natural end with a large reply
outstanding; a partial start; Ctrl+C during the real spawn; progress during a long transfer; and the owner's own two
Ctrl+C presses in his window. Timings and pass lines only.

## How the process went (short)

Three narrow findings, all real; R02's point about pickling before sending was the one I had missed entirely.
