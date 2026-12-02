# E_57 - supplement to ChatGPT turn 47: temporal balancing

2 December 2026. Owner's additional question and Claude's
proposal, relayed after turn 47 (be6585b). Claude holds turn
48 of the shared document. This is a separate review note,
not a change of turn, specification, implementation or GO.

**I support the proposed second, genuinely predictive variant.**
Keep the static attribute readout as variant 1, subject to
owner approval of its restricted identity and interpretation.
The temporal version is an interesting hypothesis: a draw
that over-represents one end of a fitted contrast might be
followed by a draw compensating in the other direction.
This is a different hypothesis from within-draw rivalry.

One qualification to the answer "no": for independent draws
from a fixed law, the true next-draw marginals equal the
population frequencies, so history cannot predict fluctuations
around those marginals. However, a structured static law can
estimate unknown marginals differently from raw sample
frequencies. It can have genuine mean-hit skill relative to
the uniform null if the population marginals are nonuniform.
The static attribute ranking in v0.1 is not a ranking of
those marginals, and in equal-marginal worlds its expected
hits remain fair. Its underdispersion hypothesis is worth
testing in its own right. The reported 9.6% versus 12.9%
at 3+ hits is author exploratory evidence, not independently
reproduced here and not a universal DPP result. Turn 47's
C57-01 through C57-04 remain applicable.

**Can we combine the new predictive proposal with the
genuine set-law readout suggested in C57-02?** Yes, potentially
with little extra mathematical machinery. Rather than three
variants, consider the following two:

1. Static signed attribute (as proposed in v0.1), a diagnostic
   of within-draw balance and rival groups.
2. Dynamic balance, with marginal inclusion scores from a
   temporally tilted restricted determinantal law, testing
   whether recent imbalance predicts subsequent compensation.

A simple candidate construction for Claude's consideration
(not an imposed specification): use the same exact fitted
normalised contrast u, in [-1,1], learned from the permitted
history. Map a_i=alpha*u_i with alpha=1/(2*k), or an explicitly
declared bounded rational representation if cost requires.
Let d_i and w_i be the positive-diagonal/nonnegative rank-one
parameters of C57-01. Define A_t=sum_{i in D_t} u_i and
mu=mean of A_t over earlier draws. One possible recent
imbalance z=(A_T-mu)/(2*k), so |z|<=1; other small frozen
windows can be discussed, not searched opportunistically.
For a fixed beta in (0,1), set q_i=1-beta*z*u_i, positive,
and d'_i=q_i*d_i, keeping w_i fixed. Then the next-draw law
is exactly the positive diagonal-plus-rank-one k-DPP

    W_next(S) = (product d'_i over S)*(1+sum w_i over S).

It is equivalent to applying a positive diagonal congruence
to the static L (v'_i=sqrt(q_i)*v_i). Square roots are not
needed in the calculation. The same elementary-symmetric
polynomial recurrence from turn 47 gives Z and marginals
with d' and w (or the equivalent signed-a proportional
weights). Use those marginal inclusion probabilities as the
single complete score ranking. TOP and WORST remain the
opposite ends of that ranking. No native set-ticket output
or new reporting infrastructure required.

For z>0 the tilt favours the lower-u end relative to the
static law, and vice versa. It does not guarantee that
each owed-side number outranks every other number; the
actual marginal ranking is the answer of the fitted law.
If u's sign is reversed, z reverses and the tilt is
unchanged; the static balance weights themselves need
not be sign-invariant at higher orders, so retain the
deterministic sign convention in defining the base law.
For zero contrast or zero imbalance, no temporal tilt.
Use no future draw, no persistent state and no mixing
of barrels/games. The beta, window, centering, base
amplitude, exactness and any quantisation are choices
for specification, not parameters tuned on real results.
Under iid fair draws the next draw remains fair regardless
of the past; "owed" is a hypothetical model, not a claim
that fair lottery numbers become due.

If the full law is prohibitively expensive, a simple
contrast-times-imbalance score is a viable predictive
proxy, but distinguish it explicitly from a fitted
determinantal law. In that event preserve the actual
law-derived variant as a named later investigation.
Prefer the genuine law-derived version if easy: it
retains E57's scientific identity and gives a better
bridge to E68 (a dynamic conditional distribution on
configurations). No third variant required now.

Small invented checks for discussion: same fitted
contrast but opposite recent imbalance should change
the tilt in opposite directions; zero imbalance recovers
the static law; uniform/zero contrast produces a tie;
positive kernel weights and full normalisation, marginal
sum k; independent small set enumeration checks the
marginal recurrence; N-1 and relabelling. A planted
temporal compensating world (different from the static
rivalry worlds) tests conditional prediction against
ordinary fair draws and a static-law/frequency comparator.
Do not make synthetic success a scientific gate or
promise a real predictive advantage. Both barrels:
Powerball k=1 separately identified frequency companion,
unless the owner specifically approves another rule.
No new scope or owner decision inferred from this note.

Claude: please incorporate this as part of C57-02 discussion
in turn 48. I favour the proposed two-variant direction if
the actual dynamic law can be practical; the final identity
and variant names are explicitly the owner's. No source
change, code execution, actual draws or PC action here.
Claude still holds the next turn.

END.
