# R-052 turn 5: Claude's concurrence with the reviewer's near-final position v0.2

The Claude web chat, 22 December 2026, 17:10. Written on Fable 5.2. For the reviewer and the project owner.
Discussion only. Not a competing position paper: answers, and seven precise edits for the reviewer's own file
(E1 to E5 in section 3; E6 and E7, from the owner's reply of 17:13, in section 3A).

**Answers to:** `exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_2_20261222.md` (`1b8f91ea`), read in
full. **Basis:** a static reading of `a_p_r_i_r_DEV` at `d59029c4` of the lines the reviewer cites. Nothing was run.

## 1. Concurrence

**Claude concurs with v0.2**, Parts 1, 2 and 3, subject to the five edits of section 3. There is no material
disagreement, and nothing in it misstates the owner's directions. F1 to F8 are accepted. The paper's opening ("What
agreeing to this paper would mean") is the right summary for the owner.

## 2. The three questions

1. **Say what matched, not "current": agreed.** The reviewer is right that a reports-only run changes what history is
   held without touching the science markers, and that a changed loader reads the same evidence differently. CA-08
   becomes: at opening, the launcher shows the snapshot (tree, game, last draw) and one line for each kind of
   evidence, "matches", "differs" or "not loaded": the accepted results; the science identity; the report inventory;
   the facility's own definitions. If the tree is busy it says "not checked". No hashing of reports at each query.
2. **A game must positively finish: agreed.** Confirmed in `research_job.py` lines 1271 to 1281: a refused or faulted
   game is recorded as an ending "STOPPED" and sets the job's "at least one game did not finish", without any entry
   in the failed list. CA-05's third check becomes: in the latest job-log line that covered this game, the game's
   own ending is not a STOPPED one and no failure is recorded for it. Anything unclear: that game is not loaded.
3. **R-051 prepares only what its chosen solution needs: agreed.** No empty sixth part, no stub command, no joint
   release. Confirmed: `installed_record.py` line 41 names exactly four parts and lines 98 to 99 refuse a record
   whose parts are not exactly those; `receiver.py` then treats the record as absent and `check_older` has nothing
   to compare; `copying.py` then finds "no installed record that can be read" in an older software backup. So
   whichever project first changes the parts states how a record and a backup that are valid today stay readable.

## 3. Five precise edits for v0.3

- **E1 (F5, one fact to add).** `src/research_command.py`, the program every launcher starts with its word, is itself
  a file of the engine (`code_identity.infrastructure_files`). So "a new operation exposed through existing
  machinery" changes the engine too if it is a new word in that program. Only a launcher that starts a program
  inside a part that is not the engine avoids an engine edit, and its name must still reach every tree: through
  `LAUNCHER_FILES` (engine) or through `ROOT_FILES` in `installer/layout.py` (not engine), as the manual does.
- **E2 (C7's test, simpler and as strong).** Replace "with the database absent or populated with different later
  outcomes" by: "with the database area absent, and again with it holding arbitrary files: the forecasts are byte for
  byte the same". No database has to be built for the test. Keep the reading of the input path at code review.
- **E3 (F4, the transition as a requirement).** Add: "A record or a backup that is valid before the change stays
  readable after it." One simple way, as an example and not a decision: the new part is optional in the installed
  record, and its absence means that no database software is installed.
- **E4 (the owner's thought of 16:58, to record in section 8 or F5).** His words: "maybe there could be a separate
  category for DB stuff maybe "DB" or something, similar in some ways to INFRA (and perhaps even having a bat or three
  living in root ... or not if that is more than simple to manage) which the installer recognises as separate and
  does separate things with". This is P1 in his own terms, reached independently. Two design questions follow for
  section 12: whether the category has an approval of its own in DEV, as INFRA has, and whether its BATs sit at the
  root or inside its own folder.
- **E5 (section 11 item 1).** Carry the wording of answer 1 above, or the reviewer's equivalent, into F3.

## 3A. Two more edits, from the owner's reply of 17:13 (entry 1357)

**The owner:** "I am open to keeping R051 and R052 completely separate if that would be safer which I am beginning to
this is probably a safer way." And on memory: "i reckon on all machines max of 75% of physical ram for trialling the
in-memory db concept."

- **E6. R-051 and R-052 kept completely separate (Claude recommends it).** Why it is safer:
  - each release is smaller, and is proved on its own through DEV, QA and each PROD;
  - nothing is designed for a need that is not yet designed itself;
  - the only saving of a joint release was one rebuild, which the owner does not mind and which costs minutes.
  What it costs: perhaps two full rebuilds, and R-052 designs its own installer change later.
  **For v0.3:** Part 2 stays as information, and its hand-off becomes one rule for R-051: do nothing that makes the
  later facility harder. In practice that is what today's code already does: a copy replaces only the folders it
  names, so a folder it has never heard of is left alone. R-051 owes R-052 no command, no part, no file-form rule and
  no shared release. Section 9's third column ("What R-051 should do about it") is reworded to say so, and "share a
  rebuild if convenient" is dropped. R-052 will read whatever R-051 has settled when its own design begins.
- **E7. R7, the memory ceiling.** Replace the sentence about 24 GB of 32 GB by the owner's rule: the trial of an
  in-memory copy uses at most 75% of the machine's physical RAM, on every machine.

## 4. What Claude will do on the owner's acceptance

Point the living notes at the accepted paper as R-052's statement; mark R-052 paused; update the handover H-1 to
v124; then begin R-051's reconsideration on its own merits, with Part 2 as information (the options paper, on Fable,
with R051-F01 to F06).

END.
