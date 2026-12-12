# The one integrated design (self-repair and ZIPs): RATIFIED, RAT-163, amended RAT-164 to RAT-167

12 December 2026, 16:30. Written by the Claude web chat. **This page is the index of the ratified design as it now
stands.** It adds nothing to it. It replaces, as the index in force,
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT166.md` (12 December 2026, 00:55), which
stays as history, as does the RAT-163 index before it.

- **RAT-163** (the owner, 11 December 2026, 00:31; decision log entry 993): the integrated design ratified.
- **RAT-164** (entry 1000): a release is one ZIP, unpacked whole by the owner; the separate SHA-256 file goes.
- **RAT-165** (entry 1019): the operations manual is concise (edition 4).
- **RAT-166** (entry 1028): B1's acceptance is one full, backed-up DEV SAME proof (passed, entry 1032; B1 accepted,
  entry 1033).
- **RAT-167** (the owner, 12 December 2026, 16:21; entry 1048): the corrections of 12 December, ratified with **the
  list of differences v0.3** he approved (his rule of entry 1036). In short: which Python runs an install or a copy,
  back to his decision of entry 934 (two stages; the pause stops and is run again); `Copy_From_Backup` in the
  release; a backup checked in two forms; an extra package a warning only; L1, L3 and L4 his decisions; five wording
  corrections; the BAT rule clarified (a simple BAT alone; no placeholder or pass-through Python program); for B1's
  fix only, a cold read of the engine difference by both AIs in place of a second DEV proof; and B1's fix as a stage
  of its own before B2's rework, with the handovers updated before the next step. The reviewer's final pass:
  entries 1046, 1047 and its relay of 16:18 (recorded in entry 1048).

**Ratifying the design, or amending it, authorised no build, install, test or run. Each build stage needs the
owner's separate GO.**

## 1. The design is exactly these documents

| Part | File | Git blob | SHA-256 |
|---|---|---|---|
| The frame (v0.9 r2) | `exchange/Claude_Integrated_Design_Simple_Frame_v0_9_CANDIDATE_r2_20261212.md` | `2a53a4f5` | `a8a7db7ab62e20293d5743ddf6119a7372716135dcfd183bd6f2903e52473d09` |
| S1 the start of every command; the installed record (v0.7 r1) | `exchange/Claude_Integrated_Design_S1_Start_And_Installed_Record_v0_7_CANDIDATE_r1_20261212.md` | `346d42a0` | `9ee79f445d2915df220d30d9df2c8004c2ab2537c02bc3c54bffff265fdf26eb` |
| S2 the results updater (v0.5) | `exchange/Claude_Integrated_Design_S2_The_Results_Updater_v0_5_20261211.md` | `312a672f` | `aff6decd18f81ecbcaff9ce6c0527b2778aba1f5dff3241670d4319cf1189c3b` |
| S3 the research job (v0.5) | `exchange/Claude_Integrated_Design_S3_The_Research_Job_v0_5_20261211.md` | `7d1f740e` | `7aff16b90131a69f136c4436d29fdebf3d32eecb3219c8e33a871db282947831` |
| S4 the reports (v0.4) | `exchange/Claude_Integrated_Design_S4_The_Reports_v0_4_20261211.md` | `beab01ac` | `47aeabeade55884dcd780924a840612af02d5ea884eec32e8d835c03bd483196` |
| S5 retire and reinstate (v0.4) | `exchange/Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_4_20261211.md` | `d533454f` | `d532a10287878557672b9d16be6fef8fa3f418749065e131a34e36e87259c727` |
| S6 settings, names, backups, the environment (v0.5 r1) | `exchange/Claude_Integrated_Design_S6_Settings_Names_Backups_Environment_v0_5_CANDIDATE_r1_20261212.md` | `aa256b4d` | `a6424343f80ae27d580ec1e26e229375098733d6e6b98a488317f3e87f728768` |
| S7 the release, the receiver, the checklists (v0.7 r2) | `exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md` | `c57fa47f` | `f7ea6ac692af07d46411b7f0bd439f5d651a2c87e5fb26c5c55c3d2c3cd22764` |
| S8 messages, the first install, the build, tests (v0.7 r2) | `exchange/Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_7_CANDIDATE_r2_20261212.md` | `d3644b46` | `d7e53db98d88d329d8133a971b9891ca6ab7e68facde363c711eaf6e6fa8c43d` |
| The final cross-check (the record of how it was checked) (v0.6 r2) | `exchange/Claude_Integrated_Design_Final_Cross_Check_v0_6_CANDIDATE_r2_20261212.md` | `b76a5a27` | `3126ea7561c5c9918f7a92f57a7a44124cf4edf32bf92b74b651a2f317aec1dc` |
| The list of differences the owner approved (RAT-167) (v0.3) | `exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md` | `ed5ccee6` | `c5af69527e9c09bf048eefa5ea129f9e1cb3bbf72ed0e042a413789eeb6c1a6c` |

They rest on the requirements baseline **`doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4.md`**
(blob `c02f3b3e`, SHA-256 `b132f1a900dfe610114cc7f670cb8a3e756a4f9274242628437a7d871fc01e98`;
RAT-160, amended by RAT-161, RAT-162, RAT-164 and RAT-167): the candidate r1
(`exchange/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4_CANDIDATE_r1_20261212.md`) with only its
title's status words and one paragraph naming the ratification changed. Papers that name the list of differences
v0.1 or v0.2 are read with v0.3. Earlier versions of every part are history, kept unchanged.

## 2. Accepted by the owner with it, and two readings he was told of

Unchanged from the RAT-163 index, sections 2 and 3: the reports limit after a reports folder is deleted; REQ-17's
reading of a retired method's reason; REQ-22's reading of what the start-of-command check covers.

## 3. What binds the build besides the design

Unchanged from the RAT-163 index, section 4, with one change: the owner's standing directions (simplicity first; a
rerun, a restore or a fresh tree for the unlikely; the science rules and safeguards never weakened), **with the BAT
rule as clarified by RAT-167** (a simple BAT alone; a thin BAT starting the program that does the work; no
placeholder or pass-through Python program) in place of "every BAT thin with its Python program"; every stage
checked against what the working system does today; the reviewer's reading notes and reviews named there; Claude's
check of every existing command; the owner's testing direction (entry 1004); the concise manual (RAT-165); and his
rule that every paper put to him carries its list of differences (entry 1036).

## 4. Where the build stands, and what comes next

- **B1** (S1 to S6, in each tree): ACCEPTED (entry 1033) on the DEV SAME proof (entry 1032).
- **B2** (S7) was coded and is ON HOLD, not reviewed (entries 1034 to 1036); its rework follows B1's fix.
- **Next: B1's fix** (S8 section 3, RAT-167): on the owner's separate coding GO, after the handovers are updated;
  its own review with both AIs' cold read of the engine difference against `f4be2260`; its suite on his PC; his
  acceptance; the handovers updated. Then **B2's rework**, its review and suite, a new INFRA flag; **B3** (the
  owner's live exercise); the first install; the stock-take; Python 3.15.3 (R-036); research. Each on the owner's
  separate GO.

END.
