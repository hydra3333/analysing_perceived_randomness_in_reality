# Reporting phase 3 - a reduced scope: MR12 (main barrel) and MR8 (v0.1, candidate)

Written by the Claude web chat (primary designer and coder), 30 November 2026, at the owner's go "to the extent the
proposal formed goes to chatgpt for review" (decision log entry 530). **Status: CANDIDATE, for the reviewer's
reading and then the owner's ratification (RAT-105). It is an amendment of the governing reporting design, RAT-74
(`doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md`), section A13's line for
phase 3, and of nothing else. It authorises no code, install or run.**

What it rests on: the owner's and the reviewer's reconsideration of phase 3 for value (entry 528), Claude's
independent assessment (entry 528), and the three-way agreement in principle (entry 529); the owner's choice that
MR2's descriptive lines are out for now (entry 530). The figures below were worked from the fair-draw laws and the
living code alone; no draw value was used.

## 0. In short

- **Phase 3 is two measures of a track:** MR12, the information gain of its main-barrel hits, and MR8, its longest
  run of draws with at least three main hits. Each is defined in R3 v0.5 section 17 and is built as defined there.
- **Why these two.** MR12 is the cheapest: it needs only the count of a track's draws by main hits, already held.
  MR8 is the only kind of evidence the reports do not yet have: every measure now reported gives the same figure
  if a track's draws are shuffled; MR8 does not.
- **Both get an exact fair-draw chance, so neither needs the label "approximate":** MR8 by R3's own method; MR12
  through the machinery already built and passed for MR1 (section 3.2 gives the evidence and the cost).
- **Everything else of the old phase 3 is deferred, not rejected:** its definitions stay in R3 (section 6).
- **A principle for any later reporting addition** (section 2).
- **Unchanged:** phases 1 and 2 as installed, every existing measure, sort, sheet and file, the yardsticks' rule,
  and the rule that no engine file changes. No rebuild.

## 1. What this replaces

| RAT-74 | Now |
|---|---|
| A13, "Phase 3: MR2, MR3, MR8, MR9, MR12, MR13, MR15; MR6 and MR14 for methods that supply their own probabilities." | "Phase 3: MR12 (main barrel) and MR8, as the phase 3 amendment sets out. Deferred, their definitions kept in R3 v0.5 section 17 and not scheduled: MR2, MR3, MR9, MR13, MR15, the Powerball-barrel form of MR12, and MR6 and MR14." |

A13's other lines stand, among them: a later measure that needs something not stored is tabled by itself, and a
required reference is never silently replaced. R3 v0.5 is not amended.

## 2. The principle for later reporting additions (agreed, entry 529)

A new reporting measure should do at least one of these: see a scientifically different kind of predictive
relationship; read existing evidence in a substantially different way; or usefully reduce the effort of finding
what is interesting. Another mathematically valid ranking is not enough by itself. Its cost is weighed too: the
added tests in the yardsticks, its overlap with what is reported, and whether the owner can read it.

## 3. MR12 - information gain of the main-barrel hits

### 3.1 What it is (R3 v0.5, MR12, main channel; unchanged)

For each scored draw of a track, u = -log2 of the fair-draw chance of at least that many main hits: 0 bits for no
hit, about 3.0 bits for three hits and 22.7 for seven in Powerball (4.1 and 25.9 in Oz Lotto). U is their total
over the track's scored draws; fair draws expect n times 0.911756 bits (Powerball) or 0.879151 (Oz Lotto), with a
standard deviation a draw of 1.138676 or 1.143974. Those four numbers were recomputed from the exact laws and
equal R3's; the code derives them from the game's laws, and a test holds them to R3's printed values.

**What it adds, and its limit.** Against MR7, which counts every hit equally, MR12 weights a draw by how
surprising its hit count is, prize or not. Under fair draws its score at a draw correlates 0.906 (Powerball) and
0.923 (Oz Lotto) with the hit count: it is mostly the same evidence, weighted towards the big-match draws, and
the Legends say so.

**The Powerball-barrel form is not built:** it is 4.321928 bits times the Powerball hit count, so its figure
would repeat MR7.PB's. Both barrels stay assessed everywhere else, as now.

### 3.2 Its fair-draw chance: exact, through MR1's machinery (a decision for the reviewer and the owner)

R3 gives MR12 a normal figure labelled APPROX_UNCALIBRATED until a simulation (N1) replaces it. Two findings say
the living system should do better at little cost:

- **The normal figure flatters.** The score of one draw is strongly skewed (2.4). For 450 Powerball draws a track
  that the normal figure puts at Z = 3.00 is exactly at about 2.86.
- **The track table has no approximate figures.** Every tested figure there carries exact tails or MR1's bracket;
  approximate figures exist only in the method table. A first approximate track figure would need its own path
  through the sort keys, the CSV, the text, the italics and the never-blue rule: more code than the measure.

MR12's total is the same kind of sum as MR1's: at each draw one of a few outcomes, each with a fixed weight in
bits and a fixed chance. So `fair_laws.RarityTails` and `answer_rarity` serve it with the weights and chances
given as arguments (seven outcomes: one to seven main hits; "no prize" becomes "no hit"), and the figure is a
BRACKET like MR1's, flowing through every existing path with nothing new downstream.

**The cost is running time, because MR12's totals are large** (about 0.9 bits at every draw, against MR1's rare
prizes). Timed in the cloud for 450 Powerball draws:

| Grid | Array | Time a game | Bracket of a figure near Z = 2.86 |
|---|---|---|---|
| 100 steps a bit | 55,000 places | 0.7 s | 2.71 to 3.02: too wide |
| 1,000 steps a bit | 555,000 places | 10 s | 2.85 to 2.88 |
| 10,000 steps a bit (MR1's) | 5.6 million places | 174 s | 2.860 to 2.864 |

**Proposed:** MR12 has a grid of its own, fixed in its slice by a benchmark, such that the two ends of its Z
differ by no more than 0.05 at the lengths of the real histories; about 1,000 steps a bit, so about ten seconds a
game at each run of the reports, `LAST` or `ALL` alike (the walk is made once). MR1's own grid and figures do not
change, and a test holds MR1's answers to what they are today. **If the owner's measurement in DEV finds the time
unwelcome,** the alternative is R3's labelled normal figure; that is then a matter for the three of us, not a
silent change.

### 3.3 What a report shows

The columns every tested measure of the track table has (its Z as two ends, its tails), and U, the expected bits
and the excess in bits. One sort, `MR12.Z` ("main-hit information against luck"), with a text file by default.

## 4. MR8 - the longest run of good-matching draws

### 4.1 What it is (R3 v0.5, MR8; unchanged)

h = 3, declared in advance; a draw is a success for a track when its ticket has at least three main hits there
(fair-draw chance 0.1248297 in Powerball, 0.05662309 in Oz Lotto: recomputed, equal to R3's). **R is the longest
run of successes at consecutive draw numbers.** A draw number the track has no score for ends a run, whatever the
reason (no forecast, no score, no line in the records): so a track's scored draws fall into stretches of
consecutive draw numbers, and a run lies within one stretch.

### 4.2 Its fair-draw chance: exact, both ends

- **P_up, the chance of a longest run of at least R,** by R3's dynamic programme over the run lengths 0 to R - 1,
  restarting at the start of every stretch; R = 0 gives 1.
- **P_lo, the chance of a longest run of at most R** (Claude's reading, for the reviewer: R3 names only P_up).
  The track table reads both ends of every figure, and an unusually short longest run is the other end of the
  same statistic, not a new test. It is the chance never to reach R + 1, taken from the same programme as the mass
  that is not absorbed: a sum of positive terms, never one minus a tail.
- The law depends only on the game, the lengths of the track's stretches and R. Tracks with the same stretches
  and the same R have, demonstrably, the same figure and share a rank.
- **It is coarse, and the Legends say so.** For 450 Powerball draws without a gap, a longest run of at least 3,
  4, 5, 6 has chance 0.54, 0.091, 0.012, 0.0015; for Oz Lotto at least 2, 3, 4 has 0.75, 0.074, 0.0043. It can
  show a striking burst and little else; it assumes no period and says nothing of whether a run will go on.

### 4.3 What a report shows

The columns every tested measure has: "observed" is R, and "luck" is fair draws' mean longest run for the same
stretches, from the same law (a description beside the chance, so that a line reads "5 against luck's 2.6"; R3
does not list it). Also the first and last draw numbers of the first run of that length, and the number of
stretches. One sort, `MR8.Z` ("longest run against luck"), with a text file by default.

## 5. Where they appear, and what does not change

- **Rankings sheet, the CSV and its companion text, the text reports, the Legends:** the two measures join the
  track table through the registry, as every measure there. **The one shading rule applies to their Z as it
  stands;** being exact, either may be blue on a valid crossing.
- **At a glance:** its fixed columns stay; its two counts a track (tests at 2 or beyond, each end) take the two
  new tests in. **The headline Z, the Methods sheet, Draw detail, Fair reference and the numbers worksheets: no
  change.**
- **The yardsticks:** two more tests a track: 28 for Powerball (2,640 in scope for forty methods, from 2,480) and
  21 for Oz Lotto (1,880, from 1,720). The lines are worked from the count, as now.
- **The reporting part alone changes** (`src/reporting/`): no engine, updater or method file; no rebuild. As
  after every change of the reporting part, each tree makes its held reports again once.

## 6. Deferred, with the definitions kept in R3

| Measure | Why not now | What it would need |
|---|---|---|
| MR13, Bayes factor | A function of MR7's total and n alone: it orders tracks as MR7 does. At n = 450 a track at luck reads -1.0 at the ratified prior scale but -0.7 or -1.3 at the two sensitivity scales | nothing stored; a candidate for the final scientific write-up |
| MR2, recurrence period | Only the two lowest divisions can have two wins; the mean gap mostly restates the win count. Out for now (the owner, entry 530) | nothing stored; lines of description, no sort or Z |
| MR3, "due" alignment | Fair draws have no memory; a ranking of it invites the wrong reading | MR2 first |
| MR9, early against late | Cheap, but a fixed halving; Draw detail's running totals show change more flexibly | nothing stored |
| MR15, spectral periodicity | Its honest chance needs simulation (N1), which is not scheduled | N1 |
| MR12, Powerball barrel | A duplicate of MR7.PB | - |
| MR6, MR14 | A stored forecast keeps scores, ranking, TOP and WORST, not the probability vector (nine of the forty methods return one) | an engine change and one rebuild of every tree; best taken when a research method needs them |

Nothing is lost by waiting: all but MR6 and MR14 are computed from stored scores at any time, and the rebuild that
first stores probabilities makes every past forecast again.

## 7. Slices, tests and the route

- **P3-S1, MR12:** the two MR1 functions take their weights and chances as arguments; MR12's request, figure,
  columns, sort and words. **P3-S2, MR8:** the run and stretches in the one pass of the track table; the exact
  law; its columns, sort and words. **P3-S3, the manual's section 2 and the READMEs,** with the two edits that
  wait for an ordinary install (the method template's guidance; a backup's measured size, about 189 MB).
- **Tests, permanent, on invented draws:** MR12's bracket holds the exact tail found by listing every outcome of a
  short history, both games; its constants equal R3's; MR1's figures are unchanged to the last bit. MR8's two
  tails equal those found by listing every sequence of a short history, with and without gaps; R = 0, a run at a
  gap's edge, a run that fills a stretch, two runs of equal length; equal stretches give equal figures. The same
  request gives the same answer whatever else is asked. Each rule has a planted fault.
- **The route, as for phase 2:** each slice read by the reviewer; the manual's words ratified; the owner's
  measurement and look in DEV; INFRA flagged; `Install.bat PROD`, then `Copy_From_PROD.bat both QA`. Then the
  owner's focused review of what phases 2 and 3 added (entry 469), and stage 2.

## 8. The ledger

| # | Point | Position |
|---|---|---|
| P3-1 | Scope: MR12 (main barrel) and MR8; the rest deferred, definitions kept | AGREED by all three (entries 528, 529); MR2 out for now, the owner (entry 530) |
| P3-2 | The principle of section 2 | AGREED (entry 529) |
| P3-3 | MR12's chance by MR1's bracket on a grid of its own, about ten seconds a game; R3's labelled normal figure only if the measured time is unwelcome | Claude proposes; the reviewer asked for reuse "only if straightforward and worthwhile" |
| P3-4 | MR8 read at both ends (P_lo as well as R3's P_up) | Claude's reading; for the reviewer |
| P3-5 | One sort a measure, by Z, each with a text file by default | Claude proposes; the owner's to choose |
| P3-6 | Where several runs share the greatest length, the first is the one shown; MR8's "luck" column is the fair-draw mean longest run | Claude's readings |

## 9. Not authorised

No implementation GO, and no install, run or measurement on the owner's PC. Phases 1 and 2 are not reopened; no
postponed option of phase 2 is revived.

END.
