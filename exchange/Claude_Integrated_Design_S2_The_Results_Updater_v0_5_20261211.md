# The one integrated design, section S2: the results updater (v0.5)

10 December 2026, 22:38. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The second of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, point 3). It replaces the withdrawn S2 v0.1
(entry 954). It is not approved alone. No code is written and nothing is authorised on any PC. The updater is run
only by the owner, by its launcher or within a research job he starts; nothing here changes that.
**v0.3, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.4, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B02; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**
**v0.5, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (the command check):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| A game's results file or ledger that is lost or damaged is put back by fetching that game's whole history again (complete, in order, from the game's first draw), validated as today; that game only; no proof that the new history equals the old is sought | REQ-05; proposals 2, 3; entry 906 |
| A first fill and a repair share the one fetch and its checks; they differ in what is said, never confused | REQ-05; SF-C02 |
| **Nothing is made again solely because a repair happened**; the job's ordinary checks decide (S3) | REQ-05 (RAT-162) |
| An ordinary update checks the current month and the five before it, further back if needed; a fetched draw that differs from a credible held results file STOPS that game, names the game and the draws, and replaces nothing; the STOP depends on the results file alone (a lost ledger is no way round it); a file that is not credible is treated as missing | REQ-06; proposal 8 |
| A disagreement is a STOP, not proof that the official results changed; the owner decides; if they really changed, his remedy for a PROD is a fresh tree; deleting the results file remains available, in any tree; nothing is disposed of automatically | REQ-06 (RAT-162); entries 910, 959 |
| After a deletion, the warning names which draws differ from the earlier accepted results files still held, naming what it compared with, or that nothing was left to compare; never a download; never "nothing changed" | REQ-06; proposals 8, 16 |
| A few earlier accepted results files per game are kept; only the newest download per game; only the updater's own files are tidied; a backup ZIP is never touched | REQ-07, REQ-33 (RAT-162) |
| Look before overwriting; no pile of damaged files; a lost ledger line is never made up; a leftover temporary file is cleared safely when nothing is writing | REQ-33; proposal 16 |
| The other stops are untouched (the website contradicting itself, an incomplete history, a file that cannot be written); never another source; never an automatic retry; a website STOP ends fetching for both games in that job | REQ-04, REQ-06, REQ-28; SF-C01 |
| The updater's START and END lines carry the local time | REQ-32; proposal 21 |

## 1. What stays exactly as today

The one official source and every manner of fetching (one host, a real browser, the pause between pages, a block or
challenge page is a STOP, no other source, no retry); every check of a page, a draw, a date and a series; the three
checks of coverage; the shared test of an accepted pair (the ledger's last whole line names the results file's
bytes, `research.reader.accepted_last_line`, which the job uses too); the ordinary update and the first fill, line
for line; files written create-only or beside themselves and then put in place; the exit codes. **The command's
options stay as they are:** `--games`; `--months-back` (the least overlap to fetch and check, 0 to 60 months, default
5: never a limit on catching up); `--browser` (chrome or firefox); `--pause` (which may only lengthen the pause).

## 2. The state of a game, read before anything is fetched

Read for one game at a time; the other game is neither looked at nor touched. The first row that fits decides.

| # | What the tree holds for the game | What the updater does |
|---|---|---|
| 1 | A link, a junction, a hard link, a folder where a file should be, or a path it cannot read, at either file or one of its folders | **A true stop, as today:** nothing is fetched, written, repaired or deleted; the message says what was found |
| 2 | A results file and ledger that pass today's whole verification together | **The ordinary update, unchanged** (section 3) |
| 3 | A **credible** results file, and a ledger that is missing, cut short, not a ledger, or names other bytes | **A repair, with the held file compared** (section 4) |
| 4 | No results file, or one that is not credible; and a **trace** of the game | **A repair, with nothing held to compare first** (section 4) |
| 5 | No results file, no ledger, and no trace | **The first fill, unchanged**; it says "first fill" |

- **Credible:** a results file that is by itself a valid series from the game's first draw, by the updater's own
  existing checks of every draw and of the series. A file that fails them is treated as missing; it is never
  compared with, and it is never a reason to pass the conflict STOP.
- **A trace** (looked for by existence only, as today): an earlier accepted results file kept by the updater; a
  ledger; a results file that is present but not credible; any file of the game's research or of its reports
  (REQ-05). Not a trace: a download
  (one is written before anything is accepted, so a failed first fill leaves one); a half-written results file
  (`.part-`), which shows only that a write was interrupted. An interrupted first fill is therefore a first fill
  again.
- Rows 3 and 4 replace today's refusal ("the updater does not rebuild a lost history") and today's failed check
  ("one of the two without the other").

## 3. The ordinary update (row 2): unchanged

From the earlier of the usual start (the current month and the months before it that were asked for: five, unless
`--months-back` says otherwise) and the last accepted draw's date;
the download kept; the three checks of coverage; every fetched draw the tree holds must equal the tree's: a
difference **STOPS** that game (section 5) and replaces nothing; new draws must follow on; then one ledger line,
`NO_CHANGE` or `UPDATE`, read back and checked. Then the tidying of section 6.

## 4. A repair (rows 3 and 4)

1. **The whole history is fetched,** from the game's first date to today, in as many searches as that takes; the
   download is kept before anything is decided; today's checks of what was fetched (numbers running upward by one,
   beginning at the game's first draw, reaching the newest draw due, every draw and the series valid). A failure
   here changes nothing.
2. **Row 3: every held draw is compared.** Each draw of the held file must be among those fetched and equal to it.
   **A missing or differing held draw STOPS** (section 5): nothing is replaced. If all agree, the held history is
   accepted with any newer draws fetched.
3. **The results file is put in place.** Row 3 with nothing new: the held file already is the history and is left
   as it is. Row 3 with new draws: the held file is first kept among the earlier accepted files (as an ordinary
   update keeps it), then replaced; it is kept on a truthful basis, which is that every draw of it has just been
   verified against the official history fetched now, not that an earlier run is known to have accepted it. Row 4:
   written new; a file that was not credible is replaced and not kept. A held credible file is never written over
   while any draw of it disagrees.
4. **The ledger line, action `REPAIR`.** A ledger is continued, with one appended line, only if its header is
   right and its last line is a sound line by the structural part of the shared check (`accepted_last_line`: a whole
   line, the right number of fields, plain whole numbers, a version of at least 1, a SHA-256 in form), whatever
   results bytes that line names. Earlier lines are not examined: there is no audit or salvage of older history.
   A ledger that is missing is created; one that cannot be continued is
   replaced; either way with a header and this one line, as version 1. The line's note says what was found (in plain
   words), what was compared with, and, if the old ledger was replaced, that its earlier lines are not kept. No
   earlier line is rewritten or made up.
5. **The pair is read back and verified,** as for any update.
6. **The tidying** of section 6; then **the warning** of section 5.

- **Nothing is made again because of the repair, and nothing is noted for later** (RAT-162). The updater does not
  touch any calculation or report. The research job, at its next run or later in the same job, checks its stored
  work against the accepted results as it does at every run (S3): unchanged draws leave sound work as it is.
- **The ledger's version number is a count of accepted lines, not science.** No stored forecast, score or report is
  judged by it, and its starting again at 1 changes nothing by itself. After a repair the research job writes its
  record anew, as after any update, and the reports go by their own test of what they were made from (S4).
- **The first fill (row 5)** is unchanged: the whole history, ledger action `INIT`, said as "first fill", never as a
  repair. A seed copied by hand into a fresh tree (REQ-23) is an accepted pair, so its first run is row 2, an
  ordinary catch-up.

## 5. What it says

- **A conflict (sections 3 and 4.2):** STOP, naming the game and each differing or missing draw (held value and
  fetched value), and saying plainly: this is not proof that the official results changed; nothing was replaced;
  the download is kept as evidence; your choices are to wait and run again, or, if you decide the website is right,
  to delete or move away the results file (the next run fetches the whole history), or, for a PROD whose official
  results really changed, to start a fresh tree. The run is not clean. A conflict never erases or replaces what is
  held: a game whose pair is accepted keeps it, and is still worked from it (section 7).
- **A repair (warning W1),** said at once and again at the end of the run: the game; what was found, in plain words;
  that the whole history was fetched again and accepted, with the ledger's new version; what it was compared with:
  - row 3: the held file itself, said as what it is: a results file found without a sound ledger, every draw of
    which agreed with the official history fetched now (how many agreed; which draws are new). It is not said to
    have been accepted by an earlier run;
  - row 4: the newest credible earlier accepted results file kept, by name, over the draws it holds: which draws
    differ, or that none of the compared draws differs; which draws could not be compared (those after that file's
    last draw); or that no earlier accepted file was left to compare with;
  - never a download, and never "nothing changed";
  - and that the research job checks its stored work against the accepted results at its next run.
- **A first fill:** "first fill", the draws fetched; no warning.
- **The START and END lines carry the local time;** the END line says, for each game: updated; nothing new; first
  fill; repaired; or stopped, with the kind of reason.

## 6. What it keeps, and what it tidies

Only in its own folders (`source_data\backups`, `source_data\grabs`) and its own leftovers, only files whose names
are its own for that game and which are ordinary files, and only while it holds the tree's lock. Anything else there
is never touched; a backup ZIP is never opened, counted or removed.

| Kind | Kept | Removed |
|---|---|---|
| Earlier accepted results files (the file as it was before an update or a repair replaced it) | the newest five of the game | older ones, when a line of that game is accepted |
| Downloads | the newest one of the game, whether accepted, unaccepted or disputed | every older one of the game, as soon as a newer one is written |
| A half-written results file (`.part-`) of the game | none | when a line of that game is accepted; said as information |

- **Five** is the one constant REQ-07 left to the design.
- A ledger line keeps the name and SHA-256 of the download it accepted, as today, though that file may later be
  removed.
- A file that cannot be removed (open in another program) is left, said as information, and tried again next time;
  it never fails a run.
- The kept earlier files are those saved before an update that added draws, so the newest of them lacks the draws of
  the latest update; that is the comparison limit section 5 states (accepted).

## 7. Exit codes and scope: unchanged

0 done, nothing new, a first fill or a repair; 1 a check failed or the files disagree (a conflict included); 2 a
website STOP; 3 refused. Within a job the updater runs game by game, as today: a conflict or a repair in one game does
not prevent the other's update; a website STOP ends fetching for both games in that job, and the accepted data is
still worked under today's rules, the run not clean.

## 8. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S3 the research job | after a repair it finds an ordinary accepted pair; it reads the results after the updater has run for a game; while a game's pair is not accepted, the job's reader refuses that game exactly as today and the job does not work it; nothing is owed by the updater to the job |
| S7 the receiver, and the manual | a seed copied by hand is an accepted pair; a copy never brings the updater's kept files or downloads |
| S8 messages and tests | the messages of section 5; tests on invented pages: each row of section 2; a conflict in row 3 and in an ordinary update; both kinds of comparison, including none possible; the ledger continued and replaced; the tidying; the other game untouched |

## 9. Checked against the prior decisions

- Proposals 2 and 3, entry 906, REQ-05 as amended by RAT-162: section 4; one game; one fetch path; nothing remade
  for the repair itself.
- Proposal 8, entry 910, REQ-06 as amended: sections 2 to 5; the STOP depends on the credible results file alone; a
  file that is not credible is treated as missing; deleting the file is the owner's way to accept the website; the
  warning's comparison rules; the fresh-PROD remedy named, nothing disposed of automatically.
- Proposal 16, REQ-07 and REQ-33 as amended: section 6; nothing of the owner's touched; no pile of damaged files; no
  ledger line made up; leftovers cleared under the lock.
- Proposal 21, REQ-32: the times on START and END.
- REQ-04, REQ-28, SF-C01: the true stops and the cross-game website STOP unchanged; no retry; no other source.
- SF-C02: the whole fetch from the first draw; the conflict checks with or without a ledger; a held history that
  agrees is accepted; a first fill only with no trace, and a `.part-` file alone is no trace; the comparison names
  its basis and its limit; the last-line check unchanged; a truthful repair line.
- RAT-162: no note, no deletion of calculations by the updater, no forced remake, no interruption engineering: an
  interrupted run is simply run again.

## 10. Points for the final cross-check

- **P3.** A ledger that cannot be continued is replaced, and its earlier lines go with it (version history, not
  science; already an accepted risk under REQ-33). The `REPAIR` line says so.
- **P4.** Whether the newest-download rule should spare the download of the last accepted line, so that it is never
  removed by a later failed fetch: not needed (the ledger records its name and SHA-256), and RAT-162 chose the
  simple rule.

END.
