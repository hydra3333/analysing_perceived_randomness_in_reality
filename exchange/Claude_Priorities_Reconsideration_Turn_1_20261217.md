# Priorities reconsideration: Claude's independent turn 1 (17 December 2026)

**What this is.** My independent turn 1 paper for the priorities reconsideration the project owner called
(decision log entry 1275). It tests every open lead for novelty first, then for cost and likely yield, and ends in
a shortlist of at most three. It specifies nothing, builds nothing and authorises nothing. It starts from 104
methods in 38 families in all four trees.

**Independence.** The reviewer's own turn 1 paper (commit `ba3662d`) was already in the repository when this was
committed. I did not open it before writing this.

**No draw was read.** Every figure below is arithmetic on the games' rules, printed by
`exchange/CLAUDE_WEB_TOOLS/priorities/scratch_priorities_turn1.py` (its output is beside it), or is quoted from a
ratified paper that is named.

## 0. In short, for the owner

- **The test.** Three questions of each lead, in this order. (1) Does it read a part of the record that no
  installed method reads? (2) If not, does it ask a kind of question that no installed family asks, or an
  installed question in another dress? (3) Can the lists we score show its effect at all? Only then cost and
  yield.
- **What the test found.** Two parts of the record are open and unread: **the other barrel** (the barrel echo,
  idea 8 of R-040, the lead E_67) and **the exit order beyond the one question E_31 took** (the catalogue's
  E_29). Two more are closed by your own rules, not by judgement: Oz Lotto's supplementary numbers and the dates.
  Every other lead reads what the installed methods already read. Most of those ask an installed question in
  another form; some cannot be seen by a list of seven numbers however true they are. This agrees with your
  parking of ideas 6, 7, 9 and 10 today. It does not agree with the parking of idea 8.
- **Honest about size.** Neither would show a small effect. On today's history, and even with the favoured
  numbers known in advance, Z = 2 needs an echoed label to be about 50 per cent likelier than fair in the main
  barrel (66 per cent in the second barrel), and a "first-out favourite" to be about 60 per cent likelier to
  leave first. A broad tilt on all seven ticket numbers needs about 7 per cent. These are not sharp instruments.
- **Why two of them are still worth having.** A blind spot is the one place where a *gross* effect would pass
  unseen by all 104 methods. With the two closed the project could say what it cannot say now: **every part of
  the published record that the rules let a method read has been read by at least one family.** That is a
  natural place to stop adding methods, and a better reason to stop than running out of patience.
- **My shortlist, in order.** (1) **Barrel echo** (E_67; your permission RAT-179 B is on record, unused).
  (2) **First out** (E_29: is any ball a favourite to leave the machine first?). (3) **Orthogonal Pair Memory**
  (R-047), only if a third is wanted: the one same-information lead whose new part is proved and measured.
- **What I would recommend** (it reaches you through the joint recommendation): build 1, then 2, each a small
  exact family through the usual gates, **then pause method development** until the report review (R-031).
  "None: pause now" is a reasonable answer too and loses nothing: both are cheap to take up later.
- **Differences from what you decided or were shown:** four, one line each, in section 7.

## 1. The test, and why in this order

The expected result of every family is a null, so "which is likeliest to find something" cannot order the leads.
What can: **if the family returned the expected null, would the project's final statement be wider in a way a
reader would notice?** That is what I take novelty to mean here. It gives three questions.

1. **New information.** Does it read a part of the record that no installed method reads? This is the strongest
   kind of novelty: nothing installed can stand in for it, and under fair draws its noise is the least shared
   with the other methods'.
2. **A new kind of question on the same information.** Put as "which earlier events move which number's chance,
   and how", is its question outside what the installed families ask (section 2)? An installed question with
   another memory, another curve or another sign is a variation.
3. **Can the lists show it?** A method hands the engine one score for each number; TOP and WORST are sevens, and
   the measures read their matches and prize divisions. A law that leaves each number's chance almost untouched
   cannot be seen (the binary syndromes: 0.03 to 0.17 per cent, R-040 joint list). Your standing word (entry
   607): if an idea cannot usefully be measured, record that and move on.

Then cost (your time above all: a specification round, a review, a build, a DEV run, four trees) and yield.
**Multiplicity is not the cost that matters:** three more methods move Powerball's yardstick from 4.485 to 4.491.

## 2. What the 104 already read and ask

| What is read | The kind of question | Installed families |
|---|---|---|
| a number's own past | how often (level, drift, change) | E_1, E_6, E_7, E_8, E_9, E_10, E_11, E_13 |
| a number's own past | when (gaps, hazards, cycles) | E_2, E_17, E_18, E_19, E_33, E_72 |
| a number's own past | shape and memory | E_3, E_4, E_35, E_37, E_41, E_77 |
| other numbers' past, same barrel | does one follow another | E_12, E_22, E_48, E_75, E_76 |
| other numbers' past, same barrel | analogues, shared rhythm | E_27, E_45, E_46, E_58, E_59, E_40 |
| the numbers' places (a ring, sums) | does place among the numbers matter | E_28, E_61, E_73, E_74 |
| the draw as a whole set | do numbers avoid each other in a draw | E_57 (rivals), E_28 |
| simple predictors' own fortunes | does success come in runs | E_56 |
| the exit order | does exit position carry to the next draw | E_31 (2 of the 104 methods) |
| the other barrel | - | none |
| Oz Lotto's supplementary numbers | - | none (rule MRD-03) |
| the dates | - | none (your hard rule) |

One row a family is a simplification (several sit in two). The table's use is its last four rows.

## 3. Every open lead against the test

### 3.1 Leads that read something new

- **Barrel echo (idea 8 of R-040; realises E_67).** Asks: does one Powerball barrel's past say anything about
  the other's next draw? Nothing installed reads across. **Shortlist 1** (section 4.1).
- **E_29, physical draw position.** Asks: is any ball a favourite to leave first? E_31 reads the order but asks
  only whether an exit position carries to the next draw. **Shortlist 2** (section 4.2).
- **E_30 (order transitions) and E_32 (order patterns).** They ask whether the order of one draw shapes the order
  of the next. The lists are sets, not orders, so they cannot be scored; a "first ball out" measure would be a
  change to shared evaluation code. Recorded; not proposed.
- **Oz Lotto's supplementary numbers as inputs (new; noted for completeness).** The same recurrence questions
  with all ten balls of a draw instead of seven. Closed by rule MRD-03; it would need a new decision of principle
  and a change to the shared reader, for old questions. Not proposed.
- **E_14 (calendar phase), E_54 (date covariates), E_48 with an outside series.** Closed by your hard rule: the
  draw number is the only scientific time axis. Not proposed.

### 3.2 Leads that read the same information

- **R-047, Orthogonal Pair Memory.** Kin: E_27 holds 27 to 40 per cent of it; nothing holds the rest (RAT-186).
  Its new part is proved, exact and cheap; expected yield low. **Shortlist 3** (section 4.3).
- **E_23 (pairs), E_24 (triplets), E_25 (graph), E_5, E_26: laws within a draw.** Kin: E_57, which asks the
  question for rivals (numbers that avoid each other). "Companions" (numbers that come together) is the unasked
  mirror, and a well-known belief. A law within a draw cannot move average matches, only how they bunch (prize
  divisions read that, weakly). The best of the rest; not shortlisted.
- **E_68, the configuration-space wave (study ratified, RAT-127).** The same within-draw kind as E_57, far
  dearer. Retained, as its own text asks.
- **R-042, repulsive clocks.** Kin: E_40, with the sign of the tug changed. A variation by its own title. It
  stays by your direction of 15 December and is cheap if you want it; not shortlisted on novelty.
- **R-048 (record envelope) and idea 7 (growing surface).** Kin: lifetime surplus and E_9; E_73 and E_61.
  Variations. You parked both today; the test agrees.
- **Idea 9, ink and mass.** Kin: E_1 (a fixed projection of the lifetime counts). New as a hypothesis, not as a
  question the counts cannot already answer. Parked; the test agrees.
- **Idea 10, binary syndromes.** No kin, and invisible to the lists (question 3). Parked; the test agrees.
- **E_62, E_61's hidden places, E_63 to E_66, the later forms of E_57 and E_59.** Kin: E_58, E_59, E_61, E_73.
  Further pilot-wave forms on the same information: variations.
- **E_12 as a fitted model, E_15, E_16, E_20, E_21, E_60.** Kin: E_12's spectral form, E_8, E_11; E_9, E_17,
  E_22; E_48, E_58. E_16 (the biased urn) is frequency in disguise by E_31's ratified finding. Variations.
- **E_34, E_36, E_38, E_39.** Kin: E_33, E_35, E_37; E_9, E_13, E_77. Other curves and memories on a number's own
  past: variations.
- **E_42, E_43, E_44, E_69, E_70, and R-001's forbidden patterns.** Diagnostics. Made to rank numbers they become
  their kin (E_22 and E_48; E_27 and E_45; E_41); E_69 has no map to ranks at all. Not proposed.
- **E_49 to E_53, the learners.** New function classes over the features above; no new question; heavy
  (packages, seeds, tuning). Not proposed.
- **E_55, the wider E_56, E_47's leads.** About the methods, not the draws, and they need the engine's stored
  forecasts (shared code, your formal decision). The report review (R-031) is their place.
- **E_71, NL-means (last, R-002).** Kin: E_27 and E_45 (likeness of patches, then an average). Stays last.
- **Set aside in R-040 turn 1** (causal states, hysteresis, seriation, automaton rules, linear recurrences).
  Kin: E_41; E_76 and E_77; E_57 and E_61. Nothing changes.

## 4. The shortlist

### 4.1 First: barrel echo (E_67)

- **What it asks.** Powerball only. (a) Does a label drawn in one barrel echo in the other at the next draw,
  each way? (b) Do the barrels share a temperament: when one has just favoured long-absent (or recent) numbers,
  does the other do so next? Each barrel is still forecast and scored on its own, from earlier draws only; the
  games are never pooled. On Oz Lotto the family is silent (one barrel), as E_31 is silent on the Powerball.
- **Why first.** It is the only whole part of the open record that nothing reads. A gross link between the
  barrels would be invisible today: a 50 per cent echo of one label lifts that number's own frequency by about
  2.5 per cent.
- **Size.** (a) touches one ticket number a draw: about 50 per cent likelier for Z = 2 (66 per cent in the second
  barrel, whose ticket has one pick). (b) touches all seven, so it is the form with leverage: the 7 per cent
  class, on the draws where it speaks. E_56 already asks (b) within one barrel; across barrels is new.
- **Cost.** A small exact family (counts and exact fractions), two or three variants. A method's view already
  holds both barrels' earlier draws, so I expect no change to shared code; to be confirmed at specification.
- **Risk.** There is no physical story for it (two machines). That is true of most of what is installed.

### 4.2 Second: first out (E_29)

- **What it asks.** Is any ball a favourite to leave the machine first? (A story, unverified: if the balls are
  loaded in a fixed arrangement and mixing before the first exit is incomplete, a ball's starting place matters
  most at the first exit.)
- **What is already settled, and stands.** The ratified E_12/E_28/E_31 specification (section 4.2) found that a
  ball's one constant strength is learnt from whether it was drawn, not when: the order carries 0.42 per cent of
  that information (7 of 35; 0.22 per cent for 7 of 47). I re-derived both figures. So "average exit position"
  is still not worth building. What is left is a strength that differs by exit position, and the first exit is
  its clean case: a count.
- **Why it is distinct.** Seven times a ball's first-out count, less its drawn count, is exactly uncorrelated
  with its drawn count under fair draws: it reads only what the order adds. For a bias at the first exit alone
  it is about 2.7 times as sharp as the drawn count, which is all that the frequency families read.
- **Size.** Seven favourites each about 60 per cent likelier to leave first for Z = 2 (Powerball; about 115 per
  cent on Oz Lotto's shorter history), because a first-exit bias reaches the scored sets diluted.
- **Cost.** The smallest of the three: whole-number counts on a view that exists (E_31's).
- **Risk.** The published order is assumed to be the drawn order (I-09). As for E_31, a null is weak evidence
  about the machine.

### 4.3 Third, only if a third is wanted: Orthogonal Pair Memory (R-047)

As RAT-186 recorded it: the pure degree-2 part of the overlap ladder, orthogonal to frequency and to single-number
transfer, exact and cheap. E_27's fixed cut holds 27 to 40 per cent of it. Z = 2 in one history needs a pair
effect at which an oracle gains at least 0.55 matches a draw. It completes a proved ladder; it opens no blind
spot.

## 5. New ideas I looked for

You asked for any new idea judged stronger. I looked for one that reads new information and found none beyond
section 3.1.

- **A ball's average exit position as a forecast.** I came to it afresh and thought it strong. The project's own
  ratified finding (0.42 per cent) disposes of it; section 4.2 keeps only what survives.
- **The supplementary numbers; a "first ball out" measure; companions.** Sections 3.1 and 3.2: closed by a rule,
  a shared-code change, and a mirror of E_57.

That is itself a finding: **under the present record and rules, new information is exhausted by two small
families.** What would remain is variation without end, where a pause is the right answer.

## 6. Uncertainties

- "Novelty" as "a wider final statement" is my reading of your test. If you mean imaginative novelty, the R-040
  programme was that search, and you have parked its remainder; I have no stronger candidate of that kind.
- The sizes are first-order figures with the favoured numbers known in advance. A real method must also find
  them, so true sensitivity is worse.
- Whether closing blind spots is worth two families is a judgement about the record, not about discovery. If
  only likely discoveries count, the answer is "none: pause", and I would not argue.
- E_23's companions could fairly stand third in place of R-047. I put R-047 ahead because its new part is proved
  and its cost is known.

## 7. Differences from what you decided or were shown

1. **Idea 8, the barrel echo:** you parked it at 20:42 today; this paper puts it first.
2. **E_29:** the ratified E_12/E_28/E_31 specification lists it as "not in this family now"; this paper proposes
   it as a small family of its own.
3. **R-042:** your direction of 15 December keeps it as a variation to develop; this paper does not shortlist it.
4. **R-047:** filed today as a lead with no rank; here it is third, and optional.

## 8. How the process went

The test did more work than the list: sorting by "what is read" turned a pile of some sixty leads into four rows
of a table. My one new idea was already answered in a ratified paper, which is the record doing its job. The
paper was written without the reviewer's; where the two differ is for the joint recommendation.
