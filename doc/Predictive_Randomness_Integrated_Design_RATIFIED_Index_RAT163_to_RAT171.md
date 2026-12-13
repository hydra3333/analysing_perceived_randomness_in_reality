# The one integrated design (self-repair and ZIPs): RATIFIED, RAT-163, amended RAT-164 to RAT-171

13 December 2026, 21:22. Written by the Claude web chat. **This page is the index of the ratified design as it now
stands.** It adds nothing to it. It replaces, as the index in force,
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT170.md` (13 December 2026), which stays as
history, as do the indexes before it.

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
- **RAT-169** (the owner, 13 December 2026, 09:34; entry 1076): the correction after B3's STOP at its step B3, with
  **the list of differences v0.6** (lines 26 and 27): a paused folder may also hold the dependency script's record
  (`transitory_data`); the pause's last instruction names a new command window. The reviewer's focused PASS (entry
  1076).
- **RAT-171** (the owner, 13 December 2026, 21:13; entry 1106): **plain environment scripts**: the proposal
  `exchange/Claude_Plain_Environment_Scripts_Proposal_v0_1_20261213.md` with its seven differences, as corrected for
  the reviewer's CONDITIONAL PASS (`a52e3baa`), carried into the design by the RAT-171 amendment below (with an eighth
  difference put to the owner with the code).
- **RAT-170** (the owner, 13 December 2026, 16:51; entry 1097): **no prescribed Python or package versions**. The
  proposal `exchange/Claude_Python_Version_Removal_Proposal_v0_3_20261213.md` with its eight differences (section 6),
  less the end-of-run version printing, read with his clarification of the outcome (entry 1096); carried into the
  design by the amendment paper below, which governs where a document says otherwise (REQ-21 replaced whole). The
  reviewer's reviews of v0.1 and v0.2 (entries 1090, 1094); his GO to code (entry 1098).
- **RAT-168** (the owner, 12 December 2026, 22:51; entry 1065): the corrections from B2's consolidated review,
  ratified with **the list of differences v0.5** he approved (lines 21 to 25): a backup unpacked once per command and
  shared by both stages, in a folder the command makes and removes (a failed removal named); refusals that give the
  fault and numbered steps with a complete example (option (a): early start-up refusals point to the manual); advice
  to use the latest approved release; the receiver checks versions and warns of extras, consistency being the
  dependency script's (one line in REQ-21). The reviewer's passes:
  `exchange/ChatGPT_B2_R2_Final_Confirmation_20261212.md` (entry 1064), after its reviews of entries 1060 and 1063.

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
| S7 the release, the receiver, the checklists (v0.7 r5) | `exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r5_20261213.md` | `b21bc3c7` | `eee5056a760c489dbee06db6c9712a8aa557c0e2db5799ab44d867c145dfc20f` |
| S8 messages, the first install, the build, tests (v0.7 r2) | `exchange/Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_7_CANDIDATE_r2_20261212.md` | `d3644b46` | `d7e53db98d88d329d8133a971b9891ca6ab7e68facde363c711eaf6e6fa8c43d` |
| The final cross-check (the record of how it was checked) (v0.6 r2) | `exchange/Claude_Integrated_Design_Final_Cross_Check_v0_6_CANDIDATE_r2_20261212.md` | `b76a5a27` | `3126ea7561c5c9918f7a92f57a7a44124cf4edf32bf92b74b651a2f317aec1dc` |
| The list of differences the owner approved (RAT-167) (v0.3) | `exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md` | `ed5ccee6` | `c5af69527e9c09bf048eefa5ea129f9e1cb3bbf72ed0e042a413789eeb6c1a6c` |
| The list of differences the owner approved (RAT-168) (v0.5) | `exchange/Claude_RAT168_List_Of_Differences_v0_5_20261212.md` | `5467b652` | `149d80e9991bfd57710421428de9a775980d3b142d4aec136dc785e910e26b04` |
| The list of differences the owner approved (RAT-169) (v0.6) | `exchange/Claude_RAT169_List_Of_Differences_v0_6_20261213.md` | `498ff6ed` | `7d1dede9dc0b02ec45735a5ec8194624eaee996ac833819e30aaa3e05dd958a1` |
| The amendment for RAT-170 (no prescribed Python or package versions) (v0.1) | `exchange/Claude_RAT170_Amendment_No_Prescribed_Versions_v0_1_20261213.md` | `c6cd191b` | `cb6f446cc100a7654f586a83fc10576d599d12ab25872b2081b5d24fae5f898a` |
| The amendment for RAT-171 (plain environment scripts) (v0.1) | `exchange/Claude_RAT171_Amendment_Plain_Environment_Scripts_v0_1_20261213.md` | `ee17c095` | `c131db29aecbd960b4e143fc922cf2a2f2f4c13b240c1b28879ae1b29ce01e48` |

They rest on the requirements baseline **`doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4_r1.md`**
(blob `8f931ccd`, SHA-256 `6bf0b1828826bde677a876bd30cfa711a3be12808b76a8c2a238a1269f80875c`;
RAT-160, amended by RAT-161, RAT-162, RAT-164, RAT-167 and RAT-168): the candidate
(`exchange/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4_r1_CANDIDATE_20261212.md`) with only its
title's status words and one paragraph naming the ratification changed. Papers that name the list of differences
v0.1 or v0.2 are read with v0.3; papers that name v0.4 are read with v0.5; papers that name S7 v0.7 r3 or r4 are
read with r5. **Every part is read with the RAT-170 amendment and then the RAT-171 amendment, which govern where it
says otherwise** (the baseline's REQ-21 is replaced whole by RAT-170's section 1, as RAT-171 amends it). Earlier
versions of every part are history, kept unchanged.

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

- **B1**, its fix, **B2** and **B3**: ACCEPTED. **QA** (`G:\a_p_r_i_r_QA`) and **PROD** (`G:\a_p_r_i_r_PROD`) on the
  3900X: ACCEPTED (entries 1083, 1097). **RAT-170** (no prescribed versions): ACCEPTED (entry 1104); all three trees
  on Python 3.15.3 by the owner's own steps (entries 1103, 1105).
- **RAT-171** (plain environment scripts): coded (entry 1107), reviewed (entries 1109, 1111) and **ACCEPTED** by
  the owner with its pip-only deviation (entry 1114), after parts D (DEV SAME), R (the release
  `RELEASE_3900X_20261213_221857` installed into QA and PROD) and Q (the two BATs in full in QA). **The build and
  install phase is complete.** **Deferred:** the PROD on the i5; Phase E's stock-take; Scheduled Tasks.
  (This status line alone was corrected on 13 December 2026, decision log entry 1116; it was written at 21:22,
  before the acceptance. Nothing else in this index changed.)

END.
