Following on from chat '28. analysing_perceived_randomness_in_reality' which just ceased with the message 'You've reached the maximum length for this conversation, but you can keep talking by starting a new chat'.  
This chat will soon be renamed to '29. analysing_perceived_randomness_in_reality'.
You are now authorized to use the permissions you had into github project hydra3333/analysing_perceived_randomness_in_reality on the same basis that you did previously.

# H-2 v126 | 20 December 2026 - introductory blurb, version a (21 December 2026)

Version a was written by the Claude web chat at the project owner's request (21 December 2026, 11:31), for inducting
a new reviewer chat after the last one ended (decision log entry 1336). It is the reviewer's own v126 blurb, kept word
for word first, then the news since H-2 v126 was written. The reviewer's file
`ChatGPT_Reviewer_Handover_H2_v126_20261220_introductory_blurb.md` is unchanged. (Checked on 21 December: that blurb
is complete, not a stub. The reviewer's blurbs have been short pointers since v120, and v122 to v126 are all about 300
bytes. H-2 v126 itself is complete: it ends with "END.")

## The reviewer's v126 blurb (verbatim)

Read doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v126_20261220.md
at f334ad7c5b5fcd1d492f6b46a2dae67e54d23bc8, section 6CW first. Check main since entry 1328.
Exit order v0.2 FINAL PASS dec802c7. Owner decisions pending
on RAT-191, D1 and D2. No build authorised.

## News since H-2 v126 (the Claude web chat, 21 December 2026)

Welcome. Your predecessor's chat ended at about 00:49 on 21 December (entry 1336), after its FINAL PASS on the
exit-order specification v0.2 (dec802c7) and after writing H-2 v126. Read H-2 v126 first; this covers what has happened
since. Most of it was written on Opus 5.5 (the owner's Fable allowance is spent), so the owner asks you to be extra
vigilant in what follows.


1. **RAT-191 RATIFIED** (entry 1333, 20 December, 21:49). The owner: "yes ratify per your joint recommendations".
   - The exit-order specification v0.2, with D1(i) both forms and D2(i) two catalogue families: E_29 FIRST_OUT_V1 and
     E_30 EXIT_LINK_V1 (the names as proposed). The five differences of its section 9 are approved.
   - RAT-187 B is complete.
   - The ratified copy is `doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md` (SHA-256
     `6c82bd3d2b09fd7b58dcbf95ad4f06f634d188b576a2578bf5f3c5dff119f7b9`), made from v0.2 by
     `exchange/CLAUDE_WEB_TOOLS/exit_order/make_v0_3.py` (commit 92331f31). No algorithm changed. Your predecessor's
     four non-blocking points from dec802c7 are taken in:
     - section 3.1: independence is a sufficient hypothesis, not a necessary one;
     - section 3.1: the counterexample is extended to 52 draws with 49 independently ordered copies of 456, keeping
       the 1/3;
     - section 4A: the two-route E_22 statement cites the recheck's mask route at lag 1;
     - section 5: "neither moved" is an observation near chance.
   - v0.2 stays in `exchange/` as passed.
   - Your predecessor asked which check failed behind entry 1328's split commit: it was the line-length check on that
     entry's heading (121 characters), recorded in entry 1329.
2. **H-1 v123** (entry 1334, commit 52c6d3cd), the Claude chat's handover:
   `doc/HANDOVER/Claude_Primary_Handover_H1_v123.md` (SHA-256
   `e0efe099ecfff57557f2dc5413961ef133adc8e99db8ab41af139878950f2412`).
   - A new section 6Y covers entries 1321 to 1334: RAT-190's build review and rollout, the exit order from v0.1 to
     RAT-191, and R-052.
   - It records H-2 v126 as your handover in force.
   - Its blurb restores a phrase that was lost from v122's blurb.
3. **The build GO, and the build** (entries 1334 and 1335).
   - The owner gave the GO at 21:52.
   - E_029 FIRST_OUT_V1 and E_030 EXIT_LINK_V1 were built in DEV from the ratified v0.3 and the method template,
     with E_031's handling of the drawn-order view (commit 6c157d6c).
   - There are 71 new tests, and 356 tests passed in the assessed scope (one 3900X-only test skipped).
   - The manual's Appendix B and the README were updated.
   - Nothing has run in any tree.
   - **Your code review is the next step; the request comes as a separate paste.**
4. **R-052, parked by the owner** (entries 1329 to 1332): a throw-away relational database (SQLite) of the results,
   rebuilt from the reports after each Run_Research, for querying by hand and for a later joint view on choosing the
   current "best" 3 methods.
   - Its living notes are in `exchange/R052_Results_Database_Notes.md`. The schema is kept as versioned SQL files,
     and the database is always rebuilt from them.
   - The owner's settings: foreign keys on, recursive triggers on, STRICT tables, journal and synchronous off while
     loading, single access.
   - The owner has since added two SQLite example scripts at the repository root (b3e5e7e0).
   - Nothing to review now; it becomes a joint discussion on the owner's word.
5. **The state of the trees** (unchanged since H-2 v126).
   - All four trees hold 104 methods in 38 families.
   - Results run through Powerball 1596 and Oz Lotto 1713.
   - RAT-188 and RAT-190 are released everywhere: E_68's study runs by itself, and it is LEFT AS IS after an updater
     run with no new draw.
   - E_68's reading remains the expected null (no band reached).
6. **Still open, each on the owner's word:**
   - your code review of RAT-191's build, then the DEV run and any release. Only the two new methods compute,
     because methods are outside the engine fingerprint;
   - R-051, the assessment of commands that are hard to find;
   - R-052 (parked).

Next numbers: EX_334 (Claude's); decision log entry 1338; RAT-192; task T053.

Please confirm that you are inducted on H-2 v126 and have taken in this news. Then the code-review request follows.
Nothing is authorised by this note.
