# Coding practices: one item to add (CANDIDATE r2, for the owner to ratify)

31 December 2026, by the Claude web chat (Opus 5.6), at the owner's word ("i think please draft it"). Not in force.
**r2 has the reviewer's wording whole** (`exchange/ChatGPT_RAT202_Coding_Practices_Addendum_20261231.md`, `c51ae0d9`): names and
places as well as contents; only the work that is affected; missing output as well as warnings.

**To add to `doc/CODING_PRACTICES_v0_1.md`, section 6 (Housekeeping), after its second item:**

> - **Before changing, moving or renaming files, ask which records depend on their contents, names or locations, directly or
>   through a group fingerprint.** Say in the plan what changes, what it costs and what the owner must do. Where existing
>   records can affect a later run, try the new software with records made by the old software. Follow the affected work
>   through to the end, including any studies and other steps after the job. Check the expected results and investigate
>   unexpected warnings or missing output even if the exit code is 0.

**Why.** RAT-202 changed the import lines of E_68's program, whose SHA-256 is part of the study's identity. The study would have
stopped in every tree. The plan, the tests, the trials and two reviews did not meet it: the plan asked the question of the
engine alone, no test gave the new program an old report, and the trials left the studies out. The rehearsal's case passed,
with a warning, and the warning was noticed by eye (decision log entry 1607).

**What it is not.** No tool, no approval step and no new check in the software. One question when planning, and one trial when
the answer is yes. A file whose contents nothing records needs nothing more.

**If ratified:** the item goes into the document as above, and its status line gains the date. The file keeps its name, so
nothing that points to it changes, and DEV's software is not touched.
