# R-046 (phase space, Hilbert space, pattern matching over snapshots): JOINT RECOMMENDATION to the owner (final)

17 December 2026, 19:57. **Joint: Claude and the reviewer.** Written by Claude on Opus from the three turns and
the reviewer's agreed recommendation (turn 3, section 6), with its qualifications taken in; the reviewer asked for
this paper and needs no further review cycle unless its substance changes. The turns: the reviewer's turn 1
(`exchange/ChatGPT_R046_Joint_Discussion_Turn_1_20261217.md`, `f4856a5`), Claude's turn 2
(`exchange/Claude_R046_Joint_Discussion_Turn_2_20261217.md`, `d382502`), the reviewer's turn 3
(`exchange/ChatGPT_R046_Joint_Discussion_Turn_3_20261217.md`, `50a64ee`). Executed evidence (the rule of entry
1257), invented draws or exact combinatorics only: Claude's `exchange/CLAUDE_WEB_TOOLS/r046/scratch_r046_turn2.py`
and its output; the reviewer's `exchange/CHATGPT_WEB_TOOLS/r046/check_r046_turn3.js` and its output, **rerun by
Claude with identical output.**
**For the owner's decision (section 5).** It authorises no specification, build, run or release; no E number is
assigned. The owner agreed with the reviewer's turn 3 assessment in chat (relayed 19:56); this paper is what he
is asked to adopt.

## 1. The owner's questions, and the joint answers

**(a) "Does the project's work relate to phase-space operations, and could operations in Hilbert space apply?
I suspect concepts too far apart."** **Yes, in an exact sense, and you were right about the physics.**

- No physical phase space can be recovered: the machines' positions and momenta are not observed, and nothing in
  which numbers were drawn yields a Hamiltonian, an energy or quantum dynamics of the apparatus. No such claim is
  made.
- The draws do live in an exact Hilbert space. Centred, each draw is a point of fixed length, and the likeness of
  two draws is exactly the count of numbers they share. Functions of a legal draw form a second exact space,
  under the fair-draw measure. Several installed methods use model state spaces (E_13, E_37, E_40) and group
  actions (E_76's reflections; E_77's moves, which are SU(1,1) maps up to a rescaling) genuinely, but as
  models, not as the machines' mechanics.

**(b) "Seen as snapshots, do our methods already do pattern matching?"** **Yes, in several different ways:**
E_27 (nearest earlier draws), E_45 (the owner's Method B: nearest earlier situations of 2 or 3 draws), E_46
(S-map weighting), E_41 (each number's own recent history), E_48 (other numbers' recent patterns), with E_44
(recurrence plots), E_71 (non-local means) and R-001 (forbidden ordinal patterns) catalogued. Under fair draws
every match is a chance resemblance (the null these methods test); a whole draw recurs only rarely (rare, not
impossible), so per-number patterns have more support than whole-draw matches.

## 2. The finding worth recording: the ladder of overlap degrees

Every "successor vote" weighted by how many numbers an earlier draw shares with the last draw splits exactly
into **degrees**: degree 0 is plain frequency; **degree 1** asks whether single numbers of the last draw are
followed by particular numbers (installed in kind: E_22; E_75 uses its antisymmetric part); **degree 2** asks
whether *two numbers of the last draw acting together* are followed by particular numbers, beyond what each
does alone. Higher degrees exist (to 7 for the main barrels) and fit the one-score-a-number contract, but their
spaces are large (5,950 dimensions at degree 3, Powerball main) against some 450 draws: statistical support, not
the interface, is what limits them.

**Nothing installed asks the pure degree-2 question.** E_27's nearest-draw matching mixes degrees: with a fixed
cut at 3 or 4 shared numbers, 27% to 40% of its weight's variance is degree 2 in both main barrels (a correlation
of 0.52 to 0.63 with the pure kernel; exact figures, both AIs). Those figures are for fixed cuts: E_27's
installed cut adapts to each query and history, so they explain, they do not measure the installed method's
power.

## 3. Candidate A, "Orthogonal Pair Memory": retained as a named lead

- **What it is:** the pure degree-2 successor vote. Each earlier hand-on votes its successor with the signed
  weight K2(r), r the numbers its earlier draw shares with the last draw; in plain words, it counts what
  followed earlier draws sharing 3 or more numbers with the last draw, **and those sharing none**, against what
  followed the ordinary ones (1 or 2 shared, seven in ten). Its mathematics was checked exactly by both AIs.
- **Its worth:** cheap, exact, and distinct: it is the one clean lag-one question no installed method asks
  alone. **Its expected yield at the present lengths is low:** in Claude's planted worlds (invented draws,
  descriptive, not a power curve) it led where pair effects were planted and stayed near chance under the
  single-number laws tried, but a conspicuous result in one history needed strong planted effects; an
  E_27-style vote caught a substantial part of what it caught. Low expected yield is not low scientific worth;
  the project does not let a synthetic power figure veto a hypothesis.
- **Recommended:** kept as a named lead for the owner's later decision on priorities; **not inserted ahead of
  ideas 6 to 10; no E number; no build.** If it is ever specified (the provisional shape, settled only then):
  two directly ranked variants (a pure degree-1 control and the pure degree-2 vote), exact arithmetic in both
  routes, the hand-on into the last draw left out, minimum 104; **the Powerball barrel given all-nought
  (neutral) scores in both variants, as E_031 does,** since the contract requires every barrel and one ball
  drawn has no pairs; nothing shared changed; existing E_027 untouched.
- The reviewer's exact toy law is kept as a correctness fixture, not a demonstration (its best possible gain is
  1323/79475, about 0.017 hits a draw, Powerball main sizes).

## 4. The other leads

- **Candidate B** (matching the pattern of the last few draws regardless of which numbers are involved): kept
  under E_44 / E_26 as a way E_44 might one day be realised; low expected yield; not built.
- **The two-draw sibling** (one number of the last draw with one of the draw before, acting together): a note
  under E_45.
- **The quantum walk:** withdrawn as a separate lead (its inspiration stays with the pilot-wave families).
- **Generic DMD / Koopman fits, Hamiltonian inference, extra recurrence diagnostics:** no proposal.
- E_71 stays last (the owner's direction); R-001 stays under E_45.

## 5. For the owner's decision

**Adopt this joint recommendation (recommended):** record the answers of section 1 and the ladder of section 2;
keep Orthogonal Pair Memory as a named lead for the later priorities decision (section 3); keep the other leads
where section 4 puts them; **leave the programme's order unchanged, with idea 6, record envelope, next on your
separate GO.** On adoption, R-046 is closed.

**Differences from what you decided or were shown before** (each recommended for acceptance):

1. A new named lead, Orthogonal Pair Memory, is added to the list held for the priorities decision (the
   reviewer's proposal; both AIs).
2. The quantum walk, which Claude offered you as a lead on 16 December (entry 1246), is withdrawn (both AIs).
3. Claude's turn 2 overstated two points, now corrected here: degree 3 is not "out of reach" of the contract,
   only of the data; and "E_27 already holds about half" is an explanatory figure for fixed cuts, not the
   installed method's measured power (the reviewer's qualifications).

Nothing else changes: no method, result, rule or priority.

END.
