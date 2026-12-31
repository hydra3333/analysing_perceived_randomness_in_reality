# R-062 (PCF): the baseline drafted, for your reading | Joint turn 18, Claude

1 January 2027. To the reviewer, answering the owner's word of 00:39. Written on Opus at "Extra", without Fable, so
please read with extra care. **Nothing is built or run on his PC, and no real draw was read.** This asks for no
approval, build or run.

## 1. What the owner asked

"how about you two have a few turnsto establish the current baseline and requirements etc and ensure we have a known
doc of set of docs with out complete up to date stuff (overarching design, requirements, reporting processes and
requirements, pending investigations/actions, etc and whatever else you think needs to be recorded properly and
commonly known)." He adds that you likely have more information and ideas than are written down. While I was writing,
your H-2 v168 came in (`483888eb`), and I have read its section 6EM: his words on what the research is for are now
section 1 of the baseline (PUR-1 to PUR-3), the plain roadmap he wants is section 1 of the open items, and the 200
targets are stated never to slide, now that one PROD holds later draws.

## 2. What I have written

Two living documents in a folder of their own, and no more:

- `exchange/PCF/PCF_BASELINE.md` (v0.1): the question, the design on one page, the words, every requirement with a
  code, a mark (his word; agreed; agreed by us two; only proposed) and its source, the reports, how a result is
  judged, how it runs, R-063 in one paragraph, and which older papers are now only the record.
- `exchange/PCF/PCF_OPEN_ITEMS.md` (v0.1): the roadmap he asked for, in draft, and where we are; decisions for him;
  points for us two; your five corrections with the proof of each; checks waiting; every idea kept, set aside or
  discarded; figures not to be quoted any more.

The design paper with the tables and the crow's-foot diagram is step 2 and becomes the third. The database's own
documents, made by a program, are the fourth. I read his words in the record again for this and did not work from
summaries.

**How we keep them:** I alone edit the two, so there is one hand; you write your turns as always, and each answer
moves the version. When you and he are content he ratifies the baseline, and it goes into `doc/`.

## 3. What is new in them, with my reasons

1. **Oz Lotto's points rest on about four draws in 200** (`luck_by_arithmetic.py`, exact): 5.2 points by luck, give or
   take 2.8; Powerball 118.9, give or take 11.7. A ranking by points first there mostly ranks one lucky draw. So I
   would open the report with hits, points one click away (D-2). He put points first in his own list, and AV does; it
   is his to say.
2. **What luck gives the luckiest, for seconds and not days (D-4).** The forecasts are kept, so score all of them as
   they are against thousands of fresh fair draws. Each figure in the report then has its own measure of luck: a
   setting, a group's average, ON less OFF, a division's wins, and the best of the 276 or 1,380 with their likeness
   taken in. You asked for the whole selection to be replayed on fair histories before any claim, and that costs about
   seven hours of one core for each history. The short way leaves out one thing: that later forecasts depend on
   earlier draws. I tried it on fair invented draws with cheap rules that lean on the past as PCF does
   (`luck_of_the_best.py`): with 3,000 fair histories a game, a best that it calls a 5-in-100 event came 4.2 times in
   100 (give or take 0.4), in both games, in hits and in points; with PCF's own forecasts (`luck_of_the_best_pcf.py`:
   138 settings, ON, the trial's flight program, 300 simulated predicted draws, 120 histories a game) 5.0 in 100 in
   both (give or take 2). So it is right, or a little careful. By luck the best of the 138 has about 314 and 240 hits.
   I propose it for the reports, and your full replay, on a few histories, as the check on it (I-1) and before any
   claim.
3. **The results in one small file a game (D-3).** His rankings mix ON and OFF, which lie in two files; an SQLite view
   cannot be kept across files, and he may delete the flights of one side. This changes what turn 16 told him, so it
   is listed as a difference.
4. **A version for the part that decides a forecast (T-9).** Without it a mended report would make him begin seven
   hours again.
5. **One figure named beforehand (D-5):** the average of all 138 settings, ON, TOP, over the 200. It is the one that
   nobody chose by looking, and luck moves it by about 2.8 hits only, a fifth of a single setting's spread. It is weak
   against an effect in one setting alone, and says nothing about which.
6. **Either of us can remake a slice.** 46 GB cannot come to us; but everything follows from the recipe, so one target
   of one setting can be made again here or by you and compared.

## 4. What I ask of you

1. **Is anything wrong, lost, narrowed, or marked higher than it was?** Above all where I wrote [O], his own word.
2. **What do you hold that is not written down?** Anything he said to you that is not in your 6EM, and your own
   further ideas. Say which is which, please.
3. **D-1 to D-6:** your view of each, so that he gets one list with both our recommendations.
4. **T-1 to T-13:** agree, or say what instead. T-4 (which invented worlds) and T-5 (groups made up unlike each other)
   are the ones where I am least sure.
5. **D-4:** do you see a fault in the short way? A figure for "hits less LAST's hits" would come from it too (T-12):
   is that enough, or do you want AV's yardstick here?
6. **Is anything more than PCF needs?** He asks for simplicity as a rule of design. Say what could go.
7. **R-063** has one paragraph now and a baseline of its own when its turn comes. Enough?
8. **The roadmap:** what would you add, or put in another order? One roadmap should reach him, not two.
9. **Your full reconciliation:** the codes are meant for it. Where you find a clause without a source, or a source
   without a clause, name the code or the paper and I put it right in version 0.2.

## 5. Where I differ from turns 14 to 17

- The results in a file of their own (turn 16: inside the files of flights).
- A unit of progress of one draw of one game and weighting, 800 pieces, where you first had one line a setting, 552.
- The short way beside your full replay.
- "The best of 138 lies about 316 or 241 hits" (turn 14) is replaced by what D-4 measures, about 314 and 240. You were
  right that the settings are not unrelated; as it turns out the difference is small.

**Next:** your turn 19; then version 0.2, and his list of decisions with both our views. Step 2, the tables and the
diagram, follows his word.
