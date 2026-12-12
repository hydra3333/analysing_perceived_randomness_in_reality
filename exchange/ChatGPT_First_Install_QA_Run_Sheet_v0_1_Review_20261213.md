# First real QA install v0.1 - focused review, 13 December 2026

CONDITIONAL PASS, run-sheet corrections only. No software changes.
Actual sheet blob2b4617b1690dec8aeac284d48e66630799ed23a6 at
15d9e74dba95fe6caccfccb792560a9b1b01d86d; entry1078 confirms owner accepted B3 and deleted scratch.
Agree both listed differences (owner folder choices and task handling).
S8 section2 step3: fresh QA, no seed/conversion/copy from old tree,
both games live first ordinary job. Old QA retained as fallback.
Reviewed historical RAT158 launcher/settings at1948f7b1, current
receiver and B3 evidence. Old Backup.bat invokes its own venv and
research_command.py backup, checks role/settings, holds lock, prints
actual path, exit0. Old QA's name must remain unchanged until backup.
No need extra backup validation campaign, restore rehearsal or SAME.

QA-B01: Q1.2 findstr backup_root is ambiguous: old ENVIRONMENT.ini
has [DEV], [QA], [PROD] sections, each backup_root. Use type
ENVIRONMENT.ini and take ONLY [QA] backup_root; verify role QA and
actual old Backup.bat printed path is in it. New INI uses that one
path in [environment]. Verify renamed destination does not already
exist and old folder present; after ren original absent, renamed
present. No replacement/deletion. Old backup before rename correct.

QA-B02: Q1.1 schtasks listing filtered on a_p_r_i_r is a useful
hint, not comprehensive identification by action. Use Task Scheduler
Actions to find QA tasks regardless of name (including indirect
cmd/BAT invocation), record previously enabled status, disable all
QA tasks and confirm none running before backup. Disabling does not
stop an already running task; let it finish normally, no Ctrl+C.
Q5 inspect complete Actions (program, args, Start in), not merely
Task To Run; correct obsolete commands/paths only with owner GO,
enable only previously enabled compatible tasks when owner approves.
Do not touch unrelated PROD/DEV tasks. This is ordinary manual
inspection, no script/export/framework required.

QA-C01 operational wording: start from nonactivated CMD; Q2 transfer
parent may already exist (fine); new unpacked release top folder
must not exist before tar. Q3 new target empty and --show leaves it
empty; edit [environment] settings, uncomment/add workers/spread,
save UTF-8 without BOM, as B3. Q3.3 NEW CMD and PC Python first
are mandatory, actual handover already qualified.
Q4 verify APPLIED 10/10 VERIFIED, accepted both game histories
through latest due, ordinary calculation/report/backup and exit0,
no residual lock, only expected warnings. On website STOP no retry
in this run. Remove blanket claim later rerun is first fill again:
one game may already have completed first fill; ordinary job
determines each game's condition. No new test scenarios.
No need add temperature checks or artificial exact forecast counts.
Minor wording: backup name collision avoidance rests on new naming
and normal receiver safeguards, not just timestamps.

With those simple run-sheet clarifications, recommend owner GO;
no further review cycle needed for these alone. QA and PROD are
separate owner GO. No PC action authorised by this review.
END.
