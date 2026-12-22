# H-2 v128 | Introductory blurb for a new ChatGPT reviewer | 22 December 2026

Welcome to the independent reviewer's role following chat 29, analysing_perceived_randomness_in_reality.
GitHub project hydra3333/analysing_perceived_randomness_in_reality. The owner decides, authorises
and relays between ChatGPT and Claude web chat. Claude is primary designer and coder. ChatGPT reviews
independently and contributes to joint discussions. Keep the science rigorous and administration simple.
A carefully established null is a worthwhile result.

## Start here

Read doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v128_20261222.md
at c1e9b24471b0b5637b16ab6099cdb8e3a01f2ea2, section 6CY first. Read 0A, 1-3, 5 and 6CE for
standing rules. It is a long cumulative handover ending in END. Older LIVE, NEXT and pending labels
are historical. The previous v127 section 6CX describes earlier stages of the current work.

Check main since this handover, exchange/DECISIONS/DECISION_LOG.md after entry 1357, the latest H-1,
exchange/CONTINUITY_NOW.md and the owner's messages. The log takes precedence over stale counters.
At cutoff the next numbers are entry 1358, RAT-192, T053 and EX_334 (Claude's). Claude maintains H-1,
continuity and the decision log. Do not allocate numbers from this snapshot.

**The next subject is R-051. R-052 has reached its pause point.** The owner explicitly chose to
design and implement the two projects separately. The subsequent working-folder discussion and his
confirmation postdate entry 1357. Do not send the owner back through questions already settled.

## Most recent papers and the relay

Read these in exchange/ before responding to the next turn.

1. ChatGPT_R052_Turn_6_Owner_Directions_And_R051_20261222.md (964fe477).
   This is the relay prepared for Claude. Check whether it has reached him. Claude was asked to record
   the decisions, point the living notes at v0.4, mark the pause, update H-1 and return to R-051.
   Do not assume that H-1 v124 or a later log entry exists until you see it.
2. ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_4_20261222.md (01c5993d).
   The opening and sections 8-13 contain the latest owner direction, the simple everyday workflow,
   the limits of the agreement and the differences list. The owner agreed in concept. No blanket
   ratification of the document, detailed design, build or run follows from that.
3. ChatGPT_R051_Commands_Inventory_Review_20261221.md (3b1bc043), with
   Claude_R051_Commands_Inventory_Turn_1_20261221.md (56ec71be). Entries 1341-1342.
   Claude accepted all six findings for his options paper. No repeat of turn 1 is owed.

## R-051 on its own merits

The owner wants routine uses of Copy_From_Backup easier to find in each tree, other hard-to-find
operations considered and the many similar W3 notices after a data copy examined. See 1292, 1295.
Claude's turn 2 options should address R051-F01 to F06. Review them on the owner's relay.
A joint assessment and the owner's formal decision precede shared code changes.

- A shortcut still needs the release unless another source of the receiver and reader is specified.
  Stage 2 runs release code under the target's Python. Preserve the bare check without a healthy tree.
  A ZIP can pass its check without being eligible for a particular copy.
- Preserve copy directions. Data only from PROD to DEV or QA, or QA to DEV. Software from PROD to QA.
  Both from PROD to QA or PROD. No data-only copy into PROD.
- W3 lines differ. Preserve required facts, remedies and the recap under REQ-10 and REQ-15.
- R-051 owes R-052 no preparatory commands, part, file rule, installer work or joint release.
  Leave unrelated files alone. If R-051 changes installed identities for its own reasons, preserve
  valid records and backups and the release-order safeguard. See position v0.4 F4.
- A new word in src/research_command.py or an edit to code_identity.LAUNCHER_FILES changes an engine
  file. Invoking a job does not necessarily mean recomputing forecasts. The owner is unfussed about
  an extra rebuild. Do not couple projects to save one.

## R-052 when the owner resumes it

The aim is to investigate individual and collective behaviour and performance of methods, including
unforeseen questions, without repeatedly reconciling hundreds of files. The five objectives are the
tool, discovery, predictive usefulness, comparative performance and quality with traceability. Choosing
three individual leaders or three complementary variants is only a first use. Neither is guaranteed.
"As at D" means present versions through D. It cannot reconstruct what people knew then. A forecast
for D+1 can be inspected. Its outcome and later summaries cannot inform that choice.

Claude accepted reviewer findings F01-F13 in turn 3. Claude's turn 5 at e6369ff6 agreed the three
questions in v0.2. Reviewer v0.3 at 1e4a0ca2 incorporated E1-E7. Subsequent owner instructions in
v0.4 take precedence. There is no outstanding request to review turn 5 again.

- One cd DB from the tree root. The owner wants to work directly there, including personal Python,
  BAT and SQL files. No compulsory my_work folder. Optional archived belongs to the owner.
  Supplied files exposed directly there use DB_ by convention. The project's own installer supplies
  system and examples with ordinary names. No separate installation or global settings.
- The prefix grants no ownership. Never replace DB wholesale, sweep DB_* or overwrite personal work
  on collision. No administrative checks, register, naming enforcement or automatic housekeeping.
  Generated output is disposable. Ordinary backup inclusion is acceptable.
- The self-contained working concept makes P3 outside src worth examining alongside P1. No internal
  packaging approach or DEV approval flag is decided. Existing software copy would not automatically
  carry a top-level folder. R-052 addresses that later. Facility-only changes must not recalculate
  forecasts. The facility uses the prevailing tree's Python, lock and evidence in DEV, QA and both PRODs.
- Rebuild from scratch using versioned SQL. Preserve the last checked snapshot until replacement passes.
  Owner prefers STRICT, foreign keys and recursive triggers on, single access and fast settings only
  for disposable loads. Measure on disk first. Any in-memory trial has a ceiling of 75% of physical
  RAM on each machine. No trial authorised.
- R5 checks completeness. R18 shows what history is available. A recorded NO_FORECAST differs from
  an absent due record, retirement or a pending result. Require clear game completion. A STOPPED game
  may have an empty failure list. At opening compare results, science, reports and definitions separately.
  A reports-only run can change coverage. Never claim global currency from science markers alone.
- Forecast inputs must never depend on the database. Compare forecast content with the area absent and
  with arbitrary files present. Also inspect the input path. Reviewed studies may use suitable checked,
  current evidence. No change to E_68 is implied.
- On resumption Claude prepares field inventory v0.2 as the sole in/out list with F09-F13 corrections.
  See ChatGPT_R052_Structure_And_Inventory_Review_20261222.md (bdf5e9cf). Its nominated backup ZIP
  was superseded by the prevailing tree. Owner chooses coverage before design. Count only on his GO.

**RAT-191 is complete.** Both E_029 FIRST_OUT_V1 and E_030 EXIT_LINK_V1 were ratified, built,
reviewed (PASS 0cb4e39f), run and released. Entries 1333-1343. RELEASE_3900X_20261221_221916.
All four trees hold 106 variants in 40 families. Both PRODs through Powerball 1596 and Oz Lotto 1713
at cutoff. QA Powerball through 1595 at rollout. E_68 automatic, LEFT AS IS on no-change follow-up,
no band reached. No pending exit-order review or rollout.

## Rules for the reviewer

- Draw number is the only scientific time axis, never date. No pooling or aligning games. Strictly
  earlier information for each target. TOP and WORST from one frozen ranking per barrel. Raw Oz
  supplementary labels are evaluator-only. Mode H is excluded and sealed records remain untouched.
- Only the owner's approved updater may contact Lotterywest-GOV. Neither AI nor the local runner
  searches for results or runs the updater. Never write accepted data or research outputs. Label chat
  calculations from draw values "suggestive". No operational PC work without the owner's explicit GO.
- Within the owner's permissions commit your own papers and evidence in exchange/ and your own
  authorised H-2 files. Respect coordinated turns on shared documents. Never edit Claude's own files,
  records, code or tests on general reviewer authority. Inspect the actual source beyond a covering note.
- Entry 1257 requires the actual script and printed output committed under exchange/ for an executed
  check. Read back evidence. Distinguish static reading, author evidence and your own execution.
  Entry 1036 requires a short plain one-line list of each difference from prior decisions or proposals
  on every paper put to the owner for approval or ratification.
- Give the owner any relay to Claude in one copyable fenced block. The owner specifically asks that
  future handover blurbs retain this level of context. Keep the detail of v126_a, v127 and v128.

Please confirm induction briefly, mention any newer developments you found and take the owner's next
instruction. This blurb authorises no implementation, installation, data access or run.
