# The design documents reissued for RAT-164, RAT-165 and RAT-166: covering note for the reviewer (v0.1)

11 December 2026, 22:45. By the Claude web chat, on Opus 5.5. The documents RAT-164 asked for before stage B2's
coding (decision log entry 1000; CP1-B03), with the two later decisions that change the same documents: RAT-165, the
concise manual (entry 1019), and RAT-166, one full DEV proof (entry 1028). Documents only: no code, nothing on any PC.
**For the reviewer's focused reading of the change only** (entry 1000: "the reviewer reads only that change").

## 1. The documents

| Part | New version (in `exchange/`) | Blob | SHA-256 | What changed |
|---|---|---|---|---|
| The frame | `Claude_Integrated_Design_Simple_Frame_v0_7_20261211.md` | `205998e8` | `61c93848cfe5ec36d793e36e2780ebed87d02390dbf6487f0f09bcbe62edc1fc` | REQ-16 to REQ-18 lines; points 7, 8; the table's install and release rows; section 5's first point |
| S1 | `Claude_Integrated_Design_S1_Start_And_Installed_Record_v0_6_20261211.md` | `01528c6c` | `713b66dbc9ea0fdf085d3d16fee4188abcf3092510a152fbc839b4947cbd7a2a` | section 4's first line: the record names the release by name and time; no ZIP SHA-256 (the receiver cannot know it) |
| S2 to S5 | unchanged (v0.5, v0.5, v0.4, v0.4) | | | none |
| S6 | `Claude_Integrated_Design_S6_Settings_Names_Backups_Environment_v0_4_20261211.md` | `be0c6a59` | `b42a18a68084631599bb4e949d357ca4ad339809dcd7df37629adf9e7f8f10cd` | `transfer_root` holds the release ZIP; a release's name ends `.zip` |
| S7 | `Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_6_20261211.md` | `aa47a296` | `cbb5e02c9f5d0d76f5aee4d56f86017ba4371e80c4b6a053ffcbb3823db72f00` | sections 0, 1 (one ZIP, its layout, `RELEASE.json`'s membership), 2 (rewritten: unpacking, the release's own check, what it is and is not, the path-and-CRC check for backups only, check-only), 3 (`-B`), 4 (the release's check first), 6 (unpack first; `Copy_From_Backup --check`), 7 (tests), 8 (REQ-18; WD-B04 superseded only as to releases) |
| S8 | `Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_6_20261211.md` | `805bac5f` | `1e2803b754bb27b77352cc88ab8e7c3f58fc7c5d098f316993246773ceb4ae9e` | section 2 (MEASURE; DEV's actual state; `Make_Release` one ZIP); 3 (the `installer\` row; the manual row; B1's one DEV proof, RAT-166); 4 (S7's tests); 5 (RAT-165); 7 |
| The cross-check | `Claude_Integrated_Design_Final_Cross_Check_v0_5_20261211.md` | `0e9800ee` | `d780202fb3e864790bb1347cffab648a514d9598b0e888ee9b4f54f9aeb5da46` | section 1's versions; section 7's count; a new section 11 (the change, the walks read again, the count) |
| The baseline | `Predictive_Randomness_Integrated_Requirements_Baseline_v1_3_CANDIDATE_20261211.md` | `54a39754` | `7505e9ef307c78c98bcc14c39927971040dd516b8014b12658b440502cf7b907` | REQ-17's last point; REQ-18's first point; REQ-19's first point; REQ-20's first and third points; the accepted risks' release row; the owner's words of entry 1000; appendix C (one row); appendix D points 4 and 6. Each place says "(RAT-164)" |

**The baseline v1.3 is a candidate** in `exchange/`. Once you have confirmed its words, Claude puts it into `doc/`
as `Predictive_Randomness_Integrated_Requirements_Baseline_v1_3.md`, byte for byte, with a new index of the design
(the RAT-163 index updated: these versions, and RAT-164 to RAT-166 named), as v1.2 was issued after your
confirmation (entry 965). The RAT-163 index in `doc/` stays as history.

## 2. CP1-B01 to CP1-B03, as made

- **CP1-B01 (truthful wording):** S7 section 2 says what the release's own check is and is not (the unpacked contents
  against `RELEASE.json` and DEV's approval; not the original ZIP's SHA-256, paths or CRCs; not independent of the
  release; a whole release wrong but consistent with itself could pass; a changed risk choice, not a stronger
  check). `RELEASE.json` is read and validated as ordinary data and holds no hash of itself; the membership uses the
  existing parts' file lists, names added only where membership needs them (no second per-file hash list). Every
  shipped file is covered (the start programs, installer, manual and example files). `Install_Release --check`
  checks the unpacked release and says in words that the ZIP's own SHA-256, paths and CRCs were not checked;
  `Copy_From_Backup --check` checks its own release first, then the backup as ratified. The starters and receiver
  run with `-B`. The baseline (REQ-17, REQ-18, REQ-20, the accepted risk) and S1 (the record) say the same.
- **CP1-B02 (one clean extraction):** unpack whole into a new short folder outside every tree; on any error, delete
  and unpack again; never over an earlier release's folder or into a tree; one check that the release folder and
  the target do not contain each other (`--show` included); an entry that is not an ordinary file or folder
  refused where the membership check meets it; no scan of the PC for trees; the fresh tree by the ratified pause
  only (CP-1's second, "own order" workflow is not carried into the design).
- **CP1-B03 (documents and tests):** the documents above; S7's and S8's test lists: one ordinary release made and
  unpacked by Windows' `tar` in a short path; missing, changed and unlisted files (a start program, the installer
  and the manual among them); an invalid `RELEASE.json`; overlap; backups' unsafe and damaged ZIPs kept. No test of
  the removed check, no campaign of corrupt ZIPs.

## 3. Points for you to confirm

1. The baseline v1.3 candidate's words, for its issue into `doc/`.
2. S7 section 2 as the whole statement of the release's check and its limits.
3. `RELEASE.json`'s membership as "the existing parts' file lists, names added only where membership needs them".
4. S8 section 2's "as it happened" sentence on DEV's actual state (entries 1027, 1028), and section 3's RAT-166.
5. That nothing else changed: S2 to S5 untouched; no walk changes its result; the count adds nothing but one
   membership check and one comparison of two folders, as CP-1 said.

END.
