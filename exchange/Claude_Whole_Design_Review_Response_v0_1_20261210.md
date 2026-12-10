# The whole-design review: Claude's response (v0.1)

10 December 2026, 23:37. By the Claude web chat, **on Fable 5.2** (the session showed Fable while this was written;
the owner has been told). It answers `exchange/ChatGPT_Integrated_Whole_Design_Review_v0_1_20261210.md` (CONDITIONAL
CONCURRENCE; six blocking findings WD-B01 to WD-B06; reading notes WD-C01 to WD-C03). No code, and nothing on any PC.

## 1. How each finding was weighed

The owner asked that the reviewer's response be examined, like the design, against the project's aims and the earlier
discussions and decisions, and not taken on its own word. Each finding was put to four questions:

1. **Does it serve the aim** (a system that just works and gives sound science), or is it a side issue?
2. **Does a requirement or an earlier decision ask for it,** or does it reopen something already settled?
3. **Is it simple?** Does it add a record, a state, a mechanism or a command, or engineer for a remote case?
4. **Does it touch the science rules or the safeguards?**

**Result: all six are accepted.** Each is a real gap or an ambiguity in a section's words; each rests on a ratified
requirement; none adds a record, a state, a mechanism, a command or any handling of interruptions; several say more
plainly what today's code already does. Nothing in the review reopens a settled decision. Where a finding could have
been read as asking for more, it is taken in its narrow form, and that is said below.

## 2. The six findings

| Finding | Verdict | Weighed against the aims and the decisions | Corrected in |
|---|---|---|---|
| **WD-B01 (a)** the look before change must cover every game whose work the job may delete; a file that cannot be reached must stop its game before anything is deleted | accept | REQ-10 says "before any destructive invalidation" and REQ-28 that nothing of the owner's is deleted on a fault. My C-07 put the stop after the engine's deletion: a real ordering fault. One sentence moves it; no machinery | S3 v0.3, section 2 steps 2 and 3; section 4 |
| **WD-B01 (b)** a failed or passed-over method must not leave a game recorded as complete | accept | REQ-09 (never certify unsupported work as current). Today's code already writes no line for a failure and records why the second series stopped; the section now says so. No new record | S3 v0.3, section 4 |
| **WD-B01 (c)** a score is made again whenever its forecast is; a missing score never discards a forecast; a failure is never stored as a declined draw | accept | REQ-03 and REQ-08. A matter of scientific correctness, stated in three sentences; the whole-method fallback stays wherever a narrower boundary is not plainly sound, so no interior patching is asked for | S3 v0.3, section 4 |
| **WD-B01 (d)** no earlier record may count as current after its work was deleted | accept | One rule: a game's record is removed with the work it describes. Simpler than what it replaces ("the record is left"), and it adds no state | S3 v0.3, section 2 steps 3 and 4 |
| **WD-B02** a ledger is continued only if its last line is sound; the comparison warning says truthfully what a held file is; reports are a trace of a game; a conflict erases nothing; the version number is not science | accept | REQ-05 names reports as a trace: S2 had left them out (a decided point partly lost). The existing shared check already tests a last line's structure, so reusing it costs nothing. C-03 (version 1 on replacement) is kept. The code confirms that no stored line is judged by the ledger's version | S2 v0.4, sections 2, 4, 5 |
| **WD-B03** a valid retirement boundary is never moved; a family is planned whole with one backup; a release calls the status code as a function; reinstating needs no readable results | accept | REQ-13 ("repeating an unchanged state keeps a valid boundary") and entry 925. S5's step 4 could silently move one game's boundary when the other game's deferred draw was settled: a real fault of science bookkeeping. One backup instead of one per variant is simpler than what I wrote | S5 v0.2, section 1 and 2; S7 v0.3, section 4 |
| **WD-B04 (a)** the seed must be checked before it is copied | accept, narrowly | REQ-23 says "checked first". `--check` now says, for a backup, whether each game's pair is accepted, by the reader the copy already uses; it refuses nothing, so a restore is not affected. No seed command | S7 v0.3, sections 2 and 6 |
| **WD-B04 (b)** a software-only copy must also check the source's pairs; where a copy may land | accept | REQ-25, as ratified: "both games' results and ledgers" are checked before anything is replaced, whatever the scope. The data rows already asked for current science. A fresh QA is made by an install, never by a copy: said in one line | S7 v0.3, section 5 |
| **WD-B04 (c)** `--check` must say which checks it made; a backup is staged outside every tree | accept | REQ-18 (RAT-161): a release has passed only when its SHA-256 was compared. Words only. The staging folder was implied ("the unpacked copy") and is now said | S7 v0.3, sections 2 and 5 |
| **WD-B05** an install or copy that completed, followed by a job that was not clean, must not be reported as refused or as clean | accept | REQ-20, REQ-32. No new exit code: the receiver says "completed" and passes on the job's own result. The job is started even when nothing changed, so a repeat never leaves owed work. The two walks the reviewer qualified are corrected: they were over-claims of mine | S7 v0.3, section 3 step 7; S8 v0.3, section 1; cross-check v0.2 |
| **WD-B06** the reports' lost record: a workbook alone is evidence; with no evidence, LAST and a plain warning with the remedy; the limit goes to the owner | accept | REQ-11, REQ-12 and the owner's own wish for a good warning. Nothing is built to tell a deleted folder from a game never reported. I had recorded the limit as accepted; the reviewer is right that only the owner can accept it, so it goes to him with the ratification | S4 v0.3, section 2; S8 v0.3 |

## 3. Taken in the narrow form (so that simplicity holds)

- **WD-B01:** no per-target proof and no patching inside a list. The first unsupported forecast or score, then
  everything after it; the whole method wherever that is not plainly sound.
- **WD-B02:** only the last line's structure is tested before a ledger is continued. No audit of older lines, no
  salvage, no retry of a failed tidy.
- **WD-B04:** the pair check in `--check` reports; it never refuses a backup, and it asks nothing else of a backup's
  science. No new mode, command or archive manager.
- **WD-B05:** nothing guards against an owner who clears a lock after a failed operation that changed no software.
  RAT-162 makes that his to put right (again, restore, or fresh).
- **WD-B06:** the evidence is files already on disk. The status file counts as evidence that the game was reported;
  it is not read as a list of workbooks to make again.

## 4. The reading notes (not gates; they bind the build, as SF-C01 to SF-C06 do)

| Note | Taken as |
|---|---|
| WD-C01 backup when `.venv` cannot run; the scope of the launchers' fingerprint | S6 already says the owner then keeps the tree by hand and no second backup tool is built. The fingerprint's scope (the new root pairs and their shared helpers) is fixed when B1 is built. No change to S1 or S6 |
| WD-C02 the exact list; the pause's instructions; the creating PC read from the name; no silent overwrite; no guessed release folder | The pause's instructions now name the listed Python and the old `.venv` (S7 v0.3). S6 already has the non-replacing rename with a number added. The rest binds the build: an ambiguous name gives "unknown"; a missing destination is asked for, not guessed |
| WD-C03 tests and transition | One modest case for each corrected interface is added to S8's gathered list (S8 v0.3, section 4); S4's repair cases are restored to it. No interruption campaign. The transition notes are as S8 section 2 already has them |

## 5. The design as it now stands

The frame v0.6; S1 v0.3; **S2 v0.4**; **S3 v0.3**; **S4 v0.3**; **S5 v0.2**; S6 v0.2; **S7 v0.3**; **S8 v0.3**; and the
cross-check **v0.2** (its walks 1, 2, 5, 6 and 9 qualified; its map and its count corrected). The earlier versions are
history. S1 and S6 are unchanged.

**What the corrections add to the count of the cross-check's section 7: nothing.** No record, state, mechanism or
command. One retire and reinstate exit code (1, a write failed part-way) is the only new number.

## 6. The one matter for the owner

With the ratification of the design (RAT-163), his explicit acceptance of this limit: **if a game's whole reports
folder is deleted, its record with it, the reports come back as the ordinary LAST, with a plain warning that names
the remedy (`Run_Reports ALL`, and ask again for any historical workbook he wants); ALL cannot know which historical
workbooks were once asked for.** Both AIs recommend YES. Nothing else in the review is his to decide.

## 7. How the process went (Claude's short note)

The review was useful and proportionate: it found two real faults I had made or left (the stop placed after a
deletion; a retirement boundary that could move) and one decided point my section had dropped (reports as a trace of
a game). My cross-check over-claimed in two walks and in calling the reports limit "accepted". None of the six
corrections needed new machinery, which suggests the simple frame is holding.

END.
