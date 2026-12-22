# R-052 | The ranking values: one row for each key, ranking names, and the tall view

**From:** Claude (web chat), 22 December 2026, 21:03, corrected 21:10 (Opus 5.6) and 21:29 (Fable 5.2).
**To:** the project owner and the reviewer.
**Companion to:** `ChatGPT_R052_DMD_Design_Requirement_20261222.md` (`0554e627`, the reviewer's file, not edited).
**Status: a worked example only.** It settles no name, key, table, view or schema: all of them are open for stage 3
and the owner's agreement, as the reviewer's file also says (`556091f1`). Nothing is designed, built or run in any
tree. **All names shown are illustrations and all values are invented.**

**It replaces** the first note ("3NF and the ranking CSVs") of section 10.2 of
`Claude_R052_Turn_7_Response_Coverage_v0_3_And_Roadmap_20261222.md`. That note called the tall form "the 3NF shape".
It was wrong: the owner pointed out that the values belong to a draw, method and type.

## 1. The stored form Claude recommends: one row for each key (open)

**The key:** game + draw + method (family/variant) + type (TOP or WORST). The reports call method + type a "track".
Since then (21:40) the owner has said that each game has its own database, so the game need not be in the key. The
example below still shows it. Whether a column for it is kept, as a label or a safeguard, is for stage 3.

A ranking CSV tests each TOP or WORST ticket against luck in 28 ways for Powerball, 21 for Oz Lotto (the measures).
Each measure has the same 17 kinds of value: observed, expected, kind, and the low and high ends of P_up, log P_up,
P_lo, log P_lo, the excess sigma, the deficit sigma and Z. The names follow a pattern, but each column is a fact of
its own about the whole key. So the width of the row is no breach of third normal form: that depends on the keys and
on what determines what, not on the number of columns.

**One qualification, as the reviewer corrected it (F10 of `9dc2ea3a`).** A table is in 3NF
when, for every non-trivial functional dependency X -> A, X is a superkey or A belongs to some candidate key. One
non-key column determining another is the common breach, not the only one. That a value can be worked out is not
enough to show a breach. What the code does (`reporting/fair_laws.py`, `Tails`; `reporting/ranking_reports.py`,
`chance_and_log`):
- the four logarithms and `kind` are the values held. Each sigma is made from a logarithm, `Z_low` is the low excess
  sigma less the high deficit sigma, and `Z_high` is the opposite ends. So the sigmas and Z are determined by
  other columns of the row. Keeping them is a reasonable, documented redundancy: they are the reports' own values;
- a chance is made from its logarithm, not the other way about. It is undefined when too small for an ordinary
  number, while its logarithm still holds it; an unknown end of a bound has neither; a true nought has a logarithm
  of minus infinity. A stored chance cannot in general give back its logarithm, so both are kept exactly;
- a rank depends on the other rows and the tie rules. It is never recalculated from one row;
- stage 3 also looks at the endpoint's repeated counts, the two sets of yardsticks, event definitions and fair
  rates, scored counts and `low_n`, and rates beside their inputs.

| mrs_game | mrs_draw | mrs_method | mrs_type | mrs_MR7_MAIN_observed | mrs_MR7_MAIN_Z_low | mrs_RANKING_MR7_MAIN_Z | mrs_MR7_PB_observed | mrs_MR7_PB_Z_low | mrs_RANKING_MR7_PB_Z |
|---|---|---|---|---|---|---|---|---|---|
| POWERBALL | 1600 | A | TOP | 310 | 0.6 | 14 | 25 | 2.4 | 2 |
| POWERBALL | 1600 | A | WORST | 295 | -0.3 | 131 | 12 | -0.8 | 160 |

**The owner's interest** is "the values for a method/draw (including rankings ...)". This is that row.

## 2. Names: the table's acronym first; the ranking pattern is not settled

- **Already in the position (v0.4; the owner's A2):** every field begins with its table's short
  acronym and an underscore, for example `drw_number`.
- **The owner's wish for rankings (20:32):** they "must be denoted with field name xxx_RANKING_yyy". **He explained
  it at 21:08:** "more like" the table name's acronym, then `_RANKING_`, then the thing, "and that is not settled".
- **Claude had read it wrongly** as what is ranked, then what it is ranked by (`MR7_MAIN_RANKING_Z`). Withdrawn.
- **Illustration only:** with an invented acronym `mrs`, the CSV's `MR7.MAIN.Z.rank` might be
  `mrs_RANKING_MR7_MAIN_Z`. The thing has to name both the measure and the sort, because one measure can have
  several rankings (Z, RATE, RAW). The field report gives each field's CSV heading whatever the name.
- **The reviewer's reply (`9dc2ea3a`):** what was agreed earlier is the table acronym at the front of each field;
  no ranking pattern was settled. It favours `<acronym>_RANKING_<full sort identifier>`, as in the illustration
  above, with a distinctive sort such as MR1-T kept identifiable and a check for names that collide once
  punctuation and case are changed. **Still open,** for the owner at stage 3.

## 3. The tall view: the same values, one row for each measure

A supplied view, worked out from the stored table when it is queried. It stores nothing; dropping it loses nothing.
One row of the view is identified by the stored key **and the measure** (the reviewer's point); that is a logical
identifier, not an enforced key. (`mrt` is an invented acronym for the view.)

| mrt_game | mrt_draw | mrt_method | mrt_type | mrt_measure | mrt_observed | mrt_Z_low | mrt_RANKING_Z |
|---|---|---|---|---|---|---|---|
| POWERBALL | 1600 | A | TOP | MR7_MAIN | 310 | 0.6 | 14 |
| POWERBALL | 1600 | A | TOP | MR7_PB | 25 | 2.4 | 2 |
| POWERBALL | 1600 | A | WORST | MR7_MAIN | 295 | -0.3 | 131 |
| POWERBALL | 1600 | A | WORST | MR7_PB | 12 | -0.8 | 160 |

- **The stored table suits** a known measure, or several side by side.
- **The tall view suits** a question about any or all measures. On the stored table that means naming every Z column.

```sql
SELECT mrt_method, mrt_type, mrt_measure, mrt_Z_low, mrt_RANKING_Z
FROM   method_result_tall
WHERE  mrt_game = 'POWERBALL' AND mrt_draw = 1600 AND mrt_Z_low > 2;     -- A, TOP, MR7_PB, 2.4, 2
```

- **How it is made:** one short SELECT for each measure, joined by UNION ALL.
- **What it holds:** the parts the measures share. A few measures have columns of their own (MR8's run, for example),
  and some have rankings the others lack (RATE, RAW). How the view shows those is for the design; the stored table
  has them all.
- **Reading it:** with so many measures some will pass 2 by luck alone, so such a query finds things to look at, not
  evidence. Observed values of different measures are in different units and are not added or averaged.

## 4. Other points for the model paper to weigh (open)

- **Two kinds of value share the key and are kept in separate tables:** what happened at that draw alone (the ticket,
  hits, division), and the running result as at that draw (the measures and rankings, over all the method's scored
  draws up to then).
- **Values that depend on the game and draw only** (how many were ranked, the yardsticks) are repeated on every CSV
  row. They belong once, in a table with key game + draw. Repeating them for convenience would be a selective
  denormalisation under R-052-DMD; a view can show them alongside instead.
- **Whole-method values** (the methods CSV) have the key game + draw + method, with no type: a table of their own.
- **The owner's rule of 22 December (21:21, 21:25):** only active, unretired variants are loaded. A reported rank
  keeps its meaning, over the report's own population, which can include variants since retired. Gaps in the
  sequence are accepted and nothing is renumbered (21:37), so the database holds one kind of ranking only.
- **The example's limits (the reviewer's F09):** it shows two measures. It establishes neither speed nor a lossless
  mapping of every special column. A sort that a measure does not have is kept distinct from a missing observation.
  If builds are ever compared, the build is part of what identifies a row.
- **A small table describing the measures** (what each is, its direction, whether it is tested) is still useful to
  the field report. It is not needed for normalisation.

## 5. Checked

The table, the view and the query of this paper were run in memory on the invented values above:
`exchange/CLAUDE_WEB_TOOLS/r052/tall_view_example.py`, output in `tall_view_example_output.txt`. It shows that the SQL
works, not how fast it is on the real quantity: the in-memory trial (stage 5) can measure that.

## 6. Differences from what the owner was shown before

- Stored form: one row for each key, not one row for each key and measure (Claude's note of 20:50 is withdrawn).
- The tall form is a supplied view; before, the wide form was to be the view.
- The separate table of ranks that Claude suggested at 20:22 is dropped: ranks are columns.
- **Corrected at 21:10:** the ranking pattern (section 2); the example's names now begin with a table acronym; the
  whole paper marked as an example that settles nothing; the qualification on Z and the logs (section 1).

- **Corrected at 21:29:** the qualification of section 1, as the reviewer corrected it; the reviewer's reply on
  naming; the owner's rule and the example's limits (section 4).

END.
