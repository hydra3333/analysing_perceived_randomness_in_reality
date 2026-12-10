# Self-repair and the ZIP work: the 26 working proposals and the integrated plan (joint document v1.1)

10 December 2026, 14:06. **The joint document of the Claude web chat and the ChatGPT reviewer, for the project
owner, version 1.1.** It replaces v1.0 (entry 919) and takes in your last observations after reading v1.0: what a
tree is, as distinct from its role and its location (proposals 24 and 6); an authorised install from DEV is where
DEV prevails (13); proposal 20 is about a fresh, empty tree only; and damaged or conflicting files kept aside must
not pile up unexamined (16). The reviewer drafted v1.1 (its candidate, commit `cc2d6d1b`); Claude confirmed it
with two notes for the requirements still to come (appendix C). The risk register v0.7 beside it
(`exchange/Claude_Self_Repair_Risk_Register_v0_7_20261210.md` and its `.xlsx`) maps all 57 risk rows to the
proposals here, both ways, and carries the register amendments of appendix B.
It is a requirements document: nothing here is designed, built or authorised.

It takes in: Claude's turn v0.3 (the 22 proposals), the reviewer's independent turn
(`exchange/ChatGPT_PhaseD_Owner_Points_A_to_E_Response_v0_1_20261210.md`, which agreed all 22 and added 23 to 26),
its supplement (`exchange/ChatGPT_PhaseD_Integrated_Design_Owner_Direction_Supplement_20261210.md`), and your two
decisions made during the reviewer's turn: **a reinstated method counts as if it had never been retired** ("for
simplicity yes"), and **one single design phase for self-repair and the ZIP work together**.

## How to read it

Each proposal says what it means, what we advise, and where it is dealt with. "Where" is one of:

- **in each tree**: what a tree's own commands do with its own files (we had called this D1);
- **in moving software and data between trees**: installs, copies, restores, new trees, the ZIP file (D2, and
  the ZIP work, phase F);
- **both, and they must agree**: the two meet here; this is why one design is right;
- **standing rule**: already in force; nothing new to build.

The numbers 1 to 26 are kept only so that each can be traced; they are grouped by subject, not in number order.
A **role** is DEV, QA or PROD; a **tree** is a particular environment, not merely its role. Several independent
trees may have the same role on the same computer. A tree's location is its computer and root folder, and may
change. A fresh empty tree, a relocated tree and a tree populated from a copy or backup are distinct cases
(proposals 20, 24). The owner does not want an identity mechanism without a worthwhile practical purpose.

## A. The aim

**1. It just works.**
- *Means:* you run the ordinary commands. If something the system can see is missing, damaged or out of date, it
  puts it right by itself where it can, and tells you. However long a recalculation takes is an acceptable price.
- *Advice:* adopt as the governing aim, with truthful limits: it cannot repair what it cannot detect, and it says
  so plainly where it could not finish.
- *Where:* both. *Status:* yours (entries 898 to 901); both AIs agree.

## B. The official draw results

**2. A results file or ledger that is lost or damaged: fetch again and remake that game.**
- *Means:* if a game's results file (`source_data\<GAME>_results_master.csv`) or its ledger is deleted, damaged or
  half written, the whole history of that game is fetched again from the official source, and that game's
  calculations and reports are made again in full. No proof of equality is required; the conflict rule in proposal 8
  still applies.
- *Advice:* agreed. It applies after any real repair of the file or ledger. It does not apply to an ordinary run
  that simply found no new draw, to a new tree's first fetch, or to clearing a leftover temporary file.
- *Where:* in each tree. *Status:* decided by you (entry 906; decision 1).

**3. The remake is of that one game, never both.**
- *Means:* a fault in OZLOTTO's results does not cost POWERBALL's calculations (today's `--rebuild-all` does both).
- *Advice:* agreed. *Where:* in each tree. *Status:* decided by you (decision 1).

**8. The website disagrees with a draw you already hold.**
- *Means:* a normal online updater checks the current month and five preceding months (further back if needed).
  If a fetched draw conflicts with a credible held draw, that game's update STOPS, names the game and
  the draws, and does not replace the results you hold. The existing saved download may be used as evidence
  subject to proposal 16; the rest of the run follows today's rules and does not finish clean. **If you decide the
  website is right, you delete that
  game's results file (or better, move it out of the tree).** The next run fetches the history afresh, remakes the
  game, and says in a numbered warning which draws now differ from what the tree held, wherever it still has
  something trustworthy to compare with. If it has nothing to compare with, it says so; it never says "nothing
  changed".
- *Advice:* agreed, with three plain rules. (i) The software cannot tell a deliberate deletion from an accident,
  so both get the same treatment and the same warning. (ii) **The STOP depends on the results file alone:** if only
  the ledger is lost and the results file is still credible (readable and valid), a disagreement still stops;
  a lost ledger is not a way round. A genuinely unusable results file is treated as missing, and refetched.
  Compare against credible previously accepted values, not merely the latest saved website download (which
  may be the disputed new download); state the basis or that comparison is unavailable. (iii) The other stops are
  untouched: the website contradicting itself, an incomplete
  history, a file that cannot be written. Never another source, never an automatic retry.
- *Where:* in each tree. *Status:* your idea (entry 910); both AIs agree; rule (ii) is the reviewer's point in
  Claude's wording.

## C. The calculations, and holes

**4. Every draw hole is filled.**
- *Means:* a draw missing where one should be (in a results file, in a method's stored forecasts and scores,
  among the reports you asked for) is filled, recalculated and re-reported. Old reports of the affected draws may
  be deleted and remade. **Not holes:** a draw a method properly declined, a draw not yet scored, draws before a
  method has enough history, draws after its retirement, reports you never asked for.
- *Advice:* agreed. *Where:* in each tree. *Status:* decided by you (decision 1).

**5. Work that is owed is never forgotten.**
- *Means:* each relevant command first looks for the holes and work still owed within its authorised scope from an
  earlier repair. A note of what is
  owed is kept until the work is truly finished, through a power cut, a closed window or a STOP.
- *Advice:* agreed. It must cover an interrupted updater, calculation, report run, retire or reinstate, and an
  interrupted install. The reports command still never fetches or calculates: it tells you what is owed and which
  command finishes it.
- *Where:* both, and they must agree (a half-finished install owes work too). *Status:* your idea (entry 907).

**6. A check at the start of every job against the last job's record.**
- *Means:* before a job replaces its record of what it last computed, it compares what is on the disk with that
  record. This catches the quiet faults: a file edited so that it still looks valid, something gone missing.
- *Advice:* agreed. It must never mistake a deliberate change for damage (new draws, a new version of a method,
  an install, a copy, a relocation, your retire or reinstate). A change of tree location or identifier alone
  is not damage (24). It is not a promise to detect everything.
- *Where:* both, and they must agree. *Status:* both AIs.

**7. Deleting something is a supported fix.**
- *Means:* while no command is running, you may delete a results file or ledger, a method's stored work, the two
  summary series, the job's record, or reports; the next run makes them again and says so.
- *Advice:* agreed. **Not fixed by deleting, because they are not made from anything else:** software, settings
  files, the approval marks, the lock, and the two small files that record your decisions about a method (its start
  draw and its retirement).
- *Where:* in each tree. *Status:* yours (entries 906, 910); both AIs agree.

## D. Methods: start, retire, reinstate

**9. A method's start-draw file is lost.**
- *Means:* it is put back from this tree's own last job record. If that cannot be trusted or is gone, the method
  counts from now, with a loud warning. Backups are not read automatically.
- *Advice:* agreed. *Where:* both, and they must agree (see 24). *Status:* both AIs; decision 2.

**10. A method's retirement file is lost.**
- *Means:* three cases. Deleted, and the last job record names it: put back, with a warning. Garbled: the file is
  kept, the method is skipped at every run with a big warning that names the command to settle it, and the run
  does not finish "clean". Gone without any trace: nobody can know; the method runs again.
  A partial loss is possible because one flag holds both games' retirement draws, but the job's records are
  separate. If only one game's credible retirement evidence survives, restore that fact and its known draw;
  for the other game, warn that its original draw is unknown and use the existing next-draw settlement rule
  when valid results are available. Do not claim that the later boundary is the recovered original.
- *Advice:* agreed; no automatic reading of backups, no extra "unresolved" bookkeeping (the garbled file or
  the existing retirement flag is itself the reminder). The last case is an accepted risk. To be plain about it: a
  wrongly revived method could change the
  rankings and both summaries without crashing; it is put right when noticed (retire it again; things are remade).
- *Where:* both, and they must agree (see 24). *Status:* decided by you (decision 2; entry 910).

**11. Retire and reinstate commands in every tree; DEV has the last word.**
- *Means:* two commands, in DEV, QA and PROD alike, each acting only on the tree it is run in: retire a method,
  reinstate a method. A retire or reinstate in QA or PROD lasts until the next approved release from DEV is
  installed there; the install then makes the tree agree with DEV, and names every method it retired or reinstated.
- *Advice:* agreed, with these conditions.
  - The commands: owner action, under the tree's lock, with the normal before-change backup for a meaningful
    change; both applicable games; a retirement starts at that tree's own next draw (defer an unavailable
    game's boundary, never guess it); repeating an unchanged valid state is harmless;
    a method that is not installed is refused; either command also settles a garbled retirement file; each says
    "this tree only: the next release from DEV may change it", and says what work is now owed and which command
    does it. Neither touches the network or another tree. A hand-deleted retirement file is still put back (10);
    the reinstate command is the deliberate way, and the start-of-job check must not undo it.
  - The release: it carries a full list of the methods it knows, each marked active or retired. An install changes
    only methods that list names; a method the list does not name is left exactly as it is. It never copies DEV's
    draw numbers. Re-applying the same approved release also reconciles a subsequent local override.
    Matching status preserves the existing local boundary. An absent retired method is not installed just
    to mark it retired. A look-only run (`--show`) changes nothing. "DEV" means an approved release from DEV, never
    a live look into the DEV tree.
  - In DEV you run the same command and commit, as now.
  - Left for the ZIP requirements to settle: an older release installed after a newer one; a retired method whose
    software has changed since it was approved; methods deliberately absent from a tree.
- *Where:* both: the commands in each tree; the list and its use in moving software between trees.
- *Status:* your idea (entries 910, 913); both AIs agree.

**23. What reinstating means.**
- *Means:* **same-version reinstatement is as if the method had never been retired.** It keeps its original
  start draw where recoverable; the draws it missed are forecast and scored under the usual scientific rules;
  historical forecasts are truthfully labelled as made after their results were on file. It counts in both
  regenerated summary series under their normal eligibility rules, including the formerly retired stretch;
  the affected reports are remade.
- *Advice:* agreed. No history of "on" and "off" periods is kept in the series (the logs still show that the
  commands were run). The same holds whether the reinstatement comes from the local command or from a release.
  A new version of a method still starts counting afresh, as today.
- *Where:* both, and they must agree. *Status:* decided by you during the reviewer's turn ("for simplicity yes").

**24. What counts as trustworthy evidence, and deliberate changes are not damage.**
- *Means:* the last job's record is used to put something back (9, 10) only if it credibly describes the
  relevant environment's accepted history, for this game and this version of the method. A record transferred
  from another tree is not by itself evidence of the destination's former local boundaries; an explicitly
  authorised adoption of history is different. Valid local recovery evidence does not cease to be useful
  solely because a tree moved or its identifier changed. Installs, copies, restores, relocation, and your
  retire and reinstate are deliberate changes and are never incorrectly "repaired" back. Read the relevant
  record before anything removes it.
- *Advice:* agreed in principle. Today SCIENCE_IDENTITY does not record which particular environment
  produced it (not just whether DEV, QA or PROD), and a data-only copy from PROD brings PROD's record
  with it. This is why ZIP and self-repair must be designed together. The owner's latest direction is
  to establish what identity information is actually useful, and use only what is needed. Consider
  computer name and normalised fully qualified root path as a simple location-based identifier,
  directly recorded or hashed if justified; a common automatic check/update mechanism for relevant
  commands could detect changes in that pair. A UUID is not a requirement. Nor is a location-based
  identifier a requirement unless it serves a worthwhile purpose. A changed identifier is normal
  and alone must not discard good calculations, reports, historical boundaries or truthful timing.
  Two independent trees at different locations must not accidentally take one another's prior local
  records as their own. A move and a copy cannot be distinguished by location change alone;
  the same computer/root may be reused. The owner thinks reuse is unlikely to matter in practice.
  Assess actual use cases and remaining risks jointly in the ZIP requirements; keep location
  detection separate from the question whether history is legitimately adopted. No central registry,
  no live cross-tree lookup. Read-only commands stay read-only; normal locks and safeguards apply.
- *Where:* both, and they must agree. *Status:* previously agreed proposal; updated for owner's observations,
  identity choice open for ZIP requirements and Claude's focused confirmation.

## E. Reports

**12. Reports are made again when missing or known to be damaged.**
- *Means:* a missing report is regenerated. If the note of which reports you had asked for is lost, all ranking
  reports, the latest workbook if enabled and any known requested historical workbooks are made.
  A truly new tree does not automatically need ALL historical reports. Full source repair remakes ALL ranking
  reports for the affected game and applicable workbooks. The reports' status file is repaired, with unknown
  original times acknowledged and current status determined from valid evidence, not file presence alone. Missing
  optional settings mean
  the defaults; a settings file that is present but invalid stops the run.
- *Advice:* agreed. A report whose content is damaged while its name still looks right may not be noticed: that is
  accepted (`Run_Reports ALL` remakes the ranking reports and the applicable workbooks). The reports command never
  fetches or calculates.
- *Where:* in each tree. *Status:* decided by you (decision 3).

## F. Software, installs and new trees

**13. Missing or changed software is noticed in ordinary runs; an authorised install puts it right.**
- *Means:* during an ordinary research, updater or reporting run, where the system can tell that installed
  software is unexpectedly missing or altered, it says so before trusting or discarding any affected work.
  Warn or STOP as appropriate and name the owner's remedy. Such a run never installs or approves software
  by itself. Normal authorised development changes in DEV are not unexpected installed-release damage.
- *Advice:* when you explicitly run an install or update from an approved DEV release, that is precisely
  when DEV prevails. Within the agreed release scope and installation rules, the installer puts missing
  approved software back, replaces altered or outdated approved software, installs approved changes and
  reconciles method status (11). It must not automatically approve anything, add an absent retired method
  just to flag it, install unapproved code or remove a method outside the agreed release scope. The
  trusted release identifies what should be installed; not every absence is detectable. Existing
  authorised procedures remain until replaced. The future ZIP requirements resolve exact scope and
  exceptional cases; `--show` is read-only.
- *Where:* both, and they must agree: ordinary local detection and repair through an authorised installation.
  *Status:* decision 4, clarified by the owner during review; reviewer concurs, Claude confirmation requested.

**19. An install ZIP is checked before it is used.**
- *Means:* its contents are verified against an identity recorded separately from the ZIP itself, and it must be
  the right release for the right kind of tree. This is for install ZIPs only, not backups.
- *Advice:* agreed. *Where:* in moving software between trees. *Status:* decided by you (entry 900).

**20. What a freshly created, empty tree gets.**
- *Means:* this proposal concerns a fresh, virgin environment, not the relocation of an existing tree or
  a tree being populated with existing calculations from an authorised copy or backup. Today's
  Create_Tree command provides DEV's approved software and official draw results, never DEV's
  calculations; the new tree calculates its own scientific results and reports. A method not marked
  installable in its present form does not travel.
- *Advice:* distinguish a fresh empty tree, a relocated existing tree, restoration of an existing
  environment, and an additional independent tree populated from permitted data or backup.
  A relocation does not invalidate otherwise good software, calculations, reports or local method
  boundaries. A restore or copy preserves valid transferred information according to the agreed
  ZIP semantics; a fresh tree may independently fetch official history instead of receiving it.
  The ZIP requirements settle permitted seed/restore/copy modes (including selected PROD backups)
  and the treatment of local versus adopted history (24). No assumption that every new tree needs
  another live PROD; no change to today's Create_Tree command until authorised.
- *Where:* in moving software and data between trees. *Status:* agreed for today's fresh-tree command
  (entry 913), scope clarified by the owner during review.

**14. The true stops stay; a new tree is the last resort.**
- *Means:* faults the system must not decide for you still stop it, with clearer messages that say what to do.
  If a tree is beyond repair, you make a new one.
- *Advice:* agreed. The old tree is set aside where practical; nothing is deleted without your word; no unsafe
  automatic retry. **That a whole tree can be made again is itself a strong remedy, and it is why most of this
  list can stay light.**
- *Where:* both. *Status:* decided by you (decision 4).

## G. Telling you what happened

**15. Warnings you can act on.**
- *Means:* ordinary work stays plain information. An abnormal repair gets a short numbered warning by kind (about
  six kinds), saying the game, the method or file, what was found, what was done, what is left, and **the exact
  command or owner action that remedies it**, where one exists; repeated at the end of the run. A run never finishes
  "clean" over an unsettled fault.
- *Advice:* agreed. *Where:* both. *Status:* both AIs; your point on naming the command (entry 910).

**16. Look before overwriting; no accumulating archive of damaged files; never invent history.**
- *Means:* use relevant credible evidence before replacing damaged or conflicting files. Preserve enough
  to investigate an unresolved material fault or recover otherwise irreplaceable information, but do not
  routinely create a new collection of damaged inputs, old reports, intermediate files or repeated copies
  of the same fault. A lost start draw, retirement draw or time is never made up.
- *Advice (reviewer's recommendation in response to your concern):* use the normal existing backups
  and existing saved updater files where sufficient; no extra copy merely for the sake of retaining it.
  Where exceptional separate evidence is necessary, keep only what is useful, name its location and
  reason in the warning, and provide an explicit end to its retention. Automatically remove only
  system-owned temporary/repair evidence that is known to be no longer needed after successful
  resolution, subject to normal lock/safety rules. A failed or interrupted repair or unresolved STOP
  must not destroy the only useful evidence. Never silently delete owner-held originals, settings,
  approval/status decisions, ordinary backup ZIPs or other unrelated files to free space. Do not retain
  regenerated derived files merely because they were replaced. No new archive manager, indefinite
  timestamped collection or routine owner housekeeping obligation just for self-repair. If existing
  saved updater grabs and old masters also warrant a retention change, assess that separately within
  the same requirements/design, not an unapproved blanket deletion; preserve the ability to compare
  credible previously accepted values where available. Choose the simplest bounded handling in the
  integrated design; no arbitrary retention period or number is set here.
- *Where:* both. *Status:* previously agreed principle, owner raises accumulation concern; proposed
  treatment for Claude's focused confirmation.

**21. The updater's END line gets a time.**
- *Advice:* agreed; an operational record only. *Where:* in each tree. *Status:* yours (entry 883).

**22. Plain words.**
- *Means:* one glossary in your terms; "make again", "put back" and "re-establish" kept distinct; codes only for
  tracing, always beside plain words.
- *Advice:* agreed. Claude adds: the single requirements baseline (step 3 below) uses **one** numbering, and maps
  every older code to it once, in an appendix. *Where:* standing rule. *Status:* yours.

## H. Standing rules (nothing new to build)

**17. The safeguards stand.**
- The one official source and its manners; no website work in `--no-update` or in the reports; the lock; your
  STOP; a job ends only workers it started itself; no automatic retry; in the ZIP arrangement no command reaches
  into another tree (today's authorised cross-tree commands stay until replaced).

**25. The science rules stand.**
- N-1 isolation; games never pooled; TOP and WORST from one ranking (the same frozen method and model); the draw
  number as the only time axis; the
  truthful timing of every forecast; both summary series exploratory, with no error bound; only approved software;
  the sealed Mode H records never altered.

**18. Not concerns.**
- No PAR2 or blockchain; no extra integrity scheme for backup ZIPs; the PC's date is yours to keep right (used for
  website date ranges and date validation, and operational records, not the science's draw-number timeline); links
  and junctions are not used.

**26. How it will be proven and brought in.**
- Tests offline on invented data, both games; rehearsals in the scratch folder; your own live exercises on
  OZLOTTO only, in throwaway trees; a separate GO from you at each step; today's trees kept as the fallback.

## The plan (your direction: one design for everything)

| Step | What happens | Our old code for it |
|---|---|---|
| 1 | Finish the self-repair requirements: this document agreed; the risk register brought into line, each of its 57 rows pointing at the relevant proposal(s) here | the register (v0.6) |
| 2 | Finish the ZIP requirements: the parked papers picked up, not restarted; brought up to date with what has been built since and the retire/reinstate, identity, install and evidence-retention clarifications; your remaining questions put to you a few at a time | phase F's requirements |
| 3 | One requirements baseline: both sets merged; overlaps and conflicts removed; one numbering, one glossary; the accepted risks listed. You approve it | (new) |
| 4 | **One design for the whole, on Fable**; the reviewer assesses the whole of it; revisions until we concur; you ratify. The design sets the build stages | phases D and F, designed together |
| 5 | Build and test in the stages the design sets, each with its review, tests, rehearsal and your GO. No extra install round in your live trees merely to show that a stage exists | - |
| 6 | Bring it into use: the intended trees and PCs set up and proven; today's trees kept as the fallback | - |
| 7 | The joint stock-take of the whole system, and its gaps | phase E |
| 8 | The reminder about Python 3.15.3; then research resumes | R-036; research |

**Claude concurs with the single design, and withdraws its lean to building the in-tree part first.** Its
assessment of 01:40 said that nothing in the ZIP work blocked that part. That was wrong in one respect, which the
reviewer found: proposal 24. Your discomfort with separate designs was well founded.

**What the single design must show before you are asked to ratify it** (the reviewer's conditions, which you
endorsed; Claude agrees with all seven):

1. **Nothing left out:** every risk row, every proposal here, every ZIP requirement and use case, and the existing
   rules, each accounted for.
2. **The parts fit:** what happens across the whole when things go half wrong, above all for evidence (24),
   retire and reinstate (11, 23), approval, owed work (5) and what software should be installed (13).
3. **The science and the safeguards are kept** (17, 25).
4. **Simple first:** reuse what already works; compare simpler ways; one mechanism, not two; any extra complexity
   justified; "make the tree again" counts as a remedy.
5. **A short table you can check,** from each requirement to where the design meets it, to an existing mechanism,
   or to an accepted risk.
6. **Both AIs assess the whole design** and concur, or show you where they differ.
7. **You ratify before anything is built.** If a flaw is found later, the design itself is amended and reviewed
   again; no stage goes its own way.

No one can promise a design free of every unforeseen flaw; these conditions are how the risk is kept small.

## How continuity is maintained during the one integrated design phase

You decided (entries 917-918) that the design can be written in sections only with exceptionally good
overarching continuity. Both AIs concur with the following process. This is a method of developing ONE design, not
separate designs.

1. **A short whole-system skeleton first.** Define the common mechanisms and rules once: tree identity and
   trustworthy evidence, unfinished work, method approval and status, release identity, warnings, and other
   shared matters identified in the completed requirements. State what each command may read, change or
   preserve and the intended interfaces. Use Fable at Extra effort. The reviewer examines the whole skeleton
   before the detailed sections begin; this is an early structural review, not ratification of a part.
2. **Sections on Fable High.** Each section declares the shared mechanisms it uses, its assumptions,
   dependencies and effects on the others. Commit the text after each section and refresh the handover.
   Maintain a single current version of shared definitions, not independent copies in different sections.
3. **One continuously maintained cross-check.** A command-versus-shared-mechanism table beside the requirements
   mapping records responsibilities and relevant read/write/preserve/invalidate behaviour, unfinished work,
   refusal and recovery. Recheck it as each section is added. If an assumption or shared definition changes,
   revisit every affected earlier section and the mapping, recording the change and unresolved matters.
   No unresolved contradiction or placeholder is silently carried through as a settled design.
4. **Final whole-design cross-check at Extra effort.** Read the whole current design in one sitting and walk
   representative end-to-end sequences that cross sections, including an interrupted install then a job,
   a data copy then a lost flag, a local retire/reinstate then a release, a repaired results file followed by
   an interrupted calculation or reporting run, and a restore or new tree establishment. Check both games'
   local boundaries, truthful provenance, owner STOP/lock rules, and whether work can be forgotten or
   inappropriately certified current. This is design reasoning, not operational testing.
5. **Independent whole-design review and owner ratification.** The reviewer independently reads the complete
   design and the cross-check evidence, challenges missing interfaces and unnecessary complexity, and the
   two AIs iterate to concurrence or identify differences. Only the owner ratifies the integrated design.
   Build stages are governed by it, and a later design deficiency is corrected in the integrated design,
   with affected sections re-reviewed. No independent stage drifts into another design.

The skeleton, definitions, mapping and cross-check should be as short as their responsibilities allow;
no elaborate framework for its own sake. The handover supports continuity but does not replace reading
the actual committed design. Report any context/effort constraint honestly; follow the standing R-037
contingency only on owner direction. Existing trees retain their present safeguards until the new
arrangements are qualified. No urgent unprotected fault has been identified.

## What is not in this list (to help you spot gaps)

- **The 57 risk rows** stay in the register; v0.7 shows, for each row, which proposals above answer it.
- **The ZIP requirements** (how a release is made, carried and installed; the second PC; each tree's own backups;
  fresh trees) are not listed here: they come in at steps 2 and 3.
- **Deliberately not done:** reading backups automatically; PAR2 or blockchain; a registry of unresolved faults;
  any history of a method's "on" and "off" periods; automatic software installation/approval by ordinary runs;
  any new permanent damaged-file archive. The ordinary owner-authorised install is not excluded (13).

## Appendix A: how v1.0 was agreed (historical)

- **Drafted by Claude** (v0.1, entry 916) from its turn v0.3, the reviewer's independent turn (commit `9fbe9315`)
  and supplement (`9b97ccd4`), and your decisions. **Reviewed independently by the reviewer** against the records
  and the current code: it concurred with all 26 proposals, the eight steps, the seven conditions, the single
  numbering and the continuity process, and amended the wording in a few places (candidate v0.2, commit
  `5d295489`): known requested workbooks, truthful status and timing, the ways a tree may be established or
  seeded, what the updater actually does on a conflict, repeat reconciliation by a release.
- **Confirmed by Claude** (entry 919), amendment by amendment, with one correction: proposal 25 keeps your own
  rule, "TOP and WORST come from one ranking", with the reviewer's term beside it. Two of the reviewer's
  sentences were put into plainer words without changing what they say (proposal 8, the STOP; proposal 11, the
  look-only run).
- **The one point that had been open between us** (proposal 10): a retirement that is known, but whose draw is
  lost for one game only. The reviewer showed the real case: one retirement file holds both games' draws, while
  the job's records are kept per game, so one game's evidence can survive without the other's. Claude checked the
  code (`method_flags.settle_retired`): today's mechanism already gives a game with no draw its next draw. So
  the surviving draw is put back, the other is set anew with a warning that it is not the original, and nothing
  new is needed.
- **Proposals 21 and 22 answer no risk row** (one is an improvement, the other a working rule); every other
  proposal answers at least one, and every risk row has at least one proposal (register v0.6, section 4A).
- None of your decisions was reopened.

## Appendix B: your completed review, the focused changes and the register reconciliation (the reviewer's)

The owner finished his observations on 10 December and requested an updated document, register where appropriate,
a relay to Claude, then handover updates by both AIs once consensus is reached. H-2 v52 records the first
observations in section 6AG.5 (commit `77ea06e4`; blurb `114f9e93`). The last two observations concern the scope
of a fresh virgin tree (20) and avoiding accumulated damaged/conflicting files (16). The owner has NOT
approved a particular retention mechanism, UUID or path identifier, nor authorised design/build.

Focused confirmation only:
1. Proposal 24 and terminology: owner initially queried ROLE, then stressed multiple movable PRODs;
   he proposed hashing the fully qualified path, not contents. Owner agrees ID changes normal, no
   discard of valid calculations/reports, no UUID OR location ID merely for identity's sake. Assess
   computer+normalised path detection and genuine needs in ZIP requirements. The location pair is
   not guaranteed globally unique, cannot distinguish a copy from a move, and is not by itself
   proof of provenance. No commitment to UUID, hash or even persistent location ID.
2. Proposal 13: ordinary operations warn/STOP without installing; authorised approved ZIP install
   is where DEV prevails within its approved scope. Change Where to BOTH. Preserve 11/19 and
   owner approval. Do not broaden to silent deletion of unlisted methods or unapproved software.
3. Proposal 20: fresh virgin tree only, distinguish move/copy/restore, no recalculation merely for
   moving. Preserve first-fill and seed choices for ZIP requirements.
4. Proposal 16: no automatic accumulating archive of damaged or conflicting files. Prefer ordinary
   backups and already existing evidence; keep minimum necessary for an unresolved material fault,
   explicit disposal when resolved. Do not silently delete irreplaceable evidence or owner backups.
   No new retention bureaucracy. The exact bounded mechanism is a later design matter. Today's
   updater itself creates timestamped grabs/previous masters (results_updater.py Store, first_fill,
   update_game), without automatic overwrite; earlier history signs include its old masters and
   temporary leftovers, not grabs. Do not treat the latest conflicting grab as a previously
   accepted master. Do not silently prune those existing files in this requirements edit.
   Assess whether existing retention needs simplification in the integrated requirements, so
   accumulated evidence is not simply moved into another indefinitely growing collection.

Register amendments recommended for Claude's next paired version (made in v0.7):
- Preserve 57 existing rows and 26 proposals, both directions of mapping. No competing workbook.
  No new risk row needed solely for these clarifications: retention/disk concern belongs with
  rows 8, 10, 49 and 56; map proposal 16 additionally to 49 and 56 (existing 8, 10, 36, 48 remain).
  Add a concise note to row 49 on possible accumulation as distinct from loss; keep row 49's
  acceptance of loss of saved copies. Note the bounded retention requirement in row 56 without
  implying permission to delete unrelated files to make room. Row 56 already covers disk full.
  Row 8: clear abandoned temporary files safely when no writer, retain only still-needed material
  evidence per 16. Row 10: no extra archive; existing accepted-value evidence where available,
  unresolved conflict remains STOP. Row 48: retain useful information only, not every damaged
  ledger forever; lost historical entries not invented.
- Proposal map title/Where for 13, 20, 16; row 33 and 44 Where BOTH and treatment distinguishes
  ordinary detection vs owner-approved install (current procedures vs future approved ZIP).
  Row 45 no new work: explicit approval never regenerated automatically. Group 5 and glossary
  approved release reflect this. Counts of Where change from 18 local / 5 between / 6 both /
  28 no new work to 18 / 3 / 8 / 28 if only rows 33 and 44 reclassified; derive counts from data.
- Proposal 24, principle 9, glossary "the job's record"/"credible", and rows 20, 21, 35, 39, 40:
  evidence must be applicable to local/authorised adopted history; relocation or ID change alone
  is not damage. Never interpret role or path alone as proof. Don't add chosen identity scheme.
  Brief role/tree/location glossary as useful. Row 55 distinguish restoration (may preserve
  history) from empty fresh replacement (can lose history); don't assert both always reset OV-1.
  Row 2 remains normal first fill; row 50 loss without traces remains honest first fill.
- Principle 5 and glossary "make again" use proposal 16's non-accumulating policy. Update
  reciprocal mappings, groups, counts, summary and workbook from same data; no new design.
- Small existing wording reconciliations while refreshing: group 4 and row 41 latest workbook
  **if enabled** plus known requested historical workbooks; row 30 status from valid evidence
  not file presence alone; row 43 ALL rankings and applicable workbooks rather than every
  historical workbook; row 12 PC date also used for date validation and operational times.
  These are already agreed v1.0 provisions, not new requirements. Row 57 preserve scoped owed
  work, including legitimate partial completion, not blanket prohibition on finishing it in
  an authorised --no-update or report-only run.
  Keep all unrelated risk ratings, decisions and established mappings unchanged.
- If Claude proposes a different bounded evidence approach, explain the difference for focused
  joint agreement, not another comprehensive risk analysis. On concurrence issue joint v1.1
  and matching register MD/XLSX, reviewer focused verification, both update handovers/blurbs,
  Claude updates decision log/continuity/reminders as appropriate, owner gets final brief
  outcome and decides progression to step 2. Owner says these are his last observations.
  No design, code, implementation, testing, install, migration or PC GO.

## Appendix C: Claude's confirmation, and two notes for the requirements still to come

- **Confirmed**, change by change, with no change of substance: proposals 6, 13, 16, 20 and 24, the paragraph on
  role, tree and location, and every register amendment of appendix B. The register v0.7 carries them; its counts
  were derived from the data and agree with the reviewer's expectation (in each tree 18; moving software and data
  between trees 3; both 8; no new work 28; no row without a proposal; proposals 21 and 22 alone answer no row).
  Checked in the code: the updater keeps every download (`source_data\grabs`) and the results file as it was
  before each update (`source_data\backups`), never writing over one; the job's record holds no location today.
- **Note 1, for proposal 24 (to be weighed in the ZIP requirements, not decided here).** The owner wants an
  identity only where it serves a real purpose. On today's evidence the purpose is narrow: everything a tree
  computed stays good after a move; the only thing that asks "is this record this tree's own?" is putting back a
  lost start or retirement draw from the job's record (proposals 9, 10). So a candidate is: a location change
  alone never invalidates anything; it only means that, until a job has run at the new location, a lost start or
  retirement draw is not put back from the old record without a warning (or your word). That case needs both a
  move and a lost flag before the next job, which is rare, and its cost is a warning and a retire or reinstate
  command. If nothing else needs the location, this may be all the identity the system needs.
- **Note 2, for proposal 16 (to be weighed in the one requirements baseline).** The updater's earlier results
  files (`source_data\backups`) are also its sign that a tree has a history: a game with no results file but
  with such a file is refused a first fill, so a lost results file is not silently replaced by a fresh history.
  Any later simplification of how those files are kept (the owner's concern about files piling up) must keep a
  sign of that kind, or decide plainly that it is no longer wanted, given proposal 2's rule that a lost results
  file is fetched again. This is exactly the kind of interaction the one design exists to catch.
- None of your decisions was reopened.

No design, code, implementation, test, install or PC GO.

END.
