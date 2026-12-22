# R-052 | The ranking values: one row for each key, ranking names, and the tall view

**From:** Claude (web chat), 22 December 2026, 21:10, on Opus 5.6. **To:** the project owner and the reviewer.
**Companion to:** `ChatGPT_R052_DMD_Design_Requirement_20261222.md` (`0554e627`, the reviewer's file, not edited).
**Status:** direction for stage 3's model paper, worked out with the owner this evening. Not a data model. Nothing is
designed, built or run in any tree. Table and view names are placeholders. **All values shown are invented.**

**It replaces** the first note ("3NF and the ranking CSVs") of section 10.2 of
`Claude_R052_Turn_7_Response_Coverage_v0_3_And_Roadmap_20261222.md`. That note called the tall form "the 3NF shape".
It was wrong: the owner pointed out that the values belong to a draw, method and type.

## 1. The stored form: one row for each key

**The key:** game + draw + method (family/variant) + type (TOP or WORST). The reports call method + type a "track".
If the design gives each game its own database, the game need not be in the key; that is still open.

A ranking CSV tests each TOP or WORST ticket against luck in 28 ways for Powerball, 21 for Oz Lotto (the measures).
Each measure has the same 17 kinds of value: observed, expected, kind, and the low and high ends of P_up, log P_up,
P_lo, log P_lo, the excess sigma, the deficit sigma and Z. The names follow a pattern, but each column is a fact of
its own about the whole key. So one row for each key, with the measures as columns, is properly normalised. It
needs no denormalisation to justify it.

| game | draw | method | type | MR7_MAIN_observed | MR7_MAIN_Z_low | MR7_MAIN_RANKING_Z | MR7_PB_observed | MR7_PB_Z_low | MR7_PB_RANKING_Z |
|---|---|---|---|---|---|---|---|---|---|
| POWERBALL | 1600 | A | TOP | 310 | 0.6 | 14 | 25 | 2.4 | 2 |
| POWERBALL | 1600 | A | WORST | 295 | -0.3 | 131 | 12 | -0.8 | 160 |

**The owner's interest** is "the values for a method/draw (including rankings ...)". This is that row.

## 2. Ranking names: `xxx_RANKING_yyy`

The owner's rule: rankings "must be denoted with field name xxx_RANKING_yyy". Claude reads xxx as what is ranked and
yyy as what it is ranked by: the CSV's `MR7.MAIN.Z.rank` becomes `MR7_MAIN_RANKING_Z`, and `MR7.MAIN.RATE.rank`
becomes `MR7_MAIN_RANKING_RATE`. **This reading is still for the owner to confirm.** The field report gives each
field's CSV heading, so either name can be traced to the other.

## 3. The tall view: the same values, one row for each measure

A supplied view, worked out from the stored table when it is queried. It stores nothing; dropping it loses nothing.

| game | draw | method | type | measure | observed | Z_low | RANKING_Z |
|---|---|---|---|---|---|---|---|
| POWERBALL | 1600 | A | TOP | MR7_MAIN | 310 | 0.6 | 14 |
| POWERBALL | 1600 | A | TOP | MR7_PB | 25 | 2.4 | 2 |
| POWERBALL | 1600 | A | WORST | MR7_MAIN | 295 | -0.3 | 131 |
| POWERBALL | 1600 | A | WORST | MR7_PB | 12 | -0.8 | 160 |

- **The stored table suits** a known measure, or several side by side.
- **The tall view suits** a question about any or all measures. On the stored table that means naming every Z column.

```sql
SELECT method, type, measure, Z_low, RANKING_Z
FROM   method_result_tall
WHERE  game = 'POWERBALL' AND draw = 1600 AND Z_low > 2;     -- A, TOP, MR7_PB, 2.4, 2
```

- **How it is made:** one short SELECT for each measure, joined by UNION ALL.
- **What it holds:** the parts the measures share. A few measures have columns of their own (MR8's run, for example),
  and some have rankings the others lack (RATE, RAW). How the view shows those is for the design; the stored table
  has them all.
- **Reading it:** with so many measures some will pass 2 by luck alone, so such a query finds things to look at, not
  evidence. Observed values of different measures are in different units and are not added or averaged.

## 4. What else the model paper takes from this

- **Two kinds of value share the key and are kept in separate tables:** what happened at that draw alone (the ticket,
  hits, division), and the running result as at that draw (the measures and rankings, over all the method's scored
  draws up to then).
- **Values that depend on the game and draw only** (how many were ranked, the yardsticks) are repeated on every CSV
  row. They belong once, in a table with key game + draw. Repeating them for convenience would be a selective
  denormalisation under R-052-DMD; a view can show them alongside instead.
- **Whole-method values** (the methods CSV) have the key game + draw + method, with no type: a table of their own.
- **A small table describing the measures** (what each is, its direction, whether it is tested) is still useful to
  the field report. It is not needed for normalisation.

## 5. Checked

The table, the view and the queries of this paper were run in memory on the invented values above:
`exchange/CLAUDE_WEB_TOOLS/r052/tall_view_example.py`, output in `tall_view_example_output.txt`. It shows that the SQL
works, not how fast it is on the real quantity: the in-memory trial (stage 5) can measure that.

## 6. Differences from what the owner was shown before

- Stored form: one row for each key, not one row for each key and measure (Claude's note of 20:50 is withdrawn).
- The tall form is a supplied view; before, the wide form was to be the view.
- The separate table of ranks that Claude suggested at 20:22 is dropped: ranks are columns, named by his rule.

END.
