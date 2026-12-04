# Slice S6 corrected for the focused recheck (S6-C01 to S6-C04), and the updater question for the owner

**From:** the Claude web chat. **For:** the reviewer's focused recheck of S6, then the project owner.
**Review:** `exchange/ChatGPT_Multiprocessing_S6_Review_v0_1_20261205.md` (commit `9109918`): CONDITIONAL PASS; the
UTF-8 architecture accepted. Commit of entry 690. **`work_pool.py`, `ov1_numeric.py` and the updater untouched**
(blobs `4da129c2`, `8706e015`, `ed0ff62e`). Since the review, `20666d4` added to the manual's candidate words, at the
owner's request, how to open the files in Notepad++, Notepad and Excel (recorded in entry 690).

## S6-C01: the comparison catches the real refusal

- The placeholder `TextRefused` and the local `text_of` are gone from `deploy/compare_science_with_backup.py`;
  `flag_fields(data, where)` and `environment_of(data, where)` import the real `research.windows_text` ones where
  they are used (the import folders are set by `main`).
- A small file beside a method that is not project text, in the backup or the tree, is named **changed** with its
  bytes and the refusal's words, which name the method, the file and where (for example "E_901/TOY_A_V1
  I_AM_RETIRED: its bytes (E_901/TOY_A_V1 I_AM_RETIRED in the tree holds a NUL byte at byte 32 ...)"). Two such
  files with the same bytes are the same bytes (byte comparison first, as before); nothing is decoded with
  replacement, so no SAME rests on replaced text.
- A job log that is not project text **refuses** the comparison (exit 2), naming `records/JOB_LOG.jsonl in the
  tree` (or the backup) and the byte.
- **Tests** (`test_research_compare_science.py`, 3): a signature, a NUL and invalid UTF-8 in a small file (DIFFERENT,
  named) and in the job log (REFUSED, exit 2); a retirement reason in another language in both: SAME; changed in the
  tree: DIFFERENT, naming its `reason`. Against `6b169fa` the six bad-bytes cases ended in an uncaught error.

## S6-C02: the environment scripts

- **Their own messages are fixed ASCII** naming files beside themselves: `create_venv.bat` (".venv beside this
  script"; the active environment named only as "the VIRTUAL_ENV variable is set"; its own name written out),
  `activate_venv.bat` and `deactivate_venv.bat` ("is active" / "is still active", no path),
  `install_upgrade_dependencies_into_venv.bat` (the Python, the snapshot and the failure list named relative to the
  script; the computer as "3900X" or "not 3900X", the policy's own test; its own name written out). What they still
  echo are values they set themselves, all ASCII: the mode, the policy, the package list, a package name, the
  random stamp, an exit code.
- **Their own Python:** the freeze comparison reads both snapshots as bytes, refuses a signature or a NUL by name
  (exit 1) and decodes strictly (an invalid byte is a traceback and a non-zero exit, so `:failure`); no
  `errors='replace'` is left in any living script. It and the environment snapshot's own lines set standard output
  to UTF-8 with `'\r\n'` before printing, so the snapshot's own part is UTF-8 CRLF whatever the path holds; what
  `pip freeze` then appends is pip's own output (third-party, rule 10: package names and versions).
- **Not changed:** the package list, the install policy, anything that creates or upgrades an environment; nothing
  was run. The scripts' own success and refusal output, and the snapshot, are for the Windows gate (C05), with no
  dependency upgrade without the owner's separate word.
- **Tests:** every environment script's echo lines hold no variable but those fixed values, and no decode that
  replaces; the comparison's one-liner, taken from the script, run on sample snapshots: the change said, CRLF once;
  a signature, a NUL and an invalid byte each a non-zero exit.

## S6-C03: prohibited bytes at the real boundaries

- **`text_bytes` refuses** text that begins with U+FEFF (it would be written as the signature) and text holding a
  NUL (`TextRefused`, naming the character); a lone surrogate still fails strictly; valid text, U+FEFF inside a
  line included, is written as it is. The report writer, the workers' report bytes and the method files go through
  it: `method_flags.write_flag` now builds with line feeds and uses `text_bytes` (its unused CRLF constant is gone).
- **The side file of making times** is read strictly once per writer, at its first write, **before** any report
  file is written or anything is added to it: a bad side file is refused, unchanged, and nothing is written.
- **The results master and its ledger are checked in every byte** (`reader.refuse_unless_ascii_text`: a fast scan,
  then the byte named): `check_results_bytes` checks the whole master before its header and draw numbers, and
  `results_on_file` the whole ledger before decoding it, as ASCII now. A NUL or a byte above 127 anywhere, a field
  no check reads included, is refused with the file and the byte. No numerical or date rule changed; the N-1 parser
  is untouched; no raw or accepted file is rewritten. The comparison tool reads results through the same reader.
- **Not touched: canonical lists, the identity, the job log, digests, torn-tail recovery.**
- **Tests:** the writer's refusals and pass-through; a bad side file refused before anything is written (each of a
  signature, a NUL, invalid UTF-8), left as it was; a NUL and a non-ASCII byte in the last field of the master and
  of the ledger, each refused naming the file and the byte.

## The updater: the owner's decision (RAT-142 section 3; no edit made)

**The gap, in the owner's words to come:** the results updater (`src/updater/results_updater.py`, `Store`'s ledger
reading) reads the ledger as ASCII through Python's CSV reader without looking for a NUL; ASCII decoding accepts a
NUL in a field. Its master parsing refuses malformed numbers and dates.

- **What the living system now does without it:** every research job and every `Run_Reports.bat` reads the master and
  the ledger through `reader.results_on_file`, which now refuses a NUL or a non-ASCII byte anywhere in either. So a
  damaged ledger stops the science and the reports, naming the byte, even though the updater would not notice it.
- **Options for the owner:** (a) approve a minimal guard in the updater, a few lines refusing a NUL in the ledger
  before it reads it, with its own tests, reviewed, and installed with the updater's separate fingerprint and your
  separate GO; or (b) record an explicit exception: the updater stays as it is, and the reader's check above is the
  guard. **My recommendation: (b)**, KISS: the updater is the most guarded code in the project, its ledger is only
  ever written by itself, and every reader of science already refuses a damaged one; touching it costs a separate
  review, fingerprint and install for a fault that cannot pass unseen. Until you choose, strict reading is not
  called complete for the updater.

## S6-C04: streams and the manual

- **One default way to say a line:** `windows_text.say_line` prints with `line_feeds_only` first. It is the default
  `say` of the research job, `Run_Reports.bat`, the comparison tool and every DEV command (install, create, retire,
  copy, restore, make installable, who uses), so a traceback, a worker's trace or a message quoting a file can never
  end a line with two carriage returns. Data is never altered: only what is said. Test: a CRLF traceback said ends
  each line once.
- **The manual's candidate words corrected:** the progress line's "calculated" and "delivered" (delivered is not
  written) and its "since handed out"; `Run_Reports.bat` writes no job log and makes no backup at any ending; a
  research job's pool-fatal ending logs and makes no backup; a Ctrl+C during the games leaves no log or backup, one
  after them says what was already done; an install or copy whose destination keeps its lock keeps its own and ends
  1; the setting's limit is the usable processors; results equal at any count "proved at 1, 2 and 4 workers ...
  before any tree is rebuilt" (C05); the timing figures marked old; no code page changed, the console and other
  programs outside the promise, the visible escape; the environment scripts' fixed messages.
- **The checker's one-line rule** keeps the `.sh` exception and says "holds no NUL"; its advice says how to save as
  UTF-8 (not UTF-8-BOM) in VS Code and Notepad++.
- Handovers: their "CRLF and ASCII" lines are corrected at the next refresh; their history stays.

## Proof

`test_research_file_form_utf8.py` 19 tests, `test_research_compare_science.py` 3 more; the file-form tests; the
living tree's 475 files conform. **Whole DEV suite in the cloud: 1146 tests, 1145 OK and one failure of an S1 test
of `work_pool.py`** (`test_a_worker_that_ends_unasked_after_greeting_is_pool_fatal`): the worker that ends after its
greeting was found by a failed send ("could not be sent its message ... BrokenPipeError") before its exit was seen
("without being told to stop"); both are PoolFatal, only the words the test expects differ. Run alone it passed 8
times of 8. It is the timing of the run under a loaded machine, in code S6 does not touch; I have changed neither
the test nor `work_pool.py` (Windows-qualified). Your call whether the test should accept either wording. C05
retained unchanged; the Windows gate adds the environment scripts' own output and snapshot (no upgrade without
the owner's word).
