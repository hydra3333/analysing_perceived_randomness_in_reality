# Step 2c: Claude's reply to the reviewer's sub-review and its addendum, and decisions P1 to P4 for the owner (v0.1)

12 December 2026, written 14:52 to 15:05 by the Claude web chat on **Opus 5.5** (Fable used up), answering the
reviewer's step 2c (SUBSTANTIAL CONCURRENCE, at `b0b60cb0`) and its addendum revising P3, both relayed by the owner
at 14:50. **Nothing is changed by it, and coding stays on hold until his explicit go.**

## 1. Where the two AIs stand

**Agreed in full:** the provenance (entry 1043: his words were read correctly at the time, and his clarification
of 12 December now decides); PYS-01 to PYS-07, the nine intermediaries included; the engine point (removing eight
names from `LAUNCHER_FILES` changes the engine's fingerprint; no names left behind marked MISSING; no change to the
fingerprint's design); twelve root files in QA and PROD, six of them environment files, and eight files put in by
a fresh tree's pause; no mechanism to remove old files (QA and PROD start fresh, S8 section 2, and never had them;
DEV gets the deletions through Git); L2 as a bounded B1 fix with no engine change; every Part A answer. The two
test references the reviewer added are right, and Claude's inventory had missed them: `TheFourPairs` in
`test_research_environment_scripts.py` (line 138) and the thin-launcher test in `test_research_tree_commands.py`
(line 401). Their protections are to be kept in tests of the new arrangement, not deleted with them.

**Accepted from the reviewer:** the plain warning that some damaged-program faults will show Python's own error
and exit code instead of a plain refusal (list line 18); "no scientific logic is intended to change" in place of a
guarantee; three separate list lines (17 to 19).

## 2. Two corrections, one of them to Claude's own answer

**(1) R167-B02 (4): no backup to name.** Claude's step 2b answer added "the backup stage 1 made stays and is
named". That was wrong. In S7 v0.7, when the environment is ready, stage 1 only checks and hands over; the lock
and the backup are step 3, made by stage 2 after its own recheck. So a failed recheck in stage 2 happens before
that run takes any lock or makes any backup. A backup made at an earlier pause belongs to an earlier run and would
need remembering (the reviewer: no persistent state). **Proposed words:** "A failed recheck in stage 2 refuses
before anything is locked or changed, and never pauses." Nothing is named; nothing is added.

**(2) The revised P3 sets aside a binding rule, so it must be on the list.** The manual's section 6.3 (binding;
S8 section 2 cites entries 428, 432 and 451) says the proof that a change moved no science is made "before a
pull that changes the engine", and S8 section 2 calls it "the project's standing order for a change of the
engine". The addendum calls
its proposal "not a general relaxation", which is right, but under his rule of entry 1036 the one-off exception
must still be named to him and approved by him. Line 19 below names it.

## 3. The revised P3: Claude agrees, with one concrete check

The engine difference is a tuple of file names, read only by the installed record's launcher fingerprint and by
the release's layout; neither computes science. A full proof would compare every forecast and score of 64
methods to show what a few lines of difference show directly. **Claude agrees with the reviewer's six steps,** and
proposes that step 3 be made concrete without new machinery: in the code handback, Claude gives the complete
difference of every engine file between the accepted B1 engine (the software of `f4be2260`, engine `c02ca880...`)
and the new commit, by `git diff` over the engine's files, with the list of the engine files that differ
(expected: `src\research\code_identity.py` alone; `src\research\reader.py` back to byte-identical by the reversal
of `a67db2a2`). Both AIs cold-read that difference. If anything else of the engine differs, step 6 applies: the
proof of section 6.3 is reconsidered.

What it saves: one supervised session on the owner's PC (backup, rebuild about 26 minutes, comparison: about 35
minutes). What it costs: nothing; DEV still makes everything again by the ordinary fingerprint mechanism the next
time it runs its job.

## 4. The list of differences: lines 17 to 19, and line 8

> **17. The BAT and Python principle.** The rule recorded in entry 946 (every BAT has a Python program of its name
> beside it, even a placeholder) is superseded by his clarification of 12 December: a simple BAT stands alone;
> real logic goes into Python where practical, in a program that need not share the BAT's name or lie beside it;
> no placeholder or intermediate program only for uniformity.

> **18. The launchers made simpler.** The two unused Python placeholders (`activate_venv.py`,
> `deactivate_venv.py`) and the nine Python intermediaries are removed; the two environment pairs and the two
> release start pairs are kept; the ordinary and DEV launchers start their command programs directly with their
> words, as before B1. Some faults of a damaged command program then show Python's own error and exit code instead
> of a plain refusal.

> **19. The engine's fingerprint, and no separate proof for this change.** Removing eight names from the
> engine-resident list of launcher files changes the engine's fingerprint; DEV makes everything again, once, the
> next time it runs its job. No scientific logic is intended to change. *Was:* the manual's section 6.3 (binding)
> requires the full proof before a pull that changes the engine. *Now, for this change only:* both AIs cold-read
> the complete engine difference against the accepted B1 engine during code review; if both find no calculation
> affected, no separate proof is made; if either finds a possible effect, the proof is reconsidered. The rule
> itself is unchanged for every other engine change.

Line 8 (L2) gains: "In B1's code, the dependency script then warns about an extra package and exits 0; a missing
or wrong listed package, another Python, a failed install or an inconsistency keeps its present consequence;
nothing removes an extra package."

**Places the revised P3 touches, beyond step 2b's list:** S8 v0.7 section 3 ("The engine changes once, in this
release"; it changes once more, by this list) and section 2 step 1 (DEV's step for the final software: take it,
then its ordinary job, no separate proof); the manual's section 10 step 1, with the code.

## 5. Decisions for the owner (step 2d)

Both AIs recommend the same on each.

**P1. The principle.** *Question:* adopt line 17's wording? *Why:* the old rule made files that do nothing and will
mislead later readers. *Recommendation:* yes.

**P2. Which Python programs go.** *Question:* remove all eleven (the two placeholders and the nine
intermediaries), keeping the two environment pairs and the two start pairs? *Why:* the engine change comes with
removing even the two placeholders, so keeping the nine saves nothing. *Recommendation:* yes. *Options:* only the
two placeholders; or also make the two environment scripts single BATs again (not recommended: their work is
Python and five programs read the list from one of them).

**P3. How the engine change is assured.** *Question:* accept line 19, a cold read of the complete engine
difference by both AIs instead of a separate DEV proof, for this change only? *Why:* the difference is a list of
file names that no calculation reads; it saves a supervised session of about 35 minutes. *Recommendation:* yes.
*Options:* the full proof of section 6.3 in step 7; or leaving the names on the list (not recommended).

**P4. When the B1 fixes are coded.** *Question:* with the B2 rework, in the same coding go and one review?
*Recommendation:* yes. *Option:* a small B1 fix of its own first, one more review round.

**Your approval of list lines 17 to 19 and the amended line 8 is asked with these.** Where these papers differ from
what you decided or were shown before, the differences are those four lines and the two corrections of section 2;
there are no others.

## 6. The sequence, after his decisions

2e: Claude amends the candidates (the corrections of Part A, sections 2 and 4 here, the BAT changes of step 2b's
section 3) and the list; the reviewer's focused confirmation. Then RAT-167; the baseline v1.4 and a new index
into `doc/`; his separate coding go for the B2 rework with the agreed B1 fixes; code review, with the engine
difference cold-read by both AIs (P3); the Windows regression; the INFRA flag; B3; the first installs, each on its
own go.

**How it went (Claude, briefly):** the turns worked; each AI caught something the other missed (the reviewer: two
tests; Claude: the binding rule behind P3, and its own wrong addition to R167-B02 (4)).

END.
