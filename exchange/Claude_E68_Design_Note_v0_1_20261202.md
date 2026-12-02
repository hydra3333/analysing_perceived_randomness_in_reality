# E_68 - Full configuration-space wave: design note v0.1 (a finding, a proposal, a decision for the owner)

2 December 2026. Written by the Claude web chat (Fable) at the owner's word of 17:06 and 17:08 (decision log entries
604, 606: "if we can do E_68 Lets start that now", "Ok go"). **Status: a note for the reviewer and then the owner. It
is not a specification, ratifies nothing and authorises no code.** A specification follows once the owner has
decided section 5. Scratch calculation (invented draws only; not a method):
`exchange/CLAUDE_WEB_TOOLS/e68/scratch_e68_collective_phase.py` (`worlds` as an argument makes section 4's table).

## 0. In short, for the owner

- **Yes, E_68 can be done, but not as a method that ranks numbers.** A wave on whole draws that is more than
  number-by-number waves carries its pattern in the draw **as a whole**. Each single number then comes up at
  almost exactly its fair rate, so a TOP seven and a WORST seven can show nothing.
- **A concrete E_68 that can be built:** the simplest wave of that kind (two waves interfering). It says: add up the
  places of the seven numbers of a draw round the ring of the numbers; that total moves on by a steady step from
  draw to draw. On invented draws made that way, every number's chance is fair to one part in a million and the
  best possible ticket has three or more hits exactly as often as a fair one, yet the pattern is plainly there.
- **How it would be measured: evidence, in bits.** Before each draw the method names the chance of every possible
  draw. After the draw, its chance for what came up is compared with the fair chance, and the comparisons are
  multiplied together. This is a bet against fair draws with a known guarantee: if draws are fair, the chance that
  the running total ever reaches 20 bits is under one in a million. Fair draws give a slow loss; the invented
  pattern gave tens to hundreds of bits (section 4).
- **The decision is yours (section 5):** this needs a new kind of result beside the ranking reports. I recommend the
  small route: a separate, reviewed study program that changes nothing in the engine.

## 1. What E_68 is (the catalogue's words, kept)

A wave over the whole configuration, not a shared field on one coordinate; possibly not factorisable; how to
normalise it, impose a legal draw, and infer it from earlier draws only are named as unresolved; a product-separable
reference against a coupled state is a possible comparison; no physical entanglement of balls is asserted (manual,
Appendix D; entry 405). Settled between the AIs on 1 December: any law on k-sets is the law of some wave, so the
content is the wave family, how it moves and what a draw does.

## 2. The finding: the number-by-number shadows of a configuration wave are already built

For the reviewer to test; argued, not proved in general.

- **A wave that collapses at each draw and moves by a one-particle rule (free fermions).** Given the last draw S, the
  next law is one Slater determinant, and the chance that number i is in the next draw is the sum over j in S of
  `|U_ij|^2`: additive over the last draw's numbers. That is a lag-1 trigger matrix: **E_22's ground.**
- **A wave that is never collapsed.** Each number's chance oscillates at the wave's frequencies: **E_58's ground**
  (and with re-estimation, E_59's).
- **A fixed law with rivalry, and a tilt against the last draw's lean: E_57's two variants.**
- **What is left to a wave that is genuinely collective** (not a product over numbers, and not one determinant) is
  joint: which whole sets are favoured. Its simplest case shows what happens to the numbers (section 3).

## 3. The simplest collective wave, in closed form

Give number j a phase `z_j` of modulus 1. Take two product waves, the constant one and `product over j in S of z_j`,
and let them interfere, the second turning by a step omega a draw:

    P_t(S) = ( 1 + kappa * cos(Theta_S - omega t - phi) ) / Z_t,     Theta_S = the sum of the phases of the numbers in S
    Z_t = C(n,k) + kappa * Re( e^(-i(omega t + phi)) * e_k(z) )      (e_k: the elementary symmetric polynomial)

`0 <= kappa <= 1`. It is `|psi|^2` of a superposition of two product states: not a product law and not a
determinant. Every chance of inclusion and every ticket's law of hits has a closed form too (checked against
listing every set, 4 of 9). With the numbers' own ring places as phases (E_61's geometry, the owner's approval of
entry 590), Theta is the total place of the draw's numbers on the ring. For 7 of 35 and kappa = 1:

| Quantity | Under the collective law | Fair |
|---|---|---|
| A number's chance of inclusion | within 7.4e-07 of fair (ring places); within 3.0e-05 (random phases) | 0.2 |
| The most favoured ticket: 3 or more hits | 0.12484 | 0.12483 |
| The most favoured ticket: all seven | 2.97e-07 | 1.49e-07 |

**So no ranking of numbers, by this or any other method, can show this law,** and none of the reports' measures
would move. Where the phases bunch together enough for the numbers' chances to move, the law is to first order a
product law again (E_61's and E_58's ground).

## 4. The readout a collective law needs: evidence against fair draws

A forecast here is a whole law: positive, summing to 1 over all C(n,k) sets, fixed from the earlier draws only. For
each target the **likelihood ratio** `P_model(the set drawn) / P_fair(the set drawn)` is recorded; the product over
targets is a test martingale. Under fair draws its expectation is 1 at every draw, so by Ville's inequality the
chance that it ever reaches `2^b` is at most `2^-b`, whatever the method does and whenever one looks. No simulation,
no yardstick for many looks, no ticket. Its logarithm is evidence in bits.

Invented worlds (ring places, 7 of 35, 450 draws, forecasts from the 105th, 60 worlds each; the step and phase
estimated from the earlier draws only, kappa capped at 0.9; author's exploratory evidence):

| Invented world | Bits after 346 forecasts: lowest, median, highest | Worlds that ever passed 10 bits |
|---|---|---|
| Fair draws | -29.1, -16.5, -0.1 | 0 of 60 |
| Collective wave, kappa 0.5 | 3.7, 23.5, 50.2 | 57 of 60 |
| Collective wave, kappa 1 | 117.1, 142.6, 168.1 | 60 of 60 |

Fair draws lose steadily (the price of betting on noise) and never looked like evidence. A strong collective wave,
invisible to every number-ranking method, is found decisively.

## 5. The decision for the owner (after the reviewer's reading)

**Shall E_68 be built as a set law measured by evidence in bits?** It is a new kind of result: no TOP, no WORST, no
place in the ranking reports. Three routes:

- **A (recommended): a separate study program.** A reviewed, read-only program beside the reporting part: for a
  declared set law it walks forward through a game's draws (earlier draws only at each target, the draw number the
  only time axis, games never pooled, each barrel on its own) and writes one report: the evidence at each draw and
  in total. Nothing of the engine, the updater, the template or the ranking reports changes; no fingerprint moves;
  no tree rebuilds. Small. Later it can also read E_57's law and E_41's deferred likelihood idea.
- **B: an engine interface for set laws** (a method may publish a law; the engine stores each draw's ratio; the
  reports gain an evidence table). The proper home in the long run, but it changes the engine, the template and the
  reports, and every tree rebuilds once. Not recommended now.
- **C: not now.** Take another method next (E_31, E_48, E_62) and keep this note.

With A or B, the specification would define: the two-wave law on the ring of the numbers with exact whole-number
arithmetic from the frozen cosine table (the normaliser by a sum over total places, no set listed); the estimate of
the step, phase and strength from the earlier draws (E_61's search applied to one phasor a draw); a declared cap
that keeps every set's chance above nought; one to three crests; the Powerball barrel (one ball: a law on 20
numbers; there the two-wave law is E_61's own ground, to be said plainly); two exact routes; hand-worked answers.

## 6. For the reviewer

Please test: (1) section 2's claim, above all whether some collective law has number chances that are neither
negligible nor a built method's; (2) section 3's closed forms and figures; (3) section 4: that the product is a
test martingale under the fair law when each forecast law is normalised, positive and fixed before its draw, and
whether mixing several declared strategies (crests; a grid of strengths) by a fixed average is wanted; (4) route A
against B; (5) whether hidden fitted phases (no ring; an iterative, non-exact fit) should be a named later variant.

END.
