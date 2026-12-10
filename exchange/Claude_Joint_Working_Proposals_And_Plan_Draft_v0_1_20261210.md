# Self-repair and the ZIP work: the working proposals, our advice on each, and the plan (draft v0.1)

10 December 2026, 10:42. Written by the Claude web chat **on Fable 5.2**, for the project owner, who asked for
"a doc of the 22 with your clarifying joint recommendations on each which gives me the chance to spot gaps"
(entry 915). **This is Claude's draft of the joint document. It becomes joint when the reviewer concurs or
amends it** (the appendix lists the few places where the wording is Claude's and awaits the reviewer).
It is a requirements document. **Nothing here is designed, built or authorised.**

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
  calculations and reports are made again in full. No attempt is made to prove the new file equals the old one.
- *Advice:* agreed. It applies after any real repair of the file or ledger. It does not apply to an ordinary run
  that simply found no new draw, to a new tree's first fetch, or to clearing a leftover temporary file.
- *Where:* in each tree. *Status:* decided by you (entry 906; decision 1).

**3. The remake is of that one game, never both.**
- *Means:* a fault in OZLOTTO's results does not cost POWERBALL's calculations (today's `--rebuild-all` does both).
- *Advice:* agreed. *Where:* in each tree. *Status:* decided by you (decision 1).

**8. The website disagrees with a draw you already hold.**
- *Means:* every run checks about five months of draws again. If one differs from your results file, the run
  STOPS, names the game and the draws, and changes nothing. **If you decide the website is right, you delete that
  game's results file (or better, move it out of the tree).** The next run fetches the history afresh, remakes the
  game, and says in a numbered warning which draws now differ from what the tree held, wherever it still has
  something trustworthy to compare with. If it has nothing to compare with, it says so; it never says "nothing
  changed".
- *Advice:* agreed, with three plain rules. (i) The software cannot tell a deliberate deletion from an accident,
  so both get the same treatment and the same warning. (ii) **The STOP depends on the results file alone:** if only
  the ledger is lost and the results file is still readable and disagrees with the website, it still stops; a lost
  ledger is not a way round. (iii) The other stops are untouched: the website contradicting itself, an incomplete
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
- *Means:* every command first looks for holes and for work still owed from an earlier repair. A note of what is
  owed is kept until the work is truly finished, through a power cut, a closed window or a STOP.
- *Advice:* agreed. It must cover an interrupted updater, calculation, report run, retire or reinstate, and an
  interrupted install. The reports command still never fetches or calculates: it tells you what is owed and which
  command finishes it.
- *Where:* both, and they must agree (a half-finished install owes work too). *Status:* your idea (entry 907).

**6. A check at the start of every job against the last job's record.**
- *Means:* before a job replaces its record of what it last computed, it compares what is on the disk with that
  record. This catches the quiet faults: a file edited so that it still looks valid, something gone missing.
- *Advice:* agreed. It must never mistake a deliberate change for damage (new draws, a new version of a method,
  an install, a copy, your retire or reinstate). It is not a promise to detect everything.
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
- *Advice:* agreed; no reading of backups, no extra "unresolved" bookkeeping (the garbled file is itself the
  reminder). The last case is an accepted risk. To be plain about it: a wrongly revived method could change the
  rankings and both summaries without crashing; it is put right when noticed (retire it again; things are remade).
- *Where:* both, and they must agree (see 24). *Status:* decided by you (decision 2; entry 910).

**11. Retire and reinstate commands in every tree; DEV has the last word.**
- *Means:* two commands, in DEV, QA and PROD alike, each acting only on the tree it is run in: retire a method,
  reinstate a method. A retire or reinstate in QA or PROD lasts until the next approved release from DEV is
  installed there; the install then makes the tree agree with DEV, and names every method it retired or reinstated.
- *Advice:* agreed, with these conditions.
  - The commands: both games; a retirement starts at that tree's own next draw; running one twice is harmless;
    a method that is not installed is refused; either command also settles a garbled retirement file; each says
    "this tree only: the next release from DEV may change it", and says what work is now owed and which command
    does it. Neither touches the network or another tree. A hand-deleted retirement file is still put back (10);
    the reinstate command is the deliberate way, and the start-of-job check must not undo it.
  - The release: it carries a full list of the methods it knows, each marked active or retired. An install changes
    only methods that list names; a method the list does not name is left exactly as it is. It never copies DEV's
    draw numbers. "DEV" means an approved release from DEV, never a live look into the DEV tree.
  - In DEV you run the same command and commit, as now.
  - Left for the ZIP requirements to settle: an older release installed after a newer one; a retired method whose
    software has changed since it was approved; methods deliberately absent from a tree.
- *Where:* both: the commands in each tree; the list and its use in moving software between trees.
- *Status:* your idea (entries 910, 913); both AIs agree.

**23. What reinstating means.**
- *Means:* **as if the method had never been retired.** It keeps its original start draw; the draws it missed are
  forecast and scored; those forecasts are truthfully labelled as made after the result was known; it counts in
  both summary series for the whole period, the retired stretch included; the affected reports are remade.
- *Advice:* agreed. No history of "on" and "off" periods is kept in the series (the logs still show that the
  commands were run). The same holds whether the reinstatement comes from the local command or from a release.
  A new version of a method still starts counting afresh, as today.
- *Where:* both, and they must agree. *Status:* decided by you during the reviewer's turn ("for simplicity yes").

**24. What counts as trustworthy evidence, and deliberate changes are not damage.**
- *Means:* the last job's record is used to put something back (9, 10) only if it was made in this tree, for this
  game, for this version of the method. A record that arrived by a copy from another tree says nothing about this
  tree. Installs, copies, restores, and your retire and reinstate are deliberate changes and are never "repaired"
  back. The record is read before anything removes it.
- *Advice:* agreed, and it is the clearest reason for one design: **today the record does not say which tree made
  it, and a data copy from PROD brings PROD's record with it.** How a tree knows its own record is therefore
  bound up with how data travels between trees.
- *Where:* both, and they must agree. *Status:* the reviewer's addition; Claude agrees.

## E. Reports

**12. Reports are made again when missing or known to be damaged.**
- *Means:* a missing report is regenerated. If the note of which reports you had asked for is lost, all ranking
  reports and the latest workbook are made. The reports' status file is repaired. Missing optional settings mean
  the defaults; a settings file that is present but invalid stops the run.
- *Advice:* agreed. A report whose content is damaged while its name still looks right may not be noticed: that is
  accepted (`Run_Reports ALL` remakes everything). The reports command never fetches or calculates.
- *Where:* in each tree. *Status:* decided by you (decision 3).

## F. Software, installs and new trees

**13. Missing or changed software is noticed, never self-installed.**
- *Means:* where the system can tell that installed software is missing or altered, it says so before trusting or
  discarding any work, and names your command. It never installs or approves anything by itself.
- *Advice:* agreed. It needs a list of what should be installed, which comes with a release; not every absence can
  be detected.
- *Where:* in moving software between trees. *Status:* decided by you (decision 4).

**19. An install ZIP is checked before it is used.**
- *Means:* its contents are verified against an identity recorded separately from the ZIP itself, and it must be
  the right release for the right kind of tree. This is for install ZIPs only, not backups.
- *Advice:* agreed. *Where:* in moving software between trees. *Status:* decided by you (entry 900).

**20. What a new tree gets.**
- *Means:* DEV's approved software and the official draw results; never DEV's calculations. A method not marked
  installable in its present form does not travel.
- *Advice:* agreed for today's command. The ZIP requirements keep one question open for you: whether a fresh tree
  may instead fetch its own history from the official source (your preference for the second PC on 8 December).
- *Where:* in moving software and data between trees. *Status:* agreed ("no issue", entry 913).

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
  command that remedies it**; repeated at the end of the run. A run never finishes "clean" over an unsettled fault.
- *Advice:* agreed. *Where:* both. *Status:* both AIs; your point on naming the command (entry 910).

**16. Look before overwriting; never invent history.**
- *Means:* damaged or conflicting files that might matter are kept aside where practical, not silently replaced.
  A lost start draw, retirement draw or time is never made up.
- *Advice:* agreed; this is not an archive of every stale report. *Where:* both. *Status:* both AIs.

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
- N-1 isolation; games never pooled; TOP and WORST from one ranking; the draw number as the only time axis; the
  truthful timing of every forecast; both summary series exploratory, with no error bound; only approved software;
  the sealed Mode H records never altered.

**18. Not concerns.**
- No PAR2 or blockchain; no extra integrity scheme for backup ZIPs; the PC's date is yours to keep right (it is
  used only to ask the website); links and junctions are not used.

**26. How it will be proven and brought in.**
- Tests offline on invented data, both games; rehearsals in the scratch folder; your own live exercises on
  OZLOTTO only, in throwaway trees; a separate GO from you at each step; today's trees kept as the fallback.

## The plan (your direction: one design for everything)

| Step | What happens | Our old code for it |
|---|---|---|
| 1 | Finish the self-repair requirements: this document agreed; the risk register brought into line, each of its 57 rows pointing at a proposal here | the register (v0.6) |
| 2 | Finish the ZIP requirements: the parked papers picked up, not restarted; brought up to date with what has been built since and with the retire and reinstate decisions; your remaining questions put to you a few at a time | phase F's requirements |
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

**Two practical notes from Claude.** (i) The single design is the largest Fable task of the project. Claude would
write it in sections and refresh its handover between them, so that a chat ending loses nothing, and will say if
the allowance runs low (R-037). (ii) Until it is built, your trees have what they have today: the backups, the
stops, and a new tree as the last resort. No urgent unprotected fault has been found.

## What is not in this list (to help you spot gaps)

- **The 57 risk rows** stay in the register; v0.6 will show, for each row, which proposal above answers it.
- **The ZIP requirements** (how a release is made, carried and installed; the second PC; each tree's own backups;
  fresh trees) are not listed here: they come in at steps 2 and 3.
- **Deliberately not done:** reading backups automatically; PAR2 or blockchain; a registry of unresolved faults;
  any history of a method's "on" and "off" periods; any repair of software by the system itself.

## Appendix: for the reviewer (where the wording is Claude's)

1. **The ledger-only case (your 2.1): agreed, stated as one rule in proposal 8 (ii):** the STOP depends on the
   results file alone. A readable results file that disagrees with the freshly fetched history stops the run
   whatever the ledger's state; an unreadable or invalid one is treated as missing. If the two agree, the ledger is
   made again and the game remade (decision 1). No special case remains.
2. **Credible recovery without a registry (your 2.2): agreed** (proposals 9, 10, 24), including reading the record
   before anything removes it and never restoring a boundary from another tree's record. **One sentence Claude
   cannot place:** "if known retirement has an unavailable exact boundary and the file is absent, do not knowingly
   count it as active in that run". If the record is trustworthy it gives the draw (put back); if it is not, it is
   not evidence; a garbled file stays and is skipped. Please name the real case this sentence covers, or agree to
   drop it: honouring it would need the "unresolved" bookkeeping we have both dropped.
3. **The scope of a release's authority (your 2.3): agreed** (proposal 11): an approved release, a full list,
   only named methods changed, never DEV's draw numbers, the same release applied again reconciles again. The
   sub-cases you list are left to the ZIP requirements.
4. **Proposals 23 to 26** are kept as numbered lines; 25 and 26 are placed among the standing rules.
5. **The plan and the seven conditions** are yours, in plain words. Claude's only additions: one numbering in the
   baseline (proposal 22), and the design written in sections.

Please concur, or amend. Then this goes to the owner as the joint document, and the register v0.6 follows.

END.
