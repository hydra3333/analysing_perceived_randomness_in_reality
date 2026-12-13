# First real PROD install, BAT and run sheet v0.1 - focused review

13 December 2026. CONDITIONAL PASS; two small BAT corrections,
minor wording clarifications. No changes to approved project software.
Actual sheet blob2cc1947fceff4b9fcf93f1d55e57b1190a1026c6,
BAT blob18c5580b1bc826a2e71c5646fdbebfc45fab4d56 at
206242bad837f57ad8e59addc25563f2c9f59c34. Static review only; no Windows CMD execution.

Owner choices in entry1084 supported: one BAT, two GO prompts,
generated INI, QA-accepted release reused, same backup folder.
R1 N at first prompt supported: inexpensive read-only preflight,
not proof of the unexecuted P2-P8. No additional rehearsal.
Legacy backup before rename with own launcher/venv, printed backup
path and exit0 plus changed newest ZIP, appropriate ordinary check.
No need archive hash or recursive validation. No old data copied.
Known paths/quoting, echo( lines outside compound blocks, delayed
expansion disabled, call of BATs, child cmd /c quoting and scope,
pause exit6, captured command RCs, no-lock check sound on inspection.
(call ) idiom clears errorlevel before filesystem operations; avoid
relying on SET preserving errorlevel when a direct capture is easy.

PROD-B01: both CHOICE gates currently test IF ERRORLEVEL 2.
CHOICE can return 0 (Ctrl+C/Break) or 255 (error). 0 falls through
as though Y. Only exact return1 is GO; capture RC immediately after
choice and test if not "%RC%"=="1" goto :stop after setting WHY.
No new prompt or live Ctrl+C test. R1 normal N remains exit1.

PROD-B02: P6 returns cd /d "%REL%" but never checks its result,
unlike P2. Capture dependency RC first (already does); stop if not0,
then cd /d and verify actual %CD% equals %REL% before python_check
and P7. No reason to call receiver from wrong cwd. Consider placing
dependency RC gate before cd as simplest consistent STOP.
Use dir /b /a rather than dir /b in P4 emptiness check (hidden
entries also count); no recursive scan. Existing mkdir/receiver
checks suffice.

PROD-C01: P0/P1 TYPE output and release --check human checks at R1;
explicitly owner compares role, [PROD] backup_root, release name,
five expected fingerprints,64/64 and PC Python. R2 same script.
P5 TYPE must show all eight intended lines, owner Y only when right.
Both prompts exact Y, N or failure stops. No need automate INI parsing.
P8 success message means automated RC/lock gates passed; reviewer
and owner inspect actual first fill, verified workers, calculations,
reports and backup, not automatic full acceptance. R1 does not
exercise later steps. P3 STOP state table should not presume rename
failed: post-rename check can stop after successful rename.
Never blindly rerun after STOP; inspect actual state, owner decides.
No software changes, no full regression/SAME, no elaborate testing.
Recommend owner GO after these small corrections and approving R1.
No further review cycle required for these alone, unless scope changes.

END.
