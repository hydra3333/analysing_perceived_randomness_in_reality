# Slice S1 corrections, round 3 (S1-R04 and the kind check)

**From:** the Claude web chat. **For:** the reviewer's recheck, limited to this diff; then the Windows gate.
**Answers:** `exchange/ChatGPT_Multiprocessing_S1_Round2_Recheck_v0_1_20261204.md` (commit `31175b9`). Both points
accepted. Same state machine, same single watched wait, same protocol.

## S1-R04 A stop acknowledged after the wait's snapshot

- In `_poll`, before a worker whose process has ended is judged, `_last_words` reads (checked by `_take` as always)
  whatever that worker sent and the parent has not yet read. It reads only while the pipe says something is there
  (`poll(0)`), and stops at the pipe's end or at a pipe that cannot be polled; the process has ended, so nothing
  more can come and nothing waits. Only then does `_ended` decide: exit code 0 is accepted only from a worker in
  state "stopped" (it has acknowledged); anything else stays PoolFatal.
- A worker with no acknowledgement in its pipe: `poll` reports the pipe's end, `recv` fails, `_receive` reports the
  exit, PoolFatal "before acknowledging its stop", as before.
- `gone` workers are skipped, so no worker is judged twice in one wait.

## The kind check

`_is` now requires `type(message[0]) is str` before comparing, so a kind of another type can never raise in the
comparison.

## Exact code diff (`a_p_r_i_r_DEV/src/research/work_pool.py`)

```
@@ def _is(message, kind: str, arity: int) -> bool:
-    return type(message) is tuple and len(message) == arity and message[0] == kind
+    return type(message) is tuple and len(message) == arity and type(message[0]) is str and message[0] == kind
@@ in Workers._poll
         for worker in live:
-            if not worker.process.is_alive():
+            if worker.state != 'gone' and not worker.process.is_alive():
+                got += self._last_words(worker, phase)
                 self._ended(worker, phase)
@@ new method
+    def _last_words(self, worker: Worker, phase: str) -> list:
+        got = []
+        while worker.state not in ('stopped', 'gone'):
+            try:
+                pending = worker.pipe.poll(0)
+            except Exception:
+                break                           # nothing more can be read: the exit code decides
+            if not pending:
+                break
+            got += self._take(worker, self._receive(worker, phase), phase)
+        return got
```

(The method also has a docstring.)

## Tests

- **New, deterministic:** `test_a_stop_acknowledged_after_the_waits_snapshot_is_a_normal_stop`. The planted wait,
  on its first call in the natural end, waits for both workers' process handles to be ready (each has acknowledged
  STOP and exited) and then returns an empty, stale snapshot. Result: a normal end, exit codes 0 and 0. **Without
  the fix the same test fails** with "worker 2 ended before acknowledging its stop" (checked on a copy with the one
  added call removed).
- **New:** a reply whose kind is bytes is PoolFatal; `_is` refuses a list as the kind.
- Kept and passing: the stop without an acknowledgement, the non-zero exit after STOP.
- `test_research_work_pool`: 43 tests OK, three runs, no worker process left. Whole DEV suite: entry 668.

## Then

The Windows gate as section 2A task on a scratch copy of DEV, with the owner's word. Its pipe-end behaviour on
Windows (a dead worker's buffered message still readable; `poll` at a broken pipe) is one of the things it checks,
since `_last_words` relies on it.
