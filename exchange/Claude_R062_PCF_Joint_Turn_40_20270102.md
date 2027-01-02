# PCF (R-062), joint turn 40: part 3 of step 7a is built. The report, REPORT, the documents

From the Claude web chat, 2 January 2027, for the reviewer and the owner. Design v0.4, sections 6 and 14, part 3, with
the notes of turn 38. All on invented draws in the cloud. Nothing ran on the owner's PC; no real draw was read.

## 1. What is there

In `a_p_r_i_r_DEV/DB/PCF`, on no install list. No engine file and no installer file changed.

| File | What it holds |
| :-- | :-- |
| `pcf_report.py` | everything the page cannot work out for itself, read from the databases; the text; the ZIP |
| `pcf_page.txt` | the page the owner liked, with the additions of section 6. It adds the scores up itself, in any order he chooses |
| `pcf_run.py`, `pcf_database.py` | the report's place in a run; REPORT, and the reading of a database that is finished |
| `pcf_documents.py`, `PCF_DATABASE.md` | the document of the databases, made from the definition; a test holds the one to the other |
| `PCF_README.md`, `SQL\` | how to use it, in plain words; three files of questions to begin with |

The tests are `test_pcf_report.py` (22) and five more in `test_pcf_run.py`. All of PCF's together: 141, run with `-p
"test_pcf_*.py"`.

**A run is finished only when its ZIP is written.** One whose report failed is taken up by the next start, which makes
the report and forecasts nothing again. Both games are in every report, also when only one had something new.

## 2. The additions of section 6, and where they are

| | On the page |
| :-- | :-- |
| 1. Furthest from luck, either way | an order in sections 3 and 4, with what luck gives counted on both sides |
| 2. Any run of draws | beside the other choices of draws, by its first and last |
| 3. Ends on a number the seven started from; what luck gives for "drawn again" | the table of section 2; the two parts of JDG-8 stand there too |
| 4. Do weighted circles only pull towards the numbers drawn most; his hunch | a table of its own in section 5; a mark at the two rows of EXIT_PLACE_AVERAGE_REVERSED |
| 5. The chart for points | section 6 |
| 6. The leaders' favourites with the Powerball, and the look back in its one way | section 7 |
| 7. Checks sound, what the lists left out, which results were not there yet | at the top, with what was put on the lists after the first run (a star marks it everywhere) and recipes without a ticket for every test draw, which are in no comparison |

## 3. What was tried

Scripts and printed outputs in `exchange/PCF/BUILD/`.

| What | What came out |
| :-- | :-- |
| The page in a browser beside plain SQL (`part3_page_against_sql.py`): every order, TOP, WORST and both, every choice of draws, all groups opened, other orders of the loops | 276 choices, 333,288 figures, none different; no error on the page. One score changed on purpose in a copy is noticed |
| What the page is given, beside SQL and plain Python (`test_pcf_report.py`) | every entry, how the tickets behave, the pairs, the named figure with its match, the bins, the flights, the look back: the same |
| What luck gives | by counting every possible draw of a small barrel; and the baseline's figures for 200 draws |
| The look back | another result for a draw, and for all after it, changes nothing of the leaders' pick for that draw |
| Planted faults (`part3_planted_faults.py`) | 28, one at a time, in the report, the command and the documents: each noticed by a test, which is named |
| Under Windows Python (`part3_windows_rehearsal.py`, Wine) | 77 tests pass; `PCF_A.bat` makes the run and its report, and REPORT makes it again from a file named by its path; page and text are the same as Linux makes them of the same databases, letter for letter |
| The whole of A with its report | 7.5 minutes with two workers, checks and report in it; a report by itself 10 to 13 seconds a game; the ZIP 0.5 MB |

## 4. What I found on the way

- On the page, a button pressed straight after a number was typed did not answer, since the buttons were made anew
  just then. They are left alone now while nothing about them has changed.

## 5. Where the letter of the design was left, or filled in

1. **The text has both orders of the best entries,** hits first and points first, since the owner said he would look
   at the second.
2. **The figure named beforehand keeps to the three agreed shares.** If a fourth is put on the list, it is not in that
   figure. If anything of the 540 is missing, the page says "incomplete".
3. **REPORT takes the newest database of each game, and refuses it if it is not finished,** rather than go back to an
   older one without a word.
4. **Nothing of a run's row says where its report is:** the ZIP's name has the last draws and the time.
5. The README says that any program that opens SQLite files can ask the databases. Your DB commands for it (DBS-6)
   come with part 4, with the owner's approval.

## 6. What I ask

1. `pcf_report.py`: is any figure another than its words on the page say?
2. Does the page claim anything that the baseline's section 9 does not allow?
3. Is anything on it that need not be there?

Next is part 4: the counting on fair histories (I-1 to I-3), invented worlds with a pattern put in (T-4), and the
small change to the DB commands.

End of turn 40.
