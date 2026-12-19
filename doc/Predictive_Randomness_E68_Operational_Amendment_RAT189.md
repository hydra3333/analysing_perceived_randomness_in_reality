# RAT-127 operational amendment: where and when the E_68 study runs (RATIFIED, RAT-189)

**Status: RATIFIED by the project owner as RAT-189** (20 December 2026, 02:10; decision log entry 1308), as
committed: the candidate `exchange/Claude_RAT127_Operational_Amendment_v0_1_20261220.md` (SHA-256
`ccf1a3845159b033903946e5ada6177602705589b6bcdae66d51df31519ff563`), reviewed by the reviewer (FINAL PASS,
`76ec2d91`), copied here unchanged below this status block.

20 December 2026. Written by the Claude web chat on Opus, as item 10 of RAT-188
(`exchange/E68_In_PROD_Joint_Recommendation_20261220.md`, ratified at decision log entry 1304). It amends the
operating parts of the ratified study specification `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md`
(RAT-127; ratified in commit `f8132462`; SHA-256 `4257a95f0b08e0ab9854684acaf914e44c88a58d9990f6cd4fecf4a4d59269b3`),
which keeps its identity and is not edited. **Nothing in the science changes:** the study ID, the law, the two
routes, the frozen table, the forward start draws (Powerball 1594, Oz Lotto 1712), the mixture, the bands and their
reading are as ratified. To be recorded (ratified) before the study's first operational use, in any tree.

## What is amended

1. **Where it lies (section 5, "where it runs"; section 10, "files and releases").** The study's four files lie in
   the reporting part, `src\reporting\studies\E_068\`, not in `studies\E_068\`. They therefore travel in every release
   with the reporting part, are approved by `Make_Installable.bat INFRA` with it, and are checked in QA and PROD by
   the installed record with it. No new release part. Section 10's "outside every release and fingerprint" no
   longer holds.
2. **Where and when it runs (section 5).** In every tree, by the tree's root command `Run_Studies.bat`, which
   `Run_Research.bat` calls after every research job that ended with 0 and was not a help request, and which the
   owner may run at any time. A study's failure never changes the research job's exit code. Installs, copies and
   report-only runs do not run it; the next ordinary research job does. Section 5's "the DEV tree only" no longer
   holds; the program accepts a tree of any role.
3. **Its software checked first (section 5; section 8).** In a QA or a PROD, under the tree's lock and before it
   computes anything, the study runs the existing installed-software check; a tree whose software differs from its
   record is refused, on the console only (exit 2), as section 8's refusals before the log are.
4. **Each tree its own record.** Each tree keeps its own reports, log and continuity under its own
   `results\studies\E_068\`; nothing of them is copied between trees by any command. **The project's reading is the
   3900X PROD's;** the i5's PROD is a cross-check at equal histories; QA's and DEV's are rehearsal and development.
5. **The continuity identity (section 15, clarification 3).** A report's identity covers the SHA-256 of the two files
   that carry the science, `collective_law_v1.py` and `study_e68.py`, with the study ID, the specification (path,
   ratification commit, SHA-256), the frozen table, and the line "Operational amendment: RAT-188 (decision log
   entry 1304), exchange/E68_In_PROD_Joint_Recommendation_20261220.md", which names the ratified joint
   recommendation this amendment writes down (not a later ratification of this paper). All four files (with
   `Run_Study_E68.bat` and `README_E68_STUDY.md`) must still be present as ordinary files before a game's work. A
   change to the science itself is made as a new study (a new ID, folder and line), never as an edit of V1.
6. **Plain lines (section 5, the reports).** After its run the study prints, for each game it read: one plain line
   for the forward test and then one for the exploratory past reading (draws scored, current and peak bits, the
   band reached by the peak in that reading's own words, the past reading never as evidence; EMPTY said plainly);
   for a game refused or with its continuity uncertain, one plain status line instead. The TXT and CSV reports are
   unchanged in form, but for the identity lines of item 5.

## Differences from what the owner decided or was shown

None beyond RAT-188's eleven, which this amendment only writes down for the specification: items 1 to 6 above are
RAT-188's items 3, 1 and 4 (with 2), 7, 7, 9 and 8.
