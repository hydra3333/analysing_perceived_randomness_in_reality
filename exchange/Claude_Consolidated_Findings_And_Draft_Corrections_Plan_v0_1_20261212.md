# Consolidated findings and recommendations, and the draft corrections plan (v0.1)

12 December 2026, 13:10. Written by the Claude web chat on **Fable 5.2**, at the owner's request (13:07), for the
reviewer to check. It brings together Claude's review (`exchange/Claude_Design_Deviation_Review_v0_1_20261212.md`,
entry 1035), the reviewer's audit (`exchange/ChatGPT_Independent_Design_Provenance_Audit_20261212.md`) and its
consolidated response (relayed 13:03), and the owner's decisions (entry 1036; 13:07). **Nothing here is done:** B2 is
on hold, and no document or code is changed until the owner's go.

## 1. Where the two reviews stand

Both AIs reviewed independently and agree. Claude has read the reviewer's consolidated response critically: it adds
no mechanism, state or command, and Claude accepts every point in it. Claude checked each of the reviewer's five
wording findings against the files: all five are right.

## 2. The findings, one list

| # | Finding | Found by | The owner's decision | Both AIs |
|---|---|---|---|---|
| F1 (DP-B01) | The whole receiver runs on the PC's own Python, against entry 934. First written in skeleton v0.1 (M8), made the common receiver in v0.2 (R4), put into the baseline v1.2 (REQ-21) unmarked | the owner; both confirm | CORRECT IT (12:58) | agree |
| F2 | `Copy_From_Backup` runs from the unpacked release; the ZIP requirements v0.9 and the baseline v1.1 had it as the receiving tree's own command; never put to him | Claude | keep it in the release if the reviewer agrees (12:58); the reviewer agrees, so: KEPT | agree |
| F3 | The baseline v1.2 holds two sentences RAT-162 did not decide (F1's and F2's) | Claude; the reviewer confirms | corrected with F1 and F2 | agree |
| L1 | A software difference in a QA or a PROD is always a STOP | Claude | KEEP | agree |
| L2 | A package installed but not on the list counted as a difference | Claude | A WARNING ONLY | agree |
| L3 | A backup has no facts file | Claude | KEEP | agree |
| L4 | Backup and transfer folders must be on a local drive | Claude | allow a network share if easy; otherwise refuse | agree; see section 4 |
| DP-B02 | The correction itself must keep an established tree's lock and backup before the pause writes anything; `--show` never writes | the reviewer | (not yet asked; no change to what he decided) | agree |
| DP-D01 | Baseline REQ-04 still says the chained record files have "their LF form"; RAT-142 made every text file CRLF on disk | the reviewer | wording, to his decision RAT-142 | agree |
| DP-D02 | Baseline REQ-12 and the frame (point 5) still say a lost record of what was asked for means ALL ranking reports; he accepted S4's limit at RAT-163 | the reviewer | wording, to his decision RAT-163 | agree |
| DP-D03 | Baseline REQ-36 still asks that "a wrong, damaged or unsafe release" be refused; RAT-164 changed what is checked | the reviewer | wording, to his decision RAT-164 | agree |
| DP-D04 | Baseline appendix B row 48 (older ledger lines damaged) reads as if any older damage were found; the register said "if noticed" | the reviewer | wording, to the agreed register | agree |
| DP-D05 | The cross-check (section 6) and the frame (section 4, the retire row) say a retire waits until every game's results can be read; S5 defers the missing game's draw and asks nothing for a reinstate | the reviewer | wording, to the ratified S5 | agree |

## 3. Two points put to the owner at 13:03; his answer (13:07): "i like that"

Claude takes that as his lean; both go on the list he approves with RAT-167.

- **A. `Copy_From_Backup --check` in two forms** (the reviewer's recommendation, which Claude accepts over its own
  earlier "always name a tree"): `--check <backup>` alone makes the path-and-CRC check and shows the backup's facts,
  on the PC's own Python, so that a backup can be checked for a restore when no tree is healthy; `--check <backup>
  <tree>` also checks that each game's pair is accepted, on that named tree's `.venv`. It always says whether the
  pairs were checked. No tree is ever found or borrowed unasked.
- **B. One ordering reading, for a copy of software or of both whose environment must pause:** before anything is
  written, everything that needs no `.venv` is checked (the ZIP; the backup's software against the installed record
  it carries); an established tree is locked and backed up; the pause puts in only the environment pairs, taken from
  that already checked software; after his rebuild, the accepted pairs and each game's record are checked before any
  software or data is replaced. A backup that fails then is refused; the tree holds only the changed environment
  pairs, and he reruns with another backup or restores the backup made before the pause. A copy of data alone never
  pauses and is checked whole first.

## 4. One thing found while drafting the plan: L4 is not free

His decision on L4 was "allow network share ... if easy otherwise refuse". The code change is small (a few lines of
one function). **But that function is in `src/research/settings.py`, which is an engine file:** changing it changes
the engine's fingerprint, so DEV would calculate everything again and the standing proof (the manual's 6.3) would be
due once more, about forty minutes of his time. Nothing else in these corrections touches the engine: L2 can be made
in the installer, in DEV's release command and in the dependency script (a root file), leaving
`src/research/package_list.py` as it is.

**Recommendation:** by his own test, L4 is not easy now. Keep refusing a network share in this round, and make the
change the next time the engine changes for another reason, when it costs nothing extra (recorded as owed).
`Make_Release <folder>` with a folder named can already write to any folder outside DEV, a share included, so a
release can go straight to a share today; only the settings' `backup_root` and `transfer_root` are held to a local
drive. **His call:** defer (recommended), or do it now with one more DEV SAME proof.

## 5. The draft corrections plan

### 5.1 Documents (first; on the owner's go; written on Fable)

| Document | Becomes | What changes |
|---|---|---|
| The baseline | v1.4 (candidate in `exchange/`, into `doc/` at RAT-167) | REQ-21: the PC's own Python makes only the first checks and the pause, the tree's own `.venv` Python runs the release's receiver for the rest; an extra package is a warning only (L2). Appendix D note 6 and REQ-25: the copy runs from the unpacked release, as his decision of 12 December (F2); the ordering reading B. REQ-18 and REQ-27: check-only in two forms (A). REQ-04 (DP-D01), REQ-12 (DP-D02), REQ-36 (DP-D03), appendix B row 48 (DP-D04). His decisions of 12 December added to its table. Every changed place marked with what decided it |
| The frame | v0.9 | section 3 points 7 and 8 (which Python; the pause's order, DP-B02); point 5 (DP-D02); section 4, the retire row (DP-D05) and the install and copy rows; section 5, the copy named as his decision |
| S1 | v0.7 | section 4, one sentence: the remedy needs the release and either a usable `.venv` or the pause |
| S6 | v0.5 | section 4: an extra package is a warning; `Make_Release` refuses for a missing or wrong listed package or Python, not for an extra one. L4 as he decides |
| S7 | v0.7 | sections 1 to 3 (the two stages; `--show` when the environment is not ready says only that it would pause and why); section 2 and 6 (check-only in two forms); section 5 (the ordering reading B); section 7 (the tests) |
| S8 | v0.7 | section 4: the tests of the two stages; nothing else |
| The cross-check | v0.6 | row C-13; the walked sequences that pass through the pause; section 6 (DP-D05) |
| The index | a new one, RAT-163 to RAT-167 | the versions in force |
| The manual (DEV; a root file) | edition 4, revised | section 11 and Appendix A: which Python does what; the two forms of `--check`; section 5: an extra package |

**With them, the list he approves (the new rule), in plain words, drafted now so that it can be checked:**
1. The installer's first part runs on the PC's own Python; the rest on the tree's own `.venv` (restores entry 934).
2. The copy command stays in the unpacked release (his decision of 12 December; a change from the ZIP requirements).
3. A software difference in a QA or a PROD stays a STOP (L1, his keep).
4. A package not on the list is a warning only (L2, his decision; changes B1 batch 2's B2-B02).
5. A backup has no facts file (L3, his keep).
6. Backup and transfer folders stay on a local drive for now (L4, if he accepts section 4), or are opened to shares.
7. `--check` on a backup works without a tree; the accepted pairs are checked only when a tree is named (A).
8. A copy of software or of both that must pause checks the backup's results after the pause, before replacing
   anything else (B).
9. Five wording corrections that change no behaviour (DP-D01 to DP-D05), each to a decision already made.

### 5.2 Does B2's code need changing? Yes, in part (Claude's assessment of its own four commits)

In full, file by file: `exchange/Claude_Build_B2_Assessment_Under_The_Corrections_v0_1_20261212.md`. In short:

| Commit | What | Stands, or changes |
|---|---|---|
| `a67db2a2` | the reader loads numpy only when a view is built | **REVERSED.** `src/` is then byte for byte B1's accepted engine; the engine's fingerprint must read `c02ca880...` again, checked at the code review |
| `41786ef4` | `Make_Release`, the release's layout, its own check, the backup ZIP check | stands, but for one line: DEV's environment check no longer refuses for an extra package (L2) |
| `9aba7980` | the receiver, the planner, the copies, the start programs, 40 tests | **reworked in part.** The first stage (the PC's own Python) keeps the release's own check, the check of the target and the environment's check, and gains the lock, the backup and the pause; it imports nothing that needs numpy. It then starts the tree's own `.venv` Python on the release's receiver and waits for it without ever ending it, passing its exit code on. The receiver, the planner, the statuses, the installed record and the job stand. The copy gains the two forms of `--check` and the ordering B. The two tests that ran a start program with numpy made unimportable become tests of the first stage; new tests of the hand-over |
| `040531a2` | the manual's section 11, the example settings, DEV's README | the manual revised as in 5.1; the rest stands |

**Also changed, outside B2:** `install_upgrade_dependencies_into_venv.py` (a root file of B1 batch 2): a package not on
the list is said as a warning and no longer makes the script report failure (L2). No file under `src/` changes
(unless he chooses L4 now).

### 5.3 The order

1. The owner's go for the documents. Claude writes them (Fable), with the list of 5.1.
2. The reviewer's focused reading of the amendments and of the list. The owner ratifies (RAT-167).
3. On his separate go: B2 reworked (Opus), as separate commits; targeted tests while coding, then the whole cloud
   suite once.
4. The reviewer's code review of all of B2 (it has read none of it yet), the engine's fingerprint among its checks.
5. On his go: the suite on his PC by the local runner (TASK_T050); `Make_Installable INFRA` and the flag committed
   (the root files and the installer changed; the engine did not, so nothing is calculated again and no DEV SAME
   proof is due).
6. B3, his live exercise; then the first installs, each on its own go.

### 5.4 What is deliberately not done

No second DEV SAME proof (unless an engine file changes). No change to S2 to S5 or to B1's accepted engine. No new
command, record, state or marker. No discovery or borrowing of a tree. No network machinery.

## 6. How the process went (Claude's note)

The owner caught this by asking a plain "why" about one sentence of an explanation. Neither AI's reviews had caught
it in two days, because each later paper was checked against the paper before it, not against his decision. The
new rule (a list of differences he approves) is the right repair; both reviews were quick and agreed without a
second round, which suggests the rest of the design's trail is sound.

END.
