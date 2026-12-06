# REPORT_T038 - part A: the real launchers in scratch trees with their own environments, under a non-ASCII folder

RESULT: PASS

- Task file: inbox/TASK_T038.md (r1) at main-repository commit 1d378830a1d46e3ae09f2339f73911a161d94078
- Run by: Claude Code (local runner), 7 December 2026, 09:50 to 10:08, Cen. Australia Standard Time
- Owner options used: U01 agreed, but not by the launch line. The owner's launch line was `Do inbox\TASK_T038.md`,
  which named no option, and the task file says "if it says nothing, U01 is not agreed". The runner therefore ran
  steps 1 to 12, stopped before step 13 and asked the owner which it was. The owner replied, in his words:
  `please run steps 13 to 20 unattended (U01 agreed`. Steps 13 to 20 then ran unattended, without waiting for the
  owner. The owner reported no stop and no temperature during the task.
- Machine: Microsoft Windows 11 Pro 10.0.26300; the runner's interpreter Python 3.15.2
  (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] at
  E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe
- The scratch trees' own Python environments, built today by each tree's own two environment scripts:
  the scratch DEV tree (step 11) version 3.15.2, packages 88; the scratch QA tree (step 17, and again at step 20
  after the install) version 3.15.2, packages 88. A new environment holds the package versions current today;
  nothing here claims they equal the real DEV tree's.
- Note on characters: the scratch trees lie under a folder whose name is not ASCII (`Prüfung`). Outputs are copied
  exactly as printed, so that name appears in them as printed; the report is otherwise plain ASCII Markdown.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | rulebook v0.10, HEAD, clean status, DEV's last commit | 0 (all four) | `1`; `1d378830a1d46e3ae09f2339f73911a161d94078`; no status output; `b133e8d7 Worker spreading (RAT-154): corrections for the reviewer's turn 46, on Opus` |
| 2 | the scratch folder is an ordinary folder on D:, task folder new | 0 | `SCRATCH CHECK PASS` |
| 3 | the task folder and its `tmp`; then 24 processors and the free space, before any download | 0; 0 | `EXIT 0`; `processors: 24 (usable by this Python: 24; at least 24 needed)`; `ENVIRONMENT PASS` |
| 4 | the fourteen reviewed blobs and DEV's commit, checked by machine | 0; 0 | fifteen lines as expected; `REPOSITORY PASS` |
| 5 | the non-ASCII folder and the wrapper | 0 | `launch.cmd: 5240 bytes, ASCII, CRLF, 22 cases; SHA-256 b1183487bc1e4cd5ae0fa770d6f63e5f8016290f7dfefcdb027f8db16f182609`; `PREPARED` |
| 6 | the scratch DEV tree from DEV's committed files, families E_001 and E_002 | 0; 0 | `files listed: 485; copied and read back: 179; families kept: ['E_001', 'E_002']`; `COPY PASS` |
| 7 | planted refusals: no settings file; three launchers, each refusing | 2; 0; 2; 0; 2; 0 | each launcher `REFUSED: ENVIRONMENT.ini is missing ...`; `179 then, 179 now`; `OUTPUT CHECK: PASS` (three times) |
| 8 | the scratch DEV tree's settings: role DEV, `workers = 10`, `spread = auto` | 0 | thirteen lines, every path under `D:\DELETE_ME`; `SETTINGS PASS` |
| 9 | planted refusals: settings but no Python environment; three launchers | 2; 0; 2; 0; 2; 0 | each launcher `REFUSED: this tree's Python ... was not found.`; `180 then, 180 now`; `OUTPUT CHECK: PASS` (three times) |
| 10 | (long) the scratch DEV tree's own `.venv`, by its own two scripts | 0; 0 | the environment made and active; `[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.` |
| 11 | the scratch DEV tree's Python | 0 | `prefix 'D:\\DELETE_ME\\a_p_r_i_r\\T038\\Pr\xfcfung\\s38_DEV\\.venv'`; `version 3.15.2`; `packages 88` |
| 12 | invented results for both games | 0 | `INVENTED RESULTS WRITTEN` |
| 13 | DEV research job through `Run_Research.bat --no-update`, 10 placed workers | 0; 0 | `APPLIED: 10 of 10 workers VERIFIED ...`; `r3: 8 lines checked whole, in order: yes`; `APPLIED CHECK: PASS`; `OUTPUT CHECK: PASS` |
| 14 | the reports through `Run_Reports.bat LAST`, 10 placed workers | 0; 0 | `REPORTS - END - ... every report asked for is made and current.`; `p3: 6 lines checked whole, in order: yes`; `APPLIED CHECK: PASS`; `OUTPUT CHECK: PASS` |
| 15 | `Make_Installable.bat ALL INFRA`; `Create_Tree.bat QA`; the QA settings | 0; 0; 0; 0 | `Done.`; `The QA tree is created.`; `c1: 3 lines checked whole, in order: yes`; `OUTPUT CHECK: PASS`; `SETTINGS PASS` |
| 16 | (long) the QA tree's own `.venv`, by its own two scripts | 0; 0 | as step 10; `[DEPS] SUCCESS. ...` |
| 17 | the QA Python; its first research job, 10 placed workers; its environment kept | 0; 0; 0; 0 | `version 3.15.2`, `packages 88`; `The job finished.`; `APPLIED CHECK: PASS`; `OUTPUT CHECK: PASS`; `SNAPSHOT MADE` |
| 18 | a real change planted in one method, and its flag | 0; 0 | `EDIT PLANTED`; `flagged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 2d3fa40f8cbb...)`; `Done.` |
| 19 | the install's plan, nothing changed | 0; 0 | `--show: nothing was changed.`; `i3s: 3 lines checked whole, in order: yes`; `OUTPUT CHECK: PASS` |
| 20 | THE INSTALL: backup, copy, and the QA tree's own child job under the lock held, 10 placed workers; its evidence; the QA Python again | 0; 0; 0; 0 | `Install finished: the QA tree has the software and its results are up to date with it.`; `i3: 16 lines checked whole, in order: yes`; `APPLIED CHECK: PASS`; `OUTPUT CHECK: PASS`; `the QA job log: 2 lines (want 2 ...)`; thirty facts each `yes`; `INSTALL CHECK: PASS`; `version 3.15.2`, `packages 88` |
| 21 | the repository untouched | 0 | no output |
| 22 | this report | - | written |
| 23 | the report committed | see below | see below |

## Outputs

Every command was run in Git Bash. Commands the task file gives without a leading `cd` were run with the shell's
working folder set to MAIN first (see Deviations); the command itself is as the task file writes it.

### Step 1

`grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md`

```text
1
```

`git rev-parse HEAD`

```text
1d378830a1d46e3ae09f2339f73911a161d94078
```

`git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox`

```text
(no output; exit code 0)
```

`git log --oneline -1 -- a_p_r_i_r_DEV`

```text
b133e8d7 Worker spreading (RAT-154): corrections for the reviewer's turn 46, on Opus
```

### Step 2

`cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "...\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "...\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T038 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

`mkdir -p "D:/DELETE_ME/a_p_r_i_r/T038/tmp"; echo "EXIT $?"`

```text
EXIT 0
```

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP=... TEMP=... "...python.exe" -I -B "...\inbox\TASK_T035_gate.py" environment --need-workers 24 --need-gb 5; echo "EXIT $?"`

```text
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
processors: 24 (usable by this Python: 24; at least 24 needed)
the suite's worker equality tests will compare 1 worker with [2, 4] (tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
physical memory: 31.9 GB; available now 15.1 GB
free space where the scratch folder is (D:\DELETE_ME): 402 GB (at least 5 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

`cd MAIN && git rev-parse HEAD:<the fourteen files> > "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "...repository.txt"; echo "EXIT $?"; cat "...repository.txt"`

```text
EXIT 0
8e3325bc081fdd0c601a62f4e25d907eb3b725c0
3dd961bece61303f5b34ab430c4a10607ad0c682
a94169a50b55df71ee613960a7a5602f8d3d06fe
22cb2aa8448acf0f78d614dc2d90b668ca5ed67d
dba9eddbe00b3de5a4101100662dcbc3288c9352
a62bbd1c3f8805362e90b9d79f98615d13a31326
73a484a927e2785a1c45bf614f054f61f722c99f
c36d32acd26680dbcf5b8a0f629287dd270c8ba9
21aeba0dc72bc43bf988e7d3118ca6cf1b67f5ef
9e03b0a20dcb852bb9c364b5173b3bc55fe86808
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74
5a74112d15e5119345ac9fde808a2f5b1991643d
b133e8d75bd1b6c491502dc6c61f03767793482c
```

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py repository "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
repository.txt: 15 lines (want 15); not as reviewed: []
REPOSITORY PASS
EXIT 0
```

### Step 5

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py prepare "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
folder made: D:\DELETE_ME\a_p_r_i_r\T038\Prüfung
its name, by code point: U+0050 U+0072 U+00FC U+0066 U+0075 U+006E U+0067; as UTF-8 bytes: 50 72 c3 bc 66 75 6e 67; folders beginning Pr: 1
launch.cmd: 5240 bytes, ASCII, CRLF, 22 cases; SHA-256 b1183487bc1e4cd5ae0fa770d6f63e5f8016290f7dfefcdb027f8db16f182609
PREPARED
EXIT 0
```

### Step 6

`cd MAIN && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T038/files.txt"; echo "EXIT $?"`

```text
EXIT 0
```

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py copy "E:\...\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T038\files.txt" "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
files listed: 485; copied and read back: 179; families kept: ['E_001', 'E_002']
COPY PASS
the scratch DEV tree's files kept for the refusals' check: 179
EXIT 0
```

### Step 7 (refusals planted on purpose; each refusal is this step's PASS)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' r1; echo "EXIT $?"`

```text
EXIT 2
EXIT 2
```

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py check-out "D:\DELETE_ME\a_p_r_i_r\T038" r1 --refused Run_Research.bat; echo "EXIT $?"`

```text
r1: exit code 2; standard output 0 bytes, 0 lines; standard error 167 bytes, 1 lines
r1 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
r1 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
r1: the refusal line: REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths.
r1: the scratch DEV tree's files against those kept: 179 then, 179 now; added, removed or changed: []
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' p1; echo "EXIT $?"`

```text
EXIT 2
EXIT 2
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" p1 --refused Run_Reports.bat; echo "EXIT $?"`

```text
p1: exit code 2; standard output 0 bytes, 0 lines; standard error 167 bytes, 1 lines
p1 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
p1 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
p1: the refusal line: REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths.
p1: the scratch DEV tree's files against those kept: 179 then, 179 now; added, removed or changed: []
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i1; echo "EXIT $?"`

```text
EXIT 2
EXIT 2
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" i1 --refused Install.bat; echo "EXIT $?"`

```text
i1: exit code 2; standard output 0 bytes, 0 lines; standard error 167 bytes, 1 lines
i1 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
i1 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
i1: the refusal line: REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths.
i1: the scratch DEV tree's files against those kept: 179 then, 179 now; added, removed or changed: []
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

### Step 8

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py settings "D:\DELETE_ME\a_p_r_i_r\T038" --role DEV --workers 10; echo "EXIT $?"`

```text
[environment]
role = DEV
workers = 10
spread = auto
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\PROD
13 lines, UTF-8 without a signature, CRLF, read back the same; every path above lies under D:\DELETE_ME
read by the tree's own settings module: role DEV; workers 10; spread auto; origins ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini'); tree D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV
the scratch DEV tree's files kept for the refusals' check: 180
SETTINGS PASS
EXIT 0
```

Every path in the file lies under `D:\DELETE_ME\`.

### Step 9 (refusals planted on purpose; each refusal is this step's PASS)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' r2; echo "EXIT $?"`

```text
EXIT 2
EXIT 2
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" r2 --refused Run_Research.bat; echo "EXIT $?"`

```text
r2: exit code 2; standard output 0 bytes, 0 lines; standard error 123 bytes, 1 lines
r2 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
r2 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
r2: the refusal line: REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first.
r2: the scratch DEV tree's files against those kept: 180 then, 180 now; added, removed or changed: []
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' p2; echo "EXIT $?"`

```text
EXIT 2
EXIT 2
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" p2 --refused Run_Reports.bat; echo "EXIT $?"`

```text
p2: exit code 2; standard output 0 bytes, 0 lines; standard error 123 bytes, 1 lines
p2 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
p2 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
p2: the refusal line: REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first.
p2: the scratch DEV tree's files against those kept: 180 then, 180 now; added, removed or changed: []
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i2; echo "EXIT $?"`

```text
EXIT 2
EXIT 2
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" i2 --refused Install.bat; echo "EXIT $?"`

```text
i2: exit code 2; standard output 0 bytes, 0 lines; standard error 123 bytes, 1 lines
i2 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
i2 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
i2: the refusal line: REFUSED: this tree's Python, .venv\Scripts\python.exe beside this launcher, was not found. Build the tree's .venv first.
i2: the scratch DEV tree's files against those kept: 180 then, 180 now; added, removed or changed: []
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

### Step 10 (long; the lines `tail` shows)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_dev_1; echo "EXIT $?"; tail -n 3 ".../out/venv_dev_1_stdout.txt"; cat ".../out/venv_dev_1_stderr.txt"`

```text
EXIT 0
EXIT 0
[VENV] This script did not install or upgrade packages.
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

(nothing on standard error)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_dev_2; echo "EXIT $?"; tail -n 3 ".../out/venv_dev_2_stdout.txt"; tail -n 5 ".../out/venv_dev_2_stderr.txt"`

```text
EXIT 0
EXIT 0
pip-review==1.3.0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_23940_7441.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

(nothing on standard error)

### Step 11

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' info_dev; echo "EXIT $?"; cat ".../out/info_dev_stdout.txt" ".../out/info_dev_stderr.txt"`

```text
EXIT 0
EXIT 0
prefix 'D:\\DELETE_ME\\a_p_r_i_r\\T038\\Pr\xfcfung\\s38_DEV\\.venv'
version 3.15.2
packages 88
```

(nothing on standard error)

### Step 12

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' invented; echo "EXIT $?"; cat ".../out/invented_stdout.txt" ".../out/invented_stderr.txt"`

```text
EXIT 0
EXIT 0
POWERBALL: invented results through draw 1259
OZLOTTO: invented results through draw 1589
INVENTED RESULTS WRITTEN
```

(nothing on standard error)

Between step 12 and step 13 the runner asked the owner which U01 was (see "Owner options used" above) and waited
for his answer. Nothing was running during that pause and nothing in the scratch folder was touched.

### Step 13

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' r3; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work|WORKERS|AVAILABLE|REQUESTED|APPLIED|Backup made|The job finished)|: finished\." ".../out/r3_stdout.txt"`

```text
EXIT 0
EXIT 0
RESEARCH JOB - START - 2026-12-07 10:03 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 6832
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 3344 22480 25688 17092 10312 17292 2164 21868 8900 18380)
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\DEV\DEV_20261207_100355_after_job.zip
RESEARCH JOB - END - 2026-12-07 10:03 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
The job finished.
```

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py check-out "D:\DELETE_ME\a_p_r_i_r\T038" r3 --ran --applied 10; echo "EXIT $?"`

```text
r3: exit code 0; standard output 4724 bytes, 31 lines; standard error 0 bytes, 0 lines
r3 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
r3 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
r3: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0
r3: 8 lines checked whole, in order: yes
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 6832
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 3344 22480 25688 17092 10312 17292 2164 21868 8900 18380)
job process: 6832; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

### Step 14

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' p3; echo "EXIT $?"; cat ".../out/p3_stdout.txt" ".../out/p3_stderr.txt"`

```text
EXIT 0
EXIT 0
REPORTS - START - 2026-12-07 10:04 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV - LAST
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 19300
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 13144 4280 23452 19596 20744 18916 12520 21144 11548 6220)
POWERBALL: reports made: 0 ranking files written for 0 draws, 0 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 0.0, laws 0.0, tables 0.0, text 0.0, CSV 0.0, workbooks 0.0, print-outs 0.0
OZLOTTO: reports made: 0 ranking files written for 0 draws, 0 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 0.0, laws 0.0, tables 0.0, text 0.0, CSV 0.0, workbooks 0.0, print-outs 0.0
REPORTS - END - 2026-12-07 10:04 - every report asked for is made and current.
```

(nothing on standard error)

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" p3 --ran --applied 10; echo "EXIT $?"`

```text
p3: exit code 0; standard output 1179 bytes, 10 lines; standard error 0 bytes, 0 lines
p3 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
p3 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
p3: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0
p3: 6 lines checked whole, in order: yes
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 19300
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 13144 4280 23452 19596 20744 18916 12520 21144 11548 6220)
job process: 19300; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

### Step 15

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' m1; echo "EXIT $?"; cat ".../out/m1_stdout.txt" ".../out/m1_stderr.txt"`

```text
EXIT 0
EXIT 0
already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
flagged: the infrastructure (engine dd4a3727f37d..., updater 69f204cea1c2..., launchers d509ec38322b...)
Done.
```

(nothing on standard error)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' c1; echo "EXIT $?"; cat ".../out/c1_stdout.txt" ".../out/c1_stderr.txt"`

```text
EXIT 0
EXIT 0
CREATE the QA tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA, from DEV (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV):
  copied: the infrastructure and 4 methods (75 files), and DEV's accepted results (4 files). The settings file was written last.
The QA tree is created. It has no Python environment and no results of its own yet. Next, in D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA: run create_venv.bat, then install_upgrade_dependencies_into_venv.bat, then Run_Research.bat --no-update (its first job computes everything, which takes a while).
```

(nothing on standard error)

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" c1 --ran; echo "EXIT $?"`

```text
c1: exit code 0; standard output 556 bytes, 3 lines; standard error 0 bytes, 0 lines
c1 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
c1 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
c1: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0
c1: 3 lines checked whole, in order: yes
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`... TASK_T038_gate.py settings "D:\DELETE_ME\a_p_r_i_r\T038" --role QA --workers 10; echo "EXIT $?"`

```text
[environment]
role = QA
workers = 10
spread = auto
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\PROD
13 lines, UTF-8 without a signature, CRLF, read back the same; every path above lies under D:\DELETE_ME
read by the tree's own settings module: role QA; workers 10; spread auto; origins ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini'); tree D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
SETTINGS PASS
EXIT 0
```

### Step 16 (long; the lines `tail` shows)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_qa_1; echo "EXIT $?"; tail -n 3 ".../out/venv_qa_1_stdout.txt"; cat ".../out/venv_qa_1_stderr.txt"`

```text
EXIT 0
EXIT 0
[VENV] This script did not install or upgrade packages.
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

(nothing on standard error)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_qa_2; echo "EXIT $?"; tail -n 3 ".../out/venv_qa_2_stdout.txt"; tail -n 5 ".../out/venv_qa_2_stderr.txt"`

```text
EXIT 0
EXIT 0
pip-review==1.3.0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_26150_9616.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

(nothing on standard error)

### Step 17

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' info_qa; echo "EXIT $?"; cat ".../out/info_qa_stdout.txt" ".../out/info_qa_stderr.txt"`

```text
EXIT 0
EXIT 0
prefix 'D:\DELETE_ME\a_p_r_i_r\T038\Pr\xfcfung\s38_QA\.venv'
version 3.15.2
packages 88
```

(nothing on standard error)

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' q1; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|WORKERS|APPLIED|The job finished)|: finished\." ".../out/q1_stdout.txt"`

```text
EXIT 0
EXIT 0
RESEARCH JOB - START - 2026-12-07 10:06 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 3004
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 11120 4652 17436 604 12204 21216 10424 15932 7628 15032)
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1590; no line yet
RESEARCH JOB - END - 2026-12-07 10:06 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1590; no line yet
The job finished.
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" q1 --ran --applied 10; echo "EXIT $?"`

```text
q1: exit code 0; standard output 4717 bytes, 31 lines; standard error 0 bytes, 0 lines
q1 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
q1 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
q1: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0
q1: 8 lines checked whole, in order: yes
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 3004
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 11120 4652 17436 604 12204 21216 10424 15932 7628 15032)
job process: 3004; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`... TASK_T038_gate.py qa-snapshot "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
the QA tree's environment kept: pyvenv.cfg SHA-256 2805583ec8cdbac9...; python.exe 255200 bytes
SNAPSHOT MADE
EXIT 0
```

### Step 18

`cd "D:/DELETE_ME/a_p_r_i_r/T038" && ... TASK_T038_gate.py plant-edit "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV\src\methods\E_002\RECUR_MEDIAN_ALL_V1\method.py: SHA-256 27328fb40573707d... -> 608894810fdd4737...
EDIT PLANTED
EXIT 0
```

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' m2; echo "EXIT $?"; cat ".../out/m2_stdout.txt" ".../out/m2_stderr.txt"`

```text
EXIT 0
EXIT 0
flagged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 2d3fa40f8cbb...)
Done.
```

(nothing on standard error)

### Step 19

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i3s; echo "EXIT $?"; cat ".../out/i3s_stdout.txt" ".../out/i3s_stderr.txt"`

```text
EXIT 0
EXIT 0
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA):
  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)
--show: nothing was changed.
```

(nothing on standard error)

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" i3s --ran; echo "EXIT $?"`

```text
i3s: exit code 0; standard output 241 bytes, 3 lines; standard error 0 bytes, 0 lines
i3s standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
i3s standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
i3s: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0
i3s: 3 lines checked whole, in order: yes
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

### Step 20

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i3; echo "EXIT $?"; grep -E "^(INSTALL|  replace|Backup made|Installed into|Now the QA|RESEARCH JOB - (START|END)|About to work|WORKERS|AVAILABLE|REQUESTED|APPLIED|REBUILT|The job finished|Install finished)" ".../out/i3_stdout.txt"`

```text
EXIT 0
EXIT 0
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA):
  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\QA\QA_20261207_100732_before_install.zip
Installed into the QA tree: 0 infrastructure files, 1 methods.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-07 10:07 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 21884
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 3672 25572 9644 23588 10520 20128 16824 23004 18936 10784)
Backup made: D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\QA\QA_20261207_100736_after_job.zip
RESEARCH JOB - END - 2026-12-07 10:07 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA
REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
The job finished.
Install finished: the QA tree has the software and its results are up to date with it.
```

`... check-out "D:\DELETE_ME\a_p_r_i_r\T038" i3 --ran --applied 10; echo "EXIT $?"`

```text
i3: exit code 0; standard output 4385 bytes, 33 lines; standard error 0 bytes, 0 lines
i3 standard output as bytes: UTF-8, no signature, no NUL, every line CRLF
i3 standard error as bytes: UTF-8, no signature, no NUL, every line CRLF
i3: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0
i3: 16 lines checked whole, in order: yes
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 21884
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 3672 25572 9644 23588 10520 20128 16824 23004 18936 10784)
job process: 21884; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
locks in the task folder: []
OUTPUT CHECK: PASS
EXIT 0
```

`... TASK_T038_gate.py check-install "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"`

```text
i3: 16 lines checked whole, in order: yes
i3: exit code 0
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 21884
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 3672 25572 9644 23588 10520 20128 16824 23004 18936 10784)
job process: 21884; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
the QA job log: 2 lines (want 2: the QA tree's first job, then the install's child job)
QA log line 1 (q1): how finished: yes
QA log line 1 (q1): no_update: yes
QA log line 1 (q1): role and tree: yes
QA log line 1 (q1): games: yes
QA log line 1 (q1): rebuilt: yes
QA log line 1 (q1): failed and warnings none: yes
QA log line 1 (q1): workers: yes
QA log line 1 (q1): workers_line as printed: yes
QA log line 1 (q1): available as printed: yes
QA log line 1 (q1): requested as printed: yes
QA log line 1 (q1): applied as printed: yes
QA log line 1 (q1): placed and complete: yes
QA log line 1 (q1): 10 entries, in worker order: yes
QA log line 1 (q1): each entry VERIFIED, its PID as printed and its handle's: yes
QA log line 1 (q1): each entry set accepted, its mask after as planned: yes
QA log line 2 (i3): how finished: yes
QA log line 2 (i3): no_update: yes
QA log line 2 (i3): role and tree: yes
QA log line 2 (i3): games: yes
QA log line 2 (i3): rebuilt: yes
QA log line 2 (i3): failed and warnings none: yes
QA log line 2 (i3): workers: yes
QA log line 2 (i3): workers_line as printed: yes
QA log line 2 (i3): available as printed: yes
QA log line 2 (i3): requested as printed: yes
QA log line 2 (i3): applied as printed: yes
QA log line 2 (i3): placed and complete: yes
QA log line 2 (i3): 10 entries, in worker order: yes
QA log line 2 (i3): each entry VERIFIED, its PID as printed and its handle's: yes
QA log line 2 (i3): each entry set accepted, its mask after as planned: yes
the QA tree's settings file as its settings step wrote it: yes; its environment as kept before the install: yes
the changed method in QA is DEV's, byte for byte: yes; the backup the install named is the one there: yes; its method differs from the installed one: yes
locks in the task folder: []
INSTALL CHECK: PASS
EXIT 0
```

`MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' info_qa2; echo "EXIT $?"; cat ".../out/info_qa2_stdout.txt" ".../out/info_qa2_stderr.txt"`

```text
EXIT 0
EXIT 0
prefix 'D:\DELETE_ME\a_p_r_i_r\T038\Pr\xfcfung\s38_QA\.venv'
version 3.15.2
packages 88
```

(nothing on standard error)

### Step 21

`cd MAIN && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange`

```text
(no output; exit code 0)
```

## Clean-up

The task file does not ask for a clean-up: the files stay in the scratch folder and the project owner deletes them
himself when he wishes. **Nothing was removed.**

What this task created under `D:\DELETE_ME\`, all of it under the one folder
`D:\DELETE_ME\a_p_r_i_r\T038`:

- `launch.cmd` (the wrapper, made at step 5)
- `repository.txt` (step 4)
- `files.txt` (step 6)
- `tree_files.json` (the scratch DEV tree's files kept for the refusals' check)
- `qa_venv_before.json` (the QA environment kept at step 17)
- `out\` (the 22 cases' `_stdout.txt`, `_stderr.txt` and `_exit.txt` files)
- `tmp\` (every scratch command's `TMP` and `TEMP`)
- `pip_cache\` (the two environment scripts' package cache)
- `Prüfung\` with `s38_DEV`, `s38_QA` and `backups` (`backups\DEV` and `backups\QA`; `s38_PROD` is named in the
  settings and was never made)
- no `gate_errors.txt`: no fault was kept.

Nothing else left the scratch folder, and nothing was written outside it except this report.

## Deviations

- Each command was run in Git Bash from a fresh shell, so where the task file gives a command without a leading
  `cd`, the runner set the shell's working folder to MAIN first (`cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" &&`),
  which is the folder the task file says to start from ("Run each command in Git Bash exactly as written, starting
  from MAIN"). The command itself was not changed. Commands the task file gives with their own `cd` were run as
  written.
- `git status` at steps 1 and 21 prints nothing when there is nothing to report, so the runner appended
  `; echo "RC $?"` to those two commands alone to show that they ended with exit code 0. Nothing else was added to
  any command.
- Option U01 was settled between step 12 and step 13 rather than by the launch line (see "Owner options used").
  No step was skipped, reordered, combined or repeated, and nothing was run twice.
- No command had to be moved to the background: the two long steps (10 and 16) each finished well inside the
  foreground limit.

## Observations

- Plain facts about what was printed, none of them a STOP line:
  - Steps 10 and 16: neither environment script printed anything on standard error; there was no notice from `pip`.
  - Step 13's `grep` and step 20's `grep` each also show a `Backup made:` line written by the research job itself
    (at step 20 that is the install's child job), besides the install's own `Backup made of the QA tree:` line.
    The task file's expected list names both kinds.
  - Steps 11, 17 and 20 all report the same Python and the same package count for both scratch trees built today:
    version 3.15.2, packages 88. A new environment holds whatever package versions are current on the day it is
    built; this says nothing about the project owner's real environments.
  - Step 14's reports run wrote no report files (`0 ranking files written for 0 draws, 0 removed; 0 other report
    files written, 0 removed`) because step 13's job had already made them, as the task file says to expect.
  - Step 3 recorded `processors: 24 (usable by this Python: 24; at least 24 needed)` and
    `free space where the scratch folder is (D:\DELETE_ME): 402 GB (at least 5 GB needed)`.
