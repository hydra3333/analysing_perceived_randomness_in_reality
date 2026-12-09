# Self-repair of the accepted results: specification (v0.1, for review)

9 December 2026. Written by the Claude web chat **on Fable 5.2**, on the project owner's word ("go phase D",
decision log entry 896). **A proposal for the reviewer's review and then the owner's ratification. Nothing here
is built, and it authorises no code, run or install.** It is phase D of the consolidated operational test plan
(RAT-159) and answers reminder R-034. It carries out what was settled on 8 December: the consultation
(`exchange/Claude_Consultation_Self_Repair_And_Build_Review_Points_v0_1_20261208.md`), the reviewer's response
(`exchange/ChatGPT_RAT157_Self_Repair_Consultation_Response_v0_1_20261208.md`) and the owner's decisions of entries
848 and 849. It amends RAT-157 (`doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md`)
in the places section 9 lists; everything of RAT-157 not named there stays.

## 0. Summary

Today the results updater refuses whenever a game's results file and its ledger are not a verified pair, and waits
for the owner. This specification makes it put them right by itself wherever that is scientifically valid, and
say so loudly with a numbered warning. It "just works"; it never guesses; it never deletes.

- **Three repairs, one decision.** The updater looks for an **anchor**: a record the tree still holds that names
  the accepted results by SHA-256 (the ledger's last whole line; failing that, the game's science identity).
  - **WARN-0001, PROVED RESTORATION FROM A LOCAL COPY:** a file in the tree has exactly the anchor's SHA-256 (the
    results file itself, or one of the updater's own saved copies). It is put back; no website is needed.
  - **WARN-0002, PROVED RESTORATION FROM THE OFFICIAL HISTORY:** no local file has it. The whole history is
    fetched from Lotterywest-GOV, and the results file built from it, through the anchor's last draw, has exactly
    the anchor's SHA-256.
  - **WARN-0003, BASELINE ESTABLISHED AGAIN, NOT PROVED EQUAL:** no anchor is left. The whole history is fetched
    and accepted as a new baseline (the owner's decision on case G, entry 848), provided no accepted results the
    tree still holds disagree with it.
  - **WARN-0004, A FIRST FILL THAT WAS INTERRUPTED WAS BEGUN AGAIN:** the same, in a tree that shows nothing but
    the leftovers of its own first fill.
- **Two refusals stay, each a stop for the owner to look into** (his governing principle: a discrepancy warrants
  investigation): **FAIL-0001**, an anchor exists and the official history does not reproduce it; **FAIL-0002**, a
  draw the tree still holds disagrees with the official history. Nothing is replaced in either.
- **Nothing is deleted or edited in place.** Every file a repair replaces is first copied, whole, into a dated
  folder in `source_data\set_aside`. Only the results file and its ledger are ever written. Lists, series, reports
  and the methods' establishment and retirement files are never touched; the research job then makes again only
  what no longer follows from the results, as it does today.
- **The reader stays strict, and `--no-update` repairs nothing.** Repair is the updater's alone.
- **Cost (question 1, section 10):** as recommended, three small engine changes ride with it (the job says each
  repair warning again at its end; the updater's END line gets its time, the owner's request of entry 883; the
  reader's ledger check is split in two without changing what it accepts). An engine change makes every tree
  recalculate everything once at its install, about 20 minutes a tree at 10 workers, no figure changing.

## 1. The principle, and what it does not change

The owner's words (entry 848) govern: a surviving checksum is not a prerequisite for recovery; where complete,
validated historical results can be obtained from Lotterywest-GOV the system may establish a scientifically valid
baseline again and recalculate as necessary; proved restoration and a baseline established again are told apart
by prominent numbered warnings; method establishment and retirement boundaries are kept; a conflicting known
accepted draw value is never silently replaced; previously stored records are not an infallible oracle, and a
discrepancy warrants investigation.

Unchanged, and outside self-repair:

- The source and its manners (RAT-157 section 2.6): Lotterywest-GOV alone, no second source, no retry, no evasion;
  a block or challenge page is a STOP. Only the owner runs the updater. No design is made for the site ceasing to
  serve its history: a repair that needs the history then STOPs, and the tree stays as it was.
- **Path faults are never repaired:** a symbolic link, a junction, a hard link, a folder where a file must be, or
  a path that cannot be examined is VERIFY FAIL exactly as today, before anything else.
- The check of a fetched draw against an accepted one (case H): in a tree whose pair verifies, a fetched draw that
  disagrees with the tree's is VERIFY FAIL, as today.
- The tree's lock, the one-game-at-a-time rule, the exit codes and the five things the engine uses of the updater.
- No program ends another process; nothing changes the PC's date; the draw number stays the only time axis.

## 2. Words

- **A whole series:** a file that reads as the game's results file from its first draw: the exact header,
  consecutive valid draws (`validate_series`), and bytes equal to the canonical form of those draws
  (`to_csv_bytes`); so a file cut short in mid-line is not one.
- **The ledger's last whole line:** the last line of the ledger that ends with its line ending and passes the
  form checks of the reader's ledger check (17 fields, whole numbers, a version of at least 1, a SHA-256 of 64
  hexadecimal characters), under the exact first line. Bytes after it (a line cut short) are a **torn tail**. A
  ledger with no such line gives no anchor.
- **The anchor:** the ledger's last whole line if there is one (its SHA-256, first draw, last draw, count and
  version); otherwise the `results` part of the game's science identity
  (`results\research\<GAME>\SCIENCE_IDENTITY.json`) if that file is a well-formed identity whose `results` holds
  a last draw not below the game's first, a version of at least 1 and a SHA-256 of 64 hexadecimal characters (the
  reviewer's point: `well_formed` does not check these; the updater does before relying on them); otherwise
  **none**. The identity names the results the last completed science was made from, not necessarily the newest
  accepted; that is enough, because newer draws are then fetched again from the source.
- **A local copy:** the results file itself, or a file in `source_data\backups` named as the updater's saved copy
  of this game's results file. It **meets the anchor** when it is a whole series, its SHA-256 is the anchor's and
  its first draw, last draw and count are the anchor's.
- **The official history:** every draw from the game's first, fetched as a first fill fetches it and passed by the
  same checks before anything is decided (it begins at the first draw, runs upward by one, reaches the newest
  draw the weekly rule dates before today; the grab is written first).
- **Set aside:** copied, whole and create-only, into `source_data\set_aside\<GAME>_<UTC time>\`, the copy read back
  and its SHA-256 compared, before the file in place is replaced. Nothing is ever deleted; the folder is never
  written again.

## 3. The decision

For each game, after the path checks (unchanged):

1. **The pair verifies** (the reader's check of the last line, then `validate_series`): the ordinary update or
   catch-up, exactly as today. This is every ordinary run.
2. **Neither file is there and the tree shows no sign of the game:** a first fill, exactly as today.
3. **Anything else is a repair.** The updater says what it found, then:
   - **(a) The anchor is found** (section 2).
   - **(b) Locally, with an anchor:** if the results file meets the anchor, or failing that one of the saved
     copies does, that file becomes the accepted results file again (section 4, WARN-0001). The pair then
     verifies, and the run goes on with the ordinary update of step 1.
   - **(c) Otherwise the official history is fetched**, the grab kept, and nothing accepted is touched until every
     check below has passed:
     - **with an anchor:** the canonical bytes of the history's draws through the anchor's last draw must have the
       anchor's SHA-256. If they do, the restoration is proved (WARN-0002). If not: **FAIL-0001**.
     - **what the tree still holds must not disagree:** every local copy that is a whole series is compared with
       the history draw by draw, over the draws it holds beyond the anchor's last draw (over all its draws when
       there is no anchor). One draw that differs: **FAIL-0002**, naming the file and the draws. (Up to the
       anchor's last draw a met anchor outranks any file: a file that differs there is shown damaged by the
       proof, and is simply set aside.)
     - **with no anchor:** the history is accepted as the baseline (WARN-0003), or, if the tree shows nothing of
       the game but a results file and a ledger without a whole line (no saved copy, no leftover of an update, no
       research file, no method folder, no set-aside folder), as the first fill begun again (WARN-0004).

The six cases of the consultation, by this rule:

| Case | What is there | Anchor | Outcome |
|---|---|---|---|
| A | an update put the new file in place and stopped before its ledger line | the ledger | WARN-0001 from the saved copy the update made (it is written before the new file is put in place; in the owner's three trees' ledgers of 8 December all 17 UPDATE lines record a saved copy with exactly the SHA-256 of the line before); the unaccepted file is set aside; the update then fetches the new draws again |
| B | a ledger line cut short; the results file is the one the last whole line names | the ledger | WARN-0001: the results file is untouched; a clean ledger is written |
| C | a first fill stopped between or within its two files | none | WARN-0004 |
| D | the results file is lost or does not match, and no saved copy does | the ledger | WARN-0002, or FAIL-0001 |
| E | the ledger is lost; the results file is the one the identity names | the identity | WARN-0001; a new ledger is begun |
| F | both lost; the identity is there | the identity | WARN-0002, or FAIL-0001 |
| G | no anchor (the identity gone too, or never written) | none | WARN-0003, or FAIL-0002 |
| H | a fetched draw disagrees with a verified pair | - | VERIFY FAIL, unchanged |

A ledger that survives without its results file, a results file without its ledger, a pair that does not agree,
and a lost pair with research left: all were refusals of RAT-157's table (section 2.1); all are now step 3.

## 4. What is written, and in what order

Every repair holds to one order, so that a PC that stops at any instant leaves either the state the repair began
from (the next run finds it and repairs it the same way) or a state nearer the end that is itself one of the
cases above. No transaction system is added.

1. Everything is decided first: the anchor, the local copy or the fetched and checked history, the new results
   file's bytes and the new ledger's bytes, in memory. The candidate pair is checked whole with the reader's own
   check (`accepted_last_line`) and `validate_series` before anything is written.
2. The files about to be replaced are set aside (section 2), with a small text file `WHAT_HAPPENED.txt` holding the
   warning's lines.
3. **The results file,** only if its bytes must change: written beside itself and renamed over it
   (`replace_atomically`, as an update does), or create-only if none is there.
4. **The ledger:**
   - its whole lines survive: they are kept byte for byte, a torn tail is dropped, and one new line is added. If
     there was a torn tail, the new ledger is written beside the old one and renamed over it; if not, the line is
     appended as today;
   - no whole line survives, or no ledger: a new ledger is written (its first line and one line), create-only, or
     beside and renamed over an unusable one.
5. The pair is read back and checked (`load_verified_master`). Only then is the warning printed as done.

**The ledger's new line** (all 17 columns, as an UPDATE line fills them; the two backup columns empty, because the
replaced file is in the set-aside folder, which the note names):

| | `action` | `version` | `master_sha256`, draws, count | added | note begins |
|---|---|---|---|---|---|
| WARN-0001 | `RESTORE` | the anchor's version + 1 | the anchor's own | 0 | `WARN-0001 proved restoration from <file>` |
| WARN-0002 | `RESTORE` | the anchor's version + 1 | of the history as written, through its newest draw | the draws beyond the anchor's last | `WARN-0002 proved: the official history through draw N reproduces SHA-256 ...` |
| WARN-0003 | `NEW_BASELINE` | 1 | of the history | all | `WARN-0003 baseline established again; not proved equal to the earlier results` |
| WARN-0004 | `INIT` | 1 | of the history | all | `WARN-0004 first fill begun again` |

The time is the time of the repair; no earlier line, time or version is invented. A ledger begun again after an
identity anchor starts at the identity's version + 1 and says so, so that no version number already carried by a
stored forecast is given a second meaning. The reader reads only the last line's version, SHA-256, draws and
count, so the two new action words need nothing of it.

After WARN-0001 the same run goes on to the ordinary update, which adds its own line. After the others the
history written already reaches the newest draw, and the run is done for that game.

## 5. What the owner sees

Each repair prints one block when it is done, in plain capitals, no colour (shown for WARN-0002):

    [MASTER] ************************************************************************************
    [MASTER] WARN-0002 POWERBALL: PROVED RESTORATION FROM THE OFFICIAL HISTORY
    [MASTER]   found:  the results file was not there; the ledger's last whole line (version 10) names
    [MASTER]           SHA-256 7664ffc35615... through draw 1594, and no file in the tree has it.
    [MASTER]   done:   the history was fetched (draws 1144..1595); through draw 1594 it has that SHA-256
    [MASTER]           exactly. It is the accepted results file again; draw 1595 was added.
    [MASTER]   proved: yes, by SHA-256. The accepted draws are the same as before.
    [MASTER]   kept:   source_data\set_aside\POWERBALL_20261211_093015Z (1 file); grab POWERBALL_grab_...
    [MASTER]   to do:  nothing. Look at the folder when convenient; the updater never deletes it.
    [MASTER] ************************************************************************************

WARN-0003's `proved:` line says `NO. A valid baseline was established again from the official source; it cannot
be shown equal to what this tree held before`, then how much of it the tree's own files bore out (`draws 1144 to
1590 agree with the updater's saved copy ...; draws 1591 to 1595 had nothing left to compare`), and its `to do:`
line says to look at the job's `written:` counts (a forecast or score written again for an old draw means that
draw's results are not what the stored science was made from; none means they are).

FAIL-0001 and FAIL-0002 are printed as `[MASTER] VERIFY FAIL: FAIL-000n: ...` (exit code 1), say what disagrees,
that nothing was replaced, where the grab is kept, and `do not retry; report it`. What the owner may then do is
the manual's to say (section 9): `Restore.bat`, or, once he has looked into it and judged the official history
right, moving the record that disagrees out of the tree himself, after which the next run establishes the baseline
again under WARN-0003. No command is added for that (question 2).

A repair ends with exit code 0. In a research job each warning's first line is said again at the job's end
(`WARNING (said again): WARN-0002 POWERBALL: ...`) and kept in the job log, and the job counts as finished; the
standalone updater's END line says `done, with N repair warning(s): see above`, and carries the time.

## 6. What follows in the research, and what is said plainly

- A results file put back byte for byte changes no forecast, score or series. The ledger's version moves on, as it
  does at every update.
- Where the accepted draws now differ from what a stored forecast or score was made from, the job drops that line
  and every later one of that method and makes them again, marked as made after their results, exactly as it does
  today when results change (`research_job.py`, the view digest and the scores worked out again). The updater
  opens no list and decides none of this.
- `IN_PLACE_SINCE` and `I_AM_RETIRED` are never touched, so each method counts from the same draw as before.
- **The same figures are not the same provenance.** After WARN-0003 the ledger begins again at version 1: its
  earlier lines, their times and versions are not recreated, and it cannot be shown that the results are those
  the tree held before. The warning, the ledger's `NEW_BASELINE` line and the set-aside folder say so for good.
- The comparison tool of the manual's section 3 compares a tree with a backup of itself; across a repair that
  began a ledger again it may report lines whose results version the new ledger does not record. That is a true
  report of a changed provenance, not a fault; the manual will say so. The tool is not changed.

## 7. What changes in the software

| File | Part | Change |
|---|---|---|
| `src\updater\results_updater.py` | the updater (its own fingerprint) | the decision of section 3 in place of the refusals; the set-aside; the two action words; the numbered messages; version 0.5 |
| `src\research\reader.py` | the engine | `accepted_last_line` is split: the form checks of a last line become `ledger_last_line`, which the updater also uses for a ledger with a torn tail. What `accepted_last_line` accepts and refuses does not change by one byte; one definition of the form stays |
| `src\research\research_job.py` | the engine | the fetch step hands the updater a list for its repair warnings and says each with `job.warn` (said again at the end; in the job log) |
| `src\research_command.py` | the engine | the standalone updater's END line gets its time (entry 883) and its count of repair warnings |
| `OPERATIONS_MANUAL.md`, `README.md` | root files | section 9 below |

No method, no list form, no report and no settings file changes. The updater reads one more file of the tree than
today, the game's science identity, and only its `results` part.

## 8. Tests and qualification (a plan; each step needs its own GO)

**In the suite (invented pages and invented trees only; no test reaches the real site):** each row of section 3's
table; the anchor's order (the ledger before the identity); an identity with a malformed `results`; a torn tail
after a line that names the file, and after one that does not; WARN-0001 from the results file and from a saved
copy; WARN-0002 with the results file absent, cut short and altered; WARN-0003 with saved copies that agree,
and with none; WARN-0004; FAIL-0001; FAIL-0002 from the results file and from a saved copy, before and beyond the
anchor; a stop of the website during the history (nothing replaced, the grab kept, the next run the same); an
interruption after each write of section 4 (the next run completes the same repair); nothing deleted, the
set-aside never written twice, the method flags untouched; a path fault still VERIFY FAIL; the job's warnings said
again and logged; `--no-update` repairs nothing; `accepted_last_line` unchanged on every existing case.

**Then, in the order of the test plan's phase D:** the reviewer's build review; the whole suite on Windows and a
scratch rebuild of DEV's data with the new engine by the local runner (as T046: RESULT SAME); **the owner's own
exercises** of four repairs on the real source, in copies of phase C's throwaway trees with damage planted by a
reviewed batch file (question 3); then the installs in DEV, QA and PROD, each by its own reviewed batch file and
its own GO, between two draws, with the counts and normal-run checks of phase B. **No real tree is damaged to
show a repair.**

## 9. The documents

- **RAT-157 as amended:** section 2.1's table rows 3 to 5 (the refusals) and its two example messages; the
  sentences of 2.1, 2.4 and 2.5 that say the updater never repairs and that the owner decides with section 9.
  Its limit of the guard (2.1, and section 13's BR-B02) stands, and matters less: a tree with nothing left is
  filled as new, and one with anything left is now filled under WARN-0003.
- **The manual:** section 1's "never filled again by itself"; section 9's rows for the updater's refusals and
  "When the results updater says the results files do not agree", rewritten as "When the results updater repairs
  the results files", keyed by the numbers; section 10 and Appendix A's line for the updater; the comparison
  tool's note of section 6 above. `README.md` likewise.

## 10. Questions for the owner (each with a recommendation)

1. **The three small engine changes of section 7, at the cost of one recalculation per tree at the install?**
   Why it matters: a repair warning printed only where it happens can scroll past in a long job; the job's end is
   where warnings are read. **Recommended: yes** (it is also the only way to give the END line its time, which
   lies in an engine file). The other option: the updater alone, no recalculation, the warnings shown once and
   kept in the ledger and the set-aside folder, the END line's time left for a later engine change.
2. **After FAIL-0001 or FAIL-0002, no new command: the owner looks into it and acts by hand as the manual says?**
   **Recommended: yes.** These should be very rare, and a switch that accepts a disagreeing history would be one
   more thing that can be mistyped. The other option: a named option of `Run_Results_Updater.bat`.
3. **The live exercises: four repairs on OZLOTTO only** (the game with the fewest searches: 5 for a history), in
   copies of phase C's trees: a ledger line cut short (WARN-0001), the results file removed (WARN-0002), both
   removed with a saved copy left (WARN-0003), one number altered with the ledger removed (FAIL-0002).
   **Recommended: yes**, about 16 page loads in all; the suite covers every other row.

## 11. Limits, stated

- A repair that needs the history depends on the official source serving it from each game's first draw (it did
  on 9 December, phase C). If it does not, the repair STOPs and nothing is changed.
- The identity anchor proves the results the last completed science was made from. Accepted draws newer than it
  are fetched again, not proved.
- WARN-0003 and WARN-0004 establish valid results; they prove nothing about what was lost.
- Self-repair puts right the results file and its ledger only. It is not a repair of the disk, of the research
  or of a backup.

END.
