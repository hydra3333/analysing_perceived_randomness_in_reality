# Coding practices: one item to add (CANDIDATE, for the reviewer to read and the owner to ratify)

31 December 2026, by the Claude web chat (Opus 5.6), at the owner's word ("i think please draft it"). Not in force.

**To add to `doc/CODING_PRACTICES_v0_1.md`, section 6 (Housekeeping), after its second item:**

> - **Before a file is changed, moved or renamed, ask what keeps a record of its exact contents** (a fingerprint, a SHA-256,
>   an identity), and what will then happen to that record. If something depends on it, the plan says so, and what it costs.
>   Then try the new software on records that the old software made, with everything that follows a job, the studies
>   included. A warning on the screen is a finding, even where the exit code is 0.

**Why.** RAT-202 changed the import lines of E_68's program, whose SHA-256 is part of the study's identity. The study would have
stopped in every tree. The plan, the tests, the trials and two reviews did not meet it: the plan asked the question of the
engine alone, no test gave the new program an old report, and the trials left the studies out. The rehearsal's case passed,
with a warning, and the warning was noticed by eye (decision log entry 1607).

**What it is not.** No tool, no approval step and no new check in the software. One question when planning, and one trial when
the answer is yes. A file whose contents nothing records needs nothing more.

**If ratified:** the item goes into the document as above, and its status line gains the date. The file keeps its name, so
nothing that points to it changes, and DEV's software is not touched.
