# R-052 stage 3: the project owner's directions on installing, releasing and copying (23 December 2026)

Recorded by the Claude web chat. **His directions for the design, in his own words; not yet his ratification,** which
he gives with the two papers. They followed Claude's ratification message (nine points; after his "yes please" of
23:07) and the reviewer's PASS on v0.5 (entry 1404). Long lines are wrapped for the records' 120 characters, and the
tabs of his first table are shown as " | "; no word is changed. In his message of 23:42 the lines that are not his
own are Claude's reply to his question, which he copied and wrote into or beneath. Claude's reading of all of it is
`exchange/Claude_R052_Stage_3_Owner_Directions_And_v0_6_20261223.md` and decision log entry 1406.

## 1. His question (23:16)

````text
Cam we clarify/discuss P6 step by step since files only get installed if they exist via the file that specifies
them ? Then clarify/discuss difference 1 since the working is ambiguous/
````

## 2. His answers (23:42)

````text
please advise me on this: Re P6:
What the install finds in QA | What it does
a) No such file in QA | Installs it - OK
b) The file is there in QA, and QA's record names it | Replaces it if it's different - OK
c) The file is there in QA, not in the QA record, and different (the installer file and the QA file are not
identical) | Stops, because it may be yours - no, replace target, I think I tried to flag the user knows that the
installer replaces whatever may be there in the target already.
d) The file is there in QA, not in the QA record, and identical (the installer file and the QA file are
identical) | This is P6 - do the same as c)


Difference 1, reworded
This is about your list and your files only.
"Held back" means they aren't sent or installed that time.
Nothing is deleted, the copies already in other trees stay as they are, and everything else goes ahead.
As the paper stands, one problem holds back all your listed files:

When | Problem | Example

Making a release in DEV |
Your list has a bad entry or names a missing file |
You list prize_anlysis.py, a typo
me:
I am happy that making a release fails if I specify it a bad file/folder which does not exist
on the basis of I prefer a good known release without potential issues in it.

Making a release in DEV |
The project's list can't be read |
We can't check whether your files clash with the project's
me:
I am happy that making a release fails if I specify it a bad file/folder which does not exist
on the basis of I prefer a good known release without potential issues in it.

Installing in QA or PROD |
One of your files would overwrite an installed project file |
The project drops DB_X.bat and you list your own DB_X.bat, but QA still has the project's one
me:
To be clear and unless you object - I don't care about what is or is not in
DB targets (QA, PROD) already, and if you concur I'd be happy to simply overwrite targets
on the basis the user knows the consequence and should do their own backups of their
own stuff (eg I regularly save stuff into folder "0save" subfolders in other projects.

Copying software from a backup |
One of your files isn't in that backup |
You deleted old_query.sql in PROD, then copy PROD's software to QA
me:
this one is a bit ot a conundrum, lets consider it and expectations of this process.
Essentially, a user would be expecting the target to be a software clone of the source
and unless too hard to do the software copy process could emit a big bold message about that.

Does that help ?
````

## 3. What Claude then proposed, in short, and his question on it (23:47)

Claude agreed, and proposed, for his "yes":

- **installing:** one rule for both lists: if a list names a file, the install puts it there and replaces whatever
  was there; only named files are touched; the install's backup holds what was replaced; the plan names each file it
  will replace, with no prompt. **One addition:** when his file replaces the project's, the tree's record must then
  show it as his, or a later project release could delete it as an old project file;
- **making a release:** if either list cannot be read, has a bad entry or names a missing file, no release is made;
  an empty list of his is still fine; unapproved `DB` software still does not block a release; the cost is that a
  wrong line in a `DB` list also holds up an urgent methods release until it is mended;
- **copying software from a backup:** one of his installed files missing from the backup: everything else is copied,
  with a big bold message naming the file, and any copy already in the target stays; a file of his edited in the
  source tree is copied as edited; one of the project's `DB` files missing or altered: all the project's `DB`
  software is left out, with the same message, and the target keeps what it has. Only files that arrived through a
  release or an earlier copy are included.

````text
re "One small addition, for `DB_X.bat`: when your file replaces the project's, QA's record must then show it as
yours. Otherwise a later project release could delete it as an old project file." where does that record exist ?
If they (system and mine) live within DB they themselves are listed (maybe?) and overwrites targets too ?  I
assume those records live elsewhere probably.
````

Claude answered that the record is the installer's own, `records\INSTALLED_DB.json` in each QA and PROD tree, outside
`DB`, beside `INSTALLED.json`; that no list can name it; and asked again whether to go ahead on that basis, the copy
rules in the table included.

## 4. His answer (23:47)

````text
yes
````

END.
