# Step 2 - independent review of Claude's consolidated ZIP requirements v0.5

10 December 2026. ChatGPT independent reviewer; owner GO entry927 and explicit relay.
**CONDITIONAL CONCURRENCE. Sound overall direction; focused corrections below.**
Requirements only. No design, build, test, installation, migration or PC authority.
The owner is unwell and wants sensible, proportionate decisions by the two AIs.
Realistic likelihood and consequences, non-critical recoverable home research,
scientific correctness, reliability and KISS govern. No elaborate protections
for negligible risks. No owner question blocks this turn.

## 1. Basis and overall direction

Read in full at main 925144c41687a1456de257586b60b907b8d06814:
- exchange/Claude_ZIP_Requirements_Consolidated_Candidate_v0_5_20261210.md,
  blob b082a79f7331692c04e662bc924530eb4ed4b761, Z01-Z20 and all sections.
- exchange/ChatGPT_Two_PC_ZIP_Requirements_And_Proposal_v0_4_20261207.md,
  blob 56a08db62a0a2e7956ee67c43ae077d70b765f70, all 584 lines.
- exchange/ZIP_Requirements_Joint_Discussion_v0_1_20261207.md,
  blob d5a619331794ac4f05593a60c8370c2a51067381, all 1181 lines/turns1-7.
- Entries824/825/835/836 and921-927; joint v1.1/register v0.7 independently
  verified entry926. Apply Option A and retention clarification 924/925.
- Read-only source checks: deploy/install_tools.py, tree_tools.py,
  research/code_identity.py, settings.py, backup.py, relevant research_job.py,
  dependency BAT; prior direct readings of method_flags, science_identity,
  updater at the same software revision. No execution, PC or site contact.
  Windows behaviours remain to be rehearsed under later separate GO.

Agree two ZIP categories, complete release, local settings, independent
environments, no persistent tree ID, fresh i5, legacy fallback on 3900X,
manual move and recovery, ordinary i5 acceptance, no separate science
fingerprint now. UF01-09 already completed under RAT157/158, not reopened.
Continue through this candidate and focused response turns, not a competing
baseline or a new shared discussion. The parked log's NEXT line still says
nobody; turn7 anticipated Claude revising its findings and reviewer
responding. Entry927/owner relay now authorise this separate review.
Leave old turns intact; Claude records pointer/dispositions on its turn.
After focused consensus issue one concise ZIP requirements candidate for
owner appraisal (reviewer consolidation or agreement with Claude's single
consolidation), then ONE reconciled step3 baseline.

**Additional owner direction during this review, in order:**
"safe recovery may be start a new prod (or QA) afresh, if need be."
"it may even be mid level resort or if need be a first level resort for
something unhealthy occurring"
AGREED. This supersedes any interpretation of new-tree recovery as
necessarily a last resort (including joint proposal14 and risk row55).
Fresh establishment is an ordinary OWNER-CHOSEN recovery option at any
appropriate point when simpler/safer than diagnosis or in-place repair.
No mandatory escalation ladder or elaborate recovery utility.
Preserve old tree/backup where practical; state consequences of genuinely
fresh scientific history, versus a replacement populated from a valid
selected snapshot. No automatic abandonment, deletion, or replacement of
an unhealthy tree; normal automatic self-repair remains as agreed. No
need to exhaust every other recovery option. Carry this clarification
into the step3 baseline and risk treatment; no separate reissue needed
of joint v1.1/register v0.7 now. No live intervention authorised.

## 2. Material corrections (NEEDED)

ZB-01 - Independently expected release identity before use (Z02-04).

Joint proposal19 requires expected install ZIP identity separate from the
ZIP itself. Internal manifest/self-declared hash and Python ZIP CRC checks
do not supply it. Z04's unpack-then-check order and update launcher do not
cover a new PC or today's QA/PROD, which have no installer. Retain owner's
release-supplied current installer, in its own top-level folder.
Recommend a simple separately recorded DEV SHA-256 of the completed
release, checked using already trusted standard tools (e.g. certutil or
Python) before extraction/execution. No signing/key service or additional
versioned helper. Owner chooses trusted project-produced archive; this
is accidental wrong/corrupt release protection, not hostile-code proof.
Check safe, unambiguous archive paths and structure before extraction;
use empty external staging, not stale unpacked files. Then the installer
checks approved inventory, plans and revalidates source/target before
mutation. Manifest lists payload, not recursively its own checksum.
Use the same practical preflight for fresh and existing trees, including
old installers. No editing release or substituting its installer by hand.
Correct Z03/04 and the walkthrough. Exact procedure belongs to design.

ZB-02 - Do not extend release integrity machinery to every backup (Z01/03).

Proposals18/19 explicitly distinguish install ZIP integrity from ordinary
backups. Withdraw mandatory per-member SHA manifest for every backup.
Use simple backup metadata as useful (role, PC, optional label, time,
known release/horizons), normal ZIP integrity/CRC and safe paths, required
content and scientific compatibility checks when consumed. No extra
cryptographic backup checksum scheme. A recovery backup can hold damaged
or incomplete state; do not refuse making it just because it cannot
certify science. A copy requires appropriate usable input before replacing
good destination data; restore can recover then self-repair.
Manifest membership alone does not guarantee safe Windows paths:
reject escaping, ambiguous/duplicate/alias and file-directory conflicts
and links as appropriate. Reuse proportionate existing checks, not a
large malicious archive test catalogue.
No-clobber covers both staging and final publication: current backup.py
90-107 exists-loop/shared .writing/os.replace can race in shared folders.
Use exclusive/unique staging and safe non-overwriting publication;
refuse a clash or choose another name. No incomplete ZIP presented as
complete. Do not mandate an extra full reread of every routine backup
merely to implement a new integrity scheme. Old backup read path retained
for migration and own recovery, no general conversion framework.

ZB-03 - Approved release vs actual installed software (Z01/02/05/06).

Agree clean INFRA approval as it stands before making release, including
all shipped installer/launcher/dependency/example/manual bytes under
appropriate deployment approval. A complete release is a complete OFFER,
not guarantee every target can take every part. Keep exact method approval,
shared helper compatibility and existing planner holds (install_tools.py
145-180). Unapproved payload may be omitted if simplest, or travel inert
and explicitly uninstallable; never run/install unapproved bytes.
Release carries explicit named active/retired intent, not DEV local
IN_PLACE_SINCE, retirement draw numbers, configuration or data.
Status and software approval separate: reconcile status of a named
existing method even if a replacement is unapproved, but never install
absent retired methods or unapproved changed code. A compatible existing
approved older version may be reinstated; if not compatible, name hold/
refusal and remedy. Do not silently change retained/extra methods via
shared helper replacement. No dependency solver.

Z05 uses last release record as expected installed roster; these are
not necessarily identical (retained extras, prior approved versions,
held-back methods, PROD software/both copies). Record actual expected
accepted installed software/fingerprints and last applied release/
provenance truthfully; a single simple record if sufficient, not two
registries. Ordinary detection uses actual expectation, not an assumed
exact release match. Preserve legitimate old/extras and distinguish
missing/altered bytes; never approve arbitrary bytes by recording them.
If expectation lost, don't invent approval; owner remedy. DEV legitimate
development/Git authority distinct. Print actual exceptions; do not
certify exact standard where there are held-back or extra parts.
Known older release refused absent explicit owner choice. Local DEV
clock/date is practical guidance, not a globally monotonic sequence
(restored DEV or changed clock); show identities and uncertainty when
ambiguous, no sequence service. Same release repeat still reconciles
status, preserves unchanged boundaries and does only necessary work.
Keep existing no-network installed target job.

ZB-04 - Explicit transfer scope and one coherent transition (Z07-11).

Ordinary matrix correct in principle. Make Z09's "last backups of the old
ones (a PROD backup, software and data)" unambiguous; do not replace the
new final release with legacy software or overwrite QA's distinct history.

(a) Fresh empty QA/PROD: approved release software, independently fetch
    whole official history; optionally owner deliberately selects accepted
    master+ledger only from a PROD backup if needed/wanted. Not a general
    PROD data-only import. STOP on source failure remains STOP; no automatic
    fallback/retry. Validate both games and definitions before seed. Start
    draws as existing rule: first valid held last draw, counts next.
(b) Data only into DEV/QA: accepted source_data and research data as today;
    no source local software/flags/settings/report preferences/logs/venv.
    Validate input; keep destination flags and reconcile actual content.
    DEV may take QA data as already agreed. QA software only from PROD:
    associated source flags travel as today, not approval authority;
    data stays, rebuild where necessary. Both into QA or PROD from PROD:
    adopt source software, associated local boundaries and science, not
    source environment settings/logs. Destination report preferences stay;
    reports regenerated as needed. No forecast merging or restamping.
    Before replacement show both games and expected rebuild, require
    deliberate older-data/software rollback choice if applicable.
    Trusted permitted snapshot software is distinct from DEV release.
(c) Own restore: owner selects intended environment's backup, role checked
    from actual contents, no persistent ID; full recoverable scope/settings,
    review local paths/PC, recreate venv, own job --no-update, then
    ordinary update. Not a general QA-to-QA clone or QA-to-PROD route.
    DEV Git + own backup/owner full backup remains distinct. Validate
    safe extraction BEFORE using archived bytes. Stage in empty folder
    outside active target, keep old aside, no overwrite of active tree.
    Restore/move helper postponed; simple manual steps rehearsed.
    Z04 never run code from backup means never execute an archive's
    source installer or arbitrary members directly. After explicit
    validated own restore/permitted software copy, installed target
    software runs normally; otherwise U10/U11 cannot work.
(d) 3900X transition: rename old QA and PROD to non-role endings, disable
    their owner Scheduled Tasks, preserve each one's backup/old tree.
    Prefer continuation of EACH own state: QA from its own QA backup,
    PROD from its own PROD backup, with final approved release in new
    target BEFORE any job. No QA data into PROD. Restore then update
    before research, or fresh release then adopt only permitted old
    state/flags; pick simpler safe sequence in design. Legacy role from
    old settings without requiring old paths on current PC; old PC
    not recorded where unknown. No general legacy conversion tool.
    Rewrite local settings as necessary, own venv; one intended full
    rebuild per existing 3900X tree (engine change under current rules),
    not a pre-design guarantee. Do not run old job then new job merely
    to do migration. Preserve original prospective marks in backups;
    new forecasts truthfully made after known outcomes. DEV stays Git.
(e) Owner's latest clarification: fresh QA/PROD is explicitly supported
    as first, intermediate or last recovery choice, as appropriate.
    Set aside damaged environment when practical, use fresh establishment
    (Z08) or permitted coherent selected backup; never quietly discard old
    history to claim repair. Fresh science/establishment/OV-1 starts as
    such. No elaborate recovery just to preserve every past record.
    A fresh PROD can independently fetch even if all project PROD
    backups lost; owner full backups help, not a mandatory dependency.
    Do not introduce any special all-backups-lost transfer exception.

Code basis: tree_tools.copy_software 137-155, check_prod_holds 158-174,
copy_from_prod 175-233, check_backup 247-279, restore 282-340.
Mainly present scopes adapted to selected ZIPs, not new transfer modes.
No data source or other environment becomes mandatory for any PROD.

ZB-05 - Interrupted receiving and first establishment (Z05/07/08/11/18).

Keep lock after substantively incomplete install OR copy. Failure before
mutation does not strand lock except existing worker safety rule. Distinguish
incomplete receiving operation (block ordinary jobs until owner remedy)
from verified complete software/data replacement with calculation/report
work owed (ordinary --no-update job can finish scoped work; nonclean
until resolved; keep lock when own workers not proved gone). Avoid deadlock
by telling owner "run same release again" while lock forbids doing so:
owner-only existing safe lock recovery, verify no live processes, explicit
retry or restore or fresh establishment; no automatic unlock/retry.
Design exact recovery, not a new lock system. First tree absent/empty;
no backup of nonexistent target; no runnable half-made target before
complete validated software/settings/venv. Owner tasks off during move/
restore/transition; verify no live job. Preview no writes, backup or
status change; real operation rechecks source/target under lock.
Use existing after-copy/install own target job --no-update, except fresh
establishment or transition sequencing where owner prepares it first.
No site fetch on install/copy/restore completion; ordinary job afterwards
owner's choice. Pre-replacement backup remains prerequisite for existing
target, not for fresh creation. If that fails, owner can create elsewhere
without destructive action on original. No new recovery bureaucracy.

## 3. Complete Z01-Z20 disposition and smaller recommendations

| Z | Disposition | Required clarification or recommendation |
|---|---|---|
| Z01 | AGREE with ZB-02/03 | Two ZIP types, full offer, no incremental releases or extra exact-standard command. U10 explicitly authorised replacement distinct. |
| Z02 | AGREE with ZB-01/03 | Clean approved INFRA, include installer and deployment files; status intent separate; no DEV draw boundaries. |
| Z03 | REVISE ZB-01/02 | Independent expected release hash; simple backup validation; safe extraction and atomic no-clobber. |
| Z04 | AGREE with ZB-01/04 | Release's own installer; same trusted preflight fresh/update. Never execute directly from backup/stage as installer. Installed restored code may run. |
| Z05 | REVISE ZB-03/05 | Actual expected installed roster, not just last release; repeated status reconciliation; backup, lock and owed-work distinctions. |
| Z06 | AGREE with clarification | Applicable approved release has last word, named status only, same version reinstatement retroactively fills; truthful made-after; retain valid start or now if lost. Option A: quote prior record, no recovery of boundaries, no tree ID. Garbled retire skips/nonclean, valid deferred game key normal. Local status changes locked, backed up before meaningful change. |
| Z07 | AGREE with ZB-04/05 | Explicit transfer scope, local vs adopted flags, settings/reports, rollback; prevalidation; no merging. |
| Z08 | AGREE with ZB-01/04/05 | Fresh i5 default, owner-selected PROD accepted-only seed alternative, no automatic fallback after STOP. |
| Z09 | AGREE with ZB-04 | Rename old trees; preserve EACH own history; final approved software before job; one intended engine rebuild, no guarantee timing. |
| Z10 | AGREE | Manual inactive move, recreate venv, adjust local settings/tasks/paths, no science invalidation from location alone. |
| Z11 | AGREE with ZB-04/05 | Validated manual own restore; fresh tree a recovery choice at any point; no forced recovery ladder or new helper. |
| Z12 | AGREE with ZB-02 and ZE-01 | No persistent ID. PC/role/time, optional human label, never overwrite. No mandatory per-line PC field. |
| Z13 | AGREE with ZE-02 | Own role/settings only, path/role guard, external folders, useful optional PC mismatch warning. |
| Z14 | AGREE | Current approved JSON including website slug/code, engine scope, both consumers; no new work. |
| Z15 | AGREE | One existing universal wheels-only dependency script; fail clearly when incomplete, verify actual imports/packages, owner prepares supported Python/Chrome. No new package-pinning policy. |
| Z16 | AGREE with ZE-03 | Bounded useful accepted evidence, no growing archive, cleanup only safe own system files. Ordinary backup ZIPs owner-held. |
| Z17 | AGREE with ZE-04 | Unattended STOP last; no new latch by default; real stops and truthful status, owner only tasks. |
| Z18 | AGREE with ZB-05 | Source/scope/target/change/rebuild/owed recap, preview, no false clean. |
| Z19 | AGREE with ZE-05 | Focused invented tests/rehearsal and ordinary i5 acceptance; no elaborate cross-PC campaign. |
| Z20 | AGREE with clarification | Defer separate scientific fingerprint, helpers, pinning, installer substitution. All PROD backups lost not a special case requiring extra transfer mode; fresh independent official fill already works when source available. |

ZE-01 (E/P) provenance: current computed_in role/root is already truthful.
Adding PC to each computed line is not necessarily "no cost" just because
one rebuild is planned: schema/reader/validators/report comparison and
old records compatibility, future storage/testing. No real scientific
use identified by owner (no pooling, no cross-PC comparator). Recommend
PC name in ZIP names/metadata and job log as needed; preserve existing
per-line origins unchanged, don't add a per-line field solely for provenance.
If Claude can demonstrate a concrete worthwhile purpose and no compatibility
machinery, consider as small enhancement; otherwise postpone. No new owner
question now. Optional instance word only when useful, not a requirement
that every tree has one. Never rely on it for safety/approval. Use distinct
backup folders, simple no-clobber. Filename collision handling also for
releases; no registry or sequence service.

ZE-02 (E) settings: PC-written-for optional warning acceptable, cheap if
settings reader already changes. Owner says ID changing normal; no refusal
just because PC differs. Is it needed? only useful as reminder of moved
settings (workers, backup/transfer path and venv). Keep if genuinely small;
do not add identity bookkeeping or auto-rewrite configuration. Existing
validity/worker/path guards remain hard checks. Guard own root derived
from launcher, suffix consistent role, no other tree paths, backup and
transfer outside active roots, owner responsible for unknown other roots.
Default workers/spread as ratified; no hidden topology changes. Never
overwrite ENVIRONMENT or REPORT_SETTINGS on install/copy. Own restore
explicitly includes its own settings, adjust on different PC.

ZE-03 (N) retention: agree retain small bounded set of recent accepted
master copies per game (number in design), and useful current/recent grab
only, no reason to keep all old grabs. Important distinction: earlier
accepted masters support both prior-history evidence and draw comparison;
grabs not evidence of acceptance. Actual updater keeps grab before
validation. Never delete only useful unresolved evidence, no new archival
queue or per-fault database. Use existing backups where sufficient;
cleanup own known superseded artifacts after accepted successful update
or completed repair, not on unresolved STOP; no arbitrary file deletion.
Repeated STOPs must not themselves generate unbounded duplicate retained
evidence; use a small bounded treatment, preserve what materially matters,
owner warning, no auto retry. If no comparison survives say so, if credible
other signs of prior history survive still repair not first fill. No
automatic reading ordinary backup ZIPs. Avoid housekeeping requirement
and unnecessary new warnings. Existing backup ZIPs never auto-deleted.
Keep before/after job backup points. No extra disk retention mechanism.

ZE-04 (N, unattended last) agree no new STOP latch by default. Existing
site STOP, current job stops fetching other game, no auto retry within
job. Scheduled normal cadence is not an evasion/retry loop; if access
blocked/challenged owner should review/disable scheduled task, don't
design daemon or retry schedule. A persistent site STOP is not necessarily
locally reproducible (site challenge gone); don't claim every STOP recurs
until manual remedy. Existing real conflict persists while credible
accepted file disagrees. Incomplete install/copy lock, ordinary owed work,
worker safety and honest nonclean status enough for this low-criticality
system. Owner sets local Scheduled Tasks, disables them for moves or
maintenance, checks console/log/exit and path; no forced process kill.
No AI/runner site/results access or task scheduling. Reopen latch only
if later actual need, no new default requirement.

ZE-05 (N) qualification: small representative invented-data tests on
both games, existing suites, Windows scratch rehearsal. Include wrong
release hash/malformed unsafe archive, role/scope/older data refusal,
held-back helper/actual software roster, same-release status reconcile,
incomplete install/copy and safe recovery (including fresh replacement),
legacy transition with final release before first job, ordinary own
restore/move, independent same-role destinations/no clobber, lost flags
Option A and retained evidence full refetch. Validate no cross-tree
live access, scope and lock/owed work. Existing worker qualification
retained; no duplication. Owner-only real OZLOTTO exercise(s) as agreed
proposal26 and i5 normal acceptance, separate explicit GO. Do not
promise exact equal bits across package versions; don't demand cross-PC
scientific rebuild for proof. Correct owner docs, examples/manual/README
deferred items and templates as relevant, not unrelated refactor.

## 4. Parked code reconciliation (all sixteen ZC rows)

| Earlier | Answer now |
|---|---|
| ZC-01 | Agree complete release, Z01-02/ZB-03. |
| ZC-02 | Agree drop separate U08 exact standard. |
| ZC-03 | Agree useful release identity, actual expected installed roster separately understood, ZB-03. |
| ZC-04 | Agree release-supplied installer, independent precheck ZB-01. |
| ZC-05 | Agree no separately maintained helper, supported Python/OS tools and release; examples included. |
| ZC-06 | Old F4 superseded; fresh i5 and optional PROD seed, ZB-04. |
| ZC-07 | Legacy backups supported for transition/own restore without old path identity, ZB-04. |
| ZC-08 | One intended rebuild across existing trees per integrated release, not guaranteed; i5 fresh default (withdraw old no-rebuild promise). |
| ZC-09 | Postpone separate scientific fingerprint, keep comprehensive approval. |
| ZC-10 | No persistent identity, optional label, no mandatory per-line PC field; ZE-01. |
| ZC-11 | Optional helpful PC warning not STOP, ZE-02. |
| ZC-12 | Incomplete install/copy block; verified receiving plus owed science distinct, ZB-05. |
| ZC-13 | Fixed approved master JSON now already engine scope, preserve. |
| ZC-14 | Q4 decided universal short wheels-only script, no PC exception. |
| ZC-15 | Release independent validation and proportional ordinary backup checks, ZB-01/02. |
| ZC-16 | Manual move/restore, safe validation/rehearsal, fresh replacement normal recovery choice, ZB-04/05. |

Q1 optional instance word; Q2 fresh i5 default; Q3 current release installer
with independent check; Q4 decided entry836. No reason to re-ask those
questions. All G/U/TPC substantive requirements preserved except explicitly
superseded above and by owner's latest directions. Correct candidate section
references (header calls section9 correct, "section7 lists where meet" is
section4; Z05/installer references section0 Z04). Plain words.

## 5. Walk realistic cases and check proportionality

- Release and update: owner approves DEV, produces complete release and
  separate digest, carries selected archive; verifies before extraction,
  applies to one QA, then chosen PROD. Hold-back methods named; actual
  installed expectation recorded; own no-fetch job. Same release repeat
  normally no extra rebuild and no changed cutoffs, reconciles local flag.
- Empty i5 PROD: Python + trusted release, local settings/venv/dependencies,
  owner first job official history. Fresh boundaries truthfully begin
  here. No need for 3900X data or direct access. If official source stops,
  STOP; explicit owner choice to seed accepted-only from PROD if available.
- Existing 3900X: each old tree aside and own recoverable history imported
  under final release; no legacy software after final approved install;
  retain backups/old prospective records. No live cross-tree access.
- Existing QA uses selected PROD ZIP: data/software/both scope, local
  settings retained; source flags only software/both; valid science kept,
  necessary changes remade, no merge. QA to DEV data similarly.
- Unhealthy QA/PROD: owner chooses ordinary self-repair, re-install,
  restore, or fresh tree (at first or any later point) based on simplest
  reliable remedy. No forced root-cause campaign to preserve data that
  can be regenerated. If fresh, truthful loss of history/old boundaries;
  keep former tree/backup where practical. No automatic replacement.
- Move/restore: owner inactive tree, external validation, correct role,
  recreate own venv, update settings/owner task path; no path-triggered
  rebuild. Ordinary currentness checks. A valid snapshot may carry old
  software; permitted own restore/PROD copy explicitly selected, not
  automatically upgraded/downgraded. If transition, final release first.
- Lost retirement after import/move: quote prior record if available,
  no put-back/no identity check, active and gap fill, owner local retire
  or next approved release. New cutoff only, no claim original restored.
  Deliberate reinstate not treated as corruption. Valid calcs not lost
  because path changes.
- Interrupted receiving: lock prevents ordinary run until owner resolves
  safely. Completed receiving with owed science permits scoped finishing
  run; no unclean success. New tree alternative always available.

No complex machinery for rare same-role cases, clock reuse, location
identity, malicious archive signing, per-PC comparators, permanent
warning registry, backup archive hashes, general legacy migration or
special recovery escalation. Preserve useful checks already in system.

## 6. Owner appraisal and next turn

Agree keep appraisal concise. Defaults for owner at consensus:
1 fresh i5 PROD, independent fill; accepted-only PROD seed if chosen.
2 keep 3900X old QA/PROD aside, continue each own valid history under final
  release; one intended rebuild in each existing tree, original marks
  retained in old evidence.
3 optional archive instance label, PC/time names, no persistent ID.
4 PC in archive/job origin, retain existing line provenance; recommend
  no extra per-line field unless concrete benefit established.
5 bounded useful updater evidence, owner backup ZIPs untouched.
6 new QA/PROD as a normal selectable remedy, even first choice; already
  directed by owner, not an unanswered question.

No owner input requested now. Claude focused response/revised candidate
to ZB-01..05 and ZE-01..05; avoid another full cycle on settled requirements.
Consensus -> one owner-facing candidate, preserve traceability, both
handovers at checkpoint, then owner appraisal and prompt before step3
(Fable High for Claude). Step2 remains Opus High; no model switch now.
Step3 incorporates latest Option A/retention/fresh recovery choice and
all ZIP requirements into ONE baseline; owner approves before integrated
design. No design/build/PC GO.

Signed: ChatGPT independent reviewer, 10 December 2026.
END.
