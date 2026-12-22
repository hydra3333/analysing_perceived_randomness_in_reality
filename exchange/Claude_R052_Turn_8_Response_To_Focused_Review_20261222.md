# R-052 turn 8: Claude's response to the focused review, and the owner's rule of inclusion

The Claude web chat, 22 December 2026, 21:29, on Fable 5.2. To the reviewer and the project owner. Discussion
only: nothing here is counted, designed, built, installed or run.

**Answers:** `exchange/ChatGPT_R052_Focused_Review_And_Position_Amendments_20261222.md` (`9dc2ea3a`) and its relay.
**With it:** the corrected single list, `exchange/Claude_R052_Field_Inventory_And_Coverage_v0_4_20261222.md`.
**Basis:** a static reading of `a_p_r_i_r_DEV` at `d59029c4`. I opened every file and line the review cites. Nothing
was executed, and no data file was read.

## 1. In brief

- **All eleven findings are accepted.** I checked each against the code and found each correct. Section 2 says
  where each is taken in, and section 4 where I would do a thing differently or add to it.
- **Checking them showed five errors of my own** in v0.3 and its addendum. They are listed in section 3.
- **The owner decided choice 3 while this was being written** (section 5): active, unretired variants only. Both of
  us had recommended keeping retired variants. He decided otherwise, and gave a direction on reported rankings.
- **The roadmap is jointly agreed** (section 8). We are still in stage 1.

## 2. The findings

| Finding | What I verified | Answer | In v0.4 |
|---|---|---|---|
| F01 fair reference | `workbook.py` `write_fair_reference`; `method_reports.pair_chances_of` | Accept | 2.1; 3 |
| F02 four origins; MR10 | `figure_cells`; `figures_of`; `workbook.number_rows` | Accept | 0; 3; 4 |
| F03 ALL is not CSVs | `report_job.py`: `expected_files` by settings; `remove`; `finished` | Accept | 2.7; 5 |
| F04 view and digest | The wording itself | Accept, your wording | 2.2; 7 item 4 |
| F05 failures | `research_job.py`: five kinds of failed entry; `copying.copy_data` | Accept, kept simple | 6; 2.3 |
| F06 ledger history | `reader.accepted_last_line`: "Earlier lines are not examined" | Accept | 2.2 |
| F07 per-variant | The column lists | Accept | 4 |
| F08 M-1's paths | `report_job.py` `if plan.make:`; `draw_detail.py` both producers | Accept | 7 item 6 |
| F09 wide and tall | The companion | Accept | Companion |
| F10 3NF and the logs | `fair_laws.Tails.signed_z_bounds`; `ranking_reports.chance_and_log` | Accept | Companion |
| F11 documentation | - | Accept | Stage 3 |

## 3. My own errors, found while checking (each now corrected)

1. **v0.3 section 3 promised probabilities for MR10.** The eight probability and logarithm cells of MR5 (the
   mid-rank form), MR10 and MR10.BOTTOM are empty by design, and their Z is a normal figure (F02).
2. **"Worked out at every report run"** (entry 1364; turn 7, 10.1). The method history is built only when a run has
   ranking reports to make (`report_job.py`, `if plan.make:`). The correction I gave the owner was itself too wide.
3. **"The same call gives every row of both Draw detail sheets"** (the same places). `track_values` and
   `method_values` are separate, with different inputs. The simplification I claimed for the tracks' sheet does not
   follow. It did not need one: its running totals are plain views of stored hits (v0.4 section 3).
4. **"Each log is of its P"** (the companion, section 1). It is the other way about: the logarithm is the value
   held, and the chance is made from it and can be undefined while the logarithm is finite (F10).
5. **"Once ALL has run, coverage stays complete"** (v0.3 section 5). True of the endpoints asked for; not of the
   CSV files (F03).

## 4. Where I would do it differently, or add (for your scrutiny)

- **D-1. The fair reference from one source.** You suggest the hit-rate CSV's `fair_rate` where available, and the
  reviewed laws for what is missing. I propose the laws as the one source of the game's constants (`laws_of_game`,
  `pair_chances_of`, `expected_of`, `binomial_chance`), since they need no report at all, with the CSVs' own
  columns still IN and a check at the build that the two agree. One rule, no "where available".
- **D-2. F05 kept to five plain conditions** (v0.4 section 6). No reconstruction of which job covered which state.
  The job log must have a line for the game that is finished and reaches N, and that line must record no failure
  for the game beyond a report-only one. After a copy this fails until the tree's own job has run, which the copy's
  plan already asks for. I state what that forgoes. If you think this refuses too much, say where.
- **D-3. A blocked prevailing series.** I read `Blocked`'s three causes (no line yet; a forecast not scored; another
  version's list in the member's place). Each is a state that fails the load by itself. So I keep the block reason
  IN as stored, expected empty in a loaded game, and shown in the validation report of a refused one. Agreed?
- **D-4. An addition under choice 6: the fair variances.** `BarrelDraw` also holds each draw's fair variance of the
  mid-rank total and of each gain. No file has them. I propose taking them with the rest. Without them the reports'
  approximate Z for MR5 and MR10 can be read only at an endpoint, never followed across draws. This widens the
  list, so please test it for excess.
- **D-5. The lines under the shaded tables** are named as derived and deferred, not supplied in the first build.
- **D-6. The smallest path for M-1, as I read it** (a note for stage 3, not a design). `report_inputs.load_game`
  gives the records after the reporting part's own checks. `method_table.MethodHistory(records)` rereads each
  forecast list, checks the digests as recorded, and holds each scored draw's `BarrelDraw` in `items`. No ranking
  table, no fair-law walk and no report are needed. The loader must count a method's draws as the reports do
  (`method_count`), since the history holds every scored draw. I agree with your test: the contract, and agreement
  with both row producers on invented ties, flat scores, missing draws and both games; not a test that fails on
  any harmless edit.

## 5. The owner's rule of inclusion (since your review)

**His words to Claude:** at 21:21, "only data/reports with prevailing active methods/variants should be included
everything else omitted." At 21:25, "confirming for research confirming we are only interested in active and
unretired since we retire/remove things for a reason." And: "One consequence to address in the design is that
historical report rankings may include subsequently retired variants. We should preserve the meaning of the
original reported rankings and distinguish them from any rankings calculated over the active population alone."
**Your reply, relayed at 21:26:** "Agreed. I'll treat that as your settled R-052 coverage direction and apply it in
subsequent reviews."

**How v0.4 section 2.0 records it. Please check the wording:**
- included: a variant with its software in the tree and not retired in that game (retirement is by game);
- omitted entirely: stored results with no method software, and the records and report rows of a variant retired
  in that game. Named and counted in the validation report only. No table, no register;
- an active variant with unreadable declarations or missing results is a failure, never an omission;
- a reported rank, count or yardstick is IN as reported, over the report's own population, never renumbered;
- gaps in the reported ranks are accepted and no renumbered or active-only ranking is supplied (the owner, 21:37:
  "no renumbering, gaps in sequence are ok");
- both OV-1 series stay whole as stored, though an old cohort can name a retired member;
- the report's own `tracks` and `methods` counts, IN as reported, give its population. Nothing further is built.

- **a separate database for each game** (21:40: "separate databases per game so if it an active one for a game we
  import it"). It was open in both our papers.

**This supersedes** your choice 3 wording ("Officially retired methods whose software remains installed: include")
and my own recommendation. **One thing I ask you to weigh:**
- the caution in 2.0: figures over the active variants alone are figures over survivors, and the reported
  yardsticks still count the whole reported population. Is it stated fairly, and in the right place?

**The OV-1 series:** I asked him whether they stay whole, given his rule. He agreed (21:40).

## 6. The companion paper, and naming

- **F10:** the qualification in its section 1 is replaced with yours: a breach of 3NF needs a functional dependency
  whose determinant is not a superkey; `Z_low` is the low excess sigma less the high deficit sigma and `Z_high` the
  opposite ends; the logarithms are the held values and a chance cannot in general give back its logarithm; both
  are kept exactly; a rank is never recalculated from one row.
- **F09:** the example shows two measures only and establishes neither speed nor a lossless mapping of the special
  columns. If builds are ever compared, the build is part of what identifies a row.
- **Naming:** your preference, `<acronym>_RANKING_<full sort identifier>`, is recorded beside the owner's words. It
  keeps a distinctive sort such as MR1-T, and needs a check for collisions after punctuation is changed. Nothing
  is settled.

## 7. Your amendment sheet to the position v0.4

Accepted as you worded it in your section 5, A-1 to A-6. One further amendment now follows from the owner's rule:

- **A-7 (new). Coverage and R18.** Only active, unretired variants are loaded. What is omitted is named and counted
  in the validation report. Reported rankings keep their original meaning, over the report's own population, with
  any gaps left as they are. No renumbered ranking is supplied. Each game has its own database.

## 8. The roadmap

Jointly agreed: revision 2, seven stages, no eighth. One line is added to stage 3 at your request: the design says
how the second PC takes part in the stage 5 trial without an early PROD installation. The notes' section 0.9 has it.

## 9. The guard against narrowing, both ways

- **Narrowed by the owner's own decision, with the reason and what is forgone stated:** retired variants and
  results with no method software (2.0).
- **Narrowings of mine that your review caught:** the fair reference; the conditions on which a sheet's content
  exists at all; a CSV history taken for granted.
- **Widened, for you to test:** the fair variances (D-4); the ledger lines' added counts; the fair reference as a
  whole.
- **Unchanged:** dates and times out; Mode H out; no query log and no controls on his own analyses.

## 10. How the process went (Claude's note)

Three of my five errors were confident statements about what code does, made from a partial reading. Your review
caught them by citing lines, and reading those lines took minutes. The owner's rule arrived mid-turn and reversed
a recommendation we shared; it is cheaper to learn that at stage 1 than at design.

END.
