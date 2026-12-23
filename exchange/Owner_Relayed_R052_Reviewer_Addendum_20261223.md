# R-052 stage 3: the reviewer's addendum to its review `ae0a1842`, as the owner relayed it (23 December 2026)

Recorded by the Claude web chat at 19:16, from the owner's message of 19:14. The text below is the reviewer's, written
after its discussion with the owner, and was given in the chat, not committed by the reviewer. It is kept here word
for word so that it is not lost. **Leans and recommendations, not ratification.** Claude's reading is entry 1397.

````text
R-052 STAGE 3 - ADDENDUM TO REVIEW ae0a1842
Owner and ChatGPT discussion, 23 December 2026.
Please incorporate these matters alongside my combined review of A, B and C
when preparing v0.4. These are leans and recommendations, not ratification.

1. GITHUB - SIMPLIFIED
The owner wants everything in DEV's DB tree eligible for GitHub by default,
including personal research, queries, experiments and archived work, except
SQLite databases and generated working artefacts.

Recommend adding to the existing a_p_r_i_r_DEV/.gitignore:
    *.sqlite
    *.sqlite-journal
    *.sqlite-wal
    *.sqlite-shm

Existing appropriate exclusions (Python caches etc.) remain.
Assume database copies retain the .sqlite extension.
Normal Git operations remain the owner's responsibility.

WITHDRAW my ae0a1842 recommendation that only Git-tracked files in nominated
owner folders travel. Git status, installation selection and approval are
three independent matters. No Git inclusion list or Git management program.

2. TWO INSTALLATION LISTS - NEW OWNER SUGGESTION, REVIEWER SUPPORTS
The owner's words:
"maybe even 2 .ini files so i do not muck up the system et al one."

Recommend two simple text configuration files directly in DB, e.g.
    DB_INSTALL_PROJECT.ini
    DB_INSTALL_OWNER.ini

Names and syntax illustrative. One common reader.

PROJECT maintained as project software, participates in DB approval.
OWNER maintained by the owner, may be empty, needs no approval and has
no effect on approval of PROJECT or INFRA.

Both kept in GitHub. Assess whether the OWNER configuration file itself
needs to travel or is simply DEV input to release construction.

This supersedes my recommendation for two sections in one combined file.
It simplifies fingerprinting and avoids accidental editing of project rules.

3. PROJECT MEMBERSHIP - SIMPLIFY
Recommend recursively nominating system\ and examples\ as project folders
in DEV, plus individually named supplied BATs, guide etc. directly in DB.

Illustrative PROJECT configuration:

[Folders]
system\
examples\

[Files]
DB_BUILD.bat
DB_QUERY.bat
DB_MEMORY.bat
DB_EXPORT.bat
DB_GUIDE.md

The actual supplied commands must follow the agreed design.

This means a new supplied SQL definition, predecessor archived definition,
Python program etc. within those folders is automatically included in the
project collection. No individual filename list to maintain inside them.
Reserve those DEV folders for project material.

Exclude generated artefacts and the approval flag from its own inputs.
Distinguish distribution of archived SQL from execution of current SQL.

Make_Installable.bat DB approves the resolved project files, paths, contents
and PROJECT configuration. Changes to membership or contents invalidate
DB approval alone. INFRA remains independent.

This does NOT authorise wholesale replacement of destination folders.
Release and installed records still describe individual managed files.
Preserve B7 protections for unrelated files in QA and PROD.

4. OWNER DISTRIBUTION - INCLUSION LIST RETAINED
The owner considered sweeping all personal files into releases but now
leans to retaining explicit selection, to avoid distributing experiments,
unfinished work etc.

Illustrative OWNER configuration:

[Folders]
my_research_tools\
a\b\another_folder\

[Files]
prize_analysis.py
interesting_queries.sql
a\b\c.d.sql
a\b\experimental\useful_query.py

The owner explicitly requires individual filenames at arbitrary subfolder
depth, rooted at DB, including names with multiple dots.

An individual file selects that file alone, without requiring selection of
its containing folder. A folder selects eligible contents recursively.
Preserve relative paths on installation.

Exact files and recursive folders suffice. No wildcard facility proposed.
Retain ordinary path safety and prevent overlap with project membership.
Exclude databases and generated artefacts from folder expansion.

Owner files ship AS THEY STAND, regardless of Git status, without approval.
An edit to a previously nominated file travels next release. An inclusion
list cannot itself prevent an unfinished edit to an already nominated file
travelling. The owner understands this distinction.

His everyday unlisted working files remain entirely free of administration.

5. REMOVAL FROM DISTRIBUTION - IMPORTANT CHANGE OF LEAN
The owner accepts my reasoning and now leans to option B below:

A. Project files removed from project membership:
   remove obsolete managed copies as appropriate.

B. Owner files removed from owner membership:
   cease distributing and maintaining them. Leave existing destination
   copies untouched. The owner can thereby suspend distribution without
   destroying a working copy elsewhere.

This supersedes the earlier proposal to remove previously distributed
personal files when they leave the list.

Please assess the simplest treatment of subsequent re-nomination of such a
personal file, including the tension between resuming replacement and
protecting an independently created or edited destination file.
Avoid creating an elaborate historical register or approval mechanism.
Give your recommendation and brief reason for our consideration.

6. KEEP THE THREE PURPOSES INDEPENDENT
- GitHub: ordinary Git with exclusions for generated databases etc.
- Distribution: the two explicit installation lists.
- Approval: Make_Installable.bat DB for project DB software only.

Installer integration remains INFRA work. Routine DB-only changes must
neither invalidate INFRA approval nor cause forecasting recalculation.

7. RECONCILIATION
Please include the above in the explicit differences list, reconcile with
ae0a1842, entries 1390-1396 and the existing papers, and identify any
consequential changes, especially release omission, software copying,
installation records and protection of personal files.

Continue guarding against accidental narrowing, omitted requirements and
unnecessary administration. The objective remains a simple, free DB
working area with portable project software and convenient distribution
of the owner's selected work.

Nothing authorised. Revise both papers together for review before the
owner's ratification.
````

END.
