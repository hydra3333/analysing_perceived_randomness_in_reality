# Step 4 - independent whole-system skeleton review v0.1

10 December 2026. ChatGPT independent reviewer.
**CONDITIONAL CONCURRENCE.** Good overall frame, but resolve the
cross-mechanism findings SK-01..08 before any detailed section.
This is the early whole-frame check, NOT ratification of any design
part. Owner RAT-160/GO942 authorises design only; owner has not read
baseline while unwell and may revisit it. Minimal input, realistic
likelihood/consequence, proportionate protection, KISS and scientific
correctness. No code, test, install, migration or PC GO.

## 1. Independent basis and answer to A-E

Read whole 484-line skeleton:
exchange/Claude_Integrated_Design_Skeleton_v0_1_20261210.md
commit88b94ea1, blobafd905aa363914dde2a20a8c4925a40c3d2e548f,
at main fb57943f6b132ecb71626be76cee200f27144a32.
Read ratified baseline doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_0.md
blob303bd46a6e35bfe78748f2e82adb191ab07a3402; entries942-944,
prior full v0.2 review and focused concurrence4e357325. Verified
blob references, not independently recomputed supplied SHA256.
Code read-only spot checks at main: research_job.py 839-887 and
previous 201-263/318-397/1120-1168; reporting/report_job.py 274-350
and pending write 516; reporting/inventory.py 116-174,204-248;
research/code_identity.py 36-84; tree_lock.py relevant ownership/
borrowed key/keep interfaces; updater/results_updater.py 447-510;
deploy/install_tools.py 145-180 shared helper planner; tree_tools.py
175-233 previous copy/child lock. No execution or PC/site contact.

A: Three new files a sensible candidate, M0..12 mostly sufficient.
   Need explicit source acceptance/debt hand-over, cross-command
   bootstrap and recovery scope, and fingerprint dependency contract
   (not additional files merely to name these). M1 and M0 distinct.
B: Section5 useful starting table, not yet every command/mechanism;
   corrections SK-08 below. Child job and pending/resume paths matter.
C: Every REQ01..37 has a named home. Some homes currently weaken
   requirements; fix SK-01..08 and cross-links. Map is structural,
   not proof of a complete design.
D: Individual O1..10 dispositions section3. Recommend keep ratified
   O1; agree O2 subject to owner approval. Only O2 needs his word
   now if you concur; no new discretionary owner questions.
E: Ten sections and broad order good. Freeze interface assumptions
   and recheck across S1..S10, particularly S2/3/4 hand-over, S1/6/7/8
   bootstrap/locks, S3/4/5 flag/report integrity. No independent
   design stages. See SK-08.

## 2. Numbered findings for amended whole skeleton

SK-01 (M2/M5/M11, S2-S4): debt hand-over must not lose work.

AGREE O3 principle: one logical obligation, existing durable carriers
where they suffice, no repeatedly deleting many minutes of valid
recomputed work. But "always written somewhere, never in two places"
is unsafe if interpreted literally. During transfer an overlap is
necessary: durably establish successor BEFORE clearing predecessor.
No transaction framework. Invariant: work always either finished or
durably represented, including at every interruption point.

(a) M11 writes remake_owed before replacing repaired history. Specify
    how a planned repair not yet accepted differs from completed
    acceptance. Example: updater stopped just after note, before master
    write; --no-update/report command sees old accepted pair or invalid
    pair. Must not clear the source-repair obligation or certify clean
    merely by recalculating old history. Reuse actual accepted master/
    ledger identity and existing validation; do not require proof of
    equality with old history. If simplest keep repair acceptance
    outstanding until validated accepted pair established and re-arm
    full remake at actual repair. If interruption before any acceptance
    and old pair remains valid, explicitly resolve whether repair is
    still needed rather than pretend it happened. No extra website
    work in --no-update/reports. A new genuine repair re-arms both
    debts even if prior report debt exists. No automatic retry.
(b) M2 calculations: read useful prior SCIENCE_IDENTITY before any
    invalidation incl engine-wide settle_infrastructure. Only clear
    remake trigger after *verified complete scoped invalidation* of
    all affected game's obsolete lists/series/current identity, under
    lock, so disk cannot falsely look complete and subsequent normal
    filling must finish full work. If stopped midway trigger stays.
    Missing/stale science record, every expected hole and existing
    method/worker failure status must ensure not clean before actual
    completion; reports refuse stale/incomplete inputs per existing
    rules. Do not publish new identity or declare whole game complete
    solely because list files exist or a held/failed method is omitted.
    Retain valid local flags and evidence; any retained foreign or
    held method's affected obsolete work must not later be reused as
    current from pre-repair inputs. Keep legitimate unavailable-method
    residual handling, not permanent debt for intentionally absent
    methods. On resumption continue completed valid lists, not erase
    them again. Existing engine marker write also needs interruption
    ordering that cannot bless old science. This is the contract to
    design in S3, not mandate new markers per method.
(c) M2 reports: section7 sequence1 currently says "every held report
    and asked-for workbook" and M2 says "every report and asked-for
    workbook"; REQ05 requires ALL affected-game ranking reports
    across every eligible scored draw, not only held/requested.
    Force ALL ranking coverage and applicable workbooks (latest
    enabled + known requested historical), even if inventory was LAST
    and no old reports survive. Write durable inventory with actual
    full requested coverage/held/wanted and pending before clearing
    report debt, before removing any outputs; don't lose known
    workbook requests. Existing report_job.Plan 298-341 loops
    self.wanted=held|new, so merely adding pending outside wanted
    does NOT generate those draws. S4 must explicitly establish
    complete coverage and pending for them, not assume pending alone.
    Lost/garbled inventory fallback ALL where prior coverage lost,
    but genuinely fresh normal LAST. Do not read pending on invalid/
    stale science as permission to certify report. Reports-only can
    finish owed reports after sound science, not calculations/fetch.
    Overlap of note and pending safe on crash; reapply idempotently,
    avoid unnecessary repeated whole-game work. Corrupt status times
    unknown. If inventory is lost after transfer, existing ALL fallback
    and accepted loss of unknown older workbook requests apply.
(d) M5 "update not finished = temporary files" insufficient alone.
    Today's Store.state/last-line checks also detect master/ledger
    split publication; no clean on unresolved source repair. Don't
    clear a temp and forget work after acceptance. Distinguish source
    failure before mutation from repair actually owed, site STOP
    ends fetch both games in that job; other accepted data per rules.
    If a command is blocked by pending installation or incomplete
    copy, ordinary owed work remains and no ordinary run clears it.
    Keep M2 simple. Not a generic transaction journal.

SK-02 (M4/M6/M2, S1/3/5/7/8): evidence, flags, imported obligations.

Agree reading old record, using hashes and existing normal holes,
no persistent tree identity. M4 must be a whole-job pre-invalidation
contract, not only after existing settle_infrastructure removes old
science (research_job.run_locked 1136 before open_game 366).
Use old record for relevant same-game/version evidence and existing
accepted file comparisons, then normal engine/method invalidations.
A list difference caused by an interrupted job, normal tail appending,
or actual explicit rebuild/retirement is not automatically evidence
of corruption; if record absent use existing readers, digests and
currentness. Scores-only missing keeps good forecasts. Don't infer
wrong status or remove sound unrelated lists from a source record.

The M4 table needs cases/qualifications:
- Garbled retirement is explicitly skip/nonclean with exact owner
  command, regardless of record/on_purpose. Valid deferred one-game
  key settles next draw, not damage. Missing start field for game
  distinct from absent/unreadable whole flag; compare relevant
  fingerprint, count from next held draw, retain lists. Garbled start
  warning even no record; first/new version/deferred INFO. SCIENCE_
  IDENTITY counted_from is eligibility (start+1), quote actual old
  start vs counted-from correctly; do not report wrong draw.
- Rows3/5: if changed valid boundary without known deliberate change,
  describe discrepancy and warn, do not assert authorised "retired
  again" or "copied". Use valid boundary as held per accepted residual,
  no invent/auto put-back. Explicit authorised change INFO; no
  escalation or registry. Option A not permission to trust garbled
  or inconsistent status. Warn once after relevant record written,
  interruption can repeat/miss. W3 clean only resolved case (O10).
- on_purpose reinstate written before removal as M6 says, NOT merely
  after change; only row1 relevant, actual scope and game/version.
  If interruption between note and removal, note alone must not make
  command appear complete or suppress unrelated later loss; normal
  disk state and existing safe command rerun/owed checks suffice.
  Retire multi-step note/backup and one atomic flag write, preserve
  valid matching boundary on same release repeat. Unreadable held
  results no guessed retirement draw; valid no-history game defer.
- Data-only copy: source record not destination boundary evidence,
  suppress only that inference on imported game. Software-only:
  source flags explicitly adopted; exact changed methods/games, not
  blanket loss exemption for unrelated flags or all methods. Both:
  coherent source flags and record should normally agree; no
  suppression needed for unrelated missing source flags. Imported
  invalid flags remain invalid, ordinary checks. No source local
  approval transferred. Reconciliation note durable before allowing
  ordinary job; cleared per relevant game AFTER new valid record,
  including interrupted record-write/clear boundary (must not
  suppress loss against replacement local record just because old
  note remained). No added permanent identity, use actual record
  continuity and conservative narrow scope.
- Section5 "takes backup's remake owed for games copied" silently
  drops destination debt and source on_purpose, and is unspecified
  for software-only, results-only, both. Explicit ownership/merge
  rules for M2, not copy entire note: data replacement may supersede
  old calculation debt only where verified adopted data/history
  truly satisfies it; retain receiving tree's report obligation
  including ALL coverage and requested historical workbooks, since
  reports/inventory NOT copied. If not demonstrably discharged,
  conservative keep/re-arm; extra recalculation acceptable. Source
  unresolved repair relevant to adopted data must be carried or
  refused as unsuitable; source report-only debt is not blanket
  destination coverage request unless owed full-game repair requires
  it. Software-only preserve data/report debt; new status/code
  changes normal checks. Do not bring source note as local boundary
  proof. Backup facts not certificate. Own restore brings own
  complete state (incl note) and checks normally. If note has stale
  intent, no permanent waiver. Keep rules small, explicit in S8.
This is the key copy/self-repair interaction, not a request for a
history database. Simple conservative re-arming where needed.

SK-03 (M1/M0/M8/M3/section4, S1/6/7/8): bootstrap and recovery.

Support distinct under-way marker, note, installed record. Do not
promise M3 always catches deletion of M1: data-only partial copy
may change no software, and fresh tree may have no installed record.
Missing intentional markers are not supported deletion. Lock plus
marker protect ordinary operation; no claim detect all hand deletion.
M0 includes kept lock meaning (unproved workers/unfinished receiving),
not just "a command is running". Keep exact RAT141/154 lock/borrowed
key/worker cleanup, parent propagates lock-kept exit, no unlock when
own children not proved gone. O1 retain ratified keep lock on
incomplete receiving error (see below), completed intentional
environment pause distinct, completed install with job fault distinct.
No backup prerequisite of nonexistent target or no-op; before
existing changes backup may itself fail -> no mutation.

Common preflight:
- Launcher pending check FIRST where possible, even if settings or
  venv missing; marker read/invalid marker refusal plain instructions.
  Section4 order0 settings check first contradicts M1 in fresh pause.
  Programs also recheck marker, installed expectation, actual paths,
  source/target plan UNDER lock (race between check and acquiring).
  Bootstrap must not depend on importing missing/changed upkeep or
  third-party modules before detecting/diagnosing expected files.
  Scope is own real root/role/safe working dirs and own venv, not
  living cross-tree discovery; no auto stale-lock clearance.
- Copy command is currently planned in src/upkeep and "runs in it"
  per section4; software-copy pause requires rebuilding that very
  venv, and copy may overwrite its executing BAT/module. Need one
  explicit standard-library preflight/resume path for receiving
  copy, available without a working target venv, including pending
  marker exception for same operation, not bypassing all target
  software validation. Install from external release stage works
  already in concept. Copy should reuse common approved receiving
  logic/staging as appropriate, not two independent installers or
  arbitrary archive code executed as installer. Avoid holding
  a target BAT open while replacing it, or old imported modules
  during own post-copy job; Windows actual new child code with
  correct lock key. S1/S8 must agree before S7/S8 detail. No new
  generic deployment framework; design the smallest bootstrap.
- Pending marker binds actual authorised source/scope (release
  checksum, chosen backup facts/name/contents as appropriate;
  no new backup crypto scheme), target role, phase. Another source
  not simply continued because owner says yes: revalidate and
  explicitly reconcile/abandon prior incomplete scope; default same
  retry or owner restore/fresh. Preserve pre-change backup/remedy.
  Marker invalid/unknown -> STOP receiving/ordinary, not assume
  no pending. Remove only after verified actual authorised installed
  record/flags/data/note written; then own no-update child while lock
  held. End rc reflects incomplete/paused/owed. Backup can preserve
  unhealthy state but don't present it as transferable healthy.
  Backup and owner recovery should not be blocked by M3/M2/game
  definition fault; if no usable venv, current Backup.bat cannot
  promise success: owner can preserve old tree/full backup by hand,
  not introduce new backup utility just for this case.
- Fresh creation: check empty (or precisely known own staged
  fresh continuation), correct QA/PROD role, no arbitrary nonempty
  folder. Examples/settings owner action and four scripts, no runnable
  partial tree. Validate supported PC Python availability before use;
  installed target exact Python/list mismatch requires owner action.
  M7 "PATH must be listed version" and M8 uses PC Python: if wrong
  base Python, can print exact requirement before touching target
  (owner installs listed Python first); no circular demand working
  target .venv. Distinguish target mismatch vs bootstrap requirement.
  DEV initial Git transition and backup own old commands only.
- M1/M2/M3 are proposal for three tree record files, not claim no
  additional temporary files or archive metadata ever. No new
  persistent registry. Keep marker writes durable/whole and invalid
  reads conservative, use existing IO discipline.

SK-04 (M3/M8/M9 and O5/O6/O8, S1/6/7/8/10): installed trust and fingerprints.

(a) O5 missing OR invalid INSTALLED in QA/PROD: recommend STOP
    research, updater, reports (ordinary scientific work), not warn
    and proceed as though approved. No known expected roster means
    cannot verify approved software nor safely detect changed engine
    before destructive invalidation. Very rare, easy remedy approved
    install/own restore/fresh; simpler than elaborate unverified mode.
    Backup and authorised recovery must still work; DEV excluded
    ordinary development not damage, actual required files and
    release approval checks stay. Do not retroactively bless
    extra methods with unknown approval on reinstallation; either
    actual approved release can establish them or hold/name/refuse
    until owner resolves. Never synthesize approval from disk hash.
(b) O6 infrastructure STOP agrees. A known altered/missing method:
    preserve its existing evidence and do not run it. If continue
    unaffected work, need explicit nonclean/held policy common to
    job, updater and reporting: don't certify current rankings
    using unverified changed code or quietly omit required method
    and declare clean, don't overwrite good prior record or
    destructively rebuild held method under unknown software.
    Existing foreign/held handling may be reused if actually fits.
    My lean STOP ordinary science on unexpected installed-method
    mismatch too unless existing hold path cleanly provides all
    guarantees; simple safe STOP proportionate, rare and easy
    owner reinstall. A deliberate planner hold of a verified old
    authorised method is different (may run compatible approved
    code). Explicitly distinguish approved retained vs unknown
    damaged/missing. No automatic new approval; no extra registry.
(c) M3 actual receipt must cover expected individual installed
    parts and method/helper dependency fingerprints, incl retained
    extras and approved held older versions. Detect unexpected
    addition too (unapproved new method), not only absent/different
    expected; do not execute newly discovered variant. Compare
    before loading/executing method code and before discarding
    data. Verify complete actual authorised plan after install
    against expected, not "nothing differs from DEV" (legitimate
    holds/extras differ). If source PROD backup has lost/invalid
    installed expectation or pending state, software/both copy
    cannot derive authority from arbitrary bytes: refuse or owner
    restore/fresh. Data-only check actual data usability not
    require source approved receipt when irrelevant. Preserve last
    DEV release applied truthfully vs software snapshot origin;
    older rollback comparison reflects actual known versions/
    source identities, not assume snapshot newer from timestamp.
(d) O8 separate upkeep part sensible **only for genuinely
    operational code**. "a change remakes nothing" not blanket
    exemption if a module changes scientific semantics or the
    meaning/validation of stored data or report currentness.
    In particular M6 status reader/eligibility and M4 calculation
    integrity, engine/forecast provenance format, game definitions
    and scientific helpers must remain in appropriate existing
    scientific fingerprint/normal invalidation rules. Current
    code_identity.infrastructure_files covers every src folder
    except updater/reporting/method variants (36-73); excluding
    src/upkeep is a new boundary. Keep scientific routines in
    existing engine, new plumbing separate where no scientific
    effect; existing method_flags semantic reader stays engine
    (upkeep may invoke it for local commands). Explicit dependency/
    ownership map incl installer standard-library imports, no
    second implementation. Changes to operational upkeep do not
    by themselves invalidate science, but if a change legitimately
    affects science, review/ordinary recalculation via existing
    engine/version mechanism, not a new postponed scientific
    fingerprint. Include upkeep/installer exact bytes in full
    INFRA approval/release and destination checks. Existing helper
    planner hold-back (install_tools.py145-180) must cover indirect
    changes to retained or held-back methods; verify compatibility
    when status active but replacement not approved. No solver.
(e) M9 DEV environment expected list read from authoritative
    script, not INSTALLED (DEV none); jobs warn mismatches and log
    actual version/required package differences. Validate all needed
    direct/transitive and consistency, exact target Python, wheels;
    approved list metadata is not second source of truth. Verify
    copy/restore matching list before executing installed code.
    Owner934 only four scripts during pause, no fifth needed if
    list inside script. Verify exact approved staged script bytes.
    R036 after E, no auto pip, no automatic numerical rebuild for
    package change alone (DEV testing judges). Separate approval
    from scientific fingerprint; keep actual installed expectation.

SK-05 (M7/M8/M10, S6/7/8): archive boundary and explicit transfer scope.

O2 one DEV-made trusted start file beside every release useful;
requires owner amendment REQ18, see section3. Three companion files
one release kind, not three distribution types. State exactly what
is trusted: independently recorded DEV digest, owner selects trusted
start file and digest, not authentication against hostile archive.
Check whole ZIP before extraction/execution, no archive-supplied
code runs for validation, safe member paths before extraction (reject
duplicates, Windows aliases, file-dir clashes, escaping, links),
empty external stage. Never merely sanitize names and call it safe.
Revalidate selected verified staged bytes before mutating target
under lock (plan and approvals). Approved installer bytes included
in INFRA approval. No signature/key scheme, don't execute arbitrary
backup members. Publication no-clobber all companions, only complete
release set usable, incomplete sidecar/start/ZIP refuses. Use Windows
safe exclusive publication, no race on .writing; don't delete owner
releases. ZIP timestamps yyyymmdd_hhmmss as agreed; PC/role/optional
instance word, name collision refuse or unambiguous unique suffix
as agreed, no identity registry.

M10 BACKUP_FACTS generated in ZIP (not permanent extra tree state).
Backup even unhealthy, missing/garbled source data/receipt/game
definitions may mean facts unknown, don't block preservation merely
because last draw/last release not readable; do not invent or certify
values. Backup still needs safe own scope/settings/lock as applicable;
role from actual verified contents/facts consistency, not filename.
For consuming backup validate role, contents, CRC/path safety and
actual selected scope; not extra cryptographic backup scheme.
Owner's restore may choose unhealthy snapshot; warn actual pending/
owed state and manual remedy. Do not certify clean simply because
backup ZIP opens.

S8 explicit matrix and command name neutral ("Copy from a backup",
not only PROD) including QA data -> DEV, PROD data -> DEV/QA,
PROD software/both -> QA, PROD both -> PROD; own restore separate,
never QA/DEV -> PROD except own permitted restore; no DEV software
release install. No live reads/locks/execute another tree. Preserve
local settings/preferences/logs; data-only source_data and research
data incl record, no local flags/venv/approval; software/both
adopt source flags/list/approved snapshot, destination reports
regenerate, no merge/restamp. Verify usable appropriate input, both
games' histories/ledger/same-horizon differences and expected
recalc, explicit older data/software choice, no overwrite before
plan/lock/backup recheck. Scope needs actual rules, not just section6
"backup fails checks". Do not demand valid source calculations for
accepted-only seed or valid software receipt for data-only if
irrelevant. Optional seed accepted master+ledger ONLY into newly
established tree prior to first science, owner choice, checked and
truthful establishment. If official STOP then no automatic fallback;
explicit owner seed only where genuinely fresh scope (don't quietly
overwrite already valid calculated other game). No legacy migration/
conversion. Fresh first ordinary full fetch default; if seed used
own no-update job then ordinary owner fetch. S8 manual restore
checklist full same safe-path rule (O9), not new helper.
Owner chooses fresh replacement even first, old aside practical.
Section6 remedies include manual safe lock clearance, no auto retry.

SK-06 (M11/M12, S2/S9): complete updater state and evidence semantics.

Table "results file and ledger both valid" means pair matches shared
accepted last-line check, not merely each parses. Credible readable
master + ledger hash/last-line mismatch/truncated ledger is repair
subject to full overlap comparison; do NOT classify credible master
as invalid and bypass STOP just because ledger differs. Full fetch
must cover all held valid draws, STOP on any conflicting or missing
held draw (existing coverage), new draws beyond held allowed: "if
equal" means agreement on held prefix/coverage, not exact file or
entire history equality. Full validation/anchors/era/date checks,
existing source manners; distinguish access errors/links/hardlinks/
folder in place from invalid contents, true STOP not permission
to delete. Actual repair re-establish accepted master+ledger, ledger
continues only if credibly valid and truthful; no fabricate old
lines, repair label appropriate, lost ledger new valid baseline.
An ordinary catch-up/NO_CHANGE or orphan temp alone not full-game
remake. Earlier accepted masters (or held credible master before
replacement) for comparison, never disputed grab. Invalid master not
accepted evidence, agree no routine extra copy; don't destroy only
material useful unresolved evidence in rare case, per REQ33. Retain
small bounded recent accepted copies, latest useful unresolved STOP
grab(s) without repeated duplicates; "next STOP replaces it" only
when same fault/evidence safely superseded, not automatically discard
different still-material unresolved conflict. No archive manager or
routine owner housekeeping. If nothing credible to compare warn
that, don't claim unchanged. Signs of prior history distinct from
comparison; grabs not sign, interrupted first fill leftover not
necessarily previous accepted history, use existing evidence and
honest classification. Full repair debt SK01. Updater END timestamp,
ordinary INFO vs numbered W kinds, unresolved failures nonclean,
explicit exact remedy, recap. W6 vs W5 scopes distinguish site STOP,
disk/worker/lock fault, held workbook, failed backup science stands.
About six kinds not quota; use existing codes/exit semantics, no
new persistent STOP latch. Site STOP suppresses further fetch for
both games, accepted data may still be worked under existing rules.

SK-07 (F4/M4/M5/O4/O9, S4/8): moves, report truthfulness and restore.

O4 agree remove root path as a reason for staleness, retain role and
actual content/engine/reporting/method/status/settings/coverage checks.
Inventory.made_from_now116-130 records [role,root], staleness204-217
compares entire key; adjust comparison not erase useful historical
computed origin. Inspect printed report provenance fields: any old
location/PC displayed must be understood as report's actual origin,
not claim current live root. Existing report bytes may remain
unchanged on move, new reports reflect actual new origin; no
restamping merely because root moved. Compatibility of old inventory
path entries, role guard still. A change of reporting software
may legitimately rebuild its reports once; no engine recalc solely
from move or installer/upkeep operational changes. Explicit ALL
repair and missing coverage, known historical workbook requests
and unknown times per SK01/REQ12. Reports-only never calc/fetch.
O9 same safe path validation applies manual restore as any ZIP use
(REQ18/27). Python testzip tests CRC, not path safety; extractall
sanitises some unsafe names, not evidence no alias/duplicate/link/
file-dir conflict. Don't claim it cannot write outside under all
conditions. No new restore command/helper necessary: short exact
trusted standard-library preflight using same validated member
rule, reuse existing validator or documented paste-proof procedure
from trusted installed/release context; never run code from backup
to check itself. Empty destination, no links, no active tree
overwrite; tasks off/no job, owner-selected correct snapshot, role
alone insufficient, own settings review/venv exact list, no-update
then ordinary. Preserve old aside; if snapshot incomplete/pending
explain normal recovery, choose another/fresh. No general hostile
archive framework. User noncritical risk does not justify weakening
already agreed simple safety checks.

SK-08 (sections4-10): command matrix, requirement homes, continuity.

Keep ten sections in given order: S1 shared entry/recovery contract,
S2 source acceptance/debt, S3 research, S4 reporting, S5 status,
S6 settings/env/backup/provenance, S7 release/installer, S8 copy/
manual restore/move, S9 messages, S10 transition/tests/manual.
S1 assumes S6/S7/S8 bootstrap, S2 assumes S3/S4 hand-over, S3
assumes S5 statuses and S6 provenance; define those interfaces
now, do not let later section silently revise. S4 inspect inventory
and actual output currentness. Maintain one source of definitions
and one table (not multiple independent documents). Table may use
short notes/column groups rather than unwieldy wide grid, but must
actually describe each command's authority/read/write/preserve/
invalidate/owed/refusal/recovery. Section5 currently omits or
misstates:
- shared start preflight and M2 read by ordinary commands, M3
  read by updater/research/reports/status, invalid receipt refusal;
  research reads results even --no-update, updater reads prior
  history traces/retention/record as evidence, report reads M2
  and potentially on_purpose/currentness, no unrelated writes;
  flags local per game, engine marker distinct; retire/reinstate
  report and calc invalidation/owed (disk where enough).
- copy M2 not simply source note; all receiving mode/marker phases,
  actual receipts, flags, package scripts and local settings,
  source validation/backup, own no-update child reads/writes
  science/report obligations; installer same, release not directly
  overwriting calcs; child lock key/kept exit. Backup carries state
  only, own role/PC metadata and output, no venv/lock. Source
  backup role/scope, fresh optional seed explicit.
- settings, approval marks (Make_Installable writes, Who_Uses
  read-only, not conflated as one "as today" row), method/helpers
  and infrastructure fingerprints, installed software, release
  create/check/extract and backup creation/check, warnings/logs/
  exit and worker ownership. M7/M8/M9/M10/M12 not merely implied
  by a narrow .venv column. Separate environment-script owner
  actions (pending allowed; activation vs create/rebuild), restore
  and move distinct, restore carries state vs move preserves,
  look-only no mutation, all relevant true stops/owner remedies.
  No requirement for every cell filled if truly irrelevant.
- explicit normal status/release/recovery interlocks: same
  release retry, pending copy/installer no other operation unless
  authorised recovery, safe lock removal owner only, missing/
  invalid marker vs ordinary owed, no actual PC work.
Requirement map all37 present. Add explicit homes/cross references:
REQ04 M0/worker/STOP/backup, S1/2/3/4/7/8/10; REQ05 full report
S4; REQ09 S2/5/7/8 as well as S1/3/4; REQ10 S5/7/8 scope;
REQ12 M2/M5 ALL and currentness S4; REQ14 F1 normal eligibility
and reports S3/4/5; REQ16/18 S6/7/8 incl manual restore checks;
REQ20/21 S1/6/7/8 actual receipt and pause; REQ22 S1/3/4/7/8;
REQ23 S1/6/7/8 first job/source; REQ25 S1/3/4/6/8; REQ26 S4
path too; REQ28 S1/2/3/4/6/7/8/9 actual fault scopes; REQ29 old
readers including reporting S3/4/6; REQ32 M12 plus source/receiving
and END time S2/7/8/9; REQ33 S2/3/4/8 backup/evidence; REQ34
scheduled refusal and truthful ends S1/2/7/8; REQ31 standing
master JSON verified in release/engine, no new design; REQ37
accepted exclusions, not missing home. No need exhaustive cross
links to every generic requirement, but specific responsibilities
must be visible. Include actual regression plan in S10 per36:
unsafe archive, no-clobber, exact list/mismatch/failure, pending
resume (copy too), new process Windows launchers, unknown receipt/
held approved code, interrupted acceptance and debt handover,
data copy then genuine unrelated flag loss, both games, local
retire/reinstate/release, restore/move and fresh. No exhaustive
campaign. Owner-only live OZLOTTO scratch separate GO, ordinary
QA then PROD/i5 both-game acceptance. E mandatory after combined
work, R036 afterward; no extra stage installs.

Extend section7 walkthroughs with shortest counterexamples:
(i) repair note before acceptance -> power loss -> --no-update;
(ii) after full invalidation before clearing trigger; after new
science record before report debt handover; after pending inventory
write before clearing note; LAST prior -> ALL rankings;
(iii) receiving software copy needs env -> venv deleted ->
scheduled job refuses -> same copy resume -> new own job/lock;
(iv) data copy while QA owes full report coverage, imported
record -> new local record -> genuine loss; (v) manual own restore
and move incl incomplete backup/pending note and retained good
reports. Keep short, not every possible crash. Existing five
sequences amend as above. Owner's integrated design continuity
requires review changed skeleton before detailed sections. Section
9 text explicitly re-review ALL affected earlier sections and
mapping on common change; record unresolved placeholders not
silently settle. Final whole Extra read then independent whole
review/owner ratification. No section approvals.

## 3. O1-O10 dispositions (explicit)

| Open point | Reviewer position |
|---|---|
| O1 release lock on error | **Retain ratified REQ20/25.** Keep lock after incomplete receiving error as now agreed, marker additional guard. Planned verified environment pause releases; complete receiving with ordinary job owed distinct; worker proof unchanged. Rare owner recovery extra step is proportionate, familiar manual procedure, no requirement change or owner question needed. |
| O2 one start file | **AGREE recommend owner approval.** One trusted DEV-made companion BAT for all releases simplifies fresh/update and avoids replacing executing target launcher. Separate trusted checksum checked before extraction/execution, safe stage, exact Python preflight, no archive-supplied bootstrap code. Publish complete set no-clobber. Changes REQ18 wording, owner word required. Until then ratified default. |
| O3 hand-over | **AGREE in principle, conditional SK01.** Durable successor first, then clear predecessor; brief overlap safe, no repeated full deletion. Debt not merely disappearing, full ALL ranking coverage, acceptance state and currentness explicit. |
| O4 move/report path | AGREE root-only change not stale; retain actual provenance and all other staleness inputs SK07. |
| O5 missing receipt | **Prefer STOP** for QA/PROD ordinary research/updater/reports when missing or invalid; owner installer/restore/fresh; backup/recovery remain. No unverified approved mode. DEV distinct. |
| O6 software differs | Infrastructure STOP agreed. Known unexpected method mismatch do not run, keep evidence. Lean same STOP rather than complex unsafe partial certification; continue unaffected only if reuse current hold semantics proves nonclean/no invalid science or destructive data loss. Verified approved retained methods distinct. SK04. |
| O7 corrupt note | AGREE conservative both games' full remake obligations with warning if genuinely unreadable/invalid contents; safe validated inputs only, no source fetch solely from note corruption, no flag put-back; lose deliberate context -> quote uncertainty, no blanket exemption. Access/IO/write failure STOP, don't assume empty or overwrite inaccessible. No clear pending M1 from M2; no extra registry. |
| O8 upkeep fingerprint | AGREE genuinely non-scientific plumbing separate. Do NOT exclude scientific dependency/semantic code from existing invalidation scope. Keep full INFRA approval; SK04(d). |
| O9 manual restore | AGREE no helper. Disagree weaker archive precheck: use same safe-path rule by simple trusted standard-library checklist, not testzip/extractall alone, SK07. |
| O10 resolved warning clean | AGREE only after actual valid new state and all relevant work completed; W3 remains in recap/log, not hidden; garbled retirement or unwritten needed state/owed work nonclean. Option A accepted residual, no new latch. |

Only O2 proposed change to owner now. Suggested plain question:
"May we have DEV make one small start BAT beside every release, used
for both a fresh tree and an update? It checks the separate ZIP checksum
before unpacking, then starts that release's installer. It avoids two
different ways of starting an installation. We recommend yes."
Do not also ask O1 unless you have a material reason to challenge
retaining the ratified behaviour. Other dispositions joint ordinary
design choices within baseline, not new requirements. Any genuinely
material requirement change still owner decision.

## 4. Next turn

Please address SK-01..08 and O1..10 in focused revised skeleton v0.2,
one frame, not detailed sections or extra framework. Keep concise
where possible; define responsibility/ordering and failure-state
contract now, exact file formats/algorithms/messages later. No need
to solve every test or implement code here. If concur O2 seek owner's
single word, update baseline/decision only upon approval. As ratified
if not approved. Both AIs check revised skeleton before any section;
Fable High for reply/sections, Extra reserved for skeleton/final
cross-check per owner instructions (prompt if needed). Handover at
skeleton checkpoint, then after each section. Owner unwell approved
baseline unread; welcome later points through normal amendment.
No design part ratification, no code/test/PC GO.

Signed: ChatGPT independent reviewer, 10 December 2026.
END.
