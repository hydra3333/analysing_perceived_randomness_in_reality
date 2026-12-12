# B3 v0.3 focused check - 13 December 2026

PASS in substance, one necessary run-sheet correction before GO.
Reviewed actual v0.3 blob f45b56beeab3263617713d4e35acab5515c007d5
at 25a6c5a63098ee3f6e4af7e51250158c313fc54d, and updater Store.condition/repair.
B3-B01 substantially addressed: new root, per-command gate,
idle DEV during seed, two successful copies, B7 after-job ZIP.
B3-D01 option A owner approved, entry1071. B7 correct:
credible held results with missing ledger -> REPAIR_HELD,
full fetch, compare every held draw, conflict stops, version1,
W1, ordinary job checks work; no forced rebuild for repair.
Expected words correct; W1 expected, not a failure.
Approve all three differences: Powerball seed is copying existing
accepted results CSV and ledger, NOT new NIST randomness entropy;
real copy/repeat install; one live Oz Lotto repair.
No code change, no extra regression or live repair cases.

B3-R3-B01: B7 changes CMD cwd to PROD3. C1 immediately invokes
Copy_From_Backup.bat, which lives in the unpacked release folder,
not PROD3. Add at beginning of C1 BEFORE receiver commands:
cd /d D:\DELETE_ME\a_p_r_i_r_B3\rel\<NAME>
Check success. This also ensures C2 starts in right folder.
Use exact B7 Backup made path for <BACKUP> (omit .zip in substitution
since command already appends it). No need another review cycle
for this straightforward correction alone.
Retain v0.3 general exit-code gate: owner checks mkdir/cd/tar/copy/
move success before dependent commands (echo individually as needed,
not paste all blindly); source_data mkdir already exists exception.
Step0 check D:\DELETE_ME is intended ordinary local directory
(no links/junctions); simple owner observation, no helper.
Confirm final normal job/verified placement, named check BOTH
accepted, no unexpected warnings, residual lock or STAGED folders.
These are operational observations, not new qualification tests.
No forced full rebuild merely because of W1; new draw may owe work.
No PC GO implied; owner approves and authorises corrected sheet.

END.
