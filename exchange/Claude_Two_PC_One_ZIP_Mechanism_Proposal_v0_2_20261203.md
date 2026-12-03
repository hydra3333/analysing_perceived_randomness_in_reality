# Two PCs, two PRODs, one way to move things: a proposal (v0.2, corrected from the owner's review)

3 December 2026, 20:47. Written by the Claude web chat (on Fable). v0.1 (18:45, `271d2b1`) was a draft for the owner
alone; he reviewed it at 20:43 ("good work", with corrections and answers). This v0.2 carries every one of them;
section 11 lists what changed. **Still a proposal. Nothing here is ratified or authorised: no code, no install, no
run, no PC work.** When the owner says so it goes to the reviewer, and it then replaces the design parts of decision
log entries 636 to 642 and section 1 (J1 to J8) of `exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md`.

Based on: the owner's words of 17:58 to 20:43 today (decision log entries 643 to 645); the living system's code read
today at main `080030a`; one cloud trial (the install planner run from software unpacked from a ZIP, entry 636); a
scan today of what arithmetic the methods use (section 8). Every command name, file name and printed line below is an
example to make the idea concrete; the exact forms are settled in the specification.

## 0. In one minute

- **Any tree can live on either PC.** The 3900X keeps DEV, QA and PROD. The i5 gets a PROD on its new SSD, and may
  later hold a QA and a DEV as well. If one PC breaks, the other can carry everything.
- **Two PRODs, each complete in itself.** Each fetches and runs on its own, perhaps by a Scheduled Task. They never
  interact.
- **One rule: trees never read each other's folders; they exchange ZIPs.** Software travels as a package ZIP made in a
  DEV. Data travels as a PROD backup ZIP, which every PROD job already makes.
- **One mechanism each:** one command installs a package (into any QA or PROD); one command copies from a PROD ZIP
  (into a DEV, a QA or another PROD).
- **Drive letters stop mattering.** A tree's settings file shrinks to three lines: its role, its own backup folder,
  its own transfer folder. A tree is wherever its folder is, at any depth, and is moved by moving the folder.
- **Every ZIP and every line says where it came from:** the PC's name is in the file names and in each line's record.
- **The price:** the settings reader is an engine file, so each tree recalculates everything once (about 50 minutes
  each on the 3900X), and the deployment commands, the manual and their tests are reworked. Done once, on the 3900X,
  before the i5's trees exist.

## 1. What you want (as corrected by you)

- **U1.** The 3900X stays the main PC for development. DEV, QA and PROD stay on it, where they are.
- **U2.** The i5-4670 gets a second PROD, on a new SSD that will be drive E: there. The normal PROD run is going to
  take a long time, and the 3900X "is starting to get tired".
- **U3.** The 3900X's PROD stays on G: on purpose. It must always be possible to install into it and to run it.
- **U4.** Drive letters differ between the PCs and are not to be changed. E:, T: and G: are in use on both. On the
  3900X, E: is nearly full, which is why PROD is on G: there.
- **U5.** New software must be installable into any QA and any PROD, on either PC, by one mechanism, from a ZIP.
- **U6.** Data comes back from a PROD by one mechanism, from a PROD backup ZIP that you name: one made by a research
  job when it ended, or by `Backup.bat`. Usually the i5's, sometimes the 3900X's.
- **U7.** Trees do not depend on drive letters. A tree may lie at any depth, as DEV does inside the Git folder, which
  itself lies inside other folders; a silly example of yours: `R:\i4670_stuff\a_p_r_i_r_PROD`. Each PC has its own
  backup folder and its own transfer folder (`a_p_r_i_r_XFER`).
- **U8.** The i5 may also hold a QA and a DEV. If one PC breaks, DEV and QA are made on the other: DEV by Git (VS Code
  with Git, a pull into a folder there), QA and PROD afresh from a ZIP.
- **U9.** You carry the ZIPs between the PCs yourself (a USB stick or a network copy). No program of the project
  reaches from one PC to the other.
- **U10.** You may set up a Windows Scheduled Task on the i5 (Windows 10) that runs `Run_Research.bat` with its output
  sent to a log file, perhaps every Thursday at 22:00, well after Powerball is drawn; and perhaps the same on the
  3900X. The task is yours: neither AI nor the local runner sets it up or starts it.

## 2. The one rule

**Trees never read each other's folders. They exchange ZIPs.**

Today DEV's commands reach into the other trees' folders to install, to copy and to restore. That is why every tree's
settings file lists where all three trees are, and why drive letters matter. If nothing reaches across, a tree needs
to know only about itself.

Two kinds of ZIP cross between trees:

| | The software package | The PROD backup |
|---|---|---|
| Made by | `Make_Installable.bat` in a DEV | every PROD job when it ends, and `Backup.bat` (both exist today) |
| Holds | all of that DEV's software with its flags, and the installing program itself; never results, settings or a Python environment; about 1 MB | the whole PROD tree: software, accepted results, every forecast, score and report, the records; not the Python environment; about 290 MB today |
| Used for | installing into any QA and any PROD | copying PROD's data (and its software) into a DEV, a QA or another PROD; making a new QA or PROD; restoring |
| Example name | `INSTALLABLE_3900X_20261210_101500.zip` | `PROD_I4670_20261210_203000_after_job.zip` |

Every tree goes on backing itself up exactly as now (`DEV_...`, `QA_...`, `PROD_...`). A tree's own backup restores
that tree. Only a PROD's backup is something other trees copy from, because PROD is where the accepted results come
from.

What the rule buys:

- **QA tests exactly what PROD gets.** Today `Install.bat QA` and `Install.bat PROD` each read DEV's folder as it is
  at that moment. With a package, QA and both PRODs install the same file.
- **Installing into QA rehearses the install into either PROD,** because it is the same command reading the same ZIP.
- **A finished ZIP cannot change while it is read,** so a copy no longer needs another tree's lock.
- **No tree needs to know where another tree is.** That is what frees the trees from drive letters and from the PC
  they are on.

## 3. The settings file

Today, every tree's `ENVIRONMENT.ini` names all six places, and all three files must agree:

    [environment]
    role = PROD
    [DEV]
    tree_root = E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
    backup_root = T:\a_p_r_i_r_backups\DEV
    [QA]
    tree_root = T:\a_p_r_i_r_QA
    backup_root = T:\a_p_r_i_r_backups\QA
    [PROD]
    tree_root = G:\a_p_r_i_r_PROD
    backup_root = T:\a_p_r_i_r_backups\PROD

Proposed: each tree's file says three things about that tree only. For example, the i5's PROD:

    [environment]
    role = PROD
    backup_root = T:\a_p_r_i_r_backups\PROD
    transfer_root = T:\a_p_r_i_r_XFER

- **The tree is the folder its launcher lies in,** on any drive and at any depth. As now, the folder's own name must
  end with the role (`..._DEV`, `..._QA`, `..._PROD`), so a tree renamed aside runs nothing. There is no `tree_root`
  line any more: to move a tree, move its folder.
- **The backup folder and the transfer folder must lie outside the tree** (today's rule for the backup folder, kept).
- **The file is the tree's own.** It is written by hand, once, on the PC where the tree lives. Nothing from a ZIP ever
  replaces it, and Git ignores it (as now).
- **`ENVIRONMENT.example.ini` would carry a ready example, with comments, for each tree on each PC** (the six rows
  below), so that writing one is a matter of copying the right block.

Where everything would be, from what you have told me:

| PC | Tree | Its folder | Its backup folder | Its transfer folder |
|---|---|---|---|---|
| 3900X | DEV | `E:\SOFTWARE-Win11\...\a_p_r_i_r_DEV` (in the Git folder, as now) | `T:\a_p_r_i_r_backups\DEV` | `T:\a_p_r_i_r_XFER` |
| 3900X | QA | `T:\a_p_r_i_r_QA` | `T:\a_p_r_i_r_backups\QA` | `T:\a_p_r_i_r_XFER` |
| 3900X | PROD | `G:\a_p_r_i_r_PROD` | `T:\a_p_r_i_r_backups\PROD` | `T:\a_p_r_i_r_XFER` |
| i5 | PROD | `E:\a_p_r_i_r_PROD` (the new SSD) | `T:\a_p_r_i_r_backups\PROD` | `T:\a_p_r_i_r_XFER` |
| i5 | QA (if made) | `G:\a_p_r_i_r_QA` | `T:\a_p_r_i_r_backups\QA` | `T:\a_p_r_i_r_XFER` |
| i5 | DEV (if made) | `G:\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV` | `T:\a_p_r_i_r_backups\DEV` (see the note) | `T:\a_p_r_i_r_XFER` |

Note: for the i5's DEV you typed the backup folder `T:\a_p_r_i_r_backups\QA`. I have taken that as a slip for
`...\DEV`, so that each tree keeps its own folder of backups; say if you meant otherwise. T: on the i5 is the i5's own
T: drive.

The transfer folder has three jobs: a DEV writes its packages there; you drop there a ZIP carried from the other PC;
and a ZIP that is being read is unpacked there, and checked, before anything touches a tree.

## 4. The commands, with examples

### 4.1 In a DEV: `Make_Installable.bat` flags, and now also makes the package

Flagging stays what it is: it records, by the content of the files, what you approve for installing. It is not aimed
at any one tree. The new part is the last line but one:

    E:\...\a_p_r_i_r_DEV> Make_Installable.bat ALL INFRA
    flagged: E_012/REGIME_W1_P3_V1 (fingerprint ...)
    already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint ...)
    ...
    flagged: the infrastructure (engine ..., updater ..., reporting ..., launchers ...)
    Package made: T:\a_p_r_i_r_XFER\INSTALLABLE_3900X_20261210_101500.zip (64 methods flagged)
    Done.

The package is the same whichever tree it will go to. If one PC dies next month, the same ZIP, or any later one,
installs into the trees of the other. You commit the flag files to Git as you do now.

### 4.2 In the tree being installed: `Install_From_Zip.bat`

Run in the folder of the tree that is to receive the software. First look, then do:

    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_3900X_20261210_101500.zip --show
    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_3900X_20261210_101500.zip

The same two lines in `G:\a_p_r_i_r_PROD` on the 3900X, and in `E:\a_p_r_i_r_PROD` on the i5 once the ZIP has been
carried into the i5's transfer folder. A bare file name is looked for in the tree's transfer folder; a full path works
too.

What it does, in this order, which is today's order:

1. Checks the ZIP: whole, readable, a package and not something else, no file name that would land outside the tree.
2. Unpacks it into the transfer folder and judges every flag again by content. A file altered on the way makes its
   flag out of date, and then it is not installed.
3. Shows what it would do (today's lines: `add:`, `replace:`, what is passed over and why; and `retire:`, section
   4.5). With `--show` it stops here.
4. Backs the tree up.
5. Installs what is flagged and differs.
6. Runs the tree's own research job without fetching, and waits for it. The job ends with a backup, as now.

What it refuses, before changing anything: a ZIP that fails a check; a tree whose lock is held; a backup that failed.

### 4.3 In the tree being filled: `Copy_From_PROD_Zip.bat`

Run in the folder of the tree that is to receive the copy. The source is any PROD's backup ZIP that you name: one a
job made when it ended, one made before an install, or one you made with `Backup.bat`.

    E:\...\a_p_r_i_r_DEV> Copy_From_PROD_Zip.bat data PROD_I4670_20261210_203000_after_job.zip
    T:\a_p_r_i_r_QA>      Copy_From_PROD_Zip.bat both PROD_I4670_20261210_203000_after_job.zip

Before it changes anything it says what it is about to copy, and you can stop there with `--show`:

    This ZIP: a PROD backup made 2026-12-10 20:30 on I4670 at E:\a_p_r_i_r_PROD
              Powerball through draw 1595, Oz Lotto through draw 1713; engine ..., 64 methods
    This tree (QA on 3900X): Powerball through draw 1594, Oz Lotto through draw 1712; engine ..., 64 methods
    It would replace: QA's software and QA's results and research data.

- **`data`** copies PROD's accepted results and everything computed from them. **`software`** makes the tree's
  software what PROD's is. **`both`** does both. A DEV takes `data` only (its software is Git's), as now.
- **It refuses a ZIP that is older than what the tree holds,** unless you say so on the command line. That stops an
  old ZIP being read by mistake.
- Then, as now: a backup of the tree first, the copy, the tree's own job without fetching.
- **On the same PC no carrying is needed:** give the full path of a ZIP in PROD's backup folder, for example
  `T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261210_203000_after_job.zip`.

**From one PROD into another (agreed by you, Q3).** The same command with `both`, run in the PROD that is to receive,
makes it an exact copy of the other as it was when that ZIP was made: software and data together. Today nothing but
software is ever copied into PROD. The new rule: **nothing is copied into a PROD except software from a package, or
the whole (software and data) of a PROD backup ZIP.** Never anything from a DEV or a QA.

### 4.4 Unchanged

`Run_Research.bat`, `Run_Results_Updater.bat`, `Run_Reports.bat`, `Backup.bat`, the environment scripts and
`Who_Uses.bat` work as they do today.

### 4.5 Retiring a method (changed from v0.1, from your two questions)

**Your first question: if I retire in DEV and then make installable, does the install at the other end sort it out?**
It should, and I now propose exactly that, because it is the same one mechanism as everything else:

1. In DEV: `Retire.bat <family/variant> "<the reason>"`. It marks the method retired in DEV, as now. You commit that
   with the flags.
2. `Make_Installable.bat` makes the package. The package says the method is retired, and why.
3. In each tree, `Install_From_Zip.bat ... --show` prints a line such as `retire: E_009/SOME_VARIANT_V1 (from
   Powerball 1600, Oz Lotto 1716)`, and the install then retires it there. Each tree writes its own draw numbers, as
   now: a method stops counting from that tree's own next draw.

An install never removes a retirement. Today, by contrast, `Retire.bat` in DEV reaches into every tree and writes
there; with trees on two PCs it cannot.

**Your second question: if I retire in PROD, back it up, and in QA copy `software` or `both` from that backup, is QA
sorted out?** Yes. Copying PROD's software carries the small files that lie beside each method, the retirement among
them, so QA then retires and counts exactly as that PROD does. That is how QA gets it today, and it stays. But DEV
would not know: a DEV takes `data` only. So I propose that a retirement is always made in DEV and travels by package,
and that the copy from PROD is how a QA is kept exactly like a PROD, not a second way to retire.

### 4.6 Making a new tree, and restoring one

A backup ZIP is the whole tree less its Python environment. So a QA or a PROD is made, or restored, by unpacking one.
For example, the i5's first PROD:

1. On the 3900X: `Backup.bat` in `G:\a_p_r_i_r_PROD`. Carry the ZIP to the i5.
2. On the i5: unpack it into a new folder `E:\a_p_r_i_r_PROD`.
3. Write that tree's own three-line settings file (section 3).
4. Build its Python environment with its two environment scripts.
5. `Run_Research.bat --no-update`. Expected: nothing is made again, 0 forecasts and 0 scores, because the software and
   the results are the same.

- **A new QA** is made the same way from a PROD backup ZIP, into a folder whose name ends `_QA`, with `role = QA` in
  its settings file. A QA is by definition PROD's software and PROD's data, to which new packages are then installed.
- **A new DEV** is Git's: a pull into a folder, its settings file, its environment, then `Copy_From_PROD_Zip.bat data
  ...` for the results.
- **A small helper would do steps 2 and 3** with the checks `Restore.bat` makes today (the ZIP whole, the right role,
  an existing folder set aside and never overwritten). It has to run from outside the tree: see 8.5 for why. Where it
  lives is a point for the specification.

### 4.7 What goes away

| Today (run in DEV, reaching into other trees) | Proposed |
|---|---|
| `Install.bat QA`, `Install.bat PROD` | `Install_From_Zip.bat <package>` in the tree |
| `Copy_From_PROD.bat data DEV`, `both QA`, `software QA` | `Copy_From_PROD_Zip.bat data`, `both`, `software` `<PROD zip>` in the tree |
| `Create_Tree.bat QA`, `Create_Tree.bat PROD` | a new tree from a PROD backup ZIP (4.6) |
| `Restore.bat <role> <zip>` | the helper of 4.6 |
| `Retire.bat` writing into every tree | `Retire.bat` in DEV; the package carries it (4.5) |
| The settings file with six paths, alike in every tree | three lines, the tree's own (section 3) |

## 5. Seven everyday stories

**A. A draw night.** On each PC that has a PROD, by hand or by its Scheduled Task:

    E:\a_p_r_i_r_PROD> Run_Research.bat

It fetches the new draw, scores, forecasts the next draw, makes the reports, and ends with a backup in that PC's
backup folder. Nothing else is needed, and the two PCs do not need each other.

**B. New methods are ready.** On the 3900X, as today: the tests, DEV's own job, then `Make_Installable.bat ALL INFRA`,
which now also makes the package; you commit the flags. Then:

    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_3900X_20261210_101500.zip --show
    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_3900X_20261210_101500.zip

When QA looks right, the same two lines in `G:\a_p_r_i_r_PROD`; and, with the ZIP carried to the i5's transfer folder,
the same two lines in `E:\a_p_r_i_r_PROD`. To keep the two PRODs in step, install into both between the same two
draws, before either fetches the next one (section 6).

**C. DEV and QA are to be brought up to date.** Carry the i5's newest PROD ZIP to the 3900X's transfer folder (or name
one of the 3900X's own), then the two lines of 4.3 (QA `both`, DEV `data`), one after the other.

**D. One PROD is to be made exactly like the other.** In the PROD that is to receive, with a ZIP of the other:

    G:\a_p_r_i_r_PROD> Copy_From_PROD_Zip.bat both PROD_I4670_20261210_203000_after_job.zip

It is then an exact copy as that ZIP was made, bookkeeping included, and carries on from there by itself.

**E. A tree is to move to another drive or folder.** Move its folder. Nothing else: its settings file moves with it,
and its backup and transfer folders are named in that file and have not moved.

**F. The i5 dies.** Nothing is needed at once: the 3900X's PROD has been running all along. DEV and QA are on the
3900X already.

**G. The 3900X dies.** On the i5, PROD has been running all along. A DEV is made there by Git (4.6), a QA from one of
the i5's PROD ZIPs (4.6), and work carries on. Packages are then made by the i5's DEV and named
`INSTALLABLE_I4670_...`.

## 6. The two PRODs (your answer to Q1: both may fetch and run for every draw)

Each PROD is complete in itself and they never interact, so both can run for every draw, each by its own Scheduled
Task if you wish. With the same software and the same accepted results they calculate identical forecasts and scores.

Two pieces of bookkeeping are kept by each tree for itself, and they are the only things that can come to differ:

- **"Made before its result".** Each tree marks a forecast by whether that tree already held the result when it made
  the forecast.
- **Each method's starting draw in the second OV-1 series.** Each tree sets it by when the method was first used
  there.

They stay the same in both PRODs as long as two things hold: both fetch every draw, and a new package is installed in
both between the same two draws. They come apart only if one PC misses a run or gets an install a draw late. An
example: a new method is installed in the i5's PROD before draw 1600 is fetched, and in the 3900X's PROD a week later.
On the i5 its forecast for 1600 reads "made before" and it counts in the series from 1600. On the 3900X its forecast
for 1600 reads "after (a look back)" and it counts from a later draw. The forecast itself is the same.

What I propose, and it is light:

- **Each line and each ZIP names its PC** (your answer to Q4), so there is never a doubt which PROD said what.
- **When the two have come apart and you want them alike again,** story D makes one an exact copy of the other.
- **A check that two PROD ZIPs agree,** line by line, built on the comparison tool DEV already has. It would tell you
  in one command whether the two PRODs are still in step, and where they differ if not.
- **If a figure is ever quoted from the project, the ZIP it came from is named.** By habit that will be the i5's.

**Running by Scheduled Task.** The research job is already close to what an unattended run needs; the specification
should make sure of these: it asks no question; it ends with one plain last line and an exit code that says finished,
finished with a warning, or stopped; a run that finds nothing new makes nothing; a second run started while one is
going is refused by the lock; and a STOP stays a STOP until you have read the log. If Thursday 22:00 comes before the
result is published, that run adds nothing and the next one picks the draw up; a second scheduled time costs nothing.
One habit matters: install a new package before that night's scheduled run, not after it, so that the new methods'
forecasts for that draw are made before its result is fetched.

## 7. What it costs

- **One recalculation in each tree.** The settings reader is one of the engine's files. Any change to an engine file
  changes the engine's fingerprint, and every tree then makes everything again: about 50 minutes each on the 3900X
  (DEV's full recalculation took about 49 minutes on 30 November, with fewer methods).
- **The "made before" status of a few lines.** After a recalculation, every forecast for a draw already on file
  truthfully reads "after (a look back)". PROD's second series began at Powerball 1594 and Oz Lotto 1711, so that is
  the lines of those draws and of each draw until the change. The series keeps its draws and its figures; the original
  records stay in the backup made before the change. The sooner the change, the fewer the lines.
- **Rework.** The deployment commands and their tests are rewritten around the ZIPs; the manual's sections 3 and 5 to
  7 and its command reference are rewritten; the local runner's rulebook names today's commands and must follow. The
  working parts are reused as they are (the install planner, the copy, the checks already take a plain folder). It is
  a specification, a review, a build and a rehearsal with scratch trees on Windows: several sessions, not one.
- **Order.** Do the change and its recalculations on the 3900X first. Only then make the i5's PROD from the 3900X's
  PROD ZIP (4.6), so the slow PC never recalculates.

**Narrowing the engine's fingerprint (Q2: you leave it to the reviewer and me).** The engine's fingerprint covers 29
files today. Some of them cannot change a single forecast: the settings reader, the lock and the backup code, for
example. That is why a plumbing change costs a scientific recalculation. In the same change those files could get a
fingerprint of their own, one that the infrastructure's flag still vouches for when installing but that makes nothing
again. After that, plumbing changes would never force a recalculation. It redefines what the engine's fingerprint
stands for, so the rule for "cannot change a result" must be strict. It goes to the reviewer as an open question, to
be attacked.

**A cheaper interim form exists.** The ZIP commands can be built with no engine change: today's settings file is kept,
each tree names its own true folder in it, and the other sections are filled in but unused. You prefer the clean
version; this is the fallback if you want the i5 running sooner.

## 8. What I was not sure of, in plainer words, with what is now known

**8.1 "Installing into a tree from inside it."** This is not a special case you would meet; it is every install under
this proposal, and the doubt is mine to settle, not yours. Today `Install.bat PROD` is a program that runs in DEV's
folder, with DEV's Python, and changes PROD's files from outside. Under the proposal `Install_From_Zip.bat` runs in
the tree it is installing, with that tree's own Python, because on the i5 there may be no DEV. So the program replaces
files of the tree it was started from. Windows sometimes refuses to replace a file that is in use. I expect no
trouble, for two reasons: the installing program's own code runs from the unpacked package in the transfer folder, not
from the tree; and an install never touches the tree's Python environment. It is proved in a rehearsal with scratch
trees before any real tree.

**8.2 The i5's Python environment.** `install_upgrade_dependencies_into_venv.bat` installs the Python packages the
system needs. Most packages can be downloaded ready-made. When no ready-made one exists for the Python version in use,
the installer has to build the package on the PC, which needs Microsoft's compilers. Your script allows that building
only on the PC named 3900X; on any other PC it insists on ready-made packages and reports a failure if one is missing.
So on the i5 it will either simply work, or stop at some package. The way to find out is to run the two environment
scripts in an empty test folder on the i5: about ten minutes, and the first thing to do there. If a package fails, the
choices are to allow building on the i5 too (the compilers would have to be installed there), or to give trees that
only run research a shorter list. The list today is a general one, longer than the living system uses.

**8.3 The size of a PROD ZIP: answered.** About 290 MB today (your listing; it has grown by 30 to 37 MB with each
eleven methods). Carrying that is nothing, and unpacking it should take a minute or two; the rehearsal will measure
it. Your ten PROD ZIPs of four days come to 2.4 GB, with 3.1 TB free on T:.

**8.4 Could results differ between the 3900X and the i5, or between Windows 10 and Windows 11?** What the code shows
today:

- **The forecasts and scores should be identical.** No method imports NumPy or SciPy. The only functions any method
  imports from Python's `math` are `comb`, `gcd` and `lcm`, which are exact whole-number functions. Each method works
  in exact whole numbers and fractions and turns its exact result into a decimal only at the very end, a step that
  rounds the same way everywhere. The engine's scoring and its OV-1 arithmetic use `comb` and `isqrt`, also exact.
  Exact arithmetic gives the same answer on any processor and any Windows.
- **The reports are where a last digit could differ.** The reporting part uses logarithms, exponentials and NumPy.
  Those come from maths libraries that can round the last digit differently on another processor or another version of
  Windows. Any such difference would be far below what the reports print, and it cannot touch a forecast, a score or a
  series.
- **Windows 10 against Windows 11:** I know of nothing we use that behaves differently in a way that changes a result.
  The same Python and the same ready-made packages serve both. What differs is around the edges: the browser the
  updater drives, Scheduled Tasks, and the maths library just mentioned.
- **A test would settle it, and I think it is worth doing once:** on the i5, in a scratch copy, recalculate everything
  from the same accepted results and compare it with the 3900X's ZIP using the comparison tool, which compares every
  field exactly. The same run tells us how fast the i5 really is, which we still do not know.

**8.5 "A tree cannot rename its own folder."** This arises only when a whole tree is put back from a backup ZIP, or a
new one is made (4.6): rare, and never on a draw night. Today `Restore.bat`, run from DEV, renames the old PROD folder
aside and puts a fresh folder in its place. Under the proposal there may be no DEV on that PC to do it from, and a
program that is running from inside `E:\a_p_r_i_r_PROD` cannot rename `E:\a_p_r_i_r_PROD`: Windows keeps hold of a
folder while a program is running in it. So the helper of 4.6 must be started from somewhere outside the tree (the
transfer folder, say), or the two steps are done by hand: rename the old folder, unpack the ZIP. I have reasoned this
and not tested it; the rehearsal will.

## 9. Your answers, and what is still open

| | Question | Your answer (20:43) |
|---|---|---|
| Q1 | How the two PRODs relate | Either; assume a Scheduled Task on both, fetching and running for every draw. They do not interact. Section 6. |
| Q2 | Narrowing the engine's fingerprint | Put it to the reviewer; the reviewer and Claude decide. |
| Q3 | Data into a PROD | Yes: software and data both, from one PROD to another, or from any PROD backup. |
| Q4 | The PC's name in names and lines | Yes: "let's make it very clear what the origin is". |
| Q5 | Installs into the 3900X's PROD | It installs as the i5's does (the same software), or is copied to from a PROD ZIP. |
| Q6 | Backup and transfer folders | Good enough: the transfer folder alongside the backups folder. |
| Q7 | The size of a PROD ZIP | About 290 MB (8.3). |
| Q8 | Section 1 | Corrected as you wrote; otherwise good. |

Still open, all small:

- **R1.** The backup folder of a DEV on the i5: `T:\a_p_r_i_r_backups\DEV`, as I have taken it (section 3)?
- **R2.** Retirement made in DEV and carried by the package (4.5): is that what you want?
- **R3.** The check that two PROD ZIPs agree (section 6): wanted?
- **R4.** The once-only test of 8.4 on the i5 (recalculate in a scratch copy and compare): wanted?

## 10. What happens next

1. With your word, this goes to the reviewer, with today's out-of-date records corrected in one go.
2. A specification, reviewed in turns, then your ratification. The engine change, the rule change of 4.3 and the
   retirement change of 4.5 are yours to decide.
3. On your separate GO: the build in DEV; a rehearsal on Windows with scratch trees standing for both PCs; the change
   through the three trees on the 3900X; the i5's environment tried; the i5's PROD made.

## 11. What changed from v0.1 (all from the owner's review of 20:43)

- Any tree may live on either PC; the i5 may hold a QA and a DEV; either PC can carry everything if the other breaks
  (U5, U8; sections 0, 3, 4.6; stories F and G). v0.1 had assumed DEV and QA on the 3900X only.
- A tree may lie at any depth, not only at the top of a drive (U7, section 3).
- The copy's source is a PROD backup ZIP that the owner names, made by a job or by `Backup.bat` (U6, 4.3). Every tree
  still backs itself up; only a PROD's backup is copied from (section 2).
- Both PRODs may fetch and run for every draw, perhaps by Scheduled Task (U10, section 6). v0.1 had suggested one
  reference and one standby.
- Example settings files, with comments, for each tree on each PC (section 3); the i5's QA and DEV added to the table.
- Retirement is made in DEV and carried by the package (4.5), from the owner's two questions.
- The PC's name also in the package's name (section 2, 4.1).
- Section 8 rewritten in plainer words; 8.3 answered from his listing; 8.4 answered from a scan of the code, with
  Windows 10 against Windows 11.
- His answers to Q1 to Q8 recorded (section 9); four small points left open.

Tonight's install into the 3900X's PROD used today's commands and is not affected by any of this.

END.
