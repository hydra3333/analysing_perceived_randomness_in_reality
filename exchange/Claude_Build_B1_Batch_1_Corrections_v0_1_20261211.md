# Build B1, batch 1: the corrections, for the reviewer's focused recheck (v0.1)

11 December 2026, 09:10. By the Claude web chat, on Opus 5.5. The owner (08:35), after RAT-164: "when
finished with this diversion lets return to where we were at and proceed", which ended his pause of 08:16. His
overnight GO (entries 995, 997) covers writing and committing code only: nothing was run on his PC, no lottery
website was contacted, nothing was installed.

What is corrected: the reviewer's review of batch 1 (its commit `2811897a`,
`exchange/ChatGPT_Build_B1_Batch_1_Review_20261211.md`): B1-B01 to B1-B06, the assertions of its section 3, and S4
item 3 as agreed in its section 4. One commit: `6afdd6e1`. Before it, main was `81012e05` (RAT-164).

## 1. What changed, finding by finding

| Finding | What the code now does | Tests |
|---|---|---|
| **B1-B01** S5, absence | `method_status.bytes_if_there` and `is_there` use `os.lstat` and a direct read: only `FileNotFoundError` is absence; a path that is not an ordinary file, or that cannot be reached, is a refusal before anything is changed (retire and reinstate alike). `next_draw` uses `is_there` for the results files. `read_retirement` parses the bytes it read (`method_flags.flag_of_bytes`, split out of `read_flag`, whose behaviour is unchanged). | a mocked `PermissionError` on the retirement file (retire and reinstate) and on a results file; a folder where the file should be |
| **B1-B01** S5, whole family | `methods_named` uses the refused list `find_variants` returns: a named method, or any member of a named family, that fails its checks refuses the command, naming it and why. A broken variant outside the request is no gate. A methods folder that cannot be read is a refusal. | a family with one valid and one broken member, refused for retire and reinstate; the valid member named alone still works |
| **B1-B02** S5, reason | For a valid file, its `reason` is kept exactly: present (even empty) stays as it is, absent stays absent. The reason typed now is for a new or garbled file only. | a valid file with no reason and with an empty reason |
| **B1-B03** S4, recovery | Only a scored draw's workbook, by its exact name (`ranking_reports.workbook_name`), is evidence of a draw; any other file under the rankings folder is not counted and cannot break the run. `read_inventory` reads with `os.lstat` and a direct read: only `FileNotFoundError` is "none"; a readable file that is not an inventory, or whose fields are not of their plain kinds (`made_from` a map, the draw lists whole numbers, `results` `[size, sha256]`, and so on), is read as lost (the agreed fallback, with the warning); a path that is not an ordinary file, or a file that cannot be reached, raises `OSError`: that game's reports are not made (today's per-game line, "THE REPORTS WERE NOT MADE"), and the inventory is left as it is. The notes begin `WARNING W4:`; their wording is corrected (status-file evidence alone no longer claims ranking reports on disk; the workbook clause follows the workbook format as set; "is"/"are" corrected). | an unrelated `notes.xlsx`, a file in a folder of the owner's own, an Excel lock file; `made_from` null; a mocked unreachable inventory and a folder in its place; status-file-only evidence |
| **S4 item 3** status file | `ReportWriter.read_times` reads `made_times.csv` once, before anything is written (now called at the start of `make_reports`): missing, or with text or rows that cannot be read, is not refused; its readable rows are kept and, if any could not be read, the file is written afresh at once (nothing is ever added to text that was not read). At the end, `tidy_times` lists each report file the lost record no longer dates with the time `unknown`, each current or not as the run found it, and the run warns `WARNING W4:`. A game's first run (no status file, nothing kept) is not a loss and says nothing. A path that is not an ordinary file, or a file that cannot be reached, is an `OSError` before anything is written. Valid CRLF UTF-8 as RAT-142 requires. | unreadable (a NUL) and missing, each with kept files; a first run; the RAT-142 test for this one derived file changed to assert the regeneration (the refusal tests of every other file are unchanged) |
| **B1-B04** S2, read first | `Store.condition` reads both files' bytes when it examines them (`read_file`: an `OSError` is a true stop, before anything is fetched), and passes the ledger's bytes on (`Condition.ledger_raw`). The accepted pair is one check from bytes already read (`Store.verify_pair`): `accepted_last_line`, then the engine reader's own `check_results_bytes` (ASCII, plain draw numbers), then `from_csv_bytes` and `validate_series`. A file that is not ASCII is therefore repair row 4 (or a credible-file comparison), never an unhandled `UnicodeDecodeError`. The repair decides from the bytes read whether the ledger is continued, and forms the ledger line, before it writes anything. A held file whose draws all agree but which is not in the standard form is kept as an earlier accepted file and replaced by the standard bytes; a held file already in the standard form with nothing new is left as it is. | a missing results file beside a ledger that cannot be read (mocked): stop, nothing fetched or written; a held file with a leading zero that agrees: replaced, kept, both programs accept the pair |
| **B1-B05** S2, own files | `Store.own_files`: only an ordinary file whose whole name has the updater's form (`<results file or ledger>.part-<digits>`; `<GAME>_master_draws_<n>-<n>_as_at_<yyyymmdd_hhmmss>Z.csv`; the grab's, with `none` allowed) is the updater's own; anything else is left alone. The ledger's own half-written files are tidied too. `tidy_older`: a folder that cannot be listed, or a file that cannot be removed, is said and left, and never fails the accepted update (nor the new download's tidy). The checks before the fetch stay strict; `signs_of_earlier_history` keeps its broad evidence and is not authority to delete. | names that only begin like the updater's (`.part-notes`, `_grab_draws_my_notes.csv`, `_master_draws_notes.csv`), a folder with a backup's name, a ledger leftover, a leftover that cannot be removed (mocked): the update stands |
| **B1-B06** S2, truthful words | The ordinary update's overlap conflict uses `conflict_words` (held and fetched values, not proof, nothing replaced, the download kept, the three choices), as the repair's does; still `VerifyFail`, exit 1. The repair records `backup_sha256` when it keeps the held file. Every ledger value goes through `ledger_text` (one line; a character beyond ASCII escaped, for example `\xe9`), and what was found names paths from the tree; the line is formed before the results file is replaced. W1 row 4 says "no credible earlier accepted results file was available (N kept, none of them readable as a valid series)" when files were kept but none was usable, and "as none was kept" otherwise. A missing ledger says it "starts again at version 1, and its earlier lines are not available". The stale words (`Store.state`, "Nothing is repaired for you") are corrected, and the module's header names the tidying as it now is. | the ordinary conflict's words; the repair's backup digest; a tree folder and a trace whose names are beyond ASCII: the ledger stays ASCII |

## 2. The assertions of the review's section 3, restored

- **(2)** another game's half-written file is untouched, and that game is not filled; the sign is named from the
  tree.
- **(6)** after the interruption, the old ledger is byte for byte as it was, and the old accepted file was kept
  first.
- **(9)** and **(12)** the new results file is in place (its exact bytes) before the reader, or the job, refuses
  it for the cut ledger line alone.
- **(11)** a job whose game lost its results and ledger, when the website STOPs the repair's fetch: exit 1, nothing
  more fetched (the other game is not asked for), the trace (the science identity) kept byte for byte, no results
  made up, the game not worked; then the ordinary repair, as before.

## 3. Choices made while correcting (each small; please confirm or correct)

1. **The updater's accepted pair now includes the engine reader's byte check** (`check_results_bytes`), so the two
   programs can never differ about a pair: a pair the updater accepted but the reader refused would now be
   repaired. The updater has always written the standard form, so no tree is expected to change because of it.
2. **An inventory or a status file that cannot be reached stops that game's reports** through today's per-game line
   and exit code for a game whose reports were not made; it is never rewritten.
3. **Excel's lock file (`~$...`) and a file being written (`.writing`) are not report files** when a lost status
   record is listed again; with the record whole, the status file lists what it did before.
4. **The warning W4 is written `WARNING W4: <game>: ...`** in the reports' lines. Saying every numbered warning again
   in the closing lines, in one form across the commands, is S1's and S3's (batch 2).
5. **A ledger that appears while a repair is creating one** is refused as the first fill refuses it (nothing added
   to it; the next run repairs).

## 4. Tests

Cloud workspace only (Linux, Python 3.13.18): the whole suite passed: 1301 tests, 7 skipped (1286 before; 15 new).
Module runs: method status 23 (1 skipped: the POSIX unreadable-file test, now also proved portably by the mocked
test); reporting recovery, file form and reporting job 84; updater 61 (2 skipped). Not run on Windows or Python
3.15.2: the local runner's, on the owner's GO. The mocked permission tests cover the pathlib behaviour of Python 3.14
and later on any system.

## 5. Still owed (unchanged by this commit)

The manual's words for the two commands, the repair, the reports' warnings and the ordinary conflict's new message
(S8 v0.5 section 5, with batch 2); S1, the rest of S3, S6 (batch 2); B2 after the CP-1 documents are reissued
(RAT-164, entry 1000).

## 6. For the reviewer

Please recheck these corrections against your findings, and only them; say whether batch 1 may stand. Nothing is
authorised on the owner's PC by this note.

END.
