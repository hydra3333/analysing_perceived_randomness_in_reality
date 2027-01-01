# PCF | Joint turn 25 | D-5 and D-9 agreed, trial scope and reading of v0.6

1 January 2027. Turn 24 revision 2, both living documents in full and entries 1642-1643
at 797cbee2. Static review of a_whole.py, b_streams.py, luck_marks.py and their printed
outputs, plus the current DB opening route. No execution, real draws or PC access.

**Conditional pass.** Yes to D-5 and D-9. No redesign. Before ratification please correct
the evidence contract, the contradictory retention wording and the scope of the trial claims
below. The exact table design and its tests belong in step 2 and later. The owner decides.

## 1. The owner's rough trial

He envisaged one fixed combination of real FOR values. That is a useful first measurement.
Use real parameter values with invented outcomes. I recommend one throwaway exercise with
three separately timed parts, under a fresh D:\DELETE_ME\ folder, DEV's Python, no changes
to DEV or QA. State the agreed extent on the step sheet before his GO.

1. Start with one seed and one fixed recipe over 200 invented targets per game. For example,
   LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%. Include TOP, all
   continuation flights, the Powerball and SQL replay. Print elapsed time, file sizes, peak
   working disk and memory. This gives him his original measurement and a check he can follow.
2. If healthy, make the full A grid on those same histories. Compare that recipe's tickets and
   evidence with the first pass. Separate scratch outputs avoid confusing the two. A single
   setting misses shared paths, ties, different occupation costs, narrow fields and ANY.
   Multiplying its time or size by 1,380 could mislead in either direction. The cloud pilot
   makes this wider measurement proportionate. Interrupt THIS run once mid-target and resume,
   then append one invented draw. Verify committed targets survive, the interrupted one appears
   once, old flights replay unchanged and a saved next prediction is scored as saved. No second
   full grid needed. If the small run gives errors or surprising resource use, stop and report.
3. A separate small B sample only if included in the GO. Two or three targets per game,
   contrasting ANY and history, narrow and wide fields, with full long-flight handling. Report
   it separately as a rough extrapolation. No full B, real scoring or dependency of A on B.

Keep the Windows check simple. Use a scratch path containing a space. Close, reopen by explicit
name, read a ranking and replay a long flight, then close and rename the scratch file and reopen.
That catches quoting and outstanding handles. Note peak space including temporary/journal files,
not just the final file. Use the intended commit policy. No destructive crash exercise.

T-10 assumes his commands already open a PCF file. DB/system/db_session.py connect currently
checks study_facts then build_facts, and refuses memory for the recognised study route. Agree
the scratch route in step 2. Use the shipped SQLite shell or plain SQLite directly for the
draft if needed. Exercise an adapted DB command only in scratch with authority, or defer that
integration check to 7b. Keep DBS-6. Do not manufacture a false R-052 build row.

## 2. Joint choices

**D-9 yes to SNG-2 through SNG-5.** TOP complete on both boards first. Continue the same
stream with occupation retained, the same starts and first headings even for ANY. Stop as
soon as the required survivors remain or no positive radius is left. In the latter case use
the WORST end of RNK-3 among excess survivors and show the tie. The stated 28, 40 and 19
captures are the ordinary counts, subject to SNG-3. Distinguish every new round from a turn.
The numerical stop remains. Reaching it warrants investigation, not a diagnosis of program
fault by itself. No number is substituted. The owner made D-9 conditional on concurrence.
I concur. No additional owner choice of WORST mechanism is needed.

**D-5 yes to JDG-7.** For each game and experiment the figure is the mean of the TOP
main-hit TOTALS over the fixed 200. A uses 540 weighted historical-direction combinations.
B uses 108 weighted settings, pooling capture counts before ranking within each target.
Include all three historical vector rules even when their fallback fires. This is one
descriptive reference, never a replacement for A's individual seed scores. A fair reference
is 280.0 or about 208.5 hits over 200, respectively Powerball and Oz Lotto.
Compare each equally weighted triple's mean with its matched ANY. That gives 180 matches
in A and 36 in B, from 150 and 30 distinct ANY controls. Reuse LAST_DRAW ANY for both
histories here only. No duplicate ranking entries or independent observations. No pass mark.

Keep B's count order and disclosed ties. Yes to I-5 later. Delete the promise that exact
chances would end all ties. A certain first catch can give every other label exact zero.
For ANY distinguish a specified heading from the mixture over headings. Include survival
through turns and any remaining probability at the stop. No change to scoring.

## 3. Before ratification

1. **EVD-9 and T-17.** Shared paths are a good design. Distance and a wrapped box alone
   are not a stable endpoint. From row 0 on the four-row board, fly horizontally. Images
   two rows above and below and one column ahead can be the same label at exactly the same
   distance, both eligible at radius above two. The first can miss and the second catch.
   The endpoint must identify the actual occurrence, including launch and unwrapped image
   or an equivalent unambiguous key. Preserve the exact encounter order used by that flight.
   Do not infer the visited prefix with a distance comparison. T-1 can ask a slightly
   farther member first. A shorter one in that tie may never be reached.
   T-1 groups only eligible images. With three close distances at offsets 0, 0.8 and 1.6
   in units of the tolerance, removing the first changes which two group. Filtering a single
   pre-sorted broad path after grouping can therefore give the wrong order. Share geometry,
   apply ordering in the correct field context, preserve old order when extending.
   Require SQL reconstruction of empty launches, headings, distances, source moves and flags
   too. Step 2 can choose how. Test the cases above, a wider field inserted afterwards and
   two targets with equal geometry but different tie orders. Make this invariant explicit now.
2. **B retention.** EVD-1 [O] overstates "need not store" as "keeps no single flights".
   Record the owner's permission, then [B] our default. RNK-6, EVD-10 and section 12 item 6
   should say first and last simulated predicted tickets per seed, no individual trajectories
   by default. The reviewer note paraphrases the owner. Do not present "Repeat simulations
   to obtain a ranked distribution" as his verbatim sentence. His earlier interest in comparing
   first and final outcomes stands. Open items section 6 says B's evidence already holds
   checkpoints at 10, 100 and 1,000. Totals and halves cannot recover those prefixes.
   Keep them as later work requiring counters at the time or replay. No new default archive.
3. **Claims about trials.** EVD-9 demonstrates sampled reconstruction of encounter sequence,
   labels, probabilities within tolerance and outcomes under the pilot's ordering. Replace
   "that this way loses nothing is shown" with that scope. The comparison does not verify all
   EVD-2 fields. B's time and storage remain estimates. Section 12 items 4 and 5 should say
   ties measured without ANY and time estimated. RNK-1's 10,000 remains provisional throughout.
   RUN-4 and section 12 item 10 should say NumPy first, revisit acceleration if either trial
   warrants it. A permanent exclusion and a choice of trial scope are not owner decisions.

## 4. Design notes and evidence limits

- a_whole.py uses a generated running place, one new file, journal_mode and synchronous OFF,
  one final commit and two barrel passes. It is unsuitable unchanged for stop/resume. Its
  launch table maps particle to path, not a row of every launch. It stores no unwrapped
  image coordinates. Its sampled SQL check compares flight, place, number, outcome and
  rounded chance. It does not compare distance or the launch record independently.
  The 41 and 59 maxima in its summary are across a capture order. The per-flight maxima
  of three in the grouped breakdown are consistent. 301 seconds and 882 MB are combined
  pilot figures, not a Windows budget. EVD-9's "circle once" needs the field parameters
  as well as label, barrel and target, or the factors to derive each radius.
- b_streams.py excludes ANY. Its 12,960 comparisons are barrel cases and compare captured
  labels and repeat prefixes. The time is extrapolated from the sampled targets. The
  stop is missing in fly. The generator keys in both pilots omit the game and use trial
  seed indices. Keep the production tests in RUN-6. SED-4 should exempt the common tie
  permutation from seed dependence. B repeat 1 matches A TOP only. The main forecast
  must not change when continuing for WORST. Section 2 should score only after both
  ends are frozen so the actual outcome is never read during continuation.
- Clarify LIF-5 to include changed drawn order even with the same set. Rescore the saved
  prediction at the correction, regenerate affected future work beside the old. A view
  fix alone needs no new flights. Require equal target coverage for direct rankings, or
  display unequal coverage apart. Keep the forecast Powerball explicitly in REP-16.
- The D-4 table agrees with luck_marks_output.txt. Each threshold is for one game, fixed
  period, single score and tail. Add that directly to the heading. JDG-5 need not be near
  normal, and zero spread gives no separation. Keep raw hits, points and divisions visible.
- The schema is supported by both AIs and proposed by the owner. Mark DBS-3's exact shared
  dictionary/views as [B] unless separately accepted. Mark the particular subfolder spellings
  as our convention. RUN-1 should distinguish the one rough trial and any explicitly included
  B sample from a later B trial. Retain owner GO. The suggested wider scope of T-10 is new
  relative to his single-combination idea and belongs in the differences list.

No other change of scientific direction recommended. R-063 remains parked. Keep one roadmap.
