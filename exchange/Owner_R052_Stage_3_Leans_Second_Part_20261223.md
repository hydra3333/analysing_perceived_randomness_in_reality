# R-052 stage 3: the project owner's further leans (23 December 2026, 17:23)

Recorded by the Claude web chat at 17:26. **His leans and thoughts, in his own words, and not his ratification.** The
paragraphs that do not begin "me:" are Claude's reply of 10:29, which he copied and wrote beneath; the last block,
"New", is wholly his. Long lines are wrapped for the records' 120 characters; no word is changed. The first part
is `exchange/Owner_R052_Stage_3_Leans_20261223.md` (entry 1390); Claude's reading of this part is entry 1393.

````text
## Six that need a word

**D1, dash instead of slash.** It works: all 106 variant names use only letters, digits and underscores. The catch
  is that the engine, reports, workbooks and OV-1 records all write `E_002/RECUR_MEAN_ALL_V1`, so a name copied from
  a report wouldn't match in a query. The slash is only ever data inside quotes, never a field or file name, so it
  causes no SQL trouble. I'd keep the slash.
me: ok kleep the slash


**E3, ship the tools.** You recalled two correctly: the `sqlite3.exe` shell and DB Browser for SQLite. The
  reviewer's earlier position was to supply the shell and not DB Browser.
- **Shell:** I agree with shipping it. It is one small file. You'd download it once from sqlite.org into DEV; I'd
  record its version and checksum, and it would travel with every release.
- **DB Browser:** I'd not ship it. It is a folder of many files that would sit in Git and in every release, tree and
  backup. You can keep your own portable copy and open the databases with it.
me: ok ship the  the `sqlite3.exe` shell... were there other things we could ship too (ok not the DB Browser) ?

**E5, restore.** Your last-resort case is already covered. A full restore unpacks the whole backup into an empty
  folder, and the backup contains all of `DB`, including your databases.
E5 was about the other operation, `Copy_From_Backup.bat`, which copies only software or data. Given your lean, I'd
  now have a software copy carry the supplied `DB` software too, so the two stay in step.
Your databases would still move only with a full restore.
me: yes to having backups and software copies also carry the supplied `DB` software too and copy it to keep them in
  step

**E7, the i5.** This is simpler than my scratch-copy idea, and I'd adopt it. The consequence is that we learn
  whether a game fits in the i5's memory only after it is installed.
That is harmless: the RAM check declines memory mode and working on the file still works. It changes a roadmap line
  agreed with the reviewer, so I'll tell it.
me: LEAN: yes. it is another prod; we install it like we would on 3900X prod (via make_installable DB) after trying
  QA/PROD on 3900X.

**E8, Claude Code reading the real trees.** This is the one I'd advise against as written.
- **Your stated purpose is already met.** Fresh test databases from real data need no new access. A task can already
  copy DEV's data into a scratch tree under `D:\DELETE_ME` and run the loader there. I only add the `DB` commands to
  the scratch list.
- **What your lean adds** is reading QA, PROD and your own research databases. That relaxes three rules you set
  deliberately: no reading QA or PROD, no reading results folders, and no displaying or computing with draw
  outcomes. It also means changing the frozen permission settings.
- **"Read-only" would rest on the rulebook's wording alone.** Windows wouldn't enforce it.
me: Discussion:
How can claude code properly final-test-run a loader without it reading a real tree from DEV QA PROD ?
In order to test "for real" (there is nothing better than running against a copy of live data with all its foibles)
  - allow Claude Code to read (at a minimum) DEV "live data/report trees" and create its own DB.
I still mildly lean read-only access to all real data/report trees.

** New: whether unapproved DB changes in DEV should block a release ?
Hmm, a very good question. A discussion and thought for you and reviewer to assess and either reject or improve on:
No it should not block, it is a bit free-form .
Maybe there a subfolder of "approved" or "current" stuff which is installable, eg bat sql py etc and especially
  loader and schema definitions etc ?
Maybe the schema etc is also version controlled, current fixed filenames in "approved" and IIRC we and/or reviewer
  discussed similar somewhere and mentioned an 'archive' folder containing versioned filenames (which is also
  installable) ?
Once we have agreed on that, define what is installable and thus forms part of a release, perhaps everything in the
  prevailing DEV DB tree at that point in time, eg
- the DB software
- the archive subfolder tree
- the approved subfolde tree
- all bat sql py in the DB tree
- the portable cmdline software et al
- excluding .sqlite database files
````

END.
