# The one integrated design, section S2: the results updater (v0.1)

10 December 2026, 19:55. Written by the Claude web chat on Fable 5.2 (High). The second of ten sections.
**It works inside the agreed frame** (`exchange/Claude_Integrated_Design_Skeleton_v0_3_20261210.md`, M11, M2, M5,
R2, R3) and the baseline v1.1, and changes neither. It follows section S1. It is not approved alone. No code is
written and nothing is authorised on any PC.

## 0. What this section settles, uses and assumes

- **Settles:** what the updater does in each state of a game's results file and ledger; the repair, step by step,
  and what holds at each interruption; what it compares and says; what it keeps and tidies.
- **Uses, unchanged:** the one official source and every manner of fetching (one host, a real browser, the pause,
  a block or challenge is a STOP, no other source, no retry); every check of a page, a draw, a date and a series;
  the three checks of coverage; the shared test of acceptance (`research.reader.accepted_last_line`); the
  create-only and write-beside-then-rename writes; the ordinary update, line for line.
- **Assumes of other sections:** S1's operation "arm a game's remake" (one whole write of the note, safe to
  repeat) and its start order, already passed when the updater runs; S3 that the job reads the note again after
  the updater has run for a game, does not work a game whose pair is not accepted, and does the remake; S4 the
  reports half of the remake; S9 the wording of every message and the END line with its time.
- **Requirements served:** REQ-05, REQ-06, REQ-07, REQ-09 (its part), REQ-23 (the first fill), REQ-28, REQ-33.
- **The updater never contacts anything but the one official source, and is run only by the owner** (by its
  launcher or by a research job he starts). Nothing here changes that.

## 1. The state of a game, read before anything is fetched

Read in this order; the first that fits decides. "The pair" is the results file and its ledger.

| # | What the tree holds for the game | State | What the updater does |
|---|---|---|---|
| 1 | A link, a junction, a hard link, a folder where a file must be, or a path that cannot be read, at either file or at one of the updater's folders | **TRUE STOP** (as today) | nothing is fetched, written, repaired or deleted; the message says what was found |
| 2 | Both files, and the pair passes today's whole verification (the ledger's last whole line names the results file's bytes; the file is a valid series from the game's first draw) | **ACCEPTED** | the ordinary update, exactly as today (section 2) |
| 3 | A results file that is **credible** (an ordinary file that is by itself a valid series from the game's first draw), and a ledger that is missing, cut short, not a ledger, or whose last line names other bytes | **REPAIR, FILE HELD** | section 3, with every held draw compared |
| 4 | No results file, or one that is not credible; and **a trace** of the game (a ledger; a kept earlier accepted results file; any file of the game's research) | **REPAIR, NO FILE** | section 3, with the comparison of section 4 |
| 5 | No results file and no ledger, and no trace | **EMPTY** | the first fill, exactly as today; it says "first fill" |

- **A trace** is looked for by existence only, as today, with two changes. A results file that is present but
  not credible is itself a trace. A results file left half-written by an interrupted write (a `.part-` file) is
  no longer a trace by itself. It shows that a write was interrupted, not
  that a history was ever accepted; an interrupted first fill is therefore a first fill again. A download was
  never a trace and still is not.
- **Credible** is judged on the file alone, by the updater's own existing checks of every draw and of the series.
  A file that fails them is treated as missing (REQ-06): it is not evidence, and it is never compared with.
- Rows 3 and 4 replace today's refusal ("the updater does not rebuild a lost history") and today's failed check
  ("one is there without the other"). Row 1 is today's, word for word in what it protects.
- The state is read for one game at a time. The other game is not looked at and not touched (REQ-05).

## 2. The ordinary update (state ACCEPTED): unchanged

Fetch from the earlier of the usual start (the current month and the five before) and the last accepted draw's
date; keep the download; the three checks of coverage; every fetched draw the tree holds must equal the tree's
(a difference changes nothing and stops that game's update, naming the game and the draws: REQ-06); new draws
must follow on; then one ledger line (`NO_CHANGE` or `UPDATE`), read back and checked. Two additions only:

- **Nothing here arms a remake.** An ordinary update, a run that found nothing new, and the clearing of a leftover
  are not repairs.
- **After an accepted line, the tidying of section 5** (this game's files only).

## 3. A repair (states 3 and 4), step by step

One fetch path serves the first fill and every repair: the whole history, from the game's first date to today,
in as many searches as that takes, with today's pause between pages.

| Step | What is done | If it stops here |
|---|---|---|
| R1 | The whole history is fetched. A blocked or unreadable page is a STOP, as today. | Nothing has changed. The game stays as it was found; the next ordinary run tries again. Nothing is retried by itself, and no other source is used. |
| R2 | What was fetched is kept as a download, before anything is decided (as today). | The same. |
| R3 | Today's checks of what was fetched: draw numbers run upward by one; it begins at the game's first draw; it reaches the newest draw due; every draw and the whole series are valid. | The same; the download is kept (section 5). |
| R4 | **State 3 only: every held draw is compared.** Each draw of the held file must be among those fetched and equal to it. Draws fetched beyond the held file's last are new. | **A missing or differing held draw STOPS:** nothing is replaced; the message names the game and the draws (REQ-06). The owner decides; if the website is right he deletes or moves away the results file, and the next run is state 4. |
| R5 | **The remake is armed** in the tree's note for this game, both parts (S1). | The pair is still not accepted, so the next run repairs again from R1 and arms again (harmless). A job run without fetching cannot read this game's results, does not work the game, and clears nothing (S3). |
| R6 | **The results file is put in place.** State 3 with nothing new: the held file already is the history; it is left as it is. State 3 with new draws: the held file is first kept as an earlier accepted file (as an ordinary update keeps it), then replaced by write-beside-then-rename. State 4: a missing file is written create-only; one that is not credible is replaced by write-beside-then-rename and is not kept. | The file is credible and the ledger does not name it: state 3 at the next run, which compares it with a fresh fetch (it will agree), arms again and goes on to R7. |
| R7 | **The ledger line**, action `REPAIR`. A ledger that is whole (a valid header, every line ending properly) is continued: the next version number, one appended line. A ledger that is missing is created, and one that cannot be continued is replaced, with a header and this one line as version 1. The line's note says which state was found and what the history was compared with. No earlier line is rewritten or invented. | A ledger line cut short by the stop is exactly state 3 again. |
| R8 | The pair is read back and verified as any accepted pair is. | A failure here is today's failed check after a write: the files are left as they are, and the message says so. |
| R9 | The tidying of section 5; then the warning (section 4). | The repair is accepted and the remake is armed; only tidying or words are missing. The research job says what is owed. |

- **The order R5 before R6 and R7 is rule R2 of the frame:** the debt is written before the thing that creates
  it. The note never says that a repair was accepted; the `REPAIR` line of the ledger is the evidence of that.
- **Every repair arms the remake,** the one in state 3 included, even when every held draw agreed and nothing was
  new (as ratified, REQ-05; confirmed by both AIs for the case of an update cut off between the results file and
  its ledger line). It is rare, and it costs time only.
- **The first fill (state 5) arms nothing:** there is nothing to make again. Its ledger line stays `INIT`.
- **What the research job then finds** is an ordinary accepted pair. Nothing else of the engine or the reader
  changes: the shared test of acceptance reads the ledger's columns and its last line, not the action word.

## 4. What a repair compares, and what it says (warning W1)

- **State 3** compares with the held results file itself (step R4). The warning says so, and says how many held
  draws agreed and which draws, if any, are new.
- **State 4** has no credible results file. It compares the fetched history, after it has been accepted, with
  **the newest kept earlier accepted results file that is credible** (section 5), draw by draw over the draws
  that file holds. A download is never compared with. The warning then says, always:
  - what it compared with, by file name; or that no earlier accepted results file was left to compare with;
  - which draws differ (by draw number), or that none of the draws compared differs;
  - which draws could not be compared (those newer than the kept file's last draw);
  - and never "nothing changed".
- In state 4 a difference found this way does **not** stop the repair: the owner's deleting of the results file
  is the agreed way of accepting the website (REQ-06), and an accidental deletion gets the same treatment and the
  same warning. Nothing but the warning tells the two apart, which is why it names the draws.
- **Every W1 also says** the game; what was found (the state, in plain words); that the whole history was fetched
  again from the official source and accepted, with the ledger's new version; and what is now owed: all of that
  game's calculations and reports will be made again, by this job if a job is running, otherwise by
  `Run_Research.bat`. It is said at once and again in the closing lines.
- **A limit, stated in the manual:** the kept earlier files are those the updater kept before each update that
  added draws (section 5), so the draws added by the most recent update are in none of them and are reported as
  "not compared". A wrong draw older than the months an ordinary update checks is found only by a repair.

## 5. What the updater keeps, and what it tidies

Per game, in the updater's two folders (`source_data\backups`, `source_data\grabs`), and only files whose names
are the updater's own for that game and which are ordinary files. Anything else there is never touched.

| Kind | Kept | Removed |
|---|---|---|
| **Earlier accepted results files** (the file as it was before an update or repair that replaced it) | the newest five of the game | older ones, when a line is accepted for that game |
| **The download of the accepted run** | the one the newest ledger line names | every older download of that game, when a line is accepted for that game |
| **Downloads of runs that did not end in acceptance** | the newest one; and, if it is a different file, the newest one that disagrees with the held results file on a draw (the evidence of an unresolved conflict) | any other unaccepted download of that game, at the end of a run that wrote a new one |
| **A results file left half-written** (`.part-`) | none | when a line is accepted for that game (it is said, as information) |

- **Five** is the number REQ-07 left to the design: enough to look back over several updates, small enough never
  to need the owner's housekeeping. It is one constant.
- Tidying happens only after acceptance (or, for unaccepted downloads, at the end of a run), under the tree's
  lock, when the game's accepted files have just been verified or left untouched. A file that cannot be removed
  (open in another program) is left, said once as information, and tried again next time; it never fails a run.
- A results file that is not credible stays where it is until a repair is accepted, and is then replaced, not
  kept: there is no archive of damaged files (REQ-07, REQ-33).
- Backup ZIPs are the owner's and are never opened, counted or removed by the updater.
- Whether a kept file counts as "credible" for section 4 is judged as in section 1, on the file alone.

## 6. Stops, exit codes and scope: unchanged, with the new cases placed

| Ending | Today's exit code | Includes, new |
|---|---|---|
| Done, or nothing new | 0 | a repair accepted (with W1); the job that ran it does not end clean until the remake is done (S3) |
| A check failed, or the files disagree | 1 | a held draw missing from, or differing from, what was fetched (R4); a failed read-back (R8) |
| STOP: the website | 2 | unchanged; ends fetching for both games in that job, as today; accepted data is still worked |
| Refused | 3 | unchanged (the last accepted draw dated after the PC's date; a bad option) |
| TRUE STOP of row 1 | 1 | unchanged |

- A fault in one game never touches the other game's files. Within a job the updater is run game by game, as
  today, so a repair or a conflict in one game does not prevent the other's update; only a website STOP does.
- The START and END lines both carry the local time (REQ-32). The END line says, per game, one of: updated,
  nothing new, first fill, repaired, stopped (with the reason's kind).

## 7. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S3 the research job | after a repair it finds an ordinary accepted pair, and `remake_owed` armed for that game; in states 3 and 4 before a repair, the reader refuses the game's results exactly as today, and the job leaves that game and its note alone |
| S4 the reports | nothing directly; the `reports` part was armed in step R5 |
| S8 the copy | a seed of results alone arrives as an accepted pair (state 2 at the next run); a copy never brings the updater's kept files or downloads |
| S9 messages | W1's content (section 4); the END line; the conflict message of R4 with the owner's choice spelled out |
| S10 tests | each row of section 1 on invented pages; each "if it stops here" of section 3; both kinds of comparison; the tidying, including a conflict download kept beside a newer one; the other game untouched throughout |

## 8. Points noted for the final cross-check

- **P4.** The earlier accepted files are kept before an update replaces the results file, as today, so the newest
  kept file lacks the draws of the latest update (section 4's stated limit). Keeping a copy at each acceptance
  instead would close that gap, at the cost of changing the reviewed order of an ordinary update. Left as today.
- **P5.** A ledger that cannot be continued is replaced, and its earlier lines are lost with it. They are history
  of versions, not science, and the `REPAIR` line's note says that the earlier ledger could not be continued.
- **P6.** S3 must read the note again after the updater has run for a game, since a repair arms it during the job.

END.
