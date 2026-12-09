# Phase D and the ZIP work: Claude's assessment of the sequencing proposal (v0.1)

10 December 2026, 01:40. Written by the Claude web chat on Opus 5.5, in answer to the reviewer's request of 00:44
(relayed by the owner, who has gone to bed): "independently assess the revised sequencing proposal, including its
advantages, disadvantages, alternatives and any improvements you recommend." For joint advice to the owner. No
design, build, install or PC GO.

## 1. The proposal and the concern behind it

The owner's concern: building self-repair under today's DEV/QA/PROD arrangements, and then the ZIP scheme, may mean
doing work twice or undoing it. The reviewer's proposal: finish the self-repair register (design deferred); resume
and finish the parked ZIP requirements; reconcile the two; one coordinated design on Fable; staged builds; then
reconsider phase E's timing.

**Claude agrees with the concern and with most of the proposal, but not with deferring all of self-repair's design
behind the whole ZIP requirements analysis.** The register itself shows why: it divides cleanly.

## 2. What in self-repair depends on the ZIP work, and what does not

The register v0.5 (`exchange/Claude_Self_Repair_Risk_Register_v0_5_20261210.md`) now marks every row with a
proposal, "Where":

- **D1, within one tree (23 rows, and the local part of row 40):** the results file and ledger repairs with the
  owner's full game remake (rows 3 to 8, 37, 48, 50, 57), draw holes, the start-of-job check, the method work and
  OV-1 (rows 15, 17, 18, 20, 38, 39), the reports' coverage and status (rows 30, 41), and putting a lost start or
  retirement draw back **from the tree's own record or own backup** (rows 21, 22, 40). Every one of these uses only
  the tree's own files. It is already what the ZIP requirement G03 demands (no process reaches into another tree).
  The ZIP scheme changes **how software and data arrive in a tree**; it does not change what a tree's updater and job
  do with their own results file, ledger, method work and reports.
- **D2, with the ZIP work (5 rows, and the install part of row 40):** installed software missing (33, 44), an
  install, copy or restore stopped half way (35), install ZIP integrity (53), a lost tree recreated (55), and DEV as
  a witness to retirements at install time (40). **These are exactly the places the ZIP scheme rewrites:**
  `Install.bat`, `Copy_From_PROD.bat`, `Restore.bat` and `Create_Tree.bat` all reach across trees today, and the ZIP
  requirements replace them (G03, G05, G06, G11, G13, TPC-04). Designing D2 now would be designing it twice. The
  reviewer's retirement example is right: the DEV cross-check belongs in the release (G11: "distribute approved
  retirement intent"), not in today's cross-tree Install.
- **No new work (28 rows):** already automatic, a true stop kept, or accepted.

## 3. The options

| | Option | For | Against |
|---|---|---|---|
| A | All of D first, as planned | D's benefit soonest | D2 built twice (once now, once under ZIP) |
| B | ZIP first, then all of D | nothing built twice | D1, the commonest faults (accidental deletion, the owner's own judgement), waits for the whole ZIP analysis, design, build and transition; research waits longer still |
| C | The reviewer's: both analyses finished, one coordinated design, staged builds | nothing built twice; common mechanisms once | D1 waits for the ZIP requirements (turn 1 of 16 open rows and 4 owner questions, parked since 8 December); a larger design and review |
| **D** | **Claude's: D1 now; D2 joins the ZIP work** | D1's value soon; nothing built twice; each design smaller | one more install round of D1 into today's three trees (as phase B: about 1.5 hours with the batch file) |

**Claude recommends D**, as a refinement of the reviewer's C rather than a rival to it: C's coordinated design and
staged build still happen, but for the part that is truly shared (D2 and the ZIP scheme). D1 depends on no ZIP
decision, so it need not wait for one.

**Checked for hidden dependencies of D1 on the ZIP work:**
- G10, provenance (computer and instance in records): if the ZIP design adds them, the record format changes; that is
  an engine change with the accepted recalculation, and changes nothing of D1's logic.
- TPC-04, retirement under a release: D2 (above).
- G16, each tree's own backups: D1 reads only the tree's own backups, as G16 requires.
- The owner's fresh QA and PROD under the ZIP scheme: they would receive D1 with the rest of the software; D1 also
  protects them from their first day.
None blocks D1.

## 4. The sequence Claude recommends

1. **Close the register** (v0.5, the reviewer's focused recheck of D4-B01 to B03).
2. **D1: design on Fable, build, suite, scratch qualification, the owner's live OZLOTTO exercises, installs in DEV,
   QA and PROD** (one reviewed batch file per tree, as phase B part 3). The updater's END line gets its time here.
3. **Phase E, the joint consolidation and gap review**, of the system as it then stands; it also sets the ZIP work's
   starting point (it was mandatory before research, entry 878).
4. **Research may resume after E** (the owner's call: entry 878 said research after D and E; with D2 moved into the
   ZIP work, research need not wait for the ZIP scheme, because D2 concerns how software arrives, not whether the
   science is right; the commonest retirement loss is already covered locally by D1).
5. **The ZIP work resumes**, carrying D2's five rows and the register's principles: requirements finished,
   reconciled, one design on Fable, staged builds, fresh QA and PROD as the owner prefers, the old ones kept as the
   fallback. It can run alongside research.

## 5. What the owner is asked (in the morning)

1. **The sequence:** D (recommended), or the reviewer's C, or A or B.
2. **Research after D1 and E**, or after the ZIP work too.

The reviewer is asked to say whether it accepts D as a refinement of C, or why not.

END.
