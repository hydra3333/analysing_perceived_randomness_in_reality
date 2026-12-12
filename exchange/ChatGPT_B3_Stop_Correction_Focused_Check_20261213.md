# B3 STOP correction - focused independent review, 13 December 2026

REVIEW PASS. Recommend RAT-169 and restart B3 on owner's GO.
Reviewed actual commit 6309eaa045a4b588a0287941627c29c7a0aca7cd
and entry1075 at fd491193e8328b51bbc8d609e30b06f636e8e880.
Only three DEV files changed: receiver.py, manual, release tests.
Net DEV delta since accepted d4b9b079 is these plus INFRA flag.
No src/ scientific code, updater, reporting, worker or lock changes.

Root cause independently confirmed at B3 STOP: dependency script's
normal transitory_data/dependency_snapshots record was excluded by
find_target's PAUSED top-level membership check. Added single name
DEPENDENCY_RECORD_FOLDER to allowed set, retaining six environment
files required, existing settings/role/lock and all other checks.
No new state, content scan or mechanism. Appropriate ordinary trust
in transitory_data, as agreed; no other top-level name admitted.
New instruction 6 correctly requires NEW CMD window because
create_venv.bat activates its environment. Applies to both receivers
using shared instructions. Actual B3 rerun sheet must have owner
open fresh CMD (not child inheriting activated shell), return to
unpacked release folder, confirm no active .venv, before each
stage1 rerun after PROD3 and QA3 dependency setup. No extra code guard
required. This is an operational clarification.

Tests: shared fixture now creates same snapshot path as dependency
script, stand-in content adequate for classification. Dedicated test
checks pause and new instruction, PAUSED with snapshot, unrelated
top-level file refused, resume success and record retained. Appropriate
focused coverage. Claude reports targeted90 OK; reviewer read actual
patch, did not independently execute suite or compute fingerprints.
B3 rerun supplies real Windows handover evidence; no full T052 or
additional SAME proof needed. First B3 run remains STOP historical.

S7 r5 blob b21bc3c7561c1d998fed5372a7741791e7d7c010:
checked against accepted r4 d9d22c90; header and two relevant
section3 changes only. List v0.6 blob498ff6ed7ee1a18f500fd061f73dcf6ad5f2fa5b:
items26/27 accurate, older list continues unchanged.
Manual11.2 correctly describes both corrections.
No requirements baseline change needed; publish updated ratified
index after owner RAT169. B1 and B2 earlier acceptance evidence
retained, focused correction accepted after owner's ratification.

Expected INFRA prefixes as reported by Claude:
engine54d96102c60b updater643fb965d5b3 reporting27c95da6a476
root0cc98afb8bf6 installerb38a31863d2a.
Owner approves items26/27, makes flag, checks matches, commits
flag by name. Owner deletes ONLY prior B3 scratch root after
evidence recorded, new approved release, restart from step0.
No old release reuse. Retain B3 v0.3 focused check C1 cwd fix and
approved one live OZLOTTO repair. No PC GO from review.
Simplicity first; no further findings.

END.
