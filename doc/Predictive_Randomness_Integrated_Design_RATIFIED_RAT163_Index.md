# The one integrated design (self-repair and ZIPs): RATIFIED, RAT-163

11 December 2026, 00:33. **Ratified by the project owner at 00:31 on 11 December 2026 (RAT-163, decision log entry
993):** "YES I ratify the integrated design, including the reports limit (RAT-163)". Both AIs had concurred (entry
992). This page is the index of the ratified design. It adds nothing to it. Written by the Claude web chat.

**Ratifying the design authorised no build, install, test or run. Each build stage needs the owner's separate GO.**

## 1. The ratified design is exactly these documents

| Part | File | Git blob | SHA-256 |
|---|---|---|---|
| The frame | `exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md` | `5222a973` | `2b23c612ce02e1a3a00cf9c81dc26d94a21c970b26621d80c02b9419526ad2b0` |
| S1 the start of every command; the installed record | `exchange/Claude_Integrated_Design_S1_Start_And_Installed_Record_v0_5_20261211.md` | `6a74c0c9` | `dd500c99be4f12b9ee0db4097e92db37b968dbf29708d0e1baf83204e91c395e` |
| S2 the results updater | `exchange/Claude_Integrated_Design_S2_The_Results_Updater_v0_5_20261211.md` | `312a672f` | `aff6decd18f81ecbcaff9ce6c0527b2778aba1f5dff3241670d4319cf1189c3b` |
| S3 the research job | `exchange/Claude_Integrated_Design_S3_The_Research_Job_v0_5_20261211.md` | `7d1f740e` | `7aff16b90131a69f136c4436d29fdebf3d32eecb3219c8e33a871db282947831` |
| S4 the reports | `exchange/Claude_Integrated_Design_S4_The_Reports_v0_4_20261211.md` | `beab01ac` | `47aeabeade55884dcd780924a840612af02d5ea884eec32e8d835c03bd483196` |
| S5 retire and reinstate | `exchange/Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_4_20261211.md` | `d533454f` | `d532a10287878557672b9d16be6fef8fa3f418749065e131a34e36e87259c727` |
| S6 settings, names, backups, the environment | `exchange/Claude_Integrated_Design_S6_Settings_Names_Backups_Environment_v0_3_20261211.md` | `d635a343` | `e40c74935187de23c3a5236e9aa6227619866f17db956c233dd071e009610a30` |
| S7 the release, the receiver, the checklists | `exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_5_20261211.md` | `1558d65d` | `894506e76db744a6043294522b778bf6bedaf091bf3ecece694af0580cc20307` |
| S8 messages, the first install, the build, tests | `exchange/Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_5_20261211.md` | `4d679611` | `2fc01b11c11393c2830072042bee36ddfafdd6198c88e95ddcc911af423dc117` |
| The final cross-check (the record of how it was checked) | `exchange/Claude_Integrated_Design_Final_Cross_Check_v0_4_20261211.md` | `10834bca` | `2a9c2fc4cabc42a5d6c1156614abd5944d7a6c8c257bee5e54e9ceb8c7ac9a21` |

They rest on the requirements baseline `doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_2.md` (RAT-160,
amended by RAT-161 and RAT-162). Earlier versions of every part are history, kept in `exchange/` unchanged.

## 2. Accepted by the owner with it

After a game's whole reports folder is deleted, its record with it, the next run makes LAST (or what was asked for)
and names the commands that bring back the rest: `Run_Reports ALL`, `Run_Reports ALL --workbooks` and `Run_Reports
DRAW n`. Every report and workbook can be made again; only the owner's former selection of historical workbooks is
not known. This is how the system behaves today.

## 3. Two readings the owner was told of

1. REQ-17: a release carries a retired method's reason in DEV's words, never a draw. It is used only when an install
   itself retires the method or settles a garbled retirement file; a method validly retired in both keeps its own
   reason and boundaries (entry 913).
2. REQ-22: the check at the start of every command covers what runs. The manual and the example settings files stay
   under DEV's approval of every release (entry 402), but are outside that check.

## 4. What binds the build besides the design

- The owner's standing directions: simplicity first, complexity only where warranted; a rerun, a restore or a fresh
  tree is the remedy for the unlikely; every BAT thin, with a Python program beside it; the science rules and the
  safeguards never weakened.
- **The lesson of 10 and 11 December: every stage is checked against what the working system does today** (today's
  manual, its commands and options, the procedures it gives the owner), not only against the requirements.
- The reviewer's reading notes SF-C01 to SF-C06 and WD-C01 to WD-C03, and the readings in its reviews:
  `exchange/ChatGPT_Integrated_Whole_Design_Review_v0_1_20261210.md`,
  `exchange/ChatGPT_Whole_Design_Focused_Review_And_Command_Check_20261210.md`,
  `exchange/ChatGPT_Design_Confirmation_And_Proportionality_Check_20261211.md` (its sections 2 and 3 above all) and
  `exchange/ChatGPT_Integrated_Design_Final_Concurrence_20261211.md`.
- Claude's check of every existing command:
  `exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.

## 5. What comes next (S8, sections 2 and 3)

Build in three stages, on Opus 5.5 (High), each with its review, its tests on the owner's PC by the local runner,
and the owner's GO: **B1** in each tree (S1 to S6), accepted in DEV by the proof that the new engine moved no
science; **B2** between trees (S7); **B3** the owner's own live exercise. Then the first install; the stock-take;
Python 3.15.3 (R-036); then research.

END.
