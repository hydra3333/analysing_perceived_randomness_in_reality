# Self-repair (phase D): the risk register v0.3, both AIs' views merged, for the owner's choices

9 December 2026. Written by the Claude web chat on Opus 5.5. **A requirements analysis, not a design** (the owner,
entries 900 and 901). It merges Claude's inventory v0.2
(`exchange/Claude_Self_Repair_Scope_Inventory_v0_2_20261209.md`) with the reviewer's independent review
(`exchange/ChatGPT_Self_Repair_Risk_Register_Review_v0_1_20261209.md`, commit `64f7a817`). Row numbers are kept: 1
to 36 are the inventory's, 37 to 57 the reviewer's additions. **What the owner is asked for is section 4:** eight
groups, each with a recommendation, and two smaller choices. Nothing is designed, built or authorised by it.

## 1. The aims and principles (agreed by both AIs; the owner's words govern)

1. **It just works.** An ordinary command finds reasonably foreseeable damage, missing files or folders, and stale
   outputs, and puts them right by itself where it can, without the owner's help.
2. **Scientific correctness first** (entry 848): validated official draws, the approved software, N-1 isolation,
   separate games, each tree's own method boundaries. Stored records are not an oracle; a discrepancy is looked
   into, not taken as proof the new figure is wrong.
3. **Recalculate and re-report what is affected.** A full rebuild is an accepted cost; avoid work that buys
   nothing.
4. **Look before overwriting.** Keep abnormal damaged inputs as evidence before replacing them (not every ordinary
   stale output: that would be a new archive system). Use existing records where they help; never require a
   surviving checksum to establish a valid new baseline.
5. **Never invent history.** Keep what cannot be derived (a method's establishment and retirement, a known
   conflicting draw, when something was first done). Say exactly what was repaired, lost, re-established, or not
   done.
6. **The existing safeguards stand:** the lock, the owner's STOP, no automatic retry of a failed command, no
   network in `--no-update` or the reports, only the owner runs the updater and his PC. Stop only the affected
   part where it is safe; never report a clean finish over an unresolved fault.

## 2. What the review corrected (checked by Claude against the code)

- **Row 17 was wrong in v0.2:** a damaged list does not stop the game. `load_variant_state` returns it as stale and
  `open_game` deletes that method's results and makes them again. **Already self-repairing.** Only faults that are
  not raised as a list fault (a record of the wrong shape inside) can still stop a game (row 17 kept, narrowed).
- **Row 18:** a missing list is already handled (a missing score list is filled; a missing forecast list rebuilds
  the method). **Already.**
- **Row 22, a real gap:** a *missing* `I_AM_RETIRED` reads as "not retired" (`status_of` looks only at whether the
  file is there), so a deleted retirement file **silently brings a retired method back**. Only an *unreadable* one
  is passed over. Row 40 covers it.
- **Row 21:** the science identity's `counted_from` is the establishment draw **plus one**; any putting back must
  allow for it. Both flag files hold both games' values in one file.
- **Rows 15 and 39, a real gap:** the job checks the newest forecast's view and then searches backwards; it does
  not re-validate every stored forecast. A record edited by accident but still well-formed can survive and be
  scored again. And the job removes the last science identity *before* reading the lists, so it cannot use that
  record to notice the change.
- **Row 30:** a damaged report inventory is already handled (the reports start again from LAST), **but** that
  silently shrinks a tree that held ALL. Row 41 covers it.
- **Row 33, 44:** the software's fingerprint covers what is present; a method folder that disappears simply drops
  out of the roster with no complaint.
- **Rows 12, 25, 31** reworded as the review says (a wrong date affects the fetch only; an interrupted job continues
  only once its lock is safely cleared; a later backup does not replace a missing earlier one).

**Claude's own addition, one cheap idea that closes several gaps (for the design, not decided here):** at the start
of every job, before anything is changed, compare the tree with the last science identity the previous job wrote:
each method's list files by size and SHA-256, its establishment and retirement draws, and the roster of methods.
Between two jobs nothing should change those except the owner's own commands (which write a new identity or remove
it). A difference is then an accident: the method concerned is made again (rows 39, 15), a lost flag is put back or
the method passed over (rows 21, 22, 40), a missing method is reported (rows 33, 44). It uses a record the job
already writes, needs no new file, and changes nothing when all agrees.

## 3. The register (L, M, H: rough relative likelihood and impact if left, not measured; owner steers them)

Status today: **A** already put right by itself; **C** can be put right, not yet; **S** a true stop (owner acts);
**N** not noticed today. Response: **R** repair, **P** prevent, **S** stop, **A** accept as is.

| # | What goes wrong | Today | Lik. | Impact | Proposed response | Group |
|---|---|---|---|---|---|---|
| 1 | tree behind | A | H | M | A catch-up | - |
| 2 | game never filled | A | H new tree | H | A first fill | - |
| 3 | update stopped after the new results file, before its ledger line | C | M | H | R local copy if it agrees, else refetch | 1 |
| 4 | ledger line cut short | C | M | H | R keep good lines, mend the tail | 1 |
| 5 | results file or ledger lost or damaged | C | M | H | R local copy or official history | 1 |
| 6 | both lost, research left | C | M | H | R official history; new baseline warned (case G) | 1 |
| 7 | first fill interrupted | C | M | H | R begin again | 1 |
| 8 | leftover `.part-` file | warns each run | M | L | R set aside once | 1 |
| 9 | results file could not be written | S | M | H | S while the cause lasts; R next run | 6 |
| 10 | fetched draw disagrees with an accepted one | S | L | H | S investigate; never replaced silently | 6 |
| 11 | website blocks or returns too little | S | M | M | S no retry; job goes on with the results it has | 6 |
| 12 | PC clock wrong | fetch skipped, warned | L | M | A; the owner corrects the clock | 6 |
| 13 | (links, junctions: withdrawn) | - | - | - | - | - |
| 14 | new draws, new or changed method, engine change | A | H | H | A | - |
| 15 | results changed under stored science | A | L | H | A; and row 39 | 2 |
| 16 | list's last line cut short | A | M | M | A | - |
| 17 | list damaged | A (rebuilt); a few shapes still stop | M | H | R widen to every data fault | 2 |
| 18 | one or both lists missing | A | M | H | A; warn if it was abnormal | 2 |
| 19 | OV-1 series missing or damaged | A | M | H | A | - |
| 20 | science identity or engine marker missing | A | M | H | A; keep what survives | 2 |
| 21 | `IN_PLACE_SINCE` unreadable or missing | written afresh: counts from now | M | H | R from the last identity; else new start, warned | 3 |
| 22 | `I_AM_RETIRED` unreadable | that method passed over | M | H | R from the last identity; else pass over | 3 |
| 23 | a method's calculation fails | warned; tried next job | M | H | A | - |
| 24 | worker process fails | S | L-M | H | S no automatic rerun | 6 |
| 25 | PC stops mid-job | continues next run, lock permitting | M | H | A; S if the lock is uncertain | 6 |
| 26 | reports stale or missing | A | M | M | A | - |
| 27 | report held open in Excel | A next run | M | M | A | - |
| 28 | reports find no current science | S | M | H | S the reports never compute science; say "run the job" | 6 |
| 29 | `REPORT_SETTINGS.ini` wrong | S for that game | L | M | S never guess the owner's settings | 6 |
| 30 | report inventory or times damaged | A, but coverage shrinks | M | M | R keep the coverage | 4 |
| 31 | backup after job not made | warned | L-M | L | A | 7 |
| 32 | stale lock | S | M after a kill | H | S manual, checked removal only | 6 |
| 33 | installed software missing or changed | partly noticed | M | H | P notice it; S owner reinstalls | 5 |
| 34 | settings, paths, Python missing | S | M | H | S | 5 |
| 35 | install, copy or restore failed part way | S | L-M | H | S keep backups; owner chooses | 6 |
| 36 | disk, clock or another program at fault | partly | M | H-M | S; R next run where possible | 6 |
| 37 | whole `source_data` folder deleted | partly | M | H | R each game from the official history | 1 |
| 38 | whole research folder (or one game's, or `variants`) deleted | partly | M | H | R walk forward, series, identity, reports | 2 |
| 39 | a stored record wrong but well-formed (accidental edit) | N | L | H | P check against the last identity; R that method | 2 |
| 40 | flag file deleted (above all `I_AM_RETIRED`) or wrongly edited | N | M | H | R from the last identity; S if retirement unknown | 3 |
| 41 | reports folder deleted: which draws and workbooks were wanted is lost | N | M | M | R from what survives; else a fallback (choice 4b) | 4 |
| 42 | `REPORT_SETTINGS.ini` deleted or changed | N | M-L | M | A defaults; warn if it is known to have changed | 4 |
| 43 | report damaged but its name still there | N | L | M | A; `Run_Reports ALL` if suspected (choice 4c) | 4 |
| 44 | method, family or shared folder lost; software edited | N | M | H | P notice against the roster; S owner reinstalls | 5 |
| 45 | `I_AM_INSTALLABLE` lost or stale | install refuses | M-L | H | A never re-approve by itself | 5 |
| 46 | `records` folder or job log lost | N | M | L-M | A start a new log; invent nothing | 7 |
| 47 | lock deleted while a command still runs | N | L | H | A; the owner's rule stands (never delete a live lock) | 6 |
| 48 | earlier ledger lines damaged, last line fine | N | L | M | A; R if a repair needs them | 1 |
| 49 | grabs or saved copies deleted or damaged | N | M | L-M | A; checked before any repair uses them | 1 |
| 50 | every trace of a game gone | N | L | M-H | A first fill; never claimed as the old history | 1 |
| 51 | results file and ledger agree but hold a wrong draw outside the usual overlap | N | L | H | A; no full re-fetch every run | 6 |
| 52 | a defect in the software itself | by review and tests | U | H | P review, tests; correct and recalculate | 6 |
| 53 | install or update ZIP cut short, altered or wrong | (no ZIPs yet) | M | H | P for phase F: checked against an identity kept outside the ZIP | 8 |
| 54 | backup ZIP damaged or its folder deleted | at restore | M | M | A (the owner: not fussed) | 7 |
| 55 | a whole tree lost, or its settings wrong but plausible | S | L-M | H | S owner recreates it; then a first fill | 5 |
| 56 | disk full, permissions, a file where a folder should be | partly | M | H | S; R once put right; never delete other files to make room | 6 |
| 57 | a repair itself interrupted | new | M if repairs | H | P/R the next run finishes it, or a clear stop | 1 |

## 4. The owner's choices

For each group: **address** (design it in phase D), **accept** (leave as it is) or **defer**. Recommendations are
both AIs' unless marked.

1. **Lost or damaged accepted results** (rows 3-8, 37, 48-50, 57). **Recommended: address.** Put the results file
   and ledger back from a local copy that agrees, otherwise from the whole official history; a history taken anew
   is warned as not proved equal to what was lost; a known conflicting draw still stops. The heart of "it just
   works".
2. **Lost or damaged science** (rows 15, 17, 18, 20, 38, 39). **Recommended: address.** Mostly automatic already;
   add the start-of-job check against the last identity (section 2), so an accidental edit is noticed and that
   method made again, and widen the rebuild to every data fault in a list.
3. **Method establishment and retirement** (rows 21, 22, 40). **Recommended: address.** Put lost or damaged flags
   back from the last identity. If a retirement cannot be known, pass that method over and say so (it must not be
   guessed); if an establishment cannot be known, count from now and say so.
4. **Reports** (rows 30, 41, 42, 43). **Recommended: address 30 and 41; accept 42 and 43.** Two choices for you:
   - **4b. If the record of which reports you wanted is lost:** recommended, make every ranking file again
     (ALL) and the latest workbook, and warn; the other way, LAST only, silently shrinks a tree that held ALL.
   - **4c. A report damaged under its own name:** recommended, accept the small risk (you judged it unlikely);
     `Run_Reports.bat ALL` remakes everything if you ever suspect one. The other way: a checksum on every report,
     more work on every run for a rare fault.
5. **Software and settings** (rows 33, 34, 44, 45, 55). **Recommended: address the noticing only** (a missing
   method or software file is reported against the last identity's roster, with the exact command to put it
   right); never install software by itself, never re-approve it.
6. **True stops, kept** (rows 9-12, 24, 25, 28, 29, 32, 35, 36, 47, 51, 52, 56). **Recommended: accept as stops,
   with clearer messages.** These need your judgement, are outside the system, or protect the PC. v0.1's question 2
   is answered here: after a conflict, no new command; you look into it and act by hand as the manual will say.
7. **Not a concern** (rows 31, 46, 54). **Recommended: accept.**
8. **Install and update ZIPs** (row 53). **Recommended: carry to phase F as a requirement:** before anything is
   installed, the whole ZIP is checked against an identity kept outside it (a hash inside the same ZIP proves
   nothing). Not built in phase D.

**Warnings (both AIs):** ordinary work (catch-up, a new method, an engine rebuild) stays plain information. Abnormal
repairs get a short numbered warning by category, about six: accepted results restored; accepted results taken
anew, not proved; damaged or missing science made again; a method's boundary restored, or not known; report coverage
restored or a fallback used; an unresolved fault, stopped. Each says the game, what was found, what was done, what
is left to do, and whether the work finished. Repeated at the job's end. The exact numbers and words are the
design's.

**Tests (both AIs):** both games offline in the suite with invented data; your live exercises on the real source
OZLOTTO only, in copies of phase C's trees, after the build passes and on your GO.

## 5. What happens next

1. **You** query the register and choose for groups 1 to 8 and choices 4b and 4c (or simply "as recommended").
2. Claude records your choices as the agreed register; the reviewer confirms it in one line.
3. **Then the design specification, on Fable**, from the agreed register only.

END.
