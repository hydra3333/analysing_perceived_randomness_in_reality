# E_68 study record (add-only)

The study's record, as section 10 of its specification provides. Add-only: entries are added at the end and never
changed or removed. Written by the Claude web chat; read by the reviewer; the owner commits or pastes a run's
small TXT report. The CSV and any set are never committed. Nothing here is a finding until an entry below says so.

## Opening (19 December 2026, before any run of the study)

- **Study ID:** `E68_RING_TOTAL_PHASE_STUDY_V1`.
- **Specification:** `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md`, ratified by the project owner,
  RAT-127 (decision log entry 610, 2 December 2026), in commit `f8132462308ca01deea755a1fb3119fbcd4f9d03`;
  SHA-256 `4257a95f0b08e0ab9854684acaf914e44c88a58d9990f6cd4fecf4a4d59269b3`. Its candidate was
  `exchange/Claude_E68_Study_Specification_v0_2_20261202.md` (`c5f1588`), with the reviewer's FINAL PASS
  (stage 6, turn 63, `0b010b6`).
- **Frozen table:** the 512 cosine values of section 2.3, SHA-256
  `8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0`.
- **The forward test's first draws (declared at ratification, section 15, Q1; kept by the owner, entry 1287):**
  Powerball 1594, Oz Lotto 1712. All three wealths start again at 1 there. Before them, the past reading is
  exploratory and indicative only.
- **The bands (section 4.4), from the mixture's peak, each game on its own:** under 10 bits, did not reach the
  noting band; 10 bits to under 20, worth noting, not a finding; 20 bits or more, strong evidence against the fair
  law by this declared test, put to the owner. The past reading's bands are exploratory only.
- **The build:** in DEV, `a_p_r_i_r_DEV/studies/E_068/` and `a_p_r_i_r_DEV/tests/test_research_study_E_068.py`;
  commit `3f5626c` (decision log entry 1289), corrected after the reviewer's CONDITIONAL PASS (E68B-C01 to C04,
  `exchange/ChatGPT_E68_Study_Build_Code_Review_20261218.md`) at decision log entry 1290. Build evidence (invented
  draws only): `exchange/CLAUDE_WEB_TOOLS/e68_build/`. Every report records the SHA-256 of the study's four files.
- **Status at this opening:** no run of the study has been made. A run in DEV needs the owner's separate GO after
  the reviewer's recheck.

## Runs

(None yet.)

### Run 1 (the owner, DEV, 19 December 2026, 22:49), and run 2 after a data copy into DEV (23:09)

Run 1 read DEV's data as it then stood: Powerball DONE to draw 1595, Oz Lotto DONE to draw 1713. DEV's Powerball
data was one draw behind PROD's, so the owner copied PROD's data into DEV (owner helper 4, decision log entry
1295) and ran the study again. Run 2: **Powerball DONE to draw 1596** (a new report beside the one to 1595; the
continuity guard passed against it); **Oz Lotto REFUSED**: "E68_STUDY_OZLOTTO_to_1713.txt exists with other
bytes; it is kept and nothing is written". That refusal is the specified behaviour (section 5) and harmless:

- The copy gave DEV PROD's Oz Lotto results file: the same draws, 1474 to 1713, but another file (another
  SHA-256 and ledger version). The TXT records the results file read, so this run's TXT differs; its CSV did not
  (the program checks the CSV first and named only the TXT), so the science of the two runs is identical.
- Run 1's Oz Lotto report to 1713 stands as the record. The next Oz Lotto draw on file gives a report to 1714,
  checked for continuity against it; no action is needed.

The two reports assessed (the owner's attached TXTs; identity lines as the build's, specification commit
`f8132462`, the four study files' SHA-256 as in decision log entry 1290):

| Game | Reading | Draws scored | Mixture final | Mixture peak (first reached) | Crests 1, 2, 3 final | Band |
|---|---|---|---|---|---|---|
| Powerball | PAST (exploratory) | 1248 to 1593 (346) | -12.684 bits | 0.372 (draw 1252) | -11.510, -13.353, -15.801 | Exploratory: did not reach the noting band |
| Powerball | FORWARD (from 1594) | 1594 to 1596 (3) | -0.105 bits | 0.000 (the start) | -0.175, 0.200, -0.406 | Did not reach the noting band |
| Oz Lotto | PAST (exploratory) | 1578 to 1711 (134) | -4.472 bits | 0.617 (draw 1614) | -4.351, -3.539, -12.663 | Exploratory: did not reach the noting band |
| Oz Lotto | FORWARD (from 1712) | 1712 to 1713 (2) | 0.061 bits | 0.061 (draw 1713) | 0.304, -0.094, -0.064 | Did not reach the noting band |

Reports: `E68_STUDY_POWERBALL_to_1596.txt` (CSV SHA-256 `b743d932...bd76683b`, results file `9af3823b...836fe39a`,
ledger version 4); `E68_STUDY_OZLOTTO_to_1713.txt` (CSV SHA-256 `23a06618...019d6c8`, results file
`7130e301...01f9b8389`, ledger version 10). The CSVs are not committed.

**Assessment (Claude, by the bands of section 4.4).** Neither game reached the noting band in either reading.
In the past readings the mixture never rose above 0.62 bits in either game and ended well below its start
(Powerball -12.7 bits over 346 draws, Oz Lotto -4.5 over 134, about -0.035 bits a draw in each): the bets lost,
as bets on a wave that is not there are expected to lose under fair draws. A negative reading is the bets' loss,
not evidence of fairness, and the past reading is exploratory in any case. The forward test has 3 and 2 draws:
it says nothing yet and goes on; its bound holds whenever it is read (under fair draws, at most 1 in 1,024 for one
game ever to reach 10 bits). **Finding: no evidence of a collective two-wave rhythm of the total place on the ring,
in either game: the expected null.** The laws fixed for the next draws (Powerball 1597, Oz Lotto 1714) are in the
reports, unscored. The forward test grows as the owner reruns the study after new draws; no rerun is scheduled.
