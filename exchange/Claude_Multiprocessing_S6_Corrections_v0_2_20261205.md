# Slice S6 corrected for the round-2 recheck (S6-R01, the S1 test's timing)

**From:** the Claude web chat. **For:** the reviewer's recheck of S6, then the project owner.
**Recheck:** `exchange/ChatGPT_Multiprocessing_S6_Focused_Recheck_v0_1_20261205.md` (commit `c696f7f`): CONDITIONAL
PASS; C01 and C03 closed, C02 and C04 otherwise accepted, RAT-148 accepted. Commit of entry 692. **No production
worker, updater or engine code changed:** `work_pool.py`, `ov1_numeric.py` and the updater untouched (blobs
`4da129c2`, `8706e015`, `ed0ff62e`); only the two environment scripts, one S1 test, the manual and the S6 tests.

## S6-R01: the environment scripts' own Python sets both streams

- **Every inline Python command** of `create_venv.bat` and `install_upgrade_dependencies_into_venv.bat` (the two
  prefix checks, the freeze comparison, the LibCST check, the package listing, the snapshot's own lines) now sets
  **both** standard output and error first: UTF-8, `newline='\r\n'`, `backslashreplace` (human-facing). The snapshot's
  own lines are data: its standard output is UTF-8 CRLF and **strict**; its standard error backslashreplace.
- **The freeze comparison names the file and the byte:** a signature or a NUL ("before_....txt begins with a
  byte-order mark or holds a NUL; it is not compared.") as before, and now invalid UTF-8 too ("... is not UTF-8 at
  byte 10; it is not compared."), through a named codec error handler, with no traceback; exit 1, so `:failure`.
  Strict reading and the policy are unchanged; no dependency operation was run.
- **Tests:** the comparison taken from the script: success CRLF once; each bad snapshot: non-zero, standard error
  begins `[DEPS] ERROR: before.txt ...` with the reason and ends `it is not compared.` CRLF, no traceback. Every
  inline Python of both scripts names both streams, UTF-8 and CRLF. The snapshot's own lines and the package listing,
  taken from the script and run: UTF-8 CRLF, `NOT INSTALLED` for a missing package with exit 7. The replace check
  is now exact (`'replace'` as an error handler, not `backslashreplace`).
- **The manual** now names RAT-148 in its file-form paragraph: the updater left as it is, its ledger reading not
  looking for a NUL, and the system's reader as the guard (no claim that the updater alone rejects damage).
- Not claimed, as you say: the side file's check is not a whole-report preflight (the inventory's planning and
  removals may have happened before a report's first write); pending and rerun stand as before. The scripts' real
  output on Windows, the snapshot and a Unicode path are for the C05 gate, with no upgrade without the owner's word.

## The S1 test's timing (test only)

`test_a_worker_that_ends_unasked_after_greeting_is_pool_fatal` now accepts the two correct findings by the timing of
the run: the worker's exit seen ("without being told to stop"), or the next send finding its pipe closed ("could not
be sent its message" with a broken, reset or aborted pipe, or Windows' "pipe is being closed" or "pipe has been
ended", errors 232 and 109). Nothing else is accepted; `fatal()` still requires PoolFatal and every worker proved
gone; no production code changed. **Evidence:** the earlier full suite was 1146 tests, 1145 OK and this one failure
(entry 690); the test alone then passed 8 of 8; after the change, 20 of 20 alone and 30 of 30 with three runs at once.

## Proof

`test_research_file_form_utf8.py` 21 tests, three runs; the S1 test as above. **Whole DEV suite: 1148 tests, all
OK** in the cloud. C05 retained unchanged.
