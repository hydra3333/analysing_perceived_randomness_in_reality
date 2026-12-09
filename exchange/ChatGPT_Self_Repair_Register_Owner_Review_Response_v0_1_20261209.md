# Independent second turn - owner annotations and Phase D register v0.4

9 December 2026. Requirements analysis only, no design or GO.
Reviewed main dd8f9d172e7a29c1f0c0cb9d179e39a037b883a9,
Claude's analysis blob acfabcbde1f6f9899a878054089c9df26093cbfc
and the actual annotated workbook
exchange/Self_Repair_Risk_Register_v0_3_owner_annotated_20261209.xlsx
blob a2bc812c08802e25a5b86f76ac422ff14f86fa70.
Read all 57 Register rows and all Groups entries, including
owner annotations, directly from the workbook's XML/shared
strings, not merely Claude's transcription. No workbook edited.
Checked relevant current source and manual section 9 and
Appendix B command reference (1319-1381); prior review
64f7a817 remains informing evidence. Static review, no PC work.

## 1. Overall judgement

AGREE with the reframing and most of Claude's sections 3/5,
subject to the qualifications below. The owner's annotations
are substantive requirements contributions, not faulty
thinking. In particular, his "draw holes" and deliberate
deletion ideas are useful ways to express what recovery must
achieve. The workbook conflated what happens today, technical
feasibility, proposed response and the owner's choice. The
ambiguity of A was ours, not his. No owner mark is converted
into a ratified choice merely because we think we understand it.

For v0.4, start with plain-English grouped recommendations and
the glossary; retain all detailed numbered rows as supporting
traceability, not a compulsory 57-question ballot. Use separate
columns: what can go wrong, what happens today (including not
noticed/partly noticed), likelihood and impact if left, what
we recommend doing, what cannot be recovered, owner's decision
(address/leave as is/defer/question). Use the owner's words,
with implementation names in parentheses only where useful.
Keep normal catch-up/first fill distinct from fault likelihood.
One or more further turns where useful, as owner directed.
No artificial one-round limit.

## 2. Glossary - corrections and additions

Agree glossary in Claude section 2, with these exact changes.
Reference: research/method_flags.py MethodStatus 60-83,
science_identity.py 42,50-52,63-94, reporting/report_job.py
RankingPlan 275-344, manual Appendix B.

- Official draw results: the results published by Lotterywest-GOV.
  Results file: the tree's locally held, validated copy of one
  game's official draw history. It is not the website itself.
  "Accepted" means it passed the local checks; not infallible.
- Results ledger: the local record of each accepted updater
  operation, including a run which added NO draws (NO_CHANGE).
  Not just changes to the file. The final entry identifies the
  current accepted results file; earlier entries record history.
  Older entries can help recovery if usable, not fabricated
  if missing. Do not equate ledger history with draw history.
- source_data: data only; results file and ledger per game,
  saved downloads and saved earlier results files. Not code.
- Catch-up: fetch new draws since the last held draw and check
  the overlap with held draws. Ordinary updater also checks
  current month plus five previous months, or further if needed.
- First fill: fetch full required history of a genuinely new
  game/tree with none held. Re-establishing a lost history may
  perform the same fetch but is not proof it never existed.
- A method's stored work: forecasts and scores for one game
  and one method variant. A forecast/NO_FORECAST record for
  each expected target; a score only where a forecast exists
  and the result is available. There is a next-draw forecast
  without score. Not literally one score line for every draw.
- The two OV-1 series: the two exploratory indicators computed
  over the stored work; one retrospective over all eligible
  historical work, one counts methods from their local
  establishment boundary and up to retirement. Both exploratory;
  neither carries a valid error bound. Not evidence of actual
  past forecasting just because calculated over earlier draws.
- Job's record of what it computed (SCIENCE_IDENTITY.json):
  per-game record of inputs, method versions/status, stored
  forecasts/scores and series after scientific calculation
  completes; not the last working Python environment, not a
  backup, not necessarily the last fully clean job or successful
  reporting/backup. It currently is removed before the game's
  science is worked, then recreated. Its survival is conditional.
- Establishment draw (owner may prefer "last draw held when
  this method version was put in place"): IN_PLACE_SINCE is
  that draw, NOT first counted draw. First counted draw =
  establishment draw + 1 (identity's counted_from). Separate
  value for each game. Not the method's first historical target.
  This remains scientifically useful for the second OV-1
  series, but does not prove a prospective method choice or
  that backfilled forecasts were originally made before results.
- Retirement draw: first draw from which that method makes no
  forecast or score and no longer counts. Its earlier work
  remains; retirement is not deletion of historical results.
  Method software version, reason and per-game status matter.
  These boundaries are historical facts, not derived outputs.
- Draw hole: a missing expected draw/target/output in the
  sequence that is supposed to exist at that layer. Not a
  legitimate NO_FORECAST, an unscored future target, a draw
  before minimum history, a retired target, an unrequested
  report/workbook or a format the settings switch off.
- Make again: generate or regenerate from sound preceding
  inputs, including filling an absent item (nothing to delete
  then). Remove/replace unusable derived outputs as necessary.
  For an abnormal damaged input, keep material evidence aside
  before replacement where possible. "Make again" includes
  recalculation and re-reporting, not merely restoring old bytes.
- Put back: restore actual recorded information from a credible
  surviving copy. Re-establish: make a new valid state without
  claiming to have recovered lost historical information.
- Report coverage: which ranking draws, formats and workbooks
  are requested/held. LAST includes new scored draws since last
  reporting and the latest; ALL every scored draw's ranking
  reports; DRAW n particular draw; ALL --workbooks every scored
  draw's workbook if enabled. ALL alone does NOT create every
  historical workbook. Report formats are owner settings.
- Clock times: recorded local/UTC times for operational history
  and provenance (e.g. forecast when computed, report when made,
  backup time). Draw number is the science timeline. Dates also
  needed for website query/validation; no rule changed.
- Temporary file: staging file for safe replacement, e.g.
  .part- or .writing; evidence of possible interrupted writing,
  not necessarily damaged accepted data. A stale one can block
  same-name reuse; never blindly delete active files.
- Repair: the umbrella of making again, putting back or
  re-establishing. Prevent = stop foreseeable damage from being
  acted on; detect = notice; stop = affected operation cannot
  safely continue; leave as is = chosen residual risk, not a
  failure to understand it. Keep these distinct.

## 3. Owner's ideas - joint advice

3.1 and 3.1a: AGREE. Deliberate deletion of supported derived
files/folders while tree idle is a valid way to request making
again, and a useful qualification exercise. Never delete a
live lock, configuration, approval, method retirement/start
flags, installed software or other irreplaceable evidence as
if it were a derived file. No wildcards or owner instructions
to delete anything now. Final manual will specify exact safe
paths/preconditions once designed/qualified. Existing ordinary
commands retained; no need for another manual force-rebuild
command solely for this.

Owner explicitly decided (906): when a results file is
deleted, deliberate or accidental, fetch that game's entire
required official history again and recalculate and re-report
that game in full, even if a surviving checksum would match.
Agree: no equality test to avoid the accepted cost. Do not
silently reinstate from a saved results file instead in this
specific deletion case. Source availability and complete
valid history still required; known conflicting accepted
draw information preserved for investigation. A digest
mismatch alone is not necessarily a known conflicting draw;
do not require old identity to agree before valid history can
be re-established. No checksum is needed to establish a new
baseline. If known conflicting values actually survive in a
credible accepted copy, do not silently replace them. Owner's
case G and H still govern. No website work in --no-update
or Run_Reports; if missing official history those commands
name the required updater/ordinary research command.

IMPORTANT: the current --rebuild-all option deletes stored
science of BOTH games, even with --game one (manual Appendix B,
research_job.settle_infrastructure). Do not literally implement
3.1a by calling that option for a single-game repair. The
requirement is game-local full recalculation/re-report, other
game unaffected by that repair. Engine change is the existing
separate case in which both are deliberately rebuilt.

Claude section4 rows3-5 says "only if results actually changed".
This predates or conflicts with 3.1a for a missing results file.
Reword all affected rows 5,6,37,50,51 and groups to agree.
For a damaged results file replaced/refetched because not
usable, recommend same full game remake, rather than need to
prove equality. For ledger-only damage with sound results
file, or an interrupted update safely put back to accepted
state, full recalc need not be forced merely to repair its
bookkeeping; ordinary science detects changed inputs. This is
my proposal, not an owner's decision about ledger-only cases.
Owner can choose always make again for those as well if simpler.
The owner's original G2 allows local recovery where known good;
3.1a supersedes that for deleted results file specifically.
Do not erase that useful distinction or mix it with all repair
paths in one row.

The owner also suggested an initial pass in each process
and a transitory flag to carry work forward. Claude's 3.1/3.6
did not fully address that thought. It is a sound requirement:
detect missing/invalid expected data before reuse; make sure
a repair of a results file cannot be forgotten if the owner
ran Run_Results_Updater alone, or power fails between the
updater and calculation/reporting. The need to make science
and reports again must survive interruption until genuinely
completed. Otherwise identical refetched bytes plus a
current-looking old identity would defeat the owner's intent.
Use existing state where sufficient, a simple durable
indication if needed; no decision now on a flag or its form.
Do not introduce an elaborate transaction/repair manager.

3.2/3.6: AGREE with "draw holes", subject to expected sequence
definition above. At source layer, distinguish a hole in locally
held draw history (repair from validated full source if required)
from a hole in what the official source actually supplies
(STOP fetching, not fabricate, no retry/evasion). Normal catch-up
currently checks coverage of requested overlap; does not repair
a damaged local pair. At forecast layer, many draw holes already
cause a rebuild of that method, missing scores can be scored.
At report layer, fill all expected missing report files, not
arbitrarily create unrequested historical workbooks. The owner
need not understand file-chain details to choose this. No new
specialised single-hole fetch or calculation algorithm required
if full remake is simpler. Avoid blanket "every data fault"
catch: distinguish damaged data from code bugs, unsafe paths
and persistent IO faults.

3.3: QUALIFIED AGREE with use of existing copies, no PAR2.
The owner asked whether multiple recent copies could be
clobbered. YES: that is a genuine limitation of the proposed
three-copy approach. Three locations are not automatically
three independent or correct versions. The job's record and
backup are produced from flags as they stand. If damage is
not noticed before use, later records/backups can repeat it.
A newer backup may also follow an incomplete/non-clean job,
or an older backup predate a real retirement.

Code: backup.py files_to_back_up/make_backup 54-108 includes
flag files and science identities in ordinary ZIP (excludes
venv/cache/lock); does not prove semantic correctness of
contents. research_job.open_game removes identity before
reading flags; science_identity.write_identity before reports;
job log/backup even after some game failures. method_flags
status_of missing I_AM_RETIRED reads active, and settle_retired
can interpret an empty file as retirement from now.
An old identity cannot override a newly authorised retirement
or genuine method revision. An identity may omit a method that
failed checks; absence of a row is not proof of being active.
The two game values in one flag need independent scrutiny,
with counted_from converted correctly (minus one).

Requirement: use surviving credible evidence of the method's
actual status before settling flags or recalculating. Validate
same tree, method, applicable version and game, authorised
changes and recorded boundaries. Read backup only when needed
and only the relevant files; no extraction over live tree, no
automatic whole-tree restore, no modification of backup. A
newest readable relevant backup may be useful, but newest
by filename/clock alone is not an authority. Use older credible
one if necessary and reconcile changes, or stop affected
method if conflicting/uncertain. No need to trawl every
backup or create new ZIPs solely for this. Owner permission
for selective reading is a real scope choice; no extra
backup-integrity project. Preserve existing owner authority
for restoring trees.

Crucial qualification to "only if all three gone, pass over":
if all evidence of prior retirement is gone, absence of a flag
may be indistinguishable from a legitimately active/new
method. Can pass over only where uncertainty is detectable.
Cannot promise never to resurrect a method in the completely
undetectable case. A blanket omission of every method without
a retirement flag would break normal active methods. Recommend
owner accept this residual risk once reasonable existing
evidence checks applied, or explicitly choose stronger
durable status protection (separate explicit active/retired
record kept independently from affected tree). That is a
requirements option, not a proposed new file format or design.
Known missing establishment: restore if credible, else start
from now with warning. Known uncertain retirement: pass over
affected method/game, BIG warning, owner decides. Do not invent
prior start or retirement dates.

PAR2 specifically: protects bytes against loss/corruption up to
the available recovery data, useful for irreplaceable large
files when recreation impossible/expensive. It cannot tell
which of several logically valid status versions is correct
or whether a legitimate new retirement superseded a snapshot.
If parity is remade from incorrect status it protects the
incorrect status; co-deletion of protected files and parity
is also a risk. For a few tiny status files, a credible plain
copy with explicit provenance is simpler, smaller in scope
and directly readable. Forecasts, scores, reports, OV1 and
official history are reproducible/refetchable and owner accepts
cost. Software has approved recovery source. No PAR2 engine,
new parity archive or routine integrity scan of backup ZIPs
recommended. For future install ZIPs verification, not parity,
is the requirement; reject bad package before installing.
If owner wants further protection for historical flags, prefer
independent small status record or retained known-good copy,
not parity. Explain residual limitation above; no guarantee.

3.4: AGREE ALL fallback when previously wanted coverage has
been lost in a previously worked game. Preserve known requested
historical workbooks where evidence survives (filenames or
valid inventory); make latest workbook if enabled. Cannot
recover exact erased historical workbook preferences. For a
genuine new tree, existing default LAST remains unless owner
chooses ALL; owner has not asked that every fresh tree start ALL.
Do not mistake intentional format suppression for draw holes.
For full recalculation after lost results file, full re-report
ranking coverage in affected game, plus known requested
workbooks/latest and usual outputs; explicit owner choice
if wants every historical workbook (ALL --workbooks).
No hidden reduction to LAST. Lost coverage and corrupt
report bytes are distinct from clock times in made_times.csv.

3.5: AGREE notice software damage and name appropriate approved
owner remedy, no auto install/reapprove. Important limitation:
Install does not add a missing method retired in DEV
(install_tools.plan_install line204); a missing historical
retired method's software may require known-good backup or
other authorised recovery, not assume Install always fixes it.
DEV recover approved Git version; QA Install from DEV or
software copy from PROD as applicable; PROD Install from DEV
or owner Restore. Make_Installable only for owner-approved
code if needed, not bless damaged tree. Missing executable or
launcher itself cannot warn by running itself. Software
presence/current fingerprint vs last roster needs distinguish
intentional change from unexpected deletion. Scope remains
detection, explicit owner action. No automatic rollback.

## 4. Row 28 and additional row interpretations

Keep Run_Reports.bat as a reporting-only command. A command
named Run_Reports must never fetch or recalculate science
unasked; owner uses ordinary Run_Research.bat to calculate
and report. If accepted results valid but science missing
or inconsistent, name Run_Research.bat --no-update --game
GAME (or ordinary job if catch-up intended); if results
missing/invalid, owner normal job/updater as appropriate.
Other game's valid reports can continue. Reports regenerate
their own missing outputs when inputs valid. This is simpler
and preserves established manual meaning. The owner's R in
row28 may mean "I want it fixed", not "Run_Reports must do
the research"; confirm this distinction explicitly.

Reviewed owner comments in workbook directly. Other than
3.1a consistency, group1 transitory indicator, glossary
corrections and three-copy caveat, Claude captured intent
well. These further row points are important:

- Rows1/2/15-20/38: yes make again where needed, many already
  automatic. Do not rate all as new repair development.
- Row8: leftover .part file from interrupted writing is not
  necessarily harmless (can cause same-name collision or show
  incomplete first fill); deal with only stale evidence under
  lock and no active writer.
- Row9 owner R: agree repair once cause cleared; persistent
  IO fault not fixable by calculation. Clarify conditional
  stop then repair rather than choose one letter.
- Row10: ordinary catch-up refetches overlap. Disagreement
  could be official correction or local alteration (or
  upstream parsing/source fault). Never silently overwrite
  known accepted conflicting draw; old validated results may
  still be used with explicit non-clean warning.
- Row21: local establishment is still useful, correct exact
  meaning as glossary. Does not claim prospective validity
  or freeze scientific method selection independently.
- Row22: garbled flag vs missing flag distinct; repair if
  credible, unresolved known retirement -> affected method
  passed over. Others continue. Not "unreadable method".
- Row23: BIG warning endorsed. Ordinary failure of one
  method allows other methods to proceed and reporting to
  be attempted, but not a guarantee that all workbooks or
  complete OV1 prevail. Prevailing series can stop early;
  incomplete/omitted method and affected scope clearly
  visible, non-clean ending. Worker failure a separate STOP.
- Row29 owner S: agree invalid report preferences require
  owner correction; no silent defaults over invalid file.
- Row30: SPLIT, not move whole row to "not a concern".
  Owner question "what times?" concerns audit times, which
  can be accepted as lost/unknown, never invented. But
  malformed made_times can block reporting today; allow
  regeneration of useful status and new times if it prevents
  "just works". Lost report coverage is a substantive group4
  repair; row41 covers it, retain linkage. See printouts.py
  Writer.write_bytes/tidy_times and report_job.RankingPlan.
- Row42 owner S: absent optional settings file intentionally
  means defaults; current three trees have none. It can be
  accepted as residual risk of unintended loss, but not
  "deleting it is harmless" universally: could lose desired
  formats/preferences in future. Owner asked S, present
  choice explicitly rather than assume accept. Invalid
  existing settings remain row29 STOP, not same case.
- Row43 owner R and Groups4c "yes sort of ... draw holes":
  not a clear acceptance of residual content corruption.
  Separate missing file/draw (automatic repair) from
  damaged but named existing report (not always detected).
  Joint recommendation: repair when noticed, cheap ordinary
  detection where proportionate, otherwise accept undetected
  plausible corruption and use Run_Reports ALL for known
  suspicion (works on valid stored science only). No
  checksum of every workbook on each run recommended.
  Ask owner explicitly about this residual risk.
- Row44 detect where credible expectation available, not
  universal ability to notice missing software.
- Row45 restore approval only by owner-approved action,
  not automatic; owner corrects software before flagging.
- Row46 log loss: accept lost operational history, continue
  if safe, no invented log entries; separate live lock risk.
- Row47: not only manual deletion of lock, e.g. mistaken
  folder deletion/another tool could remove it; owner rule
  stands; no promised detection after lock erased.
- Row48: results ledger old entries concern old update
  operations, not individual draws. Current good pair can
  stand; no obligation to reconstruct lost audit history.
  If older entries used for recovery check before relying.
- Rows49-57 marked S and "seeking joint advice" are questions,
  not decisions. Agree Claude recommendations with above
  qualifications. Row51 no proactive whole-history fetch
  every run, owner's deliberate deletion permits full
  official refetch and remake. Row52 independent review/tests
  reduce, do not eliminate, software defects. Row53 verify
  approved intended ZIP identity external to payload (phase F).
  Row54 no new backup protection. Row55 whole tree owner
  recreates or restores approved backup; first fill if no
  data, no claim original flags/history restored. Row56 STOP
  while external fault persists, repair next authorised run.
  Row57 repair interrupted: must be safe on next authorised
  run OR clear STOP if not recoverable; no automatic retry.

## 5. v0.4 and concise choices to owner

Agree Claude section5 items1-7 with amendments:
- words not letters; detection and feasibility distinct;
  group-first explanation, retain detailed rows.
- deliberate deletion and draw holes qualified as above;
  full game-local remake after deleted results file; consistent
  with all group1 rows; durable unfinished-work requirement.
- selective credible flag recovery, not blind newest fallback;
  ask owner whether to use backup as read-only third source.
- split row30; do not treat row42/43 owner marks as resolved
  acceptance; explain the two cases of settings and reports.
- no PAR2 recommended. If stronger status protection desired,
  owner can choose independent small recoverable status record;
  do not assume requested. Explicit residual total loss risk.
- no change to Run_Reports science/network boundary.

Suggest present the owner these short decisions, not ask
him to re-read and classify every register row:
1. Use the corrected terminology and support safe deliberate
   deletion of derived data. For a deleted results file,
   full refetch and full remake of that game (already his
   decision); for damaged file same, ledger-only repair
   need not force full science remake if inputs sound.
   Any unresolved owner preference on ledger-only clarify.
2. Restore historical method status from credible surviving
   information, including selective read-only backup when
   needed; agree no PAR2, accept residual if all credible
   evidence lost OR choose stronger independent status record.
3. Regenerate missing/damaged reports; fallback ALL ranking
   files plus latest/known requested workbooks when previous
   coverage lost. Accept rare undetected valid-name corruption
   unless he wants more checks; no timestamps reconstruction.
   Optional missing settings defaults; invalid existing
   settings STOP. Reports-only command stays reports-only.
4. Detect missing software where feasible, owner reinstalls/
   restores; genuine STOPs and existing lock rules remain;
   accept dispensable backup/log history, phase F ZIP
   prevention retained.

No design or code yet. Owner may amend glossary/choices.
Claude integrates this response and owner decisions into
v0.4, further round if needed. No workbook rewrite by
reviewer. No template impact yet; operational manual and
test plan later updated for ratified requirements. No actual
fault or live source testing; proposed later owner live
OZLOTTO-only and offline both-game qualification unchanged.

END.
