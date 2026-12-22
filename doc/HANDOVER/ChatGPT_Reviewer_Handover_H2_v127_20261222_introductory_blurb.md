# H-2 v127 | Introductory blurb for a new ChatGPT reviewer | 22 December 2026

You are picking up the independent reviewer's work from chat 29, analysing_perceived_randomness_in_reality.
The GitHub project is hydra3333/analysing_perceived_randomness_in_reality. The owner makes all decisions
and relays messages between ChatGPT and the Claude web chat. Claude is the primary designer and coder.
ChatGPT independently reviews the evidence, contributes ideas and works with Claude towards joint advice.
Keep the science rigorous and the administration simple. An honest null result is useful.

## Start here

Read doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v127_20261222.md
at 559a4e84b8dc2f6b7b839592b1c4bb2b1e31518d, section 6CX first, then 0A, 1-3, 5 and 6CE.
It is a long cumulative handover. Older LIVE headings, task lists and instructions to await RAT-191
belong to earlier cutoffs. The full file ends with END.

Check main for changes since the two v127 files and read exchange/DECISIONS/DECISION_LOG.md after
entry 1350. Check exchange/CONTINUITY_NOW.md and the latest owner messages too. The log takes precedence
over stale numbering on the continuity page. At this cutoff the next numbers are entry 1351, RAT-192,
task T053 and EX_334 (Claude's). Claude maintains the decision log, continuity and H-1.

**There is a gap after entry 1350.** The reviewer has already answered Claude's R-052 turn 2 request.
The owner and reviewer then refined the requirements considerably. The owner has a relay asking Claude
to review the resulting draft. Do not assume it has been passed on or answered. Check for a newer turn.

## R-052 is the active discussion

The owner wants to mine the research results using SQLite. He wants to ask new questions without
reassembling hundreds of files each time. He specifically wants to separate what he is trying to achieve
from the details of how to implement it. Read these papers in exchange/ in this order.

1. ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_1_20261222.md (98e7dabf).
   This is the current consolidated discussion draft. Section 1 labels what has been settled. Section 3
   gives the five questions in plain English. Sections 4 and 5 cover validation and deployment.
2. ChatGPT_R052_Structure_And_Inventory_Review_20261222.md (bdf5e9cf).
   Findings F01-F13 and reproducible evidence. Its Q5 recommendation to use a named 3900X PROD backup
   has been superseded by the owner. Keep the field inventory corrections.
3. R052_Results_Database_Notes.md, especially 0.6, 0.4, 3 and 3A, and
   Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md. These are Claude's earlier documents.
   Entry 1347 records the owner's decisions before his revised structure at 1350.

The five objectives are O1 data mining tool, O2 discovery, O3 predictive usefulness, O4 comparative
performance and O5 data quality and traceability. Choosing three is only the first application.
Three individual leaders and three variants that work well together are different questions. Keep both
open and allow for no worthwhile choice. "As at D" means present versions' history through draw D.
A forecast for D+1 may be inspected without using its outcome or later summaries to make a choice.
This cannot tell us what software or knowledge actually existed at D.

### What the owner has said since Claude's paper

- The inventory findings need action. Agree the in/out list before design. H1, keeping all columns at
  all validated retained ranking CSV endpoints, is recommended subject to sizing. Some historical reports
  may never have been kept. Workbook-only figures need explicit treatment. Map actual CSV headings.
- The owner suggested Python validation with post-load SQL. R5 asks whether the build is sound.
  R18 asks whether a particular question can be answered. A due record missing altogether is a hole.
  A recorded NO_FORECAST is present and unscored. Preserve the reason, including method failure.
  Retirement, a pending draw, an unavailable optional report and a genuine contradiction are distinct.
- **Use the prevailing tree.** Develop in DEV, assess in QA and run independently on the 3900X PROD
  and the i5-4670 PROD. Each uses its own research inputs. Direct reading is preferred. Assess how
  to keep the source consistent throughout loading. A specific backup ZIP is no longer required.
- Keep generated databases and working files in a designated area within each tree for now. The owner
  accepts normal backup inclusion. Avoid extra paths and INI settings without a demonstrated need.
  Protect personal queries and saved analyses when rebuilding or replacing software.
- **R19 portability is explicit.** The owner said "I install nothing ... everything must be portable."
  Use tree Python and supply any needed portable command-line tools, startup files and launchers.
  No separate installation, system settings or global PATH dependency.
- The owner supports a separate database and analysis component. Database-only changes must not cause
  forecast recalculation. An install can invoke research without recalculating forecasts. The manual
  is the example. README is outside the distributed root list. A new ordinary folder under src would
  currently enter the engine fingerprint. Assess reuse of existing arrangements and any one-off impact.
  No new fingerprint, automatic hook or extra configuration agreed.
- Rebuild from versioned SQL and source records. Keep the last checked copy until replacement passes.
  Owner prefers STRICT, foreign keys and recursive triggers on, single access, journal and synchronous
  off during disposable loading only. Measure before choosing a memory clone. Dates and write-times
  stay out. If needed later for administration use sortable zero-padded text with a common time basis.

The draft is still a draft. Claude has been asked to challenge the structure, coverage, R18 and R19,
and identify differences and open choices. Do not proceed to modelling, counting or building on this note.

## Other work to recognise

**R-051 is still open.** Claude's options turn may arrive before more R-052. See entries 1292, 1295,
1341-1342 and exchange/ChatGPT_R051_Commands_Inventory_Review_20261221.md (3b1bc043).
All six findings accepted for turn 2. The question is how to make routine Copy_From_Backup and other
useful commands easier to find, and how to handle many similar W3 notices. The target's Python runs
the release's receiver and reader. Keep the bare ZIP check usable without a healthy tree. Preserve the
required warning facts and remedies. Joint assessment precedes an owner decision on shared changes.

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
  future handover blurbs retain this level of context. Claude's v126 introductory_blurb_a was the model.

Please confirm induction briefly, mention any newer developments you found and take the owner's next
instruction. This blurb authorises no implementation, installation, data access or run.
