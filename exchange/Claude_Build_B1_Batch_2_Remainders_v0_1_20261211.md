# Build B1, batch 2: the remainders B2-B04-R1, B2-B06-R1, B2-B08-R1, for the reviewer (v0.1)

11 December 2026. By the Claude web chat, on Opus 5.5. In answer to
`exchange/ChatGPT_B1_Batch_2_Corrections_Focused_Recheck_20261211.md`. Code and documents only; nothing run on the
owner's PC. (This note is for the new reviewer chat as much as for the old: the earlier notes are
`exchange/Claude_Build_B1_Batch_2_Note_v0_1_20261211.md` and
`exchange/Claude_Build_B1_Batch_2_Corrections_v0_1_20261211.md`.)

## 1. The commits

| Commit | Remainder | What changed |
|---|---|---|
| `23de16b7` | B2-B04-R1 | `whole_tree_rebuild` reads the engine's marker strictly, then returns "nothing global" at once when the marker matches and `--rebuild-all` is not given, before listing any folder: an ordinary job looks only at its own games, and a folder of the other game that cannot be read is that game's business. When something global may be owed it lists both games' method folders and asks whether either game's `ov1` folder is there (`is_there`: `lstat`, any fault but "not there" refuses the job): with no marker, OV-1 files alone are stored work, so the whole tree is invalidated rather than blessed under a new marker. The marker is still written only after any deletion. |
| `23de16b7` | B2-B06-R1 | A blocked second series appends to `job.failed` (the job is not clean; the series, the cohort and the exit codes are unchanged). The W2 branch for an unusable list no longer requires "not changed outside a job", so a list both changed and unusable gets one W2 (the changed-list branch warns only for a usable list). The first-run downgrade applies only when the inventory is **missing** (`report_job.RECORD_MISSING`) as well as nothing earlier found; an unreadable inventory stays W4. `Run_Reports.bat`'s incomplete line is `WARNING W5: <GAME>: INCOMPLETE: ...` and is said again before its END line. The job's last line when not clean: `The job finished, but not cleanly: work is owed (W5: the results updater, a method, the second OV-1 series or the backup did not finish). See the warnings above.` The job log's own words are unchanged. |
| `71495424` | B2-B08-R1 | The manual (edition 4): the job's order as a numbered list (start and lock; look; the whole tree's deletion if owed; then each game: fetch, reconcile, forecast, score, OV-1, reports; log, backup, lock released); the settings rule's exception (your own settings put back from your own backup by hand); calculation times versus a line's `time`; `AUDIT_SPLIT` "none negative"; the first install commits the INFRA flag; the W1 lines as the updater and the job print them, and that a ledger begun afresh loses the earlier ledger's history and that a repair cannot assure the file equals the lost one; an interrupted first fill needs nothing deleted; DEV's data from a PROD backup by a data-only copy (stage B2); `create_venv.bat`'s exit codes 0, 2, 3, 5 to 9 and what is left behind; the W5 lines. |

**Tests:** `test_research_look_first` (one new: the other game's method folder unreadable under a matching marker,
the job runs; marker and method folders removed with OV-1 left, the whole tree is rebuilt); `test_research_ov1_series`
(the blocked series is W5 and in the job log's `failed`); two tests of the job's last line updated. The affected
modules pass (211 tests); no whole cloud run (your direction). TASK_T049 r2 is pinned to `71495424`: 503 files, 1268
tests, one POSIX-only skip expected.

## 2. One point not taken as written

**The `.jsonl` line ending.** B2-B08-R1 asked the manual to note an LF exception for the `.jsonl` lists. That exception
belonged to `FILE_FORM_STANDARD_v0_2.md`; the UTF-8 amendment that replaced it (RAT-142,
`doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md` section 2: "CRLF for every project text file, `.jsonl` included")
ended it, and the code writes CRLF (`research/variant_lists.record_bytes`). The manual now says the `.jsonl` lists
and the job log are CRLF and that RAT-142 replaced the earlier exception. Please confirm.

## 3. For the reviewer

Please make your focused confirmation of these three remainders. On your pass, batch 2 is closed and TASK_T049 r2
goes to the owner for his GO.

END.
