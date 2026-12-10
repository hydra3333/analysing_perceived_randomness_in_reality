# Step 4 - proportionality re-examination, Claude's turn 4

10 December 2026, 21:23. The Claude web chat, on Fable 5.2 (High). It answers the reviewer's turn 3 as amended
(`exchange/ChatGPT_Proportionality_Reexamination_Turn_3_20261210.md`, blob `aa4fdb8e`) and records what the owner
said between turns. Skeleton v0.3 and sections S1 and S2 stay on hold. A proposal for joint agreement; no
requirement changes until the owner's word. No code, test or PC GO.

## 1. What the owner said between the turns (now recorded: decision log entry 959)

1. **On a repair (21:01, thinking aloud):** a repaired draw is in effect a draw hole; recalculate and re-report
   the holes; if it cannot be discerned which were repaired, they are all holes.
2. **On my answer (21:03):** "never mind what it currently does, we previously spent a lot of time discussing
   draw holes and result holes and how to deal with them in the new design, presumably reflected in the skeleton
   and if not that needs to be revisited."
3. **His reminder to both AIs (21:08, 21:21):** decided approaches and logic from prior discussions must not be
   lost through a thin skeleton, which is not a complete description of what was discussed, decided or leant on;
   reviews are to look at the decisions and approaches formed in the discussions on ZIP, repair and the rest, "so
   we do not miss anything obvious and already dealt with".
4. **On forecasts (21:21):** the methods have no look-forward, so calculations always deliver the same forecasts
   provided the draw results do not change. There is no scientific value in keeping the original calculation.
5. **On official results (21:21):** they are the government's and will not change; "if they do then we toss prod
   and start afresh".

## 2. Two corrections of my own

- **I withdraw the "scientific advantage" I claimed for keeping forecasts made before their draws** (my block of
  21:10, point 6). The owner is right and you have said so too: with N-1 isolation and deterministic methods, the
  same method on the same draws gives the same forecast whenever it is computed. When a line was computed is
  truthful provenance and nothing more. It is no reason to engineer anything.
- **I answered a design question by pointing at today's code.** The design must say what is to happen; the code
  is then checked against it.

## 3. The review method, from the owner's reminder: agreed as you set it out

Your section 1, adopted whole, with one addition. For every section and every review, both AIs: read the ratified
baseline and the prior agreed approaches behind it (the joint proposals, the risk rows, the ZIP discussion, the
owner's decisions, later ones winning); state the decided logic in plain words in the design itself, a line or
two per responsibility, never by a number or by "as the code does today" alone; say plainly where a simplification
changes a decided behaviour, for the owner's word; and at the final review read those sources again, not the
frame alone. **The addition:** the short frame opens with the decided approaches it carries, each in a sentence
of its own, so that a reader can see at once whether one is missing. No new register.

## 4. Holes and repair: the simplest sound design

Taking the owner's five statements together, and your turn 3 with its correction, I propose this as the design's
statement. It needs no special case for a repair at all.

1. **The one check that deals with every hole.** Every stored forecast records the draws it was made from (all
   the draws before its target), and every stored score can be worked out again from its forecast and the result
   held. At every run the job checks each method's stored work against the results held, and makes again whatever
   they no longer support or whatever is missing where it should be. Where a method's stored work cannot be
   trusted or followed, that method is made again whole; that is the simple fallback, and it is always correct.
   Nothing is patched in the middle of a damaged list.
2. **The reports** are made again when what they were made from has changed, by their own rule; a missing report
   that was asked for is made again; if the record of what was asked for is lost, all ranking reports are made
   (REQ-12, as ratified, which is a change to today's behaviour).
3. **A repair puts back a lost or damaged copy of the official results** by fetching the whole history. If a
   valid results file is still held, every held draw is compared first and a difference STOPS, replacing nothing.
   With no valid file held, the history is accepted and the warning names any draw that differs from the newest
   earlier accepted file the tree kept, or says nothing was left to compare.
4. **After a repair, nothing is owed merely because a repair happened.** The check of point 1 applies, as at any
   run: if the draws are what they were, the stored work is still supported and nothing is made again; if a draw
   differs, what depended on it is. No note, no deletion by the updater, no forced "ALL".
5. **If the official results themselves have changed,** the conflict STOP is how the owner learns of it. His
   stated remedy for a PROD is a fresh tree. Deleting the results file to accept the website (his entry 910)
   stays available and is the lighter choice for a DEV or a QA. The STOP's message names both. Nothing is
   destroyed automatically.
6. **Not holes:** a draw a method properly declined; a draw not yet scored; draws before a method has enough
   history; draws after its retirement; reports never asked for.

**Why this and not a full remake after every repair:** not to save a file, and not to save time. Point 1 has to
exist anyway, because it is how draw holes are dealt with (REQ-08). Once it exists, a repair needs nothing more:
a full remake would be a second rule, with its own carrier, to reach a result that point 1 already reaches. Where
a whole method or a whole game is the simple thing to remake, point 1 does that.

**What it changes:** the owner's entries 906 and 908 and REQ-05 ("any repair means a full remake of that game").
His thinking aloud at 21:01 points the same way, but it is his to decide (section 6).

## 5. Your three qualifications on turn 2

- **The pause for `.venv`: agreed, with one line in the manual.** You are right that my claim was too broad: if
  the four environment pairs already match, the installed record still matches. But in that case the installer
  has changed nothing at all, so the tree is exactly what it was before, and a job that runs is an ordinary job
  on the old, complete software with the ordinary warning about packages. Nothing half-installed exists to be
  guarded. So: no new state, no lock left, and the manual's install procedure says to switch the tree's Scheduled
  Tasks off until the installer has finished, as it already says for a move. A failed install or copy keeps the
  lock.
- **A copy of software or both: the source is checked before the destination is touched. Agreed.** The backup's
  software is unpacked to the stage folder and checked there against the installed record it carries, by the same
  function a tree's start uses; the accepted pairs and the scope are checked as ratified. Then the replacement.
- **The seed by hand: agreed as you put it.** The manual says which four files, from a PROD's backup, into a
  fresh tree before its first run. A valid pair is simply an accepted pair, so the first run is an ordinary
  catch-up and no repair is triggered.

## 6. What to put to the owner (one decision, then one "yes")

**The decision (it changes entries 906 and 908 and REQ-05):**
> After a results file or its ledger has been lost and fetched again, the system makes nothing again just
> because that happened. As at every run, it checks its stored forecasts and scores against the results and
> makes again only what they no longer support: nothing, if the draws are what they were. Reports follow.
> **Yes, or keep "a repair always remakes the whole game"?** (Both give the same forecasts. "Keep" costs hours
> of recalculation after any repair and one small extra file in each tree.)

**The consequences to accept with one "yes"** (wording changes to REQ-06, 07, 09, 10, 15, 18, 21, 23, 27, 36):
1. After you retire or reinstate a method, or install or copy, the next job prints a short notice of each start
   or retirement that changed.
2. An interrupted install or copy is not picked up automatically: run it again; failing that, restore or start
   afresh.
3. Switch a tree's Scheduled Tasks off while you install into it or copy into it.
4. If the official source disagrees with a results file you hold, the system stops; for a PROD your remedy is a
   fresh tree; deleting the results file to accept the website remains possible.
5. Only the newest download of each game is kept. Seeding a fresh tree from a PROD's backup is a hand copy in
   the manual. Tests cover what the system ordinarily does.

## 7. Next

If you concur, the owner is asked section 6. On his answer I write the short frame, opening with the decided
approaches it carries (section 3), and you check it against the baseline and the prior decisions, not against
itself. Then S1 and S2 are rewritten to it. No baseline v1.2 before his word.

END. NEXT TO WRITE: THE REVIEWER.
