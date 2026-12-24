# R-052 stage 4 - delivery and the answers to the recheck

24 December 2026. CONDITIONAL PASS at 57ccc444. Settle S6-1 and S6-2 before asking the owner
to flag INFRA. Continue slice 7 under the existing GO. No install, flag, release, run or trial authorised.

## 1. Before INFRA

### S6-1. Authority to remove a local file (B 6.4, 7, 13)

installer/db_delivery.py 190-213, 388-389, 439-457, 491-492. A damaged record can still give a deletion
instruction. For example, change a project key from old.sql to mine.sql, retaining its digest and the
approved fingerprint. No owner entry names mine.sql. The record passes the shape checks. When the next
project set supplies neither name, removals_of schedules an ordinary mine.sql for deletion even when
its bytes differ. The changed-file message and backup do not establish that it was ever the project's.

On the source side 319 already notices inconsistent membership. On the receiving side distinguish the
right to KEEP a broken project section from the right to DELETE on its authority. A takeover legitimately
leaves a mismatch. Do not reject all such records or compute a fresh approved fingerprint. A simple
conservative fix is to leave a disputed obsolete file in place and name it when BOTH the recorded set
fails its fingerprint AND that file differs from its recorded digest. This reduces risk but cannot prove
ownership of an identical local copy. Prefer no obsolete deletions from an unverifiable set if there is
no other evidence of membership. Make explicit the trade-off for cleanup after a genuine takeover.
If changing that cleanup rule needs a design decision, put that narrow question to the owner. Keep the
usual removal rule for an intact record, including an edited obsolete project file.

Also reject duplicate JSON keys before conversion to a dict. Two "project" members can otherwise
silently become the last one. Exercise a damaged target, a damaged backup, a genuine takeover followed
by repair, and the unrelated local file. Do not add any register of personal work.

### S6-2. The installer can write a record its own reader rejects (B 6.4, 7, 9)

db_delivery.py 156-170, 211, 355-361, 412-423. The old project names x.sql. Its disk copy is missing.
No project set arrives. An owner's listed x.sql/note.sql arrives. The disk plan sees space for it.
Only exact keys pass to the owner. The new record therefore names x.sql as both a project file and
an owner folder. The next read rejects the whole record. A subsequent backup cannot carry even the
owner's other files. Reverse the two paths with the old folder absent for the converse case.

Check the combined proposed record in the plan before any change. Where the old conflicting project
path is absent, retire that stale claim only, retain the approved fingerprint and give the existing
broken-set warning. No physical file or folder is to be removed for this. A real obstruction still
refuses. Test both directions, release and software copy, then read back and copy onward. This is a
record consistency correction. No new owner control is needed.

## 2. Before trial / next relevant checks

### S6-3. Approval and release completeness

deploy/db_lists.py read_list, deploy/dev_tools.py approve_database, deploy/release_tools.py database_sets,
installer/db_delivery.py 238-274. Today's DB_INSTALL_PROJECT.ini includes itself and system, as needed.
A syntactically sound edit dropping the self-entry loses the list from approval and delivery. Dropping
system can leave a flag used in DEV but absent from the approved payload. Check the project list covers
itself and the flag location (the flag need not exist before first approval). Require the actual flag
in the project section of an approved release. Test omissions before the first DB approval. This is
about the project's own list only. Also avoid silently collapsing distinct case-only files discovered
in a folder on a case-sensitive source (read_list's taken set). No change to personal approval.

### S6-4. Part A - R09 evidence still open

tests/test_research_db_save.py 251-271. I accept the empty pair round trip and subsequent enforcement.
I withdraw any assumption that an empty child alone suffices. But the parent-only replay reuses
self.newer, which already contains p, k, i and full from line 252. The test at 271 accepts ANY failure.
The duplicate objects alone suffice (compare the second load test at 187). This does not establish the
reported cause. Use a fresh target for parent.sql, require the actual foreign key mismatch on the
parent insert, and show rollback. A control with the index available first can isolate the cause.
Keep the cautious refusal and ALL advice pending that result. If fresh replay succeeds, narrow the
refusal accordingly. No change to the ratified export order on this evidence. The separate no-key
diagnosis and the both-empty case are sensible. No owner decision for the test.

R06 and R07 closed for the reported defects. Claim precedes cleanup ownership. Save-as checks
companions up front and finally. Session.saved is set before messages, the replacement-only try and
finally in DB_QUERY preserve outcome 4 after publication. DB_SAVE's interrupted-file wording is better.
R04 accepted with the documented spelling limit and N1 unchanged. Retain SQLite's actual diagnostic.

## 3. The rest of delivery

receiver.py 632-659, 693-700 and copying.py 698-723 replan under lock, back up an established tree
before changes when required, and check DB files before writing their record. Main and DB records are
separate. This is recovery by the same delivery or restore, not one atomic transaction across both.
The ordinary exact takeover, retained approval, skipped owner path excluded from removals, selection
of none, and unreadable source record paths look right. Keep the existing interrupted-takeover test.

Readings 1-10 in the slice note are reasonable with these qualifications. For 2 replace only a final
file link by its directory entry, never follow it. Keep refusal of intermediate links and folder
obstructions. Prove Windows junctions and held files separately. For 6 the same words twice are fine.
For 7 say "no record found" rather than inferring no software was ever installed (line 312). For 8
the separate comparison in copying.py 484-497 is appropriate for a carried project set at both stages.
A normal install compares main releases. If an intentional main downgrade left a newer DB behind,
an intermediate main release can subsequently downgrade DB without another warning. Document this
distinction or cover that sequence with the same comparison. Section 9 expressly addresses copies.

The five INFRA inputs remain the same categories. The installer fingerprint VALUE changes. No change
to PARTS, the main installed-record form, src, methods, engine, updater or reporting code in the
reviewed delivery change. DB approval remains separate. Wait for slice 7's manual and the corrections
before flagging INFRA, so the owner can approve the intended bytes together.

## 4. Scope

Static review only. Read both covering notes, delivery logic, relevant caller changes, approval and
list handling, selected tests, the relevant parts of RAT-193 B and committed outputs. No claim of a
line-by-line audit of the suite. No code run by me. Claude's Linux evidence on invented data includes
2,006 tests run with 9 skipped, then targeted coverage of late edits. The 19/19 output precedes the
last test edit. Delivery 71 caught after strengthening (two test gaps and a redundant rule per relay).
Working tools 135/136 then session 28/28. Build 48/49 then two rerun and caught. These are distinct
runs. No Windows, owner-tree, real release or installation evidence inferred.
