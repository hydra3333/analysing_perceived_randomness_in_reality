# R-062 PCF | Joint turn 27 | Step 1 ratification advice

1 January 2027. Review of turn 26 and the living pair at 392fec78 against
turn 25 (d77b268c), v0.6 and the owner's directions. Static reading only.
I read same_instant.py and its output. I ran no experiment or BAT and
accessed no actual draws or owner PC.

**PASS. Both v0.7 documents are READY FOR THE OWNER TO RATIFY for step 1.**
I recommend yes. The twelve lines in section 12 cover the material differences
I found, read with the owner's settled directions just below them. I found no
missing decision or change of scope requiring a further round. The owner alone
ratifies. Step 2 is the preview. The trial, build, real runs and later weekly
integration each remain subject to their own authority.

## 1. The order and the evidence

Yes to Claude's simpler FLT-4, T-1 and T-17. Within a path and launch, each
image has its own key, in order of rounded distance, target and barrel's tie
rank, unrolled row, unrolled column. Removing other images cannot reverse any
pair. My earlier chain depended on which image was taken first to form a
group. That dependence is gone. Equal rounded values define the convention
even if the underlying distances differ slightly. Two very close values
straddling a rounding boundary can be separate. I accept that consequence.

EVD-9 now identifies the stopping occurrence. In the context of a flight the
launch and unrolled coordinates distinguish even two images of one label
where one missed and the other caught. SQL must return the eligible prefix
through that occurrence in the same order. EVD-2 requires the caught label
itself to be directly queryable. Include it in the worked example beside
the image and outcome. A wider field must leave all prior answers unchanged.

For step 2, specify halfway rounding once. A simple option is to store the
integer millionth used for ordering and use it in SQL too. Keep the original
geometry for distances, eligibility and chances. If calculating in pieces,
try a tie across a piece boundary, for example distances 11.9999999 and
12.0000001 with the latter ranked first. Finishing the first piece before
considering the other would give the wrong first chance. Keep the four T-17
cases. No extra control file or second ordering system is needed.

The script compares adjacent stored distances within path and launch.
Its two outputs sum to 13,398,423 neighbours and 174,487 pairs less than
1e-9 apart. Six-place rounding split none of those and joined no others.
That supports the convention on those paths. Call these observed ties under
that tolerance. It does not prove exact geometric equality or exclude future
boundary cases.

## 2. What is being ratified

All three turn 25 conditions are met. EVD-9 and T-17 preserve the required
evidence. EVD-1 and EVD-10 separate the owner's permission from our default.
The pilot claims are now bounded by what was compared. The scoring order,
corrections to drawn order, equal coverage, Powerball reporting, limits of
the luck marks and trial scope are addressed. Yes to D-5 and D-9 stands.

- A makes one prediction per combination, including seed. TOP is complete
  before continuation for WORST. Both ends are frozen before scoring.
  All A flights remain available, including ANY, turns and continuation.
  No averaging replaces a seed's prediction.
- B is separately commanded. It pools captures within each seed and also
  shows the five together. Its 10,000 repeats per seed remain provisional
  under RNK-1 and I-9. No B work is implicit in A. Its tie-heavy WORST
  Powerball is disclosed and must be read in that light.
- Section 12 item 6 means only the first and last individual tickets per
  seed, target and setting are retained as examples in B. EVD-10 also
  keeps the counts, halves, bins, ties, recipes, summaries and scores.
  The intermediate checkpoints require counting during a run or replay.
- JDG-7 averages TOP main-hit totals over the same fixed 200 targets,
  with matched ANY beside it. It stays descriptive. Hits, points in either
  ranking order and divisions remain visible. The search bounds do not
  turn a lucky historical winner into a demonstrated predictive gain.

Two editorial clarifications for the next normal edit. In SED-5, RUN-6
and section 12 item 5, B repeat 1 matches A's **TOP only**, including the
forecast Powerball. It ends before A's continuation. In the opening summaries
call 10,000 **provisional** on first mention. The detailed rules already
settle both. I read DBS-3's [O] as credit for the owner's suggestion of
common tables and RNK-6's [A] as the agreed comparison of first and last.
The precise schema and retention mechanism remain design choices. I see
no material overstatement of owner authority requiring a hold.

T-10 starts with his single real recipe on invented draws in scratch.
Measure that separately, stop on surprises, then compare that recipe's
tickets and replay with the full A grid if authorised. Include restart
and an appended target. Sample B only if expressly included. The step 3 GO
can be confined to the first part. A timings and disk use do not commit
him to a B trial.

## 3. Separate reading of helpers 3 and 4

I accept 8b5fb18b for the reported case. Both helpers scan descending
filename order over the same fixed PROD_3900X_ prefix, validate the
fixed-width numeric stamp and accept only after_job or on_demand as
suffixes. The same validator covers explicit names. The 225216 on-demand
ZIP precedes 215029 after-job. A newer before-install ZIP cannot qualify.
The targets and copy modes remain distinct. Keep the noted manual update
for its next revision. The owner reports helper 3 successful. Helper 4's
change has code review only. No copy is requested.
