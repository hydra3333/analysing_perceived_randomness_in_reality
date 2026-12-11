# Build B1, batch 2: the corrections B2-B01 to B2-B08, for the reviewer (v0.1)

11 December 2026. By the Claude web chat, on Opus 5.5. In answer to
`exchange/ChatGPT_Build_B1_Batch_2_Review_20261211.md` (CONDITIONAL PASS). Code and documents only: nothing was run
on the owner's PC, no lottery website was contacted, nothing was installed. ("B2-Bnn" here is your numbering: batch
2's findings, not build stage B2.)

## 1. The commits

| Commit | Findings | What changed | Tests |
|---|---|---|---|
| `a716f6f4` | B2-B01 | `research_command.run_command` takes the tree's lock first (`tree_lock`, one key) and holds it while it checks the installed software, the environment and the definitions and runs the command; each command's program is given the key and works under it (`HeldLock`, the existing mechanism); a research job given `--under-lock` borrows that lock and never takes another; `EXIT_LOCK_KEPT` keeps the lock even if no mark was written. Direct entry points (`run_reports`, `method_status.main`, `backup_alone`, `update_alone`, `research_job.run`) keep taking their own lock when given no key. Workers, the pool and the lock's ending rules are untouched. | two in `test_research_command_start`: the check runs while the command's own lock is held and the command gets that key; a lock held by another is refused before any check and left alone; `--under-lock` borrows and leaves the lock; exit 5 keeps an unmarked lock |
| `90e4123a` | B2-B02, B2-B03, B2-B07 | **The list is exact:** an installed package not on the list is a difference (`installed, not on the list`), in `package_list` and in the installer's own copy alike; the one allowance is `pip` (Python's venv installs only pip; setuptools and wheel are no longer allowed); the remedy named is to make `.venv` again (the installer never uninstalls); a `pip freeze` that fails or lists nothing is a failure. **The installed record:** an `OSError` while computing the software's fingerprints is the same STOP, naming the path; `ENVIRONMENT.example.ini` joins `tree_parts.ROOT_FILES` (shipped and approved; never `ENVIRONMENT.ini`). **Settings:** reading `ENVIRONMENT.ini` refuses plainly on any `OSError` (no `is_file` first); `backup_root` and `transfer_root` refuse an existing file and a network place (`\\` or `//`); a missing folder is still allowed (the first backup makes it). | `test_research_environment_scripts` (extra package and pip allowance, both copies), `test_research_command_start` (the extra-package warning and its remedy), `test_research_installed_record` (unreadable software; the root file), `test_research_identity` (a file, a network place, an unreadable settings file) |
| `46764186` | B2-B04, B2-B05 | **Deletion scope:** before a whole-tree deletion every file and folder under each game's `variants` and `ov1` is read (`look_first.unreachable_under`: the ordinary walk and the existing strict read), methods not in the tree and both series included; the engine's marker is read strictly first, and a folder of method results that cannot be listed refuses the job (`whole_tree_rebuild` no longer uses `glob`/`is_dir`). **The record:** used only if each method's `counted_from` and `retired_from` are whole numbers or null and its list identities `[size, SHA-256]` or null (`look_first.usable`); otherwise "its last record cannot be used", and the ordinary readers decide; a list the record held as null that is there now is a change (W2). **Flags:** a start file whose fingerprint is missing or not 64 hexadecimal characters is unreadable (written afresh, W3), a valid other fingerprint an ordinary new version; `settle_retired` reads the file strictly, refuses either game's draw that is not a whole number (nothing written; the method passed over, W3, its work kept, the remedy named), and adds no reason. | `test_research_look_first` (a foreign list and the marker unreachable; a record of another form; a list appeared since; a garbled start and retirement, no reason added); `test_research_records` (fingerprints made 64 hex; a short one is unreadable; no reason added) |
| `522ced13` | B2-B06 | The job says the reports' notes (`say_report_notes`): a `WARNING Wn:` note as its own warning (`Job.warn`, said at once and again at the end), any other as information, after a successful run and after `ReportsIncomplete` alike (whose counts are now added). Every job warning numbered by S8's kinds: W2 a list that could not be used (not a new version), W3 the start files, W5 the updater not finished, a forecast failed, the syncing cut short, the second OV-1 series stopped early, the reports not made, the backup not made, a method folder failing its checks. `Run_Reports.bat` says its numbered warnings again before its END line. The updater's END line by itself has the local time. `reported_before` is the inventory **or** a ranking report on disk, before this run writes. | `test_research_reporting_recovery` (a job says W4 and says it again; `Run_Reports` says it again before its END); `test_research_updater` (the END line's time) |
| `cacfa4fd` | B2-B08, under RAT-165 | The concise manual, edition 4 (section 3 below); edition 3's Appendix D moved unchanged to `exchange/Research_Ideas_And_Origins_From_Manual_Edition_3.md`. | none (documentation) |

**Testing (entry 1004):** each commit's affected modules while coding; the whole cloud suite twice, because B2-B06
touches every job's output: the first run found 17 failures (old warning stubs, short invented fingerprints, and the
first-run W4 below), all put right; then **1267 tests, OK, 7 skipped** at `522ced13` (Linux, Python 3.13.18). The
manual commit ran the modules that read it. TASK_T049 is repinned (r1) to `cacfa4fd`: 503 files, 1267 tests, one
skip expected on Windows.

## 2. Choices made (each small; please confirm or correct)

1. **A first run is no loss (B2-B06).** With the job now saying the reports' notes, a game's first job said
   "W4 ... no earlier reports were found". The job says that one note as information when the game had no stored
   work before the job (`Findings.earlier_work`: its record, or any method's list, read by the look). Otherwise it
   is W4, as S8 lists it. `Run_Reports.bat` keeps saying it as W4 (it cannot run on a game with no science).
2. **W5 numbering without changing exit codes.** "The second OV-1 series stops early" and "its last lines may not be
   on the disk yet" are numbered W5, as work owed; what decides clean or not is unchanged (your direction: preserve
   existing exits). A stopped series follows from a method lacking work, which is already not clean when that work
   failed; if you read S8 as requiring every W5 to make the run not clean, say so and I will make it so.
3. **"Stored results ... are left alone: this tree has no software for it"** is now information, not a warning: it
   is ordinary (a method not installed), not an abnormal repair or a change found.
4. **The pip allowance is pip alone.** If an environment built by the scripts ever brings in another bootstrap
   package, VERIFY will say so and it will be named and pinned then.
5. **B2-B03's release identity** (the installed record's `release.zip_sha256` after RAT-164) is left for the CP1
   reissue before B2, as you said: no code writes a live record yet.

## 3. The manual (B2-B08 under RAT-165)

Edition 4 replaces edition 3 whole; edition 3 is in Git. **Draft for your review.** Sections: 1 the system in brief;
2 after each draw; 3 reading the results; 4 methods; 5 settings, Python and worker processes; 6 changing the
software and **the proof that a change moved no science** (6.3, whole: the order, every pass criterion, the five
allowed differences with COMPUTED_IN now naming the PC, the outcomes); 7 backups; 8 **Ctrl+C, a lock kept, the
overheating rule and removing a left lock** (whole); 9 messages, the start of every command, W1 to W6 (W5 included),
the message table, exit codes, and **when the results updater stops** (9.4, whole and rewritten for S2: the five
states, the repair and W1, the conflict STOP and the owner's three choices, the tidying, the other updater messages;
the old "never repairs", the move-the-files recipe and the RAT-157 guard and its limit are gone); 10 **the first
install's steps** (S8 section 2, with the DEV transition: backup, pull, settings afresh, `.venv` to the list,
`Make_Installable INFRA`, the job, the proof, before any release); 11 what B2 adds; 12 standards; Appendix A the
command reference (syntax, options, exit codes, examples); Appendix B the 24 families and 64 variants, numbered,
with the catalogue and the provisional leads.

- 2,479 lines became 1,296; of the cut, 900 lines are Appendix D, kept whole in `exchange/`.
- Section 9 keeps its number: the engine's reader and the updater point to "OPERATIONS_MANUAL.md section 9".
- Dropped as history or detail: the edition notes, past measurements beyond one line each, the presentation
  history of the workbook, the RAT references of each paragraph.
- The routine HWMonitor watching at a new worker count is dropped (the owner, entry 1008: no temperature checks); the
  owner-only overheating rule stays whole.
- S4's lost-inventory remedies (`ALL`, `ALL --workbooks`, `DRAW n --game`) are named in the W4 row and in the
  messages; the status file's "unknown" times are those of the W4 note itself.

## 4. For the reviewer

Please make your focused recheck of the five commits against your findings, and read the manual (edition 4) as the
B2-B08 correction under RAT-165. On your pass: TASK_T049 (r1) for the owner's GO. Nothing is authorised on the
owner's PC.

END.
