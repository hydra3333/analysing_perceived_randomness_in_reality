# The E_68 study: the collective two-wave law on the ring of the numbers

The study of `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (ratified, RAT-127, decision log entry
610), run in every tree by its operational amendment **RAT-188** (decision log entry 1304;
`exchange/E68_In_PROD_Joint_Recommendation_20261220.md`), with **RAT-190** (decision log entry 1319;
`doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md`) for a report whose results file has changed only in
its version or its bytes. Study ID `E68_RING_TOTAL_PHASE_STUDY_V1`.

It is a **study, not a method**: it makes no forecast record, no score, no ranking report and no installable flag of
its own. It lies in the reporting part (`src\reporting\studies\E_068\`), so it travels in every release with that
part and is checked in QA and PROD with it.

## What it asks

Each draw's seven main numbers have a **total place** on the ring of the barrel's numbers: the sum of their ring
positions (number minus the lowest number), counted round the ring. The study asks whether the total place moves
round the ring in a steady rhythm from draw to draw. At every draw it fits, from the earlier draws only, a wave of
one, two or three crests round the ring (three bets), and lets each bet stake on the next total place. Under fair
draws each bet's expected wealth stays where it was (its factor's mean, given the earlier draws, is exactly 1),
while its expected evidence in bits falls or stays level at every draw; a particular fair run need not fall
steadily. The evidence is the fixed equal mixture of the three bets' wealths, in bits.

## How it runs

**By itself, after every clean ordinary research job, in every tree, while its line in `Run_Studies.bat` is
switched on.** `Run_Research.bat` calls the tree's `Run_Studies.bat` after a job that ended with 0 (not after a help
request or a job that did not end cleanly), and `Run_Studies.bat` calls this study's `Run_Study_E68.bat`. The job an
install or a copy runs, and `Run_Reports.bat`, do not run it; the next ordinary research job does. **Or at any
time:** `Run_Studies.bat` in the tree's root. Nobody needs to run `Run_Study_E68.bat` itself.

It uses the tree's own Python (`.venv`, `-I -B`); nothing is installed. It takes the tree's ordinary lock
(`records\TREE.lock`) for the whole run, so it never runs beside a research job, a copy, a restore or another study
run, and refuses if the lock is held. In a QA or a PROD it first checks the tree's installed software against its
record (the check every command makes), before it computes anything. It takes about a minute: it works out every
target's three laws twice, by two independent routes, which must agree before the target's draw is read.

**Which reading counts:** the 3900X PROD's is the project's; the i5's PROD is a cross-check at equal histories; QA's
and DEV's are rehearsal and development. Four trees are not four independent tests.

## What it reads and writes

It reads each game's accepted results (this tree's own; both games, whichever game the research job before it
worked; it fetches nothing) once, through the engine's own reader, and for each target only the draws before it
(the engine's permitted view), then that target's own draw once its laws are fixed. No date is used: the
draw number is the only time axis.

It writes only under `results\studies\E_068\` of its own tree (never copied between trees):

- `E68_STUDY_<GAME>_to_<last draw>.csv`: one line a target, from the game's 105th draw to the draw after the last on
  file: the draw; the reading (`PAST`, `FORWARD`, or `NEXT` for the unscored draw after the last on file); the
  number of earlier draws; each crest's law (`step`, `zc`, `zs`, `floor`, `capped`); each crest's factor as an
  exact fraction (empty on `NEXT`); each crest's bits, the mixture's bits and the mixture's peak so far.
- `E68_STUDY_<GAME>_to_<last draw>.txt`: the study's identity (study ID; the specification, its ratification
  commit `f8132462` and its SHA-256; its operational amendments RAT-188 and RAT-190; the frozen table's SHA-256 and
  those of the two files that carry the science, `collective_law_v1.py` and `study_e68.py`), the results file read,
  the CSV's SHA-256, the two readings' summaries with their bands, and the laws fixed for the draw after the last on
  file.
- `E68_STUDY_LOG.txt`: one line for every run that got as far as starting the games' work: the time of day, the
  games asked for, each game's last draw and its status (`DONE`, `LEFT AS IS`, `REFUSED` with the reason,
  `CONTINUITY UNCERTAIN`). A refusal before that, even one made while the lock is held (a QA's or a PROD's installed
  software not as recorded, or an output folder or the log's name not safe), is told on the console only.

**On the console**, after its run, a few plain lines for each game: the forward test first, then the exploratory
past reading, for example `E_68 POWERBALL through 1596. Forward test, 3 draws: now -0.105 bits, peak 0.000 bits:
the 10-bit threshold has not been reached.`

Reports for different last draws are kept side by side and never replaced. A run with the same code and the same
accepted results, their ledger version included, makes the same CSV and TXT, byte for byte; if both already exist it
leaves them (`LEFT AS IS`).

**The same draw range from another version of the results file (RAT-190).** An update that finds no new draw still adds
a line to the game's ledger, so its version goes up by one, and the report the study would then make for the same last
draw differs from the one on disk only in the version in the TXT's `Results file ledger version and draws`. A copy of
the data between trees may change the results file's bytes, and so the TXT's `Results file SHA-256`, and may change the
version (one or both); if it changes the E_68 CSV too, the study refuses as before. When the CSV on disk is this run's
byte for byte and the TXT differs only in those two values (each at its place and in its form: 64 lower-case hexadecimal
digits, and a whole number from 1 without a leading zero; the draw range and every other byte the same), the study
leaves both as they are, after the continuity guard below has passed, and says `LEFT AS IS` with what it found, for
example `stored ledger version 4, read version 5, results SHA-256 the same, same draw range and identical E_68 CSV,
original TXT retained`. That shows the same E_68 output for the same draw range, not the same draws (two different sets
of numbers can have the same total place); the TXT kept describes the results file it was made from.

## How to read it

- **The past reading** (draws from the 105th to the draw before the forward test's first): exploratory and
  indicative only. The study was designed after these draws existed, so no error bound is claimed for it.
- **The forward test** (from Powerball draw 1594 and Oz Lotto draw 1712, fixed at ratification; the wealths start
  again at 1 there): its bound holds. Under fair draws, the chance that one game's mixture ever reaches 2^b is at
  most 2^-b. `EMPTY` while no forward draw is on file.
- **Each game on its own**; the games are never pooled. With two games, the chance under fair draws that either
  forward trajectory ever reaches 2^b is at most twice 2^-b (2 in 1,024 for 10 bits, 2 in 1,048,576 for 20).
- **The bands**, from the mixture's peak:

| Peak | The forward test says | The past reading says |
|---|---|---|
| Under 10 bits | Did not reach the noting band. | Exploratory: did not reach the noting band. |
| 10 bits, under 20 | Worth noting; not a finding (1 in 1,024 for one game). The test goes on. | Exploratory: reached the 10-bit band; warrants attention only. |
| 20 bits or more | Strong evidence against the fair law by this declared test (1 in 1,048,576 for one game), put to the owner. | Exploratory: reached the 20-bit band; warrants attention only; the forward test decides. |

Neither reading is a probability that draws are fair, a p-value of the wave model or proof of a wave. A negative
reading is the bets' loss, not evidence of fairness. The three crests' own figures are description only. The study
never names a ticket.

- **NEXT** is the next draw not on file, which need not be a draw not yet drawn. It is a genuine
  before-the-draw forecast only when the owner establishes that it was made before that draw.

## Exit codes and refusals

**What the owner sees:** `Run_Studies.bat` ends with 0 if every study switched on ended cleanly, or 1 if any did
not (with a WARNING line naming the study); `Run_Research.bat` always ends with the research job's own exit code,
whatever the studies did. The codes below are E_68's own, which `Run_Studies.bat` reads; nobody needs to act on them
directly.

- **0**: every game asked for was `DONE` or `LEFT AS IS`.
- **2**: refused before any game's work: a wrong word on the command line, the tree's settings refused, its lock
  is held, a QA's or a PROD's installed software not as recorded, or one of the output folders (`results`,
  `results\studies`, `results\studies\E_068`) or the log's name is a link or not ordinary. These are told on the
  console only: there is no safe log yet, so no log line is written, and nothing is written but the lock while it
  was held.
- **3**: a game was `REFUSED` or its continuity is uncertain. That game has no new report; the log line (the safe
  log exists by then) gives the reason and the game's last draw once its results were read (`-` if they could
  not be read). A game is refused when: its results could not be read; it has fewer than 105 draws; the two
  routes' counts, laws or factors differed; the frozen table is damaged; one of the four study files is missing;
  one of its report names (a planned one or an earlier one) is a link or not an ordinary file (never followed);
  a report of that name exists with other bytes (but for a TXT left under RAT-190, above); a `.writing` file is
  left from an earlier fault.

A STOP is a STOP: nothing is retried or worked round.

## CONTINUITY UNCERTAIN, and what the owner does

Before it writes, the study compares this run with the game's latest earlier report that a successful run made
(its TXT and CSV both present, the CSV matching the digest the TXT records; one that does not is noted and not
counted). The study's identity (the specification, its commit and amendment, the table, and the SHA-256 of the two
files that carry the science) must be this run's; its TXT's last draw must be the one its name gives; its CSV must
have exactly the form the study writes (ASCII, every line ending CRLF, the header, one whole line for every draw from
the game's first target to its last draw + 1, the last alone its `NEXT` line); every scored line must equal this
run's line for the same draw byte for byte, and its `NEXT` line's law part this run's; and the results must not now
end before it. Otherwise the study writes no report for that game and says `CONTINUITY UNCERTAIN`.

- **Results that now end earlier** (for example after a restore): bring the tree's data up to date again, then run
  again.
- **A changed scientific file** (`collective_law_v1.py` or `study_e68.py`, even a message in it): the old evidence
  path is not silently certified. If the change is not scientific, the owner reviews that the scientific part is
  identical (the two routes, the constants, the readings and the CSV's lines), then moves the game's earlier reports
  out of `results\studies\E_068\` into a folder of his choosing (kept, not deleted), in each tree, and the study
  runs again: it then has no earlier report to compare with and starts the record afresh from the same draws, which
  must give the same lines. A change to the science itself is made as a new study (a new ID, folder and line in
  `Run_Studies.bat`), with its own forward accounting; V1's record is kept. **A change to this README or to
  `Run_Study_E68.bat` alone changes nothing of the identity** (RAT-188 item 9), though all four files must be present.
- **Lines that differ** with nothing changed: a fault, for Claude to find. Nothing is overwritten.

## The record

`exchange/E68_STUDY/E68_Study_Record.md` (add-only): the owner may commit a run's small TXT report, or paste its
summary, and Claude writes the findings assessment by the bands, read by the reviewer. The CSV is never committed.

## The files

| File | What it is |
|---|---|
| `collective_law_v1.py` | the pure law and evidence module: both routes, its own frozen constants; reads no file (identity) |
| `study_e68.py` | the walk-forward program (identity) |
| `Run_Study_E68.bat` | its small launcher, called only by the tree's `Run_Studies.bat` |
| `README_E68_STUDY.md` | this file |
| `tests\test_research_study_E_068.py` (in DEV's `tests\`) | its tests |
