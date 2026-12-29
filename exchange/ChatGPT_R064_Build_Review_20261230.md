# R-064 build review | 21b3e625 | 30 December 2026

**Corrections required before pulling for the DEV SAME proof.** An ordinary backup with the old software
is fine in the meantime. Keep a pre-pull backup of the unchanged baseline. Settle the engine corrections
together so the proof covers the final bytes and the owner need only recalculate once.

Static review against RAT-200 and RAT-201 v0.2 and entry 1591 at a7a4729e. I read the selection and writing
code, traced the install, copy, list, settings and command paths, and inspected the relevant tests and
committed outputs. The examples below are code traces. I ran nothing, accessed no draw data and changed
no software. No operational authority follows.

## 1. Can a replaced file be missing? Yes, in a case variation of the cache problem.

**R64-1 | Fix before delivery, preferably with this correction.** deploy/db_lists.py:172 rejects a cache
component ignoring case in a written path. But files_of_entry at 295 filters recursive children with
name != CACHE_FOLDER. List Kit under [Folders] with Kit/__PYCACHE__/notes.sql in DEV. It is an ordinary
SQL file and can travel. release_tools.py:132 includes the resolved DB members. The receiving DB name
check in installer/db_delivery.py:142-154 accepts this name.

Suppose QA already holds DB/Kit/__pycache__/notes.sql. On ordinary case-insensitive Windows these are
the same destination. backup.py:104 skips QA's lowercase directory before select sees a file. Delivery
can replace the old bytes without them in the ZIP. The same applies to a software copy from a backup
that carries the uppercase path. No bad exclusion list is needed.

Filter recursively discovered cache folders case-insensitively in DEV. Test both lists with a mixed-case
child below a named parent, a .sql file inside and a normal sibling. Confirm the SQL never ships.
Changing only the backup filter to skip more folders would make this worse. The v0.2 decision to fix the
sender suffices for the stated history of releases. Existing generated caches stay outside recovery.

For ordinary files the core fix works. receiver.backup_first passes before_change=True at the pause and
at an established install. copying.carry_out_copy uses it before SOFTWARE, DATA and BOTH. The shared
path protects ordinary DB replacements independently of the installed set. The DB-only install and
SOFTWARE ZIP assertions are valuable. BOTH also checks QA's old policy bytes. No extra full BOTH fixture
is needed just to repeat the ordinary DB assertion. The fresh paused folder has no prior whole-tree
backup guarantee. The owner list is preserved during a fresh install.

## 2. Can an exclusion do more than intended? Yes.

**R64-2 | Before pull, engine.** backup_exclude.read_list:130-151 clears the section for [Unknown] but
leaves the previous kind active after a malformed header. Consider these three lines.

    [Folders]
    [Files
    DB\work

The second line is reported as bad. The third still excludes the entire work folder recursively.
A heading like [Files] followed by an inline comment has the same risk. A line starting with [ cannot
begin a valid exclusion path here. Clear the section immediately, accepting only a whole valid heading.
Name the affected lines and resume at the next sound heading. Keep literal brackets within filenames.
Test both cases on a ZIP with work/keep.sql and a later valid exclusion. The existing [Programs] test
does not cover this. Also reject repeated trailing separators rather than silently stripping all of them.

**R64-3 | Before pull, engine.** backup.backup_with_words:165 selects for display, then make_backup:136
selects again for writing. A first read that fails transiently can announce no exclusions while a second
read succeeds and leaves files out. Editing the list between reads can do the same. A first walk error
can also suppress the summary entirely on a successful retry. The tree lock does not lock a text editor.
Use one selection for the real ZIP and its words, or report the selection actually used by the writer.
Keep direct make_backup callers working. Test a change between announcement and writing, and compare
the actual ZIP against what was said. This removes a redundant walk and a second list and record read.

**R64-4 | Before pull, engine.** installed_files:166-178 treats some damaged records as a trustworthy
empty or partial list. For example {"project":{"files":"abc"},"owner":null} gives three one-letter
paths. An empty object as a section also becomes an empty file set. Duplicate JSON names silently keep
the last value. Under [Folders] DB an ordinary backup can then omit software without the promised warning.
The pre-change override still protects ordinary DB files. The current test even uses partial records with
one-character digests as its good case.

Use a real valid record fixture. Reject duplicate keys and malformed format, sections and file maps,
including non-dictionaries and invalid paths or digests, to the conservative fallback. A project section
may be null. The owner section must exist in its proper form. Use installer/db_delivery.py:176-218 as
the reference without importing the installer into research. Exercise malformed but parseable records
and a real edited owner file. Distinguish a genuinely absent record from an unreadable one as v0.2 does.

**R64-5 | Before pull, engine.** can_be_left_out:106-110 never checks the game component. A literal
[Folders] entry results/research/other/reports can exclude a private or future folder outside the two
games. Limit it to the defined games, case insensitively. Add one negative case beside the two games.

A persistently undecodable list disables elective exclusions. A required file that cannot be archived
must still stop the backup. Companion grouping and protection of the two DB lists look right.

## 3. Other findings and scope

- A4 routing and empty versus absent look right. Before release, check the copied list bytes just as
  copy_data checks its files. copying.py:743-744 currently writes after the installed-record check, with
  no subsequent comparison covering this list. Use planner.differing. A staged path inspection error
  should not be advertised as absence. Prefer an explicit missing-file case over is_file() there.
- A6 suits the two fixed subfolder names. Keep name a single internal folder component when PCF calls
  it. An absolute name can otherwise replace root in root / name, and mkdir precedes the final check.
  No general folder management needed. A wrong value in valid INI syntax is deferred as intended.
- Level 6 and one progress reporter are proportionate. The double selection is the main excess.
  Wildcard warnings, project precedence even while unapproved, literal overlap and matched-file handling
  look sound apart from R64-1. The owner's stale INI comment remains his.
- Entry 1591's launcher wording, status commands, fresh pause and document changes are reasonable.
  I support the focused scope on technical grounds. Record the owner's acceptance of substituting it
  for design test 8 if still outstanding. His question about necessity alone does not establish a full
  suite pass. Claude's evidence is Linux only, 26 selected test files with skips and the planted-fault
  output. No result is inferred from stopped runs. The old-example test proves just the pause helper.
  For the correction rerun the affected groups and their new regressions, including delivery, release,
  backup, job and command paths. No demand for a second full campaign.

Please return the correction commit and evidence for focused recheck. The backup under the old software
can precede that. Hold the pull and proof until the engine fixes are in. No change to the scientific rules,
no new approval machinery and no reopening of PCF are proposed.
