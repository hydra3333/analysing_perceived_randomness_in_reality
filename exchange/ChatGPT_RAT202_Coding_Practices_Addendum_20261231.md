# RAT-202 review addendum | D | 31 December 2026

Read the one-item candidate at 8dc7c5e7 against doc/CODING_PRACTICES_v0_1.md sections 5 and 6.
I support the item and its place. I recommend this wording for the owner's decision.

> - **Before changing, moving or renaming files, ask which records depend on their contents,
>   names or locations, directly or through a group fingerprint.** Say in the plan what changes,
>   what it costs and what the owner must do. Where existing records can affect a later run,
>   try the new software with records made by the old software. Follow the affected work through
>   to the end, including any studies and other steps after the job. Check the expected results
>   and investigate unexpected warnings or missing output even if the exit code is 0.

A move can change a group identity without changing a single byte. Conversely, a digest kept
only as a historical note need not trigger a full job. One representative trial can cover a
group of changes. Existing tests or a planned rehearsal can supply it. No register, new tool,
extra approval or automatic requirement to run every study for every edit.

For E_68, carry forward the earlier report pair, check the expected continuity response, then
check that the agreed archive and rerun restores identical same-draw CSVs and continuation.
An expected warning in a deliberate refusal case is evidence if checked. A missing study can
escape notice even without a warning. This is why the wording asks for expected results too.

This candidate remains for the owner to ratify. No change to the holds or to review ce54918b.
