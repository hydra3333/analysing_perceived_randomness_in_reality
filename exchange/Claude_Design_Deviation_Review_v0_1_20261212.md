# Claude's review of the skeleton and the design for departures from what the owner decided (v0.1)

12 December 2026, 13:25. Written by the Claude web chat on **Fable 5.2**, at the owner's direction (12:34, decision
log entry 1034): "review the skeleton and design for other omissions of this nature". The reviewer makes the same
review independently. Nothing here is decided, built or authorised: it is a list of findings for the owner and
the reviewer.

## 1. What "of this nature" means, and how I looked

The case that started it: the owner decided (entry 934) how an install deals with Python and `.venv`; a review
finding asked for something narrow; Claude widened it into a rule for the whole receiver; the rule was written into
the requirements baseline and the design without being put to him as a change; both AIs passed it; he ratified
the design without knowing.

So I looked for any place where the frame, the sections S1 to S8, the cross-check or the baseline:
(a) departs from, widens or narrows something he decided, without the difference having been put to him;
(b) grew out of a review finding into something larger than the finding asked for;
(c) lost something he decided or that was agreed in discussion.

**What I compared, reading his own words rather than summaries:**
- the decision log's entries of his decisions and directions: 824, 835, 836, 842, 898 to 901, 906, 908, 910, 912 to
  918, 921, 923 to 925, 928 to 934, 937, 938, 942, 945, 946, 956 to 959, 961, 992, 993, 1000;
- the ZIP requirements v0.9, whole (the last requirements paper he appraised point by point);
- the joint proposals v1.1, sections B to G (the paper he read and called "really good");
- **the requirements baseline, line by line: v1.1 against v1.2, and v1.2 against v1.3**, checking every changed
  sentence against the decision it claims (RAT-162's one decision and five consequences as put to him in Claude's
  turn 4, section 6; RAT-164);
- the frame v0.8, sections 2 to 6, and every place in S1 to S8 and the cross-check that says which Python or
  `.venv` does what.

**What I did not re-audit:** the code of build B1 line by line (it was reviewed commit by commit and proved by the DEV
SAME proof), and the reviewer's own review files beyond the findings quoted below.

## 2. Finding 1 (the known one): which Python runs the receiver

- **He decided (entry 934, 10 December 16:03):** if the target's Python or packages are out of date, the installer
  puts in the four environment scripts and stops; he deletes and rebuilds `.venv` and runs the installer again; a
  fresh tree takes the same path. Claude's recorded agreement: "the installer runs with the tree's own Python".
  The baseline v1.1 (REQ-21) said only: "The first checks of an install assume no working `.venv`."
- **The proportionality review itself (entry 957) listed as KEPT: "the pause for `.venv` as the owner set it".**
- **The design says:** the whole receiver runs "with the PC's own Python ... standard library only ... needs nothing
  of the target's `.venv`" (frame section 3 points 7 and 8; S7 sections 1, 2 and 3; S1 section 4). The baseline
  v1.2 turned v1.1's sentence into "The installer and the copy run without the tree's `.venv`" (REQ-21), in a
  paragraph headed as a RAT-162 change.
- **Was it put to him?** No. It is not the RAT-162 decision nor any of its five consequences, and it is not among
  the three departures the frame's section 5 names. At RAT-163 he was asked one thing (the reports limit) and told
  two readings (REQ-17, REQ-22).
- **Where it came from:** the reviewer's baseline review ("diagnostics and recovery usable without the target's
  working venv") and SK-03 ("one explicit standard-library preflight/resume path ... available without a working
  target venv"); Claude's skeleton v0.2 rule R4 made that the whole receiving program.
- **The simplest correction:** the PC's own Python does only the first part (the release's own check; what the
  target is; whether its settings and `.venv` are there and at the release's list; if not, the backup of an
  established tree, the four environment pairs, and the stop with instructions). When the environment is right it
  hands over to the tree's own `.venv` Python, which runs the release's receiver code for everything else. The
  code that runs is still the release's, never the tree's own and never a backup's. `Copy_From_Backup --check`
  needs the results reader, so it names a tree whose `.venv` it borrows (the tree being restored or seeded, or any
  healthy tree). Commit `a67db2a2` (the reader's numpy change) is reversed: the engine stays `c02ca880`, and no
  second DEV SAME proof is needed.

## 3. Finding 2 (the same family): where the copy command lives

- **What he was shown and appraised:** the ZIP requirements v0.9, section 3: `Copy_From_PROD.bat` becomes "the
  receiving tree's own copy from a PROD backup ZIP". The baseline v1.1, appendix D note 6: "copy from a PROD backup
  (in the receiving tree)".
- **The design says:** `Copy_From_Backup` is a start program of the unpacked release, never a command of the tree.
  So every copy, a copy of PROD's data into DEV included, needs an unpacked release at hand.
- **Was it put to him?** Not as a decision. The frame's section 5 names it as a departure, with its reason ("a copy
  that replaces software cannot be run by the software it replaces, and one receiver is simpler than two"); the
  baseline v1.2 changed appendix D note 6 to match, without a "(RAT-162)" mark; he ratified the frame.
- **My view:** the reason is sound and I would keep it (one receiver; a copy of software safely replaces the tree's
  own launchers because none of them is running). But it changes what he does, and it is his to confirm. The
  alternative (each tree also carrying its own copy command for data alone) adds a second way to do one thing.

## 4. Finding 3: the baseline v1.2 changed two things that RAT-162 did not decide

Every sentence that differs between v1.1 and v1.2 was checked against RAT-162 (the REQ-05 decision and the five
consequences). All but two are that decision, one of the five, or wording that follows from them:
1. REQ-21: "The installer and the copy run without the tree's `.venv`" (finding 1);
2. appendix D note 6: the copy "by the same receiver run from a release folder outside the tree" (finding 2).

v1.2's header says "Each changed place says (RAT-162)"; these two were not his RAT-162 decision. v1.2 to v1.3:
every change is RAT-164, as stated. **Correction:** when he has decided findings 1 and 2, the baseline is reissued
(v1.4) with REQ-21's sentence put right and both places marked for what they are.

## 5. Lesser points: choices the two AIs made inside his wording, not put to him one by one

None of these contradicts a decision of his. Each is a choice between readings that he might have made differently,
and each affects what he sees or does. All are already built in B1 unless marked.

| # | His words | What the design does | Where it came from | My view |
|---|---|---|---|---|
| L1 | Software "noticed where possible; your command named; never self-installed" (register decision 4); REQ-22 "warns or stops as fits" | In a QA or a PROD any difference between the software and the installed record, a stray method folder included, is a STOP for every command except Backup | the reviewer's O5 and O6 on skeleton v0.1 ("a STOP, not a warning") | keep: altered software could give wrong science silently, and the remedy is one command; but it was a choice |
| L2 | "exact version of each package" (entry 930); REQ-21 "differing in any way (older, newer, missing, broken, another Python)" | A package installed in a `.venv` that is NOT on the list also counts as a difference: a warning at every command, the pause at an install, and a refusal of `Make_Release` in DEV | the reviewer's B2-B02 in B1 batch 2; S6 itself listed only missing, other version, inconsistent | his call: an extra package cannot change a result unless it changes a listed one (which is caught). Simplest: an extra is a warning only |
| L3 | A backup "carries simple facts about itself" (ZIP v0.9 Z03; baseline v1.1 REQ-18) | No facts file: the facts are read from the backup's contents and its name | both AIs, in the simplification; named in the frame's section 5 | keep: he sees the same facts |
| L4 | "The backup and transfer folders must lie outside the tree" (ZIP v0.9 Z13) | They must also be on a local drive: a network share given by its name is refused, and a mapped drive letter probably is too (not tested) | S6 ("real local folder") and the reviewer's B2-B07 | his call if he ever wants backups or releases written straight to a share between the two PCs; `Make_Release <folder>` with a folder named is not so restricted in B2 as coded |

## 6. Checked and found as he decided

| His decision | Entry | Where the design carries it |
|---|---|---|
| "It just works": what is wrong or missing is made again; a few true stops | 898, 900, 901 | S2, S3, S4; REQ-05 to REQ-12 |
| Deleting a results file is the way round a conflict; the STOP stays while it stands | 910, 961 | S2; REQ-06 |
| Every draw hole filled; a repair no longer forces a full remake | 908, 959, 961 | S3; REQ-05, REQ-08 |
| Retire and reinstate in every tree; an install makes the tree agree with DEV, and SHOULD reinstate | 910, 913 | S5; S7 section 4 |
| A reinstated method counts as if never retired | 916 | S5 |
| A lost start or retirement draw: option A, warned of, not put back | 925 | S3 (W3); REQ-15 |
| No tree identity; a move makes nothing again | 921 | S6; S4 (the folder path no longer counts) |
| A fresh QA or PROD is an ordinary recovery choice | 928, 937 | S7 section 6; REQ-27 |
| Each computed line records its PC | 929 | S3 section 5 (built) |
| The same exact package versions on every PC; the one script brings a tree to DEV's list | 930, 932 | S6 section 4 (built) |
| The 3900X's QA and PROD start fresh; the i5's PROD fresh | 931, 836 | S8 section 2; the manual's section 10 |
| The installer comes with the release, in a folder of its own; a faulty one is mended by a new release | 835 | S7 section 1 |
| A short project package list; ready-made packages only; one script | 836 | S6 section 4 (built) |
| Every BAT thin, with its Python program beside it | 945, 946 | S1 section 1 (built); B2's launchers |
| A release is one ZIP, unpacked by him; no separate SHA-256 file | 1000 (RAT-164) | S7 sections 1 and 2 |
| The seed is a hand copy; only the newest download kept; tasks off during an install or copy | 961 (RAT-162) | S7 section 6; S2 |
| A fresh tree gets no automatic job: his first ordinary run fetches | 931; ZIP v0.9 section 5 | S7 section 3 step 7 |
| Restore and move by hand | 842 ("a manual process IIRC"); ZIP v0.9 Z10, Z11 | S7 section 6 |
| The reports limit after a deleted reports folder | 993 (RAT-163) | S4 |

## 7. What I conclude

1. **One real departure (finding 1), with a sibling (finding 2), both from the same step:** skeleton v0.2's answer
   to the reviewer's SK-03, written before the owner stopped the design, and carried through the simplification
   under "kept" without being looked at again against entry 934.
2. **The requirements baseline v1.2 carried both without marking them as his decisions.** That is the worse fault:
   a requirements paper must not gain a sentence he did not decide.
3. **Four lesser choices** (section 5) were the AIs' to recommend but his to know about.
4. **Nothing else found** in what I compared. The parts of the design that were written after his reminder of
   entry 959 (S2 to S6, built as B1) match his decisions where I checked them.

**A rule I propose for both AIs from now on:** whenever a requirements or design paper goes to him for approval or
ratification, it carries a short list, in plain words, of every place where it differs from something he decided
or was shown before, one line each, whoever proposed the difference. He approves that list, not only the paper.

END.
