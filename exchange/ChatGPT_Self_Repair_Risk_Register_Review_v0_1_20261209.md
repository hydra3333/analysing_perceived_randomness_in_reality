# Independent review - Phase D requirements analysis / risk register

9 December 2026. RESPONSE TO INVENTORY v0.2; not a design pass.
Reviewed main aa1a64308c22e603d856e079c4ff0bd3b365daa3, inventory
75d33bcb/blob8d3e39da, decisions 848, 898-901, operations manual
section 9 (blob94a3579a), and targeted current source below.
Main fde87e5d adds H-1 v48 and records only (entry902); no changed
reviewed software. Owner reiterated the full reframing in reviewer
chat: consistent with entry898. Earlier specification v0.1 remains
ON HOLD, not reviewed. No code or test run, no live data access,
no design or build GO. Agree Claude merges into one register v0.3;
owner chooses risks.

## 1. Aims and governing principles

- Ordinary commands should just work: detect reasonably foreseeable
  damage, missing files/folders or stale outputs, and safely restore
  useful operation without owner intervention where feasible.
- Scientific correctness outranks historical reproducibility; use
  validated official draws, current approved software, N-1, separate
  games and genuine local method boundaries. A discrepancy warrants
  investigation, not automatic rejection of newly calculated results.
- Recalculate/re-report the affected scope when needed; full rebuild
  is an accepted cost, not something to design around at the expense
  of simplicity or correctness. Avoid work that buys nothing.
- Detect before overwriting evidence or certifying current results.
  Use existing checks, identities and known expectations when useful;
  do not invent an integrity framework or require a surviving checksum
  to establish a valid new baseline.
- Preserve genuinely non-derived facts where possible (accepted
  conflicting draw evidence, method retirement/establishment, original
  timing/provenance); never fabricate history. Say exactly what was
  repaired, lost, re-established, not current or not done.
- Respect lock ownership, owner STOP, no automatic retries of failed
  commands, no access to other trees without existing authority, no
  network in --no-update or reports. Owner alone controls updater/PC.
  Stop only affected scope where safe; do not claim a clean finish
  for a material unresolved fault.

## 2. Answers to section 5; corrections from current code

2.1 The dependency-chain rule is a good starting point, not the
whole rule. Add approved software and local flags/settings as
independent inputs to science, and report coverage/preferences as
inputs to reports. Historical timing is not derived. Some bad data
looks valid. A missing optional file is not always damage. A
permission error or file where a directory belongs is not absence.
A blocked source does not invalidate an already accepted pair.
Distinguish prevention, detection and recovery.

Set aside abnormal damaged inputs or irreplaceable evidence when
possible before destructive action; do not apply "never delete"
literally to ordinary stale derived outputs or normal engine
rebuilds. That would be a new archive system, potentially fill the
disk, and reverse accepted behaviour. Preserve material evidence;
do not silently discard known conflicts. Stop the repair if
necessary evidence cannot be kept safely or writing fails.
No detailed retention/transaction design at this stage.

2.2 Actual source findings (paths relative to a_p_r_i_r_DEV/src):

A. research/game_state.py load_variant_state 158-197 and
research/research_job.py open_game 351-398, delete_method_results
228-235: row17 incorrectly says unreadable records/gaps/repeats
always STOP. ListFault is returned as stale; caller already deletes
the affected method's result folder, reloads and recalculates.
Row18: forecasts absent and scores present -> stale/rebuild both;
scores absent and forecasts valid -> score missing draws; both
absent -> fresh walk-forward. Empty/no complete line treated as
absent by variant_lists.read_list 104-139. Ordinary missing result
folder already filled. Distinguish semantic/shape exceptions not
caught as ListFault (e.g. content list not dict, missing
content_digest or barrels, invalid types) and wrong path
type/permissions; these can stop a game rather than repair.
Do not swallow arbitrary exceptions as damage: programming defect
is a separate risk. variant_lists.check_lists 223-264 validates
sequence/status, not full content integrity.

B. Rows15/16: research_job.drop_what_results_no_longer_support
uses newest permitted-view digest then binary search for first
changed prefix; recomputes scores from stored forecast/outcome.
It does not independently validate every earlier forecast's
content or stored content_digest. game_state.summarise_target_line
137-149 trusts stored fields. A well-shaped wrong forecast with
unchanged permitted-view digest could survive normal job and be
used to recalculate scores. Existing science identity has per-file
size and SHA; report_inputs reads/compares it, but open_game removes
it BEFORE reading flags/lists and writes new one after science.
Thus Run_Research can legitimise damaged but plausible bytes.
Prior identity is useful evidence of unexpected change, not a
mandatory oracle. Need detect reasonable accidental edits,
validate semantics, rebuild as appropriate, distinguish interrupted
legitimate append, intentional method change and expected new
draws. No requirement to rerun all methods just to prove a
well-formed unchanged forecast correct. Same for an isolated old
view digest not covered by the newest-prefix check. Torn tails
are cut before append, not necessarily on a no-work run.

C. Rows21/22: method_flags.status_of/settle_in_place/settle_retired
135-210. Missing retirement file is read as NOT retired, not a
fault; this silently reactivates a retired method. Empty retirement
file can legitimately mean retire now; wrong but parseable numbers
can change boundaries silently. Missing establishment file written
as first use without unreadable warning. Both flags per variant
cover BOTH games; open_game deletes identity before settling and
can overwrite the other game's fields. Recover from credible
prior identity for matching tree/game/variant/version, consistent
with authorised change, not blindly from stale identity.
Identity counted_from = eligible_from = in_place_since + 1,
NOT raw flag value (off-by-one risk). Retirement must preserve
actual boundary/reason per game. Identity well_formed checks
little of these fields; validate their contents before recovery.
Prior completed identity may predate a real Retire, Copy or
method change; valid newer flag wins where justified, conflicts
investigated. Missing evidence: establishment can be re-established
from now with explicit lost-history warning, not claimed restored;
retirement unknown cannot safely be guessed active or retired:
pass over affected method/game and warn, owner decides.
If all evidence gone and absence indistinguishable from never
retired, detection is inherently limited; do not promise otherwise.
Preserve/consult old identity before normal removal and before
rebuild erases evidence. No global halt for one method's flag.

D. Row30: reporting/inventory.py read_inventory 144-164,
report_job.RankingPlan 275-344: malformed inventory already
caught and starts LAST. Loss/malformed inventory loses complete,
held, reported_to and asked historical workbooks.
Existing on-disk ranking files not in new expected set can then
be removed. Whole reports folder loss includes inventory; default
LAST alone does NOT restore previous ALL coverage. Separate
ordinary missing report from lost coverage intent. Recover
coverage from surviving evidence when meaningful; otherwise
owner-approved fallback (lean ALL ordinary ranking files if
previous coverage cannot be known, latest workbook plus surviving
known requested historical workbooks; warn about unknown intent).
No guarantee of original workbook set after total loss.
Report_job compares expected NAMES and input staleness, not
contents of unchanged ranking files. Existing printouts writer
compares bytes when generated. Therefore ranking CSV/text/xlsx
valid-name corruption/deletion of internal worksheet undetected
normally, whereas missing named requested/held file is detected.
Owner considers corruption unlikely: propose cheap detection of
obvious invalid file/truncation where proportionate, optional
re-report ALL for suspected damage; no routine hashing all
workbooks solely for this unless owner selects it.
printouts.Writer.write_bytes/tidy_times 134-189: invalid text
made_times.csv can prevent report writes; missing times not
recreated for existing byte-equal files; malformed rows may
be ignored, valid-looking wrong times can persist. Distinguish
from inventory; recover useful current statuses, unknown original
time explicitly unknown or actual regeneration time.

E. Row33: research/code_identity.infrastructure_files 49-74,
files_of_part 75-110, variant_folders.find_variants 187-210:
current fingerprint enumerates what is present; a missing
non-imported file or method folder is not necessarily refused.
Changed fingerprint may trigger a rebuild using damaged code,
and missing entire method directory may simply disappear from
roster (foreign lists warning if still there). Compare expected
approved installed software/roster when evidence exists BEFORE
destructive rebuild. Fingerprint is identity not completeness
proof by itself. Intentional DEV edits and approved Install,
Copy_From_PROD/retirement must remain possible. Detect and
recommend approved source repair; don't self-install software
or change installable flag to bless unknown files.
No new central manifest mandated here; owner selects prevention.

F. Row12: research_job.fetch_new_results 192-227 catches updater
failure and warns, works accepted pair if readable, job exit
non-clean. A wrong date can affect updater window/coverage, not
scientific ordering; audit times also use clock but not time axis.
Clock itself outside remit. Row25: abnormal shutdown may leave
lock, so continuation conditional on safe owner lock clearance;
not always ALREADY. See manual section9/exit5 and lock removal.
Row31: later backup does not restore a missing historical backup
or its time; merely creates another. Owner explicitly low concern.

G. Reader accepted_last_line 331-396: earlier ledger rows are
not semantically examined (CSV parsing/ASCII still apply).
Earlier version/action/audit corruption can pass final acceptance.
No invented previous ledger entries. Distinguish acceptance of
current draws from retention of past ledger history. A locally
matching valid pair does not prove official correctness throughout;
usual overlap only checks a window. Full valid official history
can establish new baseline; case H known conflicting accepted
draw remains STOP. Do not turn every ordinary run into full
historical source verification.

2.3 Local recovery of rows3/4 worth keeping as an OPTION, not
mandatory anchor architecture. If whole accepted master or
saved local copy and valid whole ledger entry agree, re-establish
the coherent local state without avoidable source traffic.
Preserve interrupted/newer evidence; if refetch needed, ordinary
owner updater and source rules. A local pair might restore only
the earlier horizon; must not say current/newer restored unless
verified. A checksum with credible provenance proves equality
to those bytes, not truth. Full validated official history if no
usable local restoration, including owner case G without checksum.
Known accepted conflicts STOP, investigate, no silent override;
also true stops for incomplete source coverage, unsafe path,
uncertain conflict, failed preservation/write, active lock or
lack of authority. Do not call missing files alone a conflict.
Previous A-H consultation remains informing evidence, not the
final algorithm.

2.4 Row24 no automatic job/worker retries; row32 no automatic
stale lock clearance (PID reuse, child/worker survival, exit5,
inherited locks). Row29 do not silently substitute report settings
defaults for an invalid existing file. Other game/science can
continue; owner corrects preferences, or explicitly chooses
defaults. Optional absent file is documented default, but its
unintended deletion may not be distinguishable from intentional
removal; see additional row42. Row28 maintain reporting read-only
science boundary; give exact corrective command, not launch a
research job implicitly. This is not a limitation of ordinary
Run_Research, which repairs and reports in one operation.

## 3. Proposed ratings and responses for every existing row

L/M/H are qualitative relative estimates for this home system,
NOT measured frequencies or calibrated probabilities. H includes
ordinary expected events, not only faults; M credible foreseeable
accident/interruption; L unusual. Impact H = scientific validity,
material historic facts or whole operation at risk; M = incomplete
game/report, lost time or meaningful inconvenience; L = small
inconvenience or dispensable operational history. Evaluate impact
if LEFT unresolved, not after successful recovery. U = not known.
Detection: Y detected (at relevant command), P partly/conditionally
detected, N normally not. Proposed treatments R repair, P prevent,
S stop affected scope / owner action, A accept or existing behaviour.
CAN is feasibility, not owner's commitment. Multiple responses in
one row are conditional branches, not requests to do everything.

The last column is proposed message intent, not final IDs or exact
wording. Normal work is INFO; repaired abnormal loss WARN, unresolved
fault WARN/STOP with truthful status. Existing warnings remain unless
change needed. Add numbered warnings only where useful; share numbers
by meaningful recovery category rather than invent one per row.
Owner selects the actual scope; priority recommendations follow.

| Row | Corrected current detection/class | Likelihood | Impact if left | Proposed response | Message intent |
|---|---|---|---|---|---|
| 1 behind | Y ALREADY | H | M | A existing catch-up | INFO draws added/range |
| 2 genuinely empty | Y ALREADY | H on new tree | H | A existing first fill | INFO first fill, no earlier comparison |
| 3 replaced master, ledger behind | Y CAN | M | H | R coherent local recovery or validated refetch | WARN interrupted update repaired; horizon/proof |
| 4 torn ledger | Y CAN | M | H | R preserve good history if possible; restore/refetch | WARN ledger tail/history repaired or re-established |
| 5 one pair member missing/damaged | Y CAN | M | H | R validated local or official recovery | WARN missing member, restored/new baseline |
| 6 both lost, prior signs | Y CAN | M | H | R complete history, preserve credible flags/conflicts | WARN history re-established, proof if available |
| 7 interrupted first fill | P CAN | M | H | R complete valid first fill if no accepted conflicting history | WARN incomplete initial fill recovered |
| 8 leftover part | Y CAN | M | L normally, M collision | R preserve relevant abnormal evidence; remove from active names | WARN interrupted temporary file dealt with |
| 9 write failure | Y partial CAN | M | H | S while cause persists; R on next authorised command once writable | WARN/STOP path and accepted-state uncertainty; later repair |
| 10 known accepted conflict | Y for fetched overlap CANNOT auto | L | H | S no silent replacement; investigate; verified old science may stand | STOP update conflict, which draws/files unchanged |
| 11 website failure/incomplete | Y CANNOT auto | M | H if no accepted pair; M otherwise | S fetch, no retry/evasion; A existing valid pair only, non-clean | WARN source unavailable, old horizon; STOP if no valid input |
| 12 PC date wrong | P ALREADY for detected date | L | M | A refuse bad fetch; S owner corrects clock, don't change it | WARN date and accepted horizon |
| 13 links/junctions | withdrawn | - | - | A existing checks unchanged | existing messages |
| 14 new draws/method/engine | Y ALREADY | H | H | A normal fill/rebuild, not fault | INFO normal calculation/rebuild reason |
| 15 changed input | Y/P ALREADY | L | H | A recompute dependent suffix; improve plausible damage detection row39 | INFO rebuild, WARN unexpected damage |
| 16 torn list tail | P ALREADY on append | M | M | A existing continuation; R if tail persists in completed list | WARN interrupted tail if meaningful |
| 17 malformed list/gap | Y/P ALREADY for ListFault, CAN for other data faults | M | H | A existing rebuild; R narrowly extend to detected data faults, preserve abnormal evidence | WARN method/game rebuilt, reason |
| 18 one/both lists missing | Y ALREADY | M | H | A missing score fill; forecast missing rebuild; differentiate abnormal loss | WARN missing list if evidence shows prior data; INFO normal first run |
| 19 OV1 series missing/damaged | Y/P ALREADY via remake | M | H | A recompute both; fix only detected input faults separately | WARN abnormal loss, current series restored |
| 20 science identity/engine marker missing | Y/P ALREADY | M | H | A re-establish by scientific job; preserve surviving evidence first | WARN identity lost/re-established; INFO full rebuild reason |
| 21 establishment unreadable/absent | P CAN | M | H | R credible per-game boundary; otherwise new start with loss warning | WARN restored or unknown prior start, new start explicitly |
| 22 retirement unreadable/absent | P CAN | M | H | R credible boundary/reason; S affected method if unresolved | WARN restored or method omitted pending decision |
| 23 failed method | Y ALREADY next run | M | H for method | A existing non-clean, no automatic rerun; correct repeat defect | WARN method/draw/reason and incomplete outputs |
| 24 worker failure | Y CANNOT auto | L/M | H | S existing exit3/5, owner next command after safe cleanup | existing STOP; lock kept if unproved |
| 25 PC interruption | P ALREADY conditional | M | H | R ordinary next command; S if lock not cleared or unsafe | INFO resumed; WARN specific repair; STOP lock |
| 26 report stale/missing | Y/P ALREADY if known wanted | M | M | A existing remake; lost inventory and corrupt bytes separate | INFO stale/remade, WARN abnormal missing report if useful |
| 27 Excel/held output | Y ALREADY next run | M | M | A existing NOT CURRENT; S owner closes file | WARN output not replaced, reason, next command |
| 28 reports lack valid science | Y CANNOT within report command | M | H | S report for game, direct to Run_Research; no hidden science | REFUSED science not certified; exact remedy |
| 29 invalid report settings | Y CANNOT recover intent | L | M | S affected report; explicit owner correction/default choice | REFUSED settings, path/field; other work stands |
| 30 inventory or times damage | Y/P mixed ALREADY/CAN | M | M | R coverage/times as 2.2D; avoid silently shrinking ALL | WARN inventory lost/recovered, times unknown |
| 31 backup after job missing | Y ALREADY for future backup only | L/M | L/M | A existing warning and manual Backup; not restore past ZIP | WARN backup not made; results stand |
| 32 stale lock | Y CANNOT auto | M after kill | H | S manual verified clearance only | existing REFUSED; do not remove live/kept lock |
| 33 software/profile missing or altered | P CANNOT self-install | M | H | P detect unexpected absence/identity; S approved install/copy/Git repair by owner | REFUSED/ WARN affected software/roster not approved |
| 34 settings/path/Python missing | Y/P CANNOT auto | M | H | S owner restore config/venv/path; no auto relocation | REFUSED precise cause, remedy |
| 35 partial install/copy/restore | Y during command, P later | L/M | H | S preserve backups, owner chooses approved resumption/restore | STOP mixed state possible, backup/path |
| 36 disk/date/other program | P CANNOT auto cause | M | H/M | S affected write/operation, owner corrects; R next run where feasible | STOP/WARN exact IO cause and what stands |

## 4. Additional or split risks (keep existing numbering stable)

Propose add 37 onward, or split existing rows with suffixes;
the cross-reference matters more than the numbering. These
address deletions at each layer and undetected faults. A number
of rows intentionally say ACCEPT; listing a risk does not
commit us to building a detector or recovery subsystem.

| ID | Risk and current detection | Likelihood | Impact | Proposed response | Message intent |
|---|---|---|---|---|---|
| 37 | Whole source_data folder removed, both games' pairs and local grabs/backups gone. P: updater sees prior research if still present; otherwise may treat as first fill | M | H | R each game independently from validated official history; reuse credible surviving facts; no new gate if none | WARN lost history/baseline, not historical equality; known conflict STOP |
| 38 | Whole results/research or one game's folder or variants subfolder removed. P: missing lists filled; engine marker may also vanish; prior identity/OV1/report intent may be lost | M | H | R walk-forward, series, identity, reports; preserve existing method flags; restore desired coverage where known | WARN abnormal recreation where detectable, actual new timing |
| 39 | Parseable but incorrect forecast, content digest, historical permitted-view digest, status or audit envelope; incomplete semantic checks; prior identity discrepancy not used by research before removal (2.2B). N/P | L | H | P/R modest existing-identity/semantic consistency checks before reuse; rebuild affected method when credible damage. Preserve known chronology only | WARN unexpected scientific records; remade from approved inputs |
| 40 | Flag deleted (especially I_AM_RETIRED), partially deleted per-game field, plausible wrong number or reason, whole set of flags lost. P/N (2.2C) | M | H | R where credible local identity survives; S affected uncertain retirement; distinguish true new method/revision/authorised retire; no invented history | WARN boundary restored/new/unknown and affected game |
| 41 | Whole reports folder or lost coverage inventory, historical report/workbook set no longer known; LAST silently shrinks complete coverage. P/N | M | M | R known held/ALL coverage, otherwise owner-approved fallback described above; avoid treating stale reports as current | WARN coverage reconstructed or fallback and limitations |
| 42 | Optional REPORT_SETTINGS.ini deleted or valid-looking altered; defaults/changed settings accepted. P/N | M/L | M | A normal optional defaults; WARN unexpected change if credible previous digest/intent, do not invent preferences; owner can restore | INFO/WARN defaults or settings changed; not proof of fault |
| 43 | Report content corrupted but expected name remains (including workbook internal deletion). N for unchanged ranking files; P for regenerated printouts | L per owner | M, misleading interpretation possible | R if detected; consider low-cost obvious-damage checks, otherwise accept residual, Run_Reports ALL for known suspicion | WARN damaged report remade; never certify contents not checked beyond current policy |
| 44 | Entire method/family or shared software folder, launcher/manual/deploy file lost; valid-looking edit to software/profile/roster. P/N, see 2.2E | M | H | P detect approved inventory discrepancies where feasible; S correct via owner-approved source, not automatic install. Entire missing launcher cannot self-report | REFUSED incomplete/unexpected software; explicit recovery |
| 45 | I_AM_INSTALLABLE flag missing/changed, stale or forged valid-looking. P: deploy checks present computed identity; research not gated | M/L | H for deployment | A existing valid deployment checks, S owner re-mark only approved files; never restore permission from science identity | REFUSED unmarked/stale; no automatic approval |
| 46 | Entire records folder/job log or part of log lost; next log append recreates folder but does not reconstruct history (research_job.write_job_log 947ff). N/P | M | L/M | A continue if no active lock uncertainty; keep surviving logs, do not invent previous runs; optionally WARN detected damage, no audit reconstruction | WARN history unavailable; new records begin |
| 47 | TREE.lock/records folder removed while a command still runs; exclusive-create lock cannot detect vanished lock by itself. N for another command seeing absent lock | L, high consequence | H | P retain existing owner rule never delete live lock/records; consider only proportionate detection if already supported; no PID guessing, no new service. S known concurrent/uncertain ownership | STOP known uncertainty; cannot promise detect erased lock |
| 48 | Earlier ledger rows invalid/removed while final accepted row still valid. P/N, reader checks last entry not history | L | M, H if used as recovery authority | A current validated pair can stand; R ledger if actual defect detected, preserve genuine history, state audit gap; no mandatory new chain | WARN ledger history incomplete, accepted horizon valid |
| 49 | Grabs or local updater backup files/folders deleted/corrupted; not needed for normal valid pair; presence may count as past-history sign, not necessarily valid bytes | M | L/M | A no mandatory restoration; verify only before relying on them for recovery; R master separately if needed | WARN optional recovery evidence unavailable only when relevant |
| 50 | All traces of a game's former existence gone, including last traces erased by ordinary engine rebuild (manual s9 accepted limitation). N | L | M/H lost historic proof | A existing first-fill behaviour when indistinguishable from genuinely new; if prior facts survive, R row6; preserve evidence before planned recovery where feasible | INFO first fill, never claim original history proven |
| 51 | Master and ledger agree but contain plausible wrong draw or date, outside ordinary overlap; valid but wrong accepted bytes. N/P | L | H | P existing strict validation/overlap, no automatic full re-fetch every run. S investigate known conflict, explicit owner scientific correction | STOP conflict, no assertion of undetectable truth |
| 52 | Valid inputs but algorithm/engine/report logic defect produces wrong figures; no corruption check guarantees science. N/P | U | H | P existing independent review/tests; correct approved code and recalculate, no automatic diagnosis/patch | WARN/STOP known defect, not current until corrected |
| 53 | Installation/update ZIP truncated, altered, wrong payload/version or unsafe contents. New phase F, not installed today | M | H | P mandatory carried to ZIP requirements: verify whole intended package against independently trusted expected identity before any install, also normal payload/path/role checks; S mismatch. Hash kept only inside same untrusted ZIP not independent proof | REFUSED package identity/integrity, nothing installed |
| 54 | Backup ZIP missing/damaged or backup folder deleted (owner not fussed). P at backup/restore | M | M if needed | A no proactive archive checks or automatic repair; retain existing validation when actually restoring, use another authorised recovery source if available | STOP invalid restore; WARN backup failure |
| 55 | Tree entirely lost, or wrong but plausible configuration including workers/settings/paths. P/N; no command if tree absent | L/M | H | S owner recreate/install/restore with own venv and actual settings; no speculative reconstruction. Fresh tree then first fill/walk-forward | explicit owner procedure; no self-repair claim when command absent |
| 56 | Disk-full or permissions, file in directory's place, directory in list's place; not simple deletion. P/Y | M | H | S if inaccessible/unsafe; R after cause corrected; distinguish missing from unreadable; no delete unrelated files to free space | WARN/STOP named path, state, remedy |
| 57 | Repair interrupted after preserving data or partially writing replacement. New behaviour to qualify | M conditional on repair | H | P/R safe continuation on next authorised run or clear STOP; never imply repaired before validated; no new automatic retry | WARN interrupted repair, recovered state or STOP |

Additional deletion coverage explicit: master/ledger and entire
source_data (5/6/37); grabs/backups (49/54); individual forecast,
score, method result folder and entire game/research (18/38);
OV1/identity/engine marker (19/20); flags (40/45);
reports individual and entire folder, inventory, times/settings
(26/30/41/42/43); records/log/lock (46/47); method/infra,
launcher/manual/venv/settings and entire tree (44/34/55).
No change to frozen historical Mode H records, links/junctions
scope or old retired system. No need to test every hypothetical
file deletion individually if same recovery path is demonstrated.

## 5. Setup, priorities and owner's decisions

Agree one Claude register and independent reviewer response,
Claude merges v0.3. Owner can query list, choose risks, then agree
responses before specification. Keep original row numbers or
traceable splits; add explicit detection today and detection
proposed, loss/recovery limits, proposed rating, owner choice
(address/accept/defer), response and message intent. For owner,
group related rows in plain English rather than force 57 individual
votes. Keep all rows in register; no risk-score multiplication,
precise probabilities or formal FMEA ceremony. Ratings are
recommendations, not facts; owner steers likelihood and tolerance.
One round each is sensible, but resolve material disagreements or
owner questions rather than force premature consensus.

Recommended focus (subject to owner choice):
1. Whole/file/folder loss and malformed data, rebuilding ordinary
   derived science, safe accepted-results recovery, preserving
   known retirement/establishment, report coverage and damaged
   metadata, and avoiding false clean completion. Most direct
   contribution to "it just works".
2. Cheap, material detection gaps: plausible altered forecasts,
   missing software/method roster, deleted retirement flags.
   Existing identities are valuable where available, not a reason
   to add elaborate anchor hierarchy. Preserve evidence before
   normal deletion/removal. Select checks proportionate to risk.
3. Low-priority report-byte damage and audit history: recover
   when noticed, don't require universal continuous checksums.
   Owner not fussed by backup ZIPs; ordinary existing safeguards
   enough. Retain real stops for missing approved inputs, conflicting
   known accepted draws, unresolved retirement, active/uncertain locks,
   persistent IO faults, source failure and worker failures. Do not
   convert owner's STOP into automatic continuation.
4. ZIP install/update prevention requirement explicitly carry into
   parked F (row53); not Phase D ZIP implementation. Trusted
   expected package identity independent of archive contents;
   precise mechanism for later ZIP design.
5. Two owner choices especially worth surfacing: fallback report
   coverage when ALL/DRAW/workbook intent is lost, and tolerance
   for previously undetectable parseable report corruption.
   Retirement cannot be guessed; establishment can start anew
   with truthful warning if prior history truly unavailable.
   Unknown config/preferences are not scientific derived data.

Warnings: normal catch-up/rebuild/method addition remain INFO.
For abnormal loss/repair, propose short numbered warnings by
category: accepted history restored; history re-established not
proved; damaged/missing science remade; flag boundary restored or
re-established/unknown; report coverage/metadata restored or
fallback; unresolved issue STOP. Include game/method/path where
relevant, consequence, action taken, remaining action and whether
normal work completed. Repeat important messages at job end.
No new warning framework or final numbering now. Owner's earlier
updater END time request remains in D. Keep existing non-clean
exit/stop semantics, truthful warning even if underlying repair
succeeds, decide exact exit semantics in specification.

Live exercises: agree OZLOTTO only for owner-run official-source
repair exercises in disposable copies of retained C scratch trees,
after approved specification/build/scratch gates and separate GO.
Common game-parameterised logic should be exercised offline on
BOTH games including PB-specific fields, with synthetic/invented
data, no website access by either AI or runner. Need enough tests
for materially distinct repair paths and no-repeat normal behaviour;
not one live fetch per register row. No changes to actual C evidence
or real DEV/QA/PROD until separately approved. D includes installs
and qualification in all three, then E mandatory.

Template impact: no method contract or boilerplate change indicated
by this requirements analysis. Reassess at design/build if common
interfaces/diagnostics change. Manual s9, operational test plan and
relevant documentation must reflect selected behaviour once agreed;
keep earlier consultation as history. No current claim of a
completed design, code review, independent execution or exhaustive
fault inventory. This is targeted static inspection of current
recovery/detection paths, not every deploy/reporting source line.

END.
