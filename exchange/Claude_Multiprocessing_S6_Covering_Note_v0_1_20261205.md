# Slice S6: the UTF-8 file form for the project's text, and the manual

**From:** the Claude web chat. **For:** the reviewer's review of S6, then the project owner.
**Rules:** `doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md` (RAT-142), rules 1 to 12 and its sections 4 and 5; the
multiprocessing design (RAT-140) section 8's slice S6. Commit of entry 689. **`work_pool.py` untouched** (blob
`4da129c2`); `ov1_numeric.py` untouched (blob `8706e015`); **the updater untouched** (section 3: its master and
ledger are ASCII by definition and conform).

## The rule in code

`src/research/windows_text.py` (engine) is the one place:

- `text_bytes(text)`: ordinary project text as its file's bytes: CRLF (`windows_lines`), UTF-8, no signature.
- `text_of(data, where)`: a strict reader: refuses a leading signature (EF BB BF), a NUL and invalid UTF-8 itself
  (`TextRefused`, a `ValueError`), naming the file and the byte.
- `set_up_standard_streams()`: standard output and error in UTF-8, the line ending `'\r\n'` named outright, and
  `backslashreplace` for a character that cannot be encoded (human-facing streams only).
- `line_feeds_only(text)`: text that already holds carriage returns made line feeds only, before a CRLF stream.
- Its stale header (".jsonl never pass through here; LF") corrected.

## Every place the living code names an encoding, classed (section 4)

| Kept ASCII by definition (rule 5) | Moved to UTF-8, read strictly (rule 6) |
|---|---|
| the results master and ledger: `reader.py` (header now compared as bytes; the first field of a bad line shown as its bytes; no `errors='replace'` left), `scoring.py`, `workbook.py`'s result line; the updater | report files and the side file of making times: `printouts.report_bytes`, `ReportWriter` (append and tidy), now `text_bytes` and `text_of` |
| list records and the science identity (JSON with escapes): `variant_lists.py`, `inventory.py`'s list scan, `science_identity.py` | the report inventory (`inventory.read_inventory`) and the report settings (`report_settings.read_settings`; its digests hash the text as UTF-8, the same bytes for ASCII content) |
| fingerprinted texts: `code_identity.py`, `variant_folders.fingerprint`, `tree_parts.py` (UTF-8 hashing, unchanged) | the tree's settings (`settings.read_settings`), a backup's settings (`tree_tools`), method declarations (`variant_folders`, `install_tools`) |
| the OV-1 kernel's canonical table (`ov1_numeric.py`, untouched) | the small files beside a method (`method_flags`: read and write); the lock file (`tree_lock`: written and read as UTF-8; a tree's path is never in it) |
| `compare_science_with_backup.py`'s reads of results and lists | `compare_science_with_backup.py`: its two `errors='replace'` decodes are strict now. A small file that is not project text is named as a difference ("not project text: ..."), never compared as replaced text; a job log that is not project text refuses the comparison |

- **A retirement's reason** may now be printable text in any language (`method_flags.write_retired`,
  `Retire.bat`): it was refused unless ASCII, which rule 6 lifts for ordinary text. It reaches the science identity
  only as a JSON escape, so no file that is ASCII by definition changes. Two tests that refused a reason with an
  accented letter (`test_research_records`, `test_research_tree_moves`) now refuse a control character instead and
  accept the accent; a third expects the strict reader's words ("not UTF-8 at byte 1"). This is my reading of
  rule 6 for a reason the owner types; if you would keep reasons ASCII, it is two lines back.
- **No digest or fingerprint changes for unchanged content.** The canonical encoding is untouched; the settings'
  digests hash the same bytes for ASCII content; reports hold the same bytes (the S2 and S5 equality tests pass).
  The engine's fingerprint changes (windows_text, reader, settings, tree_lock, method_flags, variant_folders) and
  rides the design's one rebuild; the reporting part's too.

## Entry points, pipes and launchers (rules 8 to 10)

- `src/research_command.py`, `deploy/dev_command.py` and `deploy/compare_science_with_backup.py` set both streams
  first thing in their `__main__` block. Python's own traceback, printed after that, is CRLF once (tested).
- **No text pipe exists between project programs:** a destination's job started by an install or a copy writes to
  the same console (it is not piped), and the workers' pipes are binary. So rule 9 has nothing to frame; the job's
  tracebacks are said as Python makes them (line feeds only).
- **The eleven launchers of the project's programs** print only fixed ASCII refusals naming files beside the
  launcher ("ENVIRONMENT.ini is missing beside this launcher", ".venv\Scripts\python.exe beside this launcher",
  "src\research_command.py beside this launcher"): no path or variable is echoed. They are root files in the
  launchers' fingerprint: installing only. **Left as they are, for your eye:** the four environment scripts
  (`create_venv.bat`, `install_upgrade_dependencies_into_venv.bat`, `activate_venv.bat`, `deactivate_venv.bat`)
  still echo the venv's and Python's paths in their progress lines. They are setup scripts the owner runs by hand,
  not launchers of the project's programs, and the paths they print are what he needs to see; rule 10 names "a
  launcher". I would leave them; say if you read rule 10 otherwise.

## The checker (`deploy/file_form.py`)

- A leading signature is a fault ("begins with the UTF-8 signature ..."), and `to_form` refuses to convert such a
  file; invalid UTF-8 and a NUL were already faults. Its one-line rule now says "UTF-8 without a signature and ends
  its lines CRLF".
- `text_without_a_named_encoding(source)`: `open()`, `io.open()`, `os.fdopen()` and a path's `.open()` in a text
  mode, reading or writing, without `encoding=`; `.read_text()` and `.write_text()` without it; a temporary file in
  a text mode without it. Nothing more elaborate.
- **Run over the living tree** (`src`, `deploy`, `tests`, `method_template` and DEV's root files, 475 files): every
  file conforms. A test asserts that `src` and `deploy` hold no text read or written without an encoding and no
  write without a line ending; the existing test that checks every file two jobs write now also checks for a
  signature.

## The manual (edition 3's candidate words, for ratification)

`a_p_r_i_r_DEV/OPERATIONS_MANUAL.md`, marked in its status paragraph as a candidate until your pass and the owner's
ratification: section 0's process rule as amended (RAT-141); section 1's exit codes; section 2's note that with
workers the `seconds:` line's parts are not elapsed times; **section 8, "Worker processes"** (the setting, Task
Manager, progress, the time lines and the job log's keys, a worker's failure (3), Ctrl+C (4), a worker not proved
ended (5) and how the lock is then removed); section 9's new messages and the exit-code table with 3, 4 and 5 for
both commands; section 10's file form; Appendix B's `Run_Reports.bat`.

**Other documents:** `doc/CODING_PRACTICES_v0_1.md` does not say "ASCII", so it needs no change. The handovers'
"CRLF and ASCII" (H-1 v38 section 9; the blurbs) are corrected at their next refresh. Nothing in `doc/` changes now.

## Proof in the cloud

`tests/test_research_file_form_utf8.py` (13 tests): the strict reader and each reader of ordinary text (report
settings, method flags, tree settings, inventory) refuse a signature, a NUL and invalid UTF-8 with the file and the
byte; non-ASCII text through the report writer and its side file (exact UTF-8 bytes, CRLF once, no signature),
a retirement reason, the report settings, a tree and its lock at a path with non-ASCII characters; a record with a
non-ASCII value keeps its canonical bytes, escaped, and its line is ASCII; the checker's signature fault, its
refusal to convert, its search, and the living code clean; a program's redirected output and its traceback UTF-8 and
CRLF once, a lone surrogate escaped, an entry point's own output CRLF; every launcher's echo lines free of any
variable. The file-form tests and every other test pass. **Whole DEV suite: 1137 tests OK** in the cloud.

## For C05 on Windows (section 5 of the amendment; not runnable in the cloud)

Through the real launchers in a scratch tree: standard output and error redirected by CMD (`>` and `2>`) compared
as bytes, launcher lines included; a tree whose path holds a non-ASCII character, with each launcher refusal (no
settings file, no environment, no program) and a successful run; the console checked by eye; the visible escape.

## Next

The reviewer's review of S6. Then the C05 proof stage and the Windows timings (a local-runner task, on the owner's
GO), then one rebuild a tree: DEV, a trial install into QA, PROD, each on his word.
