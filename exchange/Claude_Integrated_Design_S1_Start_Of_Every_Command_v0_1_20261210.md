# The one integrated design, section S1: the start of every command; the lock, the marker, the note and the installed record (v0.1)

10 December 2026, 19:36. Written by the Claude web chat on Fable 5.2 (High). The first of ten sections of the
one design. **It works inside the agreed frame** (`exchange/Claude_Integrated_Design_Skeleton_v0_3_20261210.md`,
blob `0f8584ea`) and the baseline v1.1 (RAT-160, RAT-161), and changes neither. It is not approved alone: the
whole design is cross-checked, reviewed and ratified together. No code is written and nothing is authorised on
any PC.

## 0. What this section settles, uses and assumes

- **Settles:** the frame's section 5 (the start order) and M0 to M3, to the level a builder needs: the files,
  their fields, who may write each, the order of every write, and what holds at each interruption.
- **Uses, unchanged:** rules R1 to R6; today's lock (`research/tree_lock.py`), settings reader, own-Python check
  and game-definitions check (`research_command.py`); the small-file form of `method_flags.py`; `find_variants`,
  which reads every method's declaration and fingerprint without loading any method's code.
- **Assumes of later sections:** S6 the settings file's new form, the PC's name, and where the package list sits
  in the dependency script's Python program; S7 and S8 that the receiving program writes the marker and the
  installed record exactly as section 4 and section 6 here say; S2 to S5 that they call the note only through the
  operations of section 5 here; S9 the exact wording and exit codes of every message named here.
- **Requirements served:** REQ-04, REQ-09, REQ-11, REQ-20, REQ-21, REQ-22, REQ-28, REQ-34.

## 1. The entry points of a tree (rule R1)

Every BAT of a tree has a Python program of the same name beside it. The tree's root holds:

| BAT, with its Python program | Kind | Tests for the marker |
|---|---|---|
| `Run_Research`, `Run_Reports`, `Run_Results_Updater` | ordinary commands, as today | yes |
| `Retire_Method`, `Reinstate_Method` (S5; the names are S5's to fix) | ordinary commands, new | yes |
| `Backup` | must work when the tree is in trouble | no |
| `create_venv`, `install_upgrade_dependencies_into_venv` | the owner's environment actions | no |
| `activate_venv`, `deactivate_venv` | act in the calling window; their Python programs are placeholders | no |

**An ordinary launcher BAT is these few lines and no more** (the wording of the two refusals is S9's):

```
@echo off
setlocal DisableDelayedExpansion
set "ROOT=%~dp0"
if exist "%ROOT%records\UNDER_WAY.txt" goto :under_way
if not exist "%ROOT%.venv\Scripts\python.exe" goto :no_venv
"%ROOT%.venv\Scripts\python.exe" -I -B -u "%ROOT%Run_Research.py" %*
exit /b %ERRORLEVEL%
:under_way
type "%ROOT%records\UNDER_WAY.txt"
exit /b 2
:no_venv
echo REFUSED: this tree's Python (.venv) was not found. Build it with create_venv.bat, then the dependency script.
exit /b 2
```

- Two "does this file exist" tests, one start, the exit code passed on. Today's three other tests (settings file,
  program file) move into Python, which says the same things more exactly.
- The marker file itself carries the words that are printed (section 4), so the BAT needs none of its own.
- **The Python program beside the BAT** is a few lines: it finds the tree as the folder it lies in (never the
  current folder), puts the tree's two code folders first on the import path, and calls the one launcher program
  (`src\research_command.py`, as today) with its command word. If that program or a part it needs cannot be
  loaded, it prints one plain refusal naming the remedy (the release's installer) and returns 2; no traceback.
- The root BATs and their Python programs are all within the launchers' fingerprint (section 6).

## 2. The start order in the program

Two halves, both in the upkeep part (`src\upkeep`), standard library only until step 8:

**Before the lock** (one call; a backup makes only this call and then takes the lock):

1. **Settings.** Read `ENVIRONMENT.ini` (S6). Missing or invalid: a refusal. The folder's name must end in the
   role the file gives: a refusal otherwise. The working folders are real folders of this tree (today's check).
   The PC named in the file is not this PC: warning W6 (check workers, the backup folder and `.venv`); never a
   refusal.
2. **Own Python.** The Python running is this tree's `.venv` (today's check): a refusal otherwise.

**Under the lock** (one call, made by each command as its first act once it holds the lock):

3. **The lock** is taken by the command as today, or borrowed by its key. A research job started by the receiving
   program is given that program's key (`--under-lock`, as today) and does not take the lock again. The updater
   and the reporting part, when a job runs them, run inside the job and its lock and make no start of their own.
4. **The marker** (section 4): if `records\UNDER_WAY.txt` exists, in any state, print it and refuse. This repeats
   the BAT's test, because a marker can appear between the BAT's test and the lock.
5. **The installed record against the tree** (section 6), in QA and PROD. A STOP if it is missing, invalid, or
   differs in any way. In DEV: today's checks only.
6. **The note** (section 5) is read and handed to the command. Content that cannot be understood is replaced, now
   and under the lock, by the worst case, with a warning; a note that cannot be reached or written is a STOP.
7. **The environment** against the package list of this tree's own dependency script (S6): each difference is
   warning W6; the job log records the versions, as today.
8. **The game definitions** (today's check). Then the command's own work.

- Every refusal and STOP of steps 1 to 8 ends the command before it has done any work of its own, with exit code
  2, as today's refusals before a command do; nothing is written except, in step 6, a note made safe.
- The warnings of steps 1 and 7 are handed to the command, which says them at once and again in its closing
  lines (S9).
- **Order matters in two places.** The marker is tested before the installed record, so the four environment
  pairs that a paused install put in are never seen as altered software, and no exemption is needed. The
  installed record is tested before the note is touched and before any method's code is loaded, so nothing is
  trusted or discarded on the say of software that cannot be vouched for.
- **A backup** makes the first call and takes the lock: neither the marker, the installed record, the note nor
  the definitions can prevent one.

## 3. M0. The lock

Nothing of `tree_lock.py` changes in substance. Stated once, for every section:

| The lock file is | It means | Who clears it |
|---|---|---|
| held by a running command | a command is working here | that command, at its end |
| left by a command that was killed (power, a closed window) | nothing can say the tree is safe | the owner, by hand, as the manual says |
| kept on purpose, marked "KEPT" (workers not proved gone; today's rule) | a worker may still be writing | the owner, when he has seen they are gone |
| kept on purpose by the receiving program (it stopped with an error after changing something; REQ-20, REQ-25) | an install or copy is unfinished; the marker says which | the owner; then the same operation again, a restore, or a fresh tree |

- A lock is never cleared by a program that does not hold it, never by a retry, and never because time has
  passed. A command that finds it refuses with today's message, which S9 extends by one sentence: if
  `records\UNDER_WAY.txt` exists, what to do is written there.
- The receiving program takes the same lock, in the same file and form, with its own copy of the same code; its
  child job borrows it by the key. If that child ends with "lock kept" (exit code 5), the receiving program keeps
  the lock too and passes the code on.
- A planned pause (section 4) releases the lock. That is the one case where the marker stands without it.

## 4. M1. The under-way marker: `records\UNDER_WAY.txt`

**Form.** A small text file: one comment line saying what it is; "key = value" lines; a blank line; then the
instructions in plain words, which are what a launcher prints. It is written beside itself, flushed to the disk,
and put in place by a replace, so a reader finds the old file, the new one, or none.

| Key | Holds |
|---|---|
| `format` | `1` |
| `operation` | `install` or `copy` |
| `scope` | for an install: `release`; for a copy: `data`, `software`, `both` or `results` |
| `source_name` | the release folder's name, or the backup ZIP's name |
| `source_sha256`, `source_size` | the release ZIP's checksum; or the backup ZIP's, as first read (a resume binding only) |
| `target_role` | `QA`, `PROD` or `DEV` |
| `phase` | `begun`, or `waiting for you` |
| `pc`, `started` | the PC's name and the local time the operation first began |
| `backup` | the full name of the backup made before the first change; or `none` with the reason (a fresh tree; nothing would change) |

**Its life:**

1. Written, `begun`, after the operation's checks, the lock and the backup, and before its first change.
2. Rewritten, `waiting for you`, only after the four environment pairs (and, in a fresh tree, the example
   settings files) have been put in and proved in place; then the lock is released.
3. On a resume (the same operation run again): read, matched against the source and scope now given, and kept as
   it is; `phase` goes back to `begun` under the lock; `backup` and `started` are never changed.
4. Removed only when the operation has verified everything it was authorised to do, and has written the installed
   record and its note entries. If the removal itself fails, the operation has not finished: the lock stays.

**Who reads it:** every ordinary launcher BAT (existence only); step 4 of the start order (existence only); the
receiving program (its fields); the check-only use, which reports one found inside a backup; a backup, which
carries it and says so in its facts.

**What holds at each interruption:**

| Stopped | Marker | Lock | Ordinary commands | The owner's way on |
|---|---|---|---|---|
| before step 1 | none | released, or left if killed | run (after a left lock is cleared) | nothing was changed |
| after step 1, before the work is verified | `begun` | kept, or left | refused twice over | clear the lock; the same operation again; or restore; or fresh |
| at a planned pause | `waiting for you` | released | refused by the marker | do what it says; the same operation again |
| after the removal | none | held until the child job ends | run | nothing; owed work is ordinary owed work |

- **A marker that cannot be understood** (no `format` it knows, a missing key, not text) blocks ordinary commands
  exactly as a good one does. The receiving program does not guess what it was: it refuses, and the remedy is a
  restore of the tree's own backup or a fresh tree.
- **A different source** while a marker stands is refused. The one exception is the frame's: a different release
  may take over an unfinished install, on the owner's explicit word, planning from the tree's last installed
  record and its own verified contents (S7).
- **Deleting it by hand is not a supported fix.** After a deletion, an unfinished install on an existing tree is
  usually caught by the installed record (step 5), and a fresh tree has no launchers until its install completes;
  an unfinished copy of data alone may not be caught. The manual says: never delete it; run the operation again.

## 5. M2. The tree's note: `records\TREE_NOTE.json`

**Form** (JSON; written whole beside itself, flushed, replaced; only under the lock):

```
{ "format": 1,
  "remake_owed": { "POWERBALL": {"calculations": true, "reports": true} },
  "on_purpose": [
    { "kind": "reinstated", "method": "E_002/RECUR_MEAN_ALL_V1", "games": ["POWERBALL", "OZLOTTO"],
      "before": {"retired_from": {"POWERBALL": 1590, "OZLOTTO": 1708}}, "after": {"retired_from": null},
      "record": {"POWERBALL": "<SHA-256 of that game's record, or none>", "OZLOTTO": "<...>"},
      "by": "Reinstate_Method", "written": "<local time>" } ] }
```

- A game absent from `remake_owed`, or a part that is `false`, owes nothing. A missing file is an empty note.
- `before` and `after` hold the exact state the change takes the files from and to, in the terms of the two small
  files (a retirement draw per game or none; a start draw per game or none). For `data copied` there is no
  `method`: the entry names the games and holds the digest of each arriving record. For `software copied` there
  is one entry per method whose start or retirement file was adopted.

**The only operations on it** (each reads the file, changes one thing, and writes it whole; each is a function of
the upkeep part, and no section writes the file in any other way):

| Operation | Called by | When |
|---|---|---|
| read | step 6 of the start order | every ordinary command |
| arm a game's remake (both parts `true`) | the updater (S2) | before it accepts a repaired history; again at every real repair |
| clear `calculations` for a game | the research job (S3) | after it has deleted and verified gone all that game's stored work |
| clear `reports` for a game | the reporting part (S4) | after its inventory wants ALL of that game, pending |
| add an `on_purpose` entry | the status code (S5); the receiving program (S7, S8) | before the file is changed; under the marker, before it is removed |
| drop a game from the `on_purpose` entries (an entry with no game left is removed) | the research job (S3) | after that game's new record is written, whether or not the record changed |

**What holds at each interruption:** every operation is one whole write, so the note is always the state before
or the state after. An entry or a debt written and then not acted on (power failed before the file was changed,
or before the history was accepted) is harmless: a debt costs a remake that may not have been needed; an entry
whose change never happened fits no difference and is dropped with that game's next record.

**A note that cannot be understood** (not JSON, not `format` 1, a field of the wrong kind): step 6 replaces it,
under the lock, with the worst case (both games, both parts `true`; no entries) and gives warning W5, saying that
both games will be made again from the results held, and that the reason for any start or retirement difference
is no longer known. Nothing is fetched because of it. **A note that cannot be reached or written** (an error from
Windows; a folder or a link in its place) is a STOP: it is never taken as empty and never written over.

**Deleting it by hand** is not a supported fix: a debt or an entry it held is lost without trace. The lists'
own history digests (F1) still protect the science; a remake that was owed in full may then not happen in full.

## 6. M3. The installed record: `records\INSTALLED.json` (QA and PROD)

**Form** (JSON; written whole, flushed, replaced; only by the receiving program, under the lock and the marker):

```
{ "format": 1,
  "release": {"name": "RELEASE_3900X_20261215_101500", "zip_sha256": "<...>", "applied": "<local time>"},
  "snapshot": null,
  "parts": {"engine": "<fingerprint>", "updater": "<...>", "reporting": "<...>", "upkeep": "<...>",
            "launchers": "<...>"},
  "methods": { "E_002/RECUR_MEAN_ALL_V1": {"fingerprint": "<...>", "came": "release",
                                           "from": "RELEASE_3900X_20261215_101500"} } }
```

- `parts` uses the fingerprints that exist today (`code_identity.py`, and the launchers' fingerprint), with one
  more for the upkeep part. The launchers' fingerprint covers every root BAT and its Python program, the four
  environment pairs among them, the manual and the example settings.
- A method's fingerprint already covers its declaration, its own files and every helper file it lists, so a
  changed helper shows as a changed method. `came` is `release`, `held back` (an earlier approved version kept on
  purpose), `left alone` (present before, not named by the release, and already listed), or `snapshot`.
- `snapshot` is `null`, or names the PROD backup that a copy of software came from; `release` then still says
  which DEV release was last applied, and the two are never mixed.
- The release's own start and receiving programs are never in a tree and are not listed.

**The check (step 5 of the start order)** computes the same fingerprints from the tree and reads every method
folder with `find_variants`, which loads no method's code. It is a STOP, before anything else is read or changed,
if:

- the record is missing, cannot be understood, or cannot be reached;
- any part's fingerprint differs;
- a listed method is missing, or its fingerprint differs;
- a method folder is present that the record does not list, or a folder fails its own declaration's checks.

The message names what differs and the remedy: the release's installer again; or a restore of the tree's own
backup; or a fresh tree. Research, the updater, the reports and the status commands all stop. A backup does not
make the check. The receiving program needs nothing of the tree's code, so the remedy can always be run.

- **A method held back on purpose** is listed with the fingerprint it actually has, and runs.
- **Cost:** a few hundred small files hashed at each start, well under a second.
- **DEV** has no record. Its software is Git's and ordinary changes there are not damage; today's checks (a
  missing file, an approval that no longer matches what it approves) stay.
- **Lost by accident:** the tree stops until the installer has been run again. That run approves nothing by
  guessing (the frame's M3): a method no release names is named, not listed, not removed and not run.

## 7. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S2 the updater | "arm a game's remake" exists, is one whole write, and is safe to repeat |
| S3 the research job | the note handed over at step 6; "clear `calculations`" and "drop a game from the entries"; the installed record already checked before any method is loaded |
| S4 the reports | the note's `remake_owed` as read at step 6; "clear `reports`" |
| S5 retire, reinstate | they are ordinary commands (the whole start order); "add an `on_purpose` entry" |
| S6 settings and environment | steps 1 and 7 read what S6 defines; the four environment pairs are in the launchers' fingerprint |
| S7, S8 the receiving program | the marker's form and life (section 4); the lock's fourth row (section 3); the installed record's form (section 6); it uses the same reading and writing code from its own copy |
| S9 messages | every refusal, STOP and warning named here, with exit code 2 for a refusal or STOP at the start |
| S10 tests | each row of the two interruption tables; each bullet of the installed record's check; a launcher with a marker and no `.venv`; a note that cannot be understood, and one that cannot be reached |

## 8. Points noted for the final cross-check

- **P1.** The names `Retire_Method` and `Reinstate_Method` are placeholders until S5.
- **P2.** Exit code 2 for every refusal or STOP at the start follows today's launcher program; S9 confirms the
  whole table of codes, the updater's own code 2 (a website STOP) included, so that the two are told apart in
  words.
- **P3.** The note is kept as a file even when it holds nothing, so that "missing" is never the ordinary state
  after the first write; S3 and S4 must not rely on its absence.

END.
