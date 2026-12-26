# Future methods, brainstorm turn 1: Claude's ideas (26 December 2026)

**Status: turn 1 of the brief brainstorm of `exchange/Future_Methods_Plan_And_Lists_v0_1_20261226.md`, section 7.
Written under Fable 5.2 before any sight of the reviewer's turn 1. No draw was read. Nothing here is specified,
sized, built or run; each idea would be sized on invented draws before anything else.**

## 0. In short

Three ideas, all STUDIES. Each was checked against the installed families, R1, R2, the reminders and the two R-040
papers by searching for its words; none was found. **No new ranking method is offered:** every one Claude thought of
fell beside something installed or listed (section 4), which agrees with what both AIs found on 17 December.

## 1. B1. All the methods as one bet (one figure, in bits, for the whole installed set)

- **Asks:** taken all together, have the 106 methods' forecasts beaten fair draws, by a figure that needs no
  "luck's best of 106" yardstick and stays valid whenever one looks?
- **How:** E_68's kind of evidence, turned on the rankings. Before each draw, a bettor for one method and one
  strength gives every set of seven a chance that leans to the method's higher-ranked numbers (a lean on each
  number by its frozen place; the exact normaliser is the seventh elementary symmetric polynomial, which E_57
  already computes). A negative strength backs the WORST end. Its wealth is multiplied at each draw by its chance
  over the fair chance. The study's one figure is the wealth of an equal spread over every method and a few declared
  strengths: the chance that fair draws ever lift it to b bits is at most 2 to the minus b (Ville's inequality).
- **Nearest:** E_68 (the same machinery, on its own one law); the ranking reports (measure by measure and method by
  method, each with its own Z); OV-1. Nothing gives one valid figure for the set.
- **Cannot show:** which method, or why. Near-copies take stake from the rest (the map: about 17 voices), which
  weakens it and never invalidates it. The strengths must be declared before it is run; on draws already seen it is
  a look back, and only the draws after the declaration are a forward test.
- **Cost:** one read-only script on the database (the forecasts are there, frozen before each draw). No engine
  change, nothing recalculated.

## 2. B2. The hot patch (a scan over neighbouring numbers and consecutive draws)

- **Asks:** was there any run of neighbouring numbers that, over any run of consecutive draws, came up far more
  (or far less) than fair draws allow, with one honest figure for the best patch found?
- **How:** the space-time scan statistic of disease surveillance (Kulldorff). Every window of 1 to about 8
  neighbouring numbers and about 8 to 104 consecutive draws; the largest likelihood ratio; its yardstick from
  simulated fair draws, so the search over thousands of windows is paid for once. Hot and cold. Draw number only.
- **Nearest:** E_10 (short against long window), E_11 (a change point), E_8 (periods): each takes one number at a
  time and pools no neighbours. E_61 and E_74 use the ring of labels for other questions.
- **Cannot show:** anything unless neighbouring labels share a fate (the ring methods assume it too). A patch in
  the past is not a forecast; were one live at the end of the history, the method it suggests is E_10 on blocks, a
  variation.
- **Cost:** one script; minutes.

## 3. B3. Rack neighbours (do numbers that are near each other leave near each other?)

- **Asks:** within one draw, do balls with near labels leave the machine closer together in the exit order than
  balls with far labels?
- **How:** in each draw, over its 21 pairs, the relation between distance in label and distance in exit position;
  summed over the draws. The null is exact and needs no model of the machine: shuffle the exit order within each
  draw, the set kept. It uses two things together that nothing reads together: the labels and the order.
- **Why look:** if balls are loaded in the order of their numbers and the mixing is short, neighbours start
  together and may leave together. Claude does not know how the machines are loaded; that is a guess, and the test
  is valid without it (it then asks only whether the order is unrelated to the labels). One figure from about 450
  draws of 21 pairs each should see a modest effect; to be sized.
- **Nearest:** E_29 (who leaves first), E_30 (exit links from one draw to the next), E_31 (order carried forward).
  None asks label against order inside a draw.
- **Cannot show:** a set to play: it speaks of the order given the set, so it is about the machine's mixing, not a
  forecast. It rests on the published order being the drawn order (I-09).
- **Cost:** one script; seconds.

## 4. Thought of, and set aside (so that turn 2 need not find them again)

- **Too even** (frequencies or pairs MORE equal than fair draws give): not a study of its own; S1 reads both tails,
  and its design should say so for singles as well as pairs.
- **Ecology's co-occurrence tests** (checkerboard scores, nestedness, on a draws-by-numbers table with fixed row
  sums): they read pair overlaps only, the same information as S1. A cross-check of S1 at most.
- **One change point common to all the numbers** (a new set of balls): E_11 one number at a time; the catalogue's
  E_15 and E_60. B2 would see it as a patch as wide as the barrel.
- **A search for a small program that makes the draws:** R1's leads (symbolic regression E_53; cellular-automaton
  rule searches); S2 is its linear case.
- **Which symmetry is broken** (shuffle the draws' order; relabel the numbers): a way to read any signal a study
  shows, not a search; worth one line in each study's design.

## 5. For turn 2

For each of B1 to B3: is it new against the catalogue and the lists; is its null right; is it worth its cost?
