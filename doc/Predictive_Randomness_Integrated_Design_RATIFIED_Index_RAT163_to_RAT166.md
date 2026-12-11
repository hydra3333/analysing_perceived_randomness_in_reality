# The one integrated design (self-repair and ZIPs): RATIFIED, RAT-163, amended RAT-164 to RAT-166

12 December 2026, 00:55. Written by the Claude web chat. **This page is the index of the ratified design as it now
stands.** It adds nothing to it. It replaces, as the index in force,
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_RAT163_Index.md` (11 December 2026), which stays as history.

- **RAT-163** (the owner, 11 December 2026, 00:31; decision log entry 993): the integrated design ratified.
- **RAT-164** (entry 1000): a release is one ZIP, unpacked whole by the owner; the separate SHA-256 file goes; with
  the reviewer's CP1-B01 to CP1-B03.
- **RAT-165** (entry 1019): the operations manual is concise (edition 4).
- **RAT-166** (entry 1028): B1's acceptance is one full, backed-up DEV SAME proof in place of a scratch proof followed
  by DEV's; every criterion and allowance unchanged; MEASURE kept.
- The reviewer's focused reading of the reissued documents: REVIEW PASS, all five confirmations, CP1-B01 to CP1-B03
  closed (`exchange/ChatGPT_RAT164_165_166_Document_Delta_Review_20261212.md`, its commit `66053e33`; entry 1031),
  with one wording correction (N01) made in the frame v0.8.

**Ratifying the design, or amending it, authorised no build, install, test or run. Each build stage needs the
owner's separate GO.**

## 1. The design is exactly these documents

| Part | File | Git blob | SHA-256 |
|---|---|---|---|
| The frame | `exchange/Claude_Integrated_Design_Simple_Frame_v0_8_20261212.md` | `54f4a934` | `9a674a181227a4622ca1d887f1df6a4090f78416959ed01a828b014e17a8cb62` |
| S1 the start of every command; the installed record | `exchange/Claude_Integrated_Design_S1_Start_And_Installed_Record_v0_6_20261211.md` | `01528c6c` | `713b66dbc9ea0fdf085d3d16fee4188abcf3092510a152fbc839b4947cbd7a2a` |
| S2 the results updater | `exchange/Claude_Integrated_Design_S2_The_Results_Updater_v0_5_20261211.md` | `312a672f` | `aff6decd18f81ecbcaff9ce6c0527b2778aba1f5dff3241670d4319cf1189c3b` |
| S3 the research job | `exchange/Claude_Integrated_Design_S3_The_Research_Job_v0_5_20261211.md` | `7d1f740e` | `7aff16b90131a69f136c4436d29fdebf3d32eecb3219c8e33a871db282947831` |
| S4 the reports | `exchange/Claude_Integrated_Design_S4_The_Reports_v0_4_20261211.md` | `beab01ac` | `47aeabeade55884dcd780924a840612af02d5ea884eec32e8d835c03bd483196` |
| S5 retire and reinstate | `exchange/Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_4_20261211.md` | `d533454f` | `d532a10287878557672b9d16be6fef8fa3f418749065e131a34e36e87259c727` |
| S6 settings, names, backups, the environment | `exchange/Claude_Integrated_Design_S6_Settings_Names_Backups_Environment_v0_4_20261211.md` | `be0c6a59` | `b42a18a68084631599bb4e949d357ca4ad339809dcd7df37629adf9e7f8f10cd` |
| S7 the release, the receiver, the checklists | `exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_6_20261211.md` | `aa47a296` | `cbb5e02c9f5d0d76f5aee4d56f86017ba4371e80c4b6a053ffcbb3823db72f00` |
| S8 messages, the first install, the build, tests | `exchange/Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_6_20261211.md` | `805bac5f` | `1e2803b754bb27b77352cc88ab8e7c3f58fc7c5d098f316993246773ceb4ae9e` |
| The final cross-check (the record of how it was checked) | `exchange/Claude_Integrated_Design_Final_Cross_Check_v0_5_20261211.md` | `0e9800ee` | `d780202fb3e864790bb1347cffab648a514d9598b0e888ee9b4f54f9aeb5da46` |

They rest on the requirements baseline **`doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_3.md`**
(blob `54a39754`, SHA-256 `7505e9ef307c78c98bcc14c39927971040dd516b8014b12658b440502cf7b907`; RAT-160, amended by
RAT-161, RAT-162 and RAT-164), issued byte for byte from the candidate the reviewer confirmed. The cross-check v0.5
names the frame v0.7; the frame v0.8 differs from it only by N01. Earlier versions of every part are history, kept
unchanged.

## 2. Accepted by the owner with it, and two readings he was told of

Unchanged from the RAT-163 index, sections 2 and 3: the reports limit after a reports folder is deleted; REQ-17's
reading of a retired method's reason; REQ-22's reading of what the start-of-command check covers.

## 3. What binds the build besides the design

Unchanged from the RAT-163 index, section 4: the owner's standing directions (simplicity first; a rerun, a restore or
a fresh tree for the unlikely; every BAT thin with its Python program; the science rules and safeguards never
weakened); every stage checked against what the working system does today; the reviewer's reading notes and
reviews named there; Claude's check of every existing command. Since then: the owner's testing direction (entry
1004) and the concise manual (RAT-165).

## 4. Where the build stands, and what comes next

- **B1** (S1 to S6, in each tree): batch 1 closed (entry 1005) and its Windows run passed (T048, entry 1015); batch 2
  closed (entry 1024) and its Windows run passed (T049, entries 1026, 1027). **B1's acceptance:** the one full DEV
  SAME proof (RAT-166; S8 section 2 step 1; the manual's section 6.3), with MEASURE, each step on the owner's GO.
- Then **B2** (S7, between trees), **B3** (the owner's live exercise), the first install, the stock-take, Python
  3.15.3 (R-036), then research. Each on the owner's separate GO.

END.
