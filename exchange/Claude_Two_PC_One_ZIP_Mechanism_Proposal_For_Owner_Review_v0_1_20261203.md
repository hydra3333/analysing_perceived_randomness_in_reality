# Two PCs, two PRODs, one way to move things: a proposal for the owner's review (v0.1, a draft)

3 December 2026, 18:32. Written by the Claude web chat (on Fable) at the owner's request (18:28): "make the proposal
human readable with examples since I'd like to review it before we involve chatgpt. I would like to try to catch
anything I had mis-stated or made unclear."

**A draft for the owner. Not yet for the reviewer. Nothing here is agreed, ratified or authorised: no code, no
install, no run, no PC work.** When the owner has corrected it, it goes to the reviewer, and it then replaces the
design parts of decision log entries 636 to 642 and section 1 (J1 to J8) of
`exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md`.

Based on: the owner's words of 17:58 to 18:28 today (decision log entry 643 and this entry's); the living system's
code read today at main `080030a`; one cloud trial (the install planner run from software unpacked from a ZIP, entry
636). Every command name, file name and printed line below is an example to make the idea concrete; the exact forms
are settled in the specification.

## 0. In one minute

- **Two PRODs.** The i5 gets a PROD on its new SSD and does the normal runs. The 3900X keeps its PROD on G: as a
  backup that can take over.
- **One rule: trees never read each other's folders; they exchange ZIPs.** Software travels as a package ZIP made in
  DEV. Data travels as a PROD backup ZIP, which every PROD job already makes.
- **One mechanism each:** one command installs a package (into QA, into either PROD); one command copies from a PROD
  ZIP (into DEV, QA, or the other PROD).
- **Drive letters stop mattering.** A tree's settings file shrinks to three lines: its role, its own backup folder,
  its own transfer folder. A tree is wherever its folder is, and can be moved by moving the folder.
- **The price:** the settings reader is an engine file, so each tree recalculates everything once (about 50 minutes
  each on the 3900X), and the deployment commands, the manual and their tests are reworked. Done once, on the 3900X,
  before the i5's PROD exists.
- **For you:** please check section 1 line by line, and answer the questions of section 9.

## 1. What I understand you want (please check every line)

- **U1.** The 3900X stays the main PC for development. DEV, QA and PROD stay on it, where they are.
- **U2.** The i5-4670 gets a second PROD, on a new SSD that will be drive E: there. The normal PROD run is going to
  take a long time, and the 3900X "is starting to get tired", so the i5's PROD does the normal runs: it fetches each
  new draw and runs the research job.
- **U3.** The 3900X's PROD stays on G: on purpose, as a backup. If the i5 dies, it must be possible to install into it
  and to run it.
- **U4.** Drive letters differ between the PCs and are not to be changed. E:, T: and G: are in use on both. On the
  3900X, E: is nearly full, which is why PROD is on G: there.
- **U5.** New software must be installable into QA, into the 3900X's PROD and into the i5's PROD by one mechanism,
  from a ZIP.
- **U6.** Data comes back from a PROD to DEV and QA by one mechanism, from a PROD ZIP: usually the i5's, sometimes the
  3900X's.
- **U7.** You would like the trees not to depend on drive letters, so that a folder can be moved; and each PC to have
  its own backup folder and its own transfer folder (`a_p_r_i_r_XFER`).

Three things you did not say, which I have assumed:

- **A1.** You carry the ZIPs between the PCs yourself (a USB stick or a network copy). No program of the project
  reaches from one PC to the other.
- **A2.** DEV and QA exist only on the 3900X. The i5 has no DEV, no Git and no tests: only PROD.
- **A3.** Only you run the updater, as now, and normally only in the PROD that is doing the normal runs.

## 2. The one rule

**Trees never read each other's folders. They exchange ZIPs.**

Today DEV's commands reach into the other trees' folders to install, to copy and to restore. That is why every tree's
settings file lists where all three trees are, and why drive letters matter. If nothing reaches across, a tree needs
to know only about itself.

There are two kinds of ZIP:

| | The software package | The PROD backup |
|---|---|---|
| Made by | `Make_Installable.bat` in DEV | every PROD job when it ends, and `Backup.bat` (both exist today) |
| Holds | all of DEV's software with its flags, and the installing program itself; never results, settings or a Python environment; about 1 MB | the whole PROD tree: software, accepted results, every forecast, score and report, the records; not the Python environment |
| Used for | installing into QA and into either PROD | copying PROD's data (and its software) into DEV, into QA, or into the other PROD; and restoring |
| Example name | `INSTALLABLE_20261210_101500.zip` | `PROD_I4670_20261210_203000_after_job.zip` |

What the rule buys:

- **QA tests exactly what PROD gets.** Today `Install.bat QA` and `Install.bat PROD` each read DEV's folder as it is
  at that moment. With a package, QA and both PRODs install the same file.
- **Installing into QA rehearses the install into the i5's PROD,** because it is the same command reading the same
  ZIP.
- **A finished ZIP cannot change while it is read,** so a copy no longer needs another tree's lock.
- **No tree needs to know where another tree is.** That is what frees the trees from drive letters.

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

- **The tree is the folder its launcher lies in.** As now, the folder's name must end with the role (`..._DEV`,
  `..._QA`, `..._PROD`), so a tree renamed aside runs nothing. There is no `tree_root` line any more: to move a tree,
  move its folder.
- **The backup folder and the transfer folder must lie outside the tree** (today's rule for the backup folder, kept).
- **The file is the tree's own.** It is written by hand, once, on the PC where the tree lives. Nothing from a ZIP ever
  replaces it, and Git ignores it (as now).

Where everything would be. The tree folders are as you described them; the backup and transfer folders are examples
and are your choice:

| PC | Tree | Its folder | Its backup folder | Its transfer folder |
|---|---|---|---|---|
| 3900X | DEV | `E:\SOFTWARE-Win11\...\a_p_r_i_r_DEV` (in the Git folder, as now) | `T:\a_p_r_i_r_backups\DEV` | `T:\a_p_r_i_r_XFER` |
| 3900X | QA | `T:\a_p_r_i_r_QA` | `T:\a_p_r_i_r_backups\QA` | `T:\a_p_r_i_r_XFER` |
| 3900X | PROD (the backup one) | `G:\a_p_r_i_r_PROD` | `T:\a_p_r_i_r_backups\PROD` | `T:\a_p_r_i_r_XFER` |
| i5 | PROD (the normal runs) | `E:\a_p_r_i_r_PROD` (the new SSD) | `T:\a_p_r_i_r_backups\PROD` (the i5's own T:) | `T:\a_p_r_i_r_XFER` (the i5's own T:) |

The transfer folder has three jobs: DEV writes its packages there; you drop there a ZIP carried from the other PC; and
a ZIP that is being read is unpacked there, and checked, before anything touches a tree.

## 4. The commands, with examples

### 4.1 In DEV: `Make_Installable.bat` flags, and now also makes the package

Flagging stays what it is: it records, by the content of the files, what you approve for installing. It is not aimed
at any one tree. The new part is the last line:

    E:\...\a_p_r_i_r_DEV> Make_Installable.bat ALL INFRA
    flagged: E_012/REGIME_W1_P3_V1 (fingerprint ...)
    already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint ...)
    ...
    flagged: the infrastructure (engine ..., updater ..., reporting ..., launchers ...)
    Package made: T:\a_p_r_i_r_XFER\INSTALLABLE_20261210_101500.zip (64 methods flagged)
    Done.

The package is the same whichever tree it will go to. If the i5 dies next month, the same ZIP, or any later one,
installs into the 3900X's PROD. You commit the flag files to Git as you do now.

### 4.2 In the tree being installed: `Install_From_Zip.bat`

Run in the folder of the tree that is to receive the software. First look, then do:

    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_20261210_101500.zip --show
    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_20261210_101500.zip

The same two lines in `G:\a_p_r_i_r_PROD` on the 3900X, and in `E:\a_p_r_i_r_PROD` on the i5 once the ZIP has been
carried into the i5's transfer folder. A bare file name is looked for in the tree's transfer folder; a full path works
too.

What it does, in this order, which is today's order:

1. Checks the ZIP: whole, readable, a package and not something else, no file name that would land outside the tree.
2. Unpacks it into the transfer folder and judges every flag again by content. A file altered on the way makes its
   flag out of date, and then it is not installed.
3. Shows what it would do (today's lines: `add:`, `replace:`, what is passed over and why). With `--show` it stops
   here.
4. Backs the tree up.
5. Installs what is flagged and differs.
6. Runs the tree's own research job without fetching, and waits for it. The job ends with a backup, as now.

What it refuses, before changing anything: a ZIP that fails a check; a tree whose lock is held; a backup that failed.

### 4.3 In the tree being filled: `Copy_From_PROD_Zip.bat`

Run in the folder of the tree that is to receive the copy. The source is any PROD's backup ZIP.

    E:\...\a_p_r_i_r_DEV> Copy_From_PROD_Zip.bat data PROD_I4670_20261210_203000_after_job.zip
    T:\a_p_r_i_r_QA>      Copy_From_PROD_Zip.bat both PROD_I4670_20261210_203000_after_job.zip

Before it changes anything it says what it is about to copy, and you can stop there with `--show`:

    This ZIP: a PROD backup made 2026-12-10 20:30 on I4670 at E:\a_p_r_i_r_PROD
              Powerball through draw 1595, Oz Lotto through draw 1713; engine ..., 64 methods
    This tree (QA): Powerball through draw 1594, Oz Lotto through draw 1712; engine ..., 64 methods
    It would replace: QA's software and QA's results and research data.

- **`data`** copies PROD's accepted results and everything computed from them. **`software`** makes the tree's
  software what PROD's is. **`both`** does both. DEV takes `data` only (its software is Git's), as now.
- **It refuses a ZIP that is older than what the tree holds,** unless you say so on the command line. That stops an
  old ZIP being read by mistake.
- Then, as now: a backup of the tree first, the copy, the tree's own job without fetching.
- **On the same PC no carrying is needed:** give the full path of a ZIP in PROD's backup folder, for example
  `T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261210_203000_after_job.zip`.

**Bringing one PROD level with the other** is this same command with `both`, run in the PROD that is to be brought
level. This is one deliberate change to a rule. Today nothing but software is ever copied into PROD. The new rule
would be: **nothing is copied into a PROD except software from a package, or the whole of another PROD's backup.**
Never anything from DEV or QA.

### 4.4 Unchanged

`Run_Research.bat`, `Run_Results_Updater.bat`, `Run_Reports.bat`, `Backup.bat`, the environment scripts and
`Who_Uses.bat` work as they do today.

### 4.5 Retiring a method

Today `Retire.bat` runs in DEV and writes into every tree. Proposed: it runs in the tree where the method is to stop,
and writes there only, with that tree's own next draws, as now. Order: the PROD doing the normal runs first; then DEV,
with the same reason. QA and the other PROD receive it with their next copy from that PROD's ZIP, as QA does today.

### 4.6 Making a new tree, and restoring one

A backup ZIP is the whole tree less its Python environment. So a tree is made, or restored, by unpacking one. For
example, the i5's first PROD:

1. On the 3900X: `Backup.bat` in `G:\a_p_r_i_r_PROD`. Carry the ZIP to the i5.
2. On the i5: unpack it into a new folder `E:\a_p_r_i_r_PROD`.
3. Write that tree's own three-line settings file (section 3).
4. Build its Python environment with its two environment scripts.
5. `Run_Research.bat --no-update`. Expected: nothing is made again, 0 forecasts and 0 scores, because the software and
   the results are the same.

A small helper would do steps 2 and 3 with the checks `Restore.bat` makes today (the ZIP whole, the right role, the
old folder set aside, never overwritten). Where that helper lives is a point for the specification: a tree that is
damaged cannot repair itself.

### 4.7 What goes away

| Today (run in DEV, reaching into other trees) | Proposed |
|---|---|
| `Install.bat QA`, `Install.bat PROD` | `Install_From_Zip.bat <package>` in the tree |
| `Copy_From_PROD.bat data DEV`, `both QA`, `software QA` | `Copy_From_PROD_Zip.bat data`, `both`, `software` `<PROD zip>` in the tree |
| `Create_Tree.bat QA`, `Create_Tree.bat PROD` | a new tree from a ZIP (4.6) |
| `Restore.bat <role> <zip>` | the helper of 4.6 |
| `Retire.bat` writing into every tree | `Retire.bat` in the tree (4.5) |
| The settings file with six paths, alike in every tree | three lines, the tree's own (section 3) |

## 5. Five everyday stories

**A. A draw night.** On the i5:

    E:\a_p_r_i_r_PROD> Run_Research.bat

It fetches the new draw, scores, forecasts the next draw, makes the reports, and ends with a backup in the i5's backup
folder. Nothing else is needed. The 3900X is not involved.

**B. New methods are ready.** On the 3900X, as today: the tests, DEV's own job, then `Make_Installable.bat ALL INFRA`,
which now also makes the package; you commit the flags. Then:

    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_20261210_101500.zip --show
    T:\a_p_r_i_r_QA> Install_From_Zip.bat INSTALLABLE_20261210_101500.zip

When QA looks right, carry the same ZIP to the i5's transfer folder, and there:

    E:\a_p_r_i_r_PROD> Install_From_Zip.bat INSTALLABLE_20261210_101500.zip --show
    E:\a_p_r_i_r_PROD> Install_From_Zip.bat INSTALLABLE_20261210_101500.zip

The 3900X's PROD gets it either by the same two lines there, or later, when it is next brought level from the i5's ZIP
(story D).

**C. DEV and QA are to be brought up to date.** Carry the i5's newest PROD ZIP to the 3900X's transfer folder, then
the two lines of 4.3 (QA `both`, DEV `data`), one after the other.

**D. The i5 dies, or you want the backup PROD current.** On the 3900X, with the newest ZIP of the i5's PROD that you
have:

    G:\a_p_r_i_r_PROD> Copy_From_PROD_Zip.bat both PROD_I4670_20261210_203000_after_job.zip

The 3900X's PROD is then an exact copy of the i5's as it was when that ZIP was made. From then on `Run_Research.bat`
there does the normal runs: it fetches whatever draws it lacks and carries on. The takeover is noted in the decision
log by draw number. With no recent ZIP at all, the 3900X's PROD can simply be run: it catches up from its own records.

**E. A tree is to move to another drive.** Move its folder. Nothing else: its settings file moves with it, and its
backup and transfer folders are named in that file and have not moved.

## 6. The two PRODs: how they relate (your decision, Q1)

With the same software and the same accepted results, both PRODs calculate identical forecasts. If each ran on its
own, they would still differ in two pieces of bookkeeping:

- **"Made before its result".** Each tree marks this by when it fetched the result itself.
- **Each method's starting draw in the second OV-1 series.** Each tree sets it by when the method was first used
  there.

An example: a new method is installed in the i5's PROD before draw 1600 is fetched, and in the 3900X's PROD a week
later. On the i5 its forecast for 1600 reads "made before" and it counts in the series from 1600. On the 3900X its
forecast for 1600 reads "after (a look back)" and it counts from a later draw. The forecast is the same; the two
histories are not.

My suggestion: **one PROD is the reference at a time,** normally the i5's. It fetches and runs. **The other is a
standby,** brought level from the reference's ZIP whenever you like (story D), which copies the bookkeeping too, so
the two then agree in everything. It runs on its own only when it takes over, and a takeover or a hand-back is noted
in the decision log by draw number.

The alternative is that both fetch and run for every draw. It works, since each tree is complete in itself, but then
there are two slightly different histories, and you would need to say which one the project's figures come from.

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

**A second thing the same change could do (your decision, Q2).** The engine's fingerprint covers 29 files today. Some
of them cannot change a single forecast: the settings reader, the lock and the backup code, for example. That is why a
plumbing change costs a scientific recalculation, and it is what made SUBST look so expensive this afternoon. In the
same change those files could get a fingerprint of their own, one that the infrastructure's flag still vouches for
when installing but that makes nothing again. After that, plumbing changes would never force a recalculation. It
redefines what the engine's fingerprint stands for, so the rule for "cannot change a result" must be strict, and I
would want the reviewer to attack it.

**Two small additions that the engine change makes free.** With two PRODs, their ZIPs and their lines should say which
PC made them. I would put the PC's name into the backup's file name (`PROD_I4670_...`, `PROD_3900X_...`) and into each
line's "computed in" note, beside the role and the folder.

**A cheaper interim form exists.** The ZIP commands can be built with no engine change: today's settings file is kept,
each tree names its own true folder in it, and the other sections are filled in but unused. Moving a tree is then
"move the folder and correct one line". You said you prefer the clean version; this is the fallback if you want the i5
running sooner.

## 8. What I am not sure of

1. **Installing into a tree from inside it.** The installing program would run from the unpacked package, with the
   tree's own Python. I expect that to work on Windows; it must be proved in a rehearsal with scratch trees before a
   real tree sees it.
2. **The i5's Python environment.** The dependency script allows building a package from source only on the PC named
   3900X. On any other PC it takes ready-made wheels only, and one package without a wheel for Python 3.15 makes it
   fail. That is the first thing to try on the i5, before any tree exists. A shorter package list for a PROD-only PC
   would lower the risk.
3. **How big your PROD ZIPs are.** A copy from a ZIP must unpack it first. I do not know the size, so I cannot say how
   long that takes.
4. **Whether any method's last digits could differ between the two PCs.** The shared helpers I have read work in exact
   whole numbers and fractions, but I have not checked every method. It matters only where one line is calculated on
   both PCs and compared; a standby brought level by copying never recalculates.
5. **Things about Windows I have reasoned and not tested:** that a tree cannot rename its own folder while its own
   Python runs from inside it (hence the helper of 4.6).

## 9. Questions for you

- **Q1.** The two PRODs: one the reference at a time with the other a standby (my suggestion), or both fetch and run
  for every draw?
- **Q2.** Narrow the engine's fingerprint in the same change, so that plumbing never forces a recalculation again:
  yes, no, or put it to the reviewer first?
- **Q3.** The rule change of 4.3: data may go into a PROD, but only as the whole of another PROD's backup. Agreed?
- **Q4.** The PC's name in backup file names and in each line's "computed in" note. Agreed? The names would be
  whatever Windows reports on each PC.
- **Q5.** Should the 3900X's PROD receive every install itself, or only be brought level from the i5's ZIP? Both work.
- **Q6.** The backup and transfer folders on each PC: is T: right on both, and is `T:\a_p_r_i_r_XFER` the name you
  want?
- **Q7.** Roughly how big is one of your PROD backup ZIPs today?
- **Q8.** Is anything in section 1 wrong, or missing?

## 10. What happens after your review

1. I correct this draft from your answers.
2. It goes to the reviewer, with today's out-of-date records corrected in one go.
3. A specification, reviewed in turns, then your ratification. The engine change and the rule change are yours to
   decide.
4. On your separate GO: the build in DEV; a rehearsal on Windows with scratch trees standing for both PCs; the change
   through the three trees on the 3900X; the i5's environment tried; the i5's PROD made.

Tonight's install into the 3900X's PROD uses today's commands and is not affected by any of this.

END.
