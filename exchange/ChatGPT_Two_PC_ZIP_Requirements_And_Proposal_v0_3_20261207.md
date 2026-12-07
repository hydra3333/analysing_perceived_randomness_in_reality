# One DEV, multiple independent QA and PROD environments, ZIP-only exchange
## Consolidated requirements and proposal v0.3

7 December 2026. Written by ChatGPT, independent reviewer, at the
owner's request, following the owner/reviewer requirements discussion
after completion of multiprocessing and worker spreading on the 3900X.

**Status: working proposal for three-way requirements review.**
The owner has agreed the revised requirements in principle, except
where marked OPEN. This is not a ratified specification, a design
decision on the open alternatives, or a GO to build, install, migrate,
run, schedule, change code or touch the owner's PC. Claude is invited
to challenge and improve the proposal independently, not merely accept
it. The owner alone decides and ratifies. KISS, reliability and
scientific correctness govern. All examples of commands, filenames,
paths and mechanisms are illustrative, not instructions to execute.

## 0. Provenance and scope

This is a consolidated successor to:
- exchange/Claude_Two_PC_One_ZIP_Mechanism_Proposal_v0_2_20261203.md
  (blob d9651fad1b12acdc12323f210246d62d33d0f05f; entries643-646).
- exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md, ChatGPT
  turn8 (eba3d07; TPC-01..09, CONDITIONAL proposal PASS), and Claude's
  provisional responses preserved in decision entry649. Claude's
  turn9 was parked, never written.
- exchange/ChatGPT_Two_PC_ZIP_Relocation_Requirement_v0_1_20261204.md
  (blob 33042f34705b6d8088282452e4b0e983e6f949de).
- H-1 v43, H-2 v46, entries818-820 and the subsequent owner/reviewer
  requirements discussion, including the owner's latest reopening of
  R10 (installer delivery and bootstrap).
Basis: main 346e2be692ace910140a977b45d7bfce2006a494, entry820.
Earlier files remain unchanged as the historical record. This proposal
replaces their superseded assumptions for discussion, not any ratified
operational or scientific rule. No old decision is silently revived.
The earlier SUBST, matching six-path configuration, one-PROD, secondary
DEV toolbox and pre-multiprocessing design assumptions are discarded.

In particular, R1/R2/R3/R4 in entry646 were already answered: i5 DEV
backup path was agreed if DEV existed there (now conditional on disaster
recovery, not a second live DEV); retirement originated in DEV; no
dedicated two-PROD comparator unless needed; an easy optional comparison
was acceptable. The latest owner direction reduces cross-PC testing to
ordinary i5 operational acceptance. Do not re-ask those historical
questions as if unanswered.

## 1. Intended outcome and agreed requirements

| ID | Requirement | Intended outcome |
|---|---|---|
| G01 | One authoritative DEV | One active Git-based development authority, presently on E: on the 3900X. No competing DEV instances. Recovery/replacement on another PC remains possible if necessary; not a second simultaneous DEV. |
| G02 | Independent QA and PROD | Any number of QA or PROD instances, on either PC or on the same PC, independently runnable. No hard-coded limit or required central PROD. |
| G03 | No external touch | A process in one environment never directly reads, modifies, locks, deletes, launches a job in, or otherwise reaches into another environment's live tree. Exchange only explicitly selected completed ZIPs outside live trees. |
| G04 | One transfer mechanism | ZIP files for transfers on one PC or between PCs. The owner carries/copies them; project code does not reach across computers. |
| G05 | Software distribution | One authoritative DEV can supply approved software to every QA and PROD. Same release can be tested in QA and applied to chosen PRODs. |
| G06 | Data distribution | Selected backup ZIPs may supply data or software according to the permitted matrix in section3. No uncontrolled cross-role import. |
| G07 | Arbitrary location | Real local drive/path at any permitted folder depth, without matching drive letters, SUBST, symlinks, junctions or cross-tree path maps. Retain an effective role/path guard and make it usable for multiple instances. |
| G08 | Local configuration | An environment knows its own role, backup and transfer locations, workers and spread, plus whatever minimal identity is agreed. Launcher-derived root. No locations of other environments. Local settings never overwritten accidentally by transfer. |
| G09 | Relocation | Preserve appropriate data/configuration, recreate .venv at new path/PC, install supported PyPI dependencies. Update local backup/transfer and owner's scheduled paths as needed. |
| G10 | Provenance | Distinguish computer, role, environment instance and local creation datetime. Preserve original scientific origin on copy. Exact instance identity mechanism OPEN (section6). |
| G11 | Retirement | Retirement originated in DEV; distribute approved retirement intent; each receiving environment applies its own appropriate next-draw cutoffs. Retain existing retirement science. |
| G12 | Unattended operation | Owner may independently configure Scheduled Tasks for chosen PRODs. Neither AI nor runner sets them up or runs them. STOP policy to be discussed LAST. |
| G13 | Fresh establishment | A new QA or PROD can be made when no other working project environment exists on that computer. Existing supported Python installation, global or per-user, assumed. DEV is different: Git-based establishment/recovery. |
| G14 | Simplicity and reliability | Reuse existing sound mechanisms, preserve science and safety. No elaborate deployment framework. Do not add complexity solely to avoid occasional rebuilds or support hypothetical cases. |

The 3900X retains authoritative DEV and at least its operational PROD.
The i5-4670 is intended to have a PROD and may have QA; its new SSD
and existing drive letters are the owner's choice. No new active DEV
on the i5 under the single-DEV requirement. Other QA/PROD instances
are permitted but not required. A computer failure does not prevent
another already established PROD from operating.

The no-external-touch rule is stronger than merely removing network
access. It applies on the same machine too. A destination may read a
selected ZIP in a transfer or backup directory outside live trees;
it must not use another tree as a source directory, take that tree's
lock or run its Python. A shared external transfer folder is allowed
if safely managed; it is not another environment. Any external
bootstrap/restore helper is explicitly owner-invoked for one named
target, not a DEV command reaching across live environments. The
owner remains responsible for locating folders safely outside all
live trees where the program cannot know the other roots. No registry
of all installations simply to recreate today's cross-tree coupling.

## 2. Illustrative use cases: agree before choosing the package design

The owner specifically questioned whether a DEV ZIP serves too many
purposes or whether several release ZIPs would be preferable.
Do NOT assume the earlier one-general-purpose-package design is settled.
Review these cases and add, remove or combine them before specification.

| ID | Use case | Desired result / issue to settle |
|---|---|---|
| U01 | Establish/recover authoritative DEV | Git clone/pull and supported local environment, recover data as permitted; do not replace Git software with a QA/PROD snapshot. One active DEV only. |
| U02 | Establish a brand-new QA or PROD | Empty destination, no other installed project required. Obtain trusted executable software, role-local configuration, dependencies and appropriate data; see bootstrap choices. |
| U03 | Infrastructure-only update | Update approved engine, reporting, updater, launchers/manual/deployment as relevant; leave methods and local state alone unless required. |
| U04 | Add approved methods | Add selected new methods with their required shared helpers, calculate only what legitimately needs work. |
| U05 | Update approved existing methods | Replace approved versions and rebuild affected science by existing rules. |
| U06 | Retire methods | Apply approved retirement intent even if method bytes did not change; local cutoff, repeat safe. |
| U07 | Apply a normal release | All selected/approved applicable additions, updates, retirements and infrastructure together. |
| U08 | Match an exact approved software standard | Explicitly decide whether supported as a distinct replacement operation; absence in an ordinary update must NOT silently remove a method. Define preservation/retirement of extras, effects on science and recovery before adopting. |
| U09 | Populate data from an allowed source | Explicit chosen QA/PROD backup and permitted destination, preserve origin; validate compatibility, report expected recalculation. |
| U10 | Replace PROD from another PROD | Software and data together from a selected PROD backup; destination remains its own environment. No partial PROD import from another role. |
| U11 | Recover from own backup | Restore the appropriate environment safely, preserve local configuration/identity as intended; DEV software remains Git-based. |
| U12 | Relocate an environment | Move or restore to a new real path or PC, recreate venv, preserve compatible science; update local paths. |
| U13 | Repeat an already-applied release | Truthful no-op or only newly necessary actions; no shifted retirement cutoffs, duplicated work or unnecessary backup/rebuild. |
| U14 | Recover after interrupted update/copy | Retain backup, identify incomplete operation, follow specific recovery path; no automatic blind repeat. |

U08 is an OPEN capability, not an owner-approved instruction to delete
methods. It may be unnecessary if ordinary releases plus permitted
backup copying meet every practical need. U13/U14 are acceptance cases
for ordinary operations, not necessarily new commands.

## 3. Permitted transfer directions (current owner/reviewer agreement)

| Selected ZIP source | DEV destination | QA destination | PROD destination |
|---|---|---|---|
| DEV software release | Not used; DEV software from Git | Software | Software |
| QA backup | Data | Own-environment restore only | Not allowed |
| PROD backup | Data | Data, software or both | Software AND data |

Restoring an environment from its own backup is recovery, not a
general inter-environment copy mode. All roles need appropriate
recovery; DEV software remains Git's. The table does not prohibit
own-PROD restoration. It does not imply that a QA backup is a general
source for cloning unrelated QA instances. Explicitly settle if
replacement/recovery of a lost QA counts as its own restoration.
Initial QA/PROD establishment is a separate scenario, likely using
a full approved release plus permitted source data, or a coherent PROD
backup. Do not turn initial establishment into a loophole in this
matrix. Confirm exact creation paths after the use-case discussion.

Source role must be verified from actual archive contents, not just
filename. Never copy QA or DEV data into PROD. Imported records retain
original provenance even after later permitted transfers. Define
accepted-result validation and origin appropriately; role of a backup
producer and origin of individual computed records are distinct.
Do not invent a central data authority or automatic synchronization.

## 4. What kinds of ZIP are needed? (OPEN, TPC-02/03/04)

Working hypothesis: two fundamental archive categories might suffice.
This is NOT a decision that they are sufficient, or that multiple
release variants must be produced.

A. **Software release ZIP**: carries approved software, appropriate
   existing flags/manifest and retirement intent. No accepted results,
   research results, local live settings or .venv. An exact snapshot
   may need declarations/roster information for unflagged methods
   and shared dependencies so the planner can safely determine what
   is actually approved. Presence of bytes does not grant approval.
B. **Environment backup ZIP**: retains recoverable software, accepted
   results, computed science, records and reports, flags and relevant
   local configuration as evidence. Exclude .venv, active lock and
   caches as in today's backups. A receiving copy operation imports
   only its explicitly permitted scope, not every archived file.
   A backup valid for recovery is not necessarily a complete,
   current and internally consistent scientific clone.

Three-way review should compare at least:
- One comprehensive release archive, with receiving operations
  selecting initial establishment, normal approved update, or an
  explicitly permitted full-standard replacement.
- Separate full initial-install release and incremental update
  release(s), possibly made together from the same approved state.
- Another simpler arrangement if it covers the cases without
  duplicating formats, logic or administrative work.

Do we need partial/selected updates, a single latest approved standard,
a full replacement, or just the existing add/replace/retire model?
Must an old release remain installable deliberately? What is the
bootstrap if no environment exists? How does retirement-only release
work? How are shared helpers and nonflagged dependencies handled?
What happens if a target contains an extra or retired method?
Answers drive archive scope; do not choose filenames or command
syntax first. No automatic removal of absent methods in an ordinary
update. No accidental downgrade, implicit unretirement or mixture of
incompatible method/helpers. Preserve owner approval over exact bytes.

A release should be complete and safely publishable, not an unfinished
archive exposed to a reader. Reuse existing flag checks and planner
where practical. A failed flagging operation must not be advertised
as a clean approved release. No changes to current approvals yet.

## 5. Receiving, installing, bootstrap and validation (R10 REOPENED)

The owner's latest point is important: a current installer supplied
with a release may be safest in some circumstances, particularly
when the i5 has no DEV and when the installed installer is obsolete
or no destination yet exists. We must not settle this in advance.

Earlier positions: proposal v0.2 carried installer in the package;
turn8 required trusted preflight before any archive-supplied code
execution; entry649 records Claude's stricter preference for never
executing archive code and using locally installed approved installer.
The owner now explicitly reopens that choice. The remaining requirement
is that execution be deliberate, reliable and from an approved source,
not that one particular installer-delivery method is mandatory.

Compare:
1. **Already-installed destination installer**: use existing trusted
   local code to validate and apply a package. Simpler trust boundary;
   requires a compatible existing installer and a solution for
   initial establishment, format evolution and recovery.
2. **Installer delivered with the current approved release**: can use
   exactly the matching latest installer without DEV on that PC.
   Need a trusted initial validation/launch route; safely extract
   first, establish origin and approval, then run only the intended
   installer. The archive's own self-checks cannot independently
   authenticate its code. Do not execute arbitrary unvalidated ZIP
   members. Owner's trust in the release is necessary in either case.
3. **Small independent bootstrap/helper outside the target**: from
   approved DEV/Git distribution or another approved delivery route,
   using the installed system Python if appropriate. Can establish
   an empty target and perform whole-folder recovery where Windows
   cannot rename a running tree's own folder. Risk: extra artifact,
   version management and duplication if not kept small.

A hybrid may be simplest: minimal stable bootstrap for fresh
establishment or incompatible versions, then validated approved
current installer, with ordinary updates using a common path.
This is an option, not a decision. Compare how each operates for
U02, U03, U07, U08, U11 and U14, including no working DEV on i5,
old installer versus new package, and interrupted self-update.
The fact that an installer is newest does not by itself establish
safety; the fact that it is older and local does not establish
compatibility. Do not rely on an execution mechanism that cannot
be installed or recovered in the very circumstances it must handle.
A tree's updater/installer cannot run another tree's job.

TPC-02: keep ZIP validation proportionate. Python standard-library
ZIP readability and CRC checks, required member/inventory and role
checks, existing approval/fingerprint checks, safe paths (no absolute
or escaping paths, Windows aliases/duplicates, links or ambiguous
file-directory names), and appropriate destination lock and backup
are a reasonable baseline. Reuse existing checks. CRC detects
corruption, not authenticity; content hashes establish agreement
with expected bytes, not that a hostile archive is trustworthy.
Owner chooses trusted project-produced archives. No PKI, signing
service, package database, daemon or new generic framework.
Check before destructive replacement; unique safe staging outside
live trees where needed, no untrusted executable extraction/run,
no silent overwrites of ZIPs, no partially published ZIP accepted.
Owner completes transfer before use; completed ZIP is not inherently
immutable. Preview as useful (existing --show), real operation
revalidates/replans under destination lock. Show source and scope,
potential downgrade/older data, and expected rebuild before action.
Respect current no-process-kill rule and held-lock child handoff
where applicable; verify Windows self-replacement and launcher
behaviour on scratch. New installed job must use installed software,
not stale imported modules. Exact implementation follows design.

## 6. Data, provenance, retirement and settings

TPC-03: define transfer contents precisely. Today's data copy includes
source_data and results/research, software copy includes source code
and root software files plus retirement/establishment flags, and
reports may be regenerated. Do not silently copy source role, live
ENVIRONMENT.ini, venv, report configuration, job logs or other local
state over a destination. Decide exact treatment of reports, local
REPORT_SETTINGS.ini, status/establishment and flags in the specification.
A coherent PROD 'both' copy should retain compatible accepted and
computed science and producer provenance; it is not a promise that
the whole destination folder is byte-identical after its own job.
Full restore differs from software/data transfer.
Check both games independently: an older last accepted draw in
either game is not a normal upgrade; refuse or require explicit
owner-chosen rollback mode. Same draw number with different
accepted-result content can indicate a correction, not identity;
use existing reader/ledger checks and explain discrepancy.
Dates of ZIPs alone do not establish recency or validity of data.
No merge of competing forecasts; explicit selected source replaces
defined scope. Preserve pre-operation backup; uncertain or partial
snapshot must not be presented as a clean complete import.

TPC-04: retirement intent is an approved DEV action independent of
method-byte changes. Under an update, target derives its own next
accepted draw per game under its lock; already retired cutoff/reason
must not drift upon repeat; absence of retirement in an older release
does not unretire. Missing retired method need not be added merely
to retire it. Resolve simultaneous replacement and retirement and
any reactivation policy explicitly; do not casually overwrite or
remove historical science. PROD software/both snapshot copy into an
allowed target can carry its original retirement/establishment
state as source state, distinct from applying release intent.
DEV data import preserves DEV's local software authority.
Different environments may legitimately have different retirement
and prevailing OV-1 boundaries.

TPC-05 and G10: provenance distinguishes computer, role and instance.
Use local creation datetime YYYYMMDD_HHMMSS, zero-padded and sortable
within the same clock, appended to ZIP filenames before extension
(the owner is not asking to rename every scientific record).
Illustrative only: PROD_3900X_<instance>_after_job_20261207_220001.zip.
Keep time of creation/origin inside archive and in relevant records;
local clocks can differ, so timestamp is not global ordering.
Prevent collisions, never overwrite another instance's backup.
Three-way proposals for instance identity:
- Computer name + role + actual folder path (no new setting, but
  path-based identity changes on relocation and names may be long).
- Owner-assigned simple instance name, alongside computer/role
  (human readable; establish uniqueness and copy/restore policy).
- Persistent generated identifier (robust across moves, less
  readable, possible needless complexity).
Reviewer tentatively favours considering the second; owner has not
selected one. Distinguish identity from location, and new clone from
relocation or recovery of the same environment. Decide whether a
simple name plus external separate backup folders suffices; do not
introduce a global registry without compelling need. Preserve
legacy unknown PC/instance as not recorded, never infer from current
destination. New computed lines identify actual local producer;
imported lines unchanged. No artificial restamping of time or
"made before" status. Consider compatibility of existing role/path
computed_in, comparator and report aggregation. Keep old evidence
readable, no per-line proliferation without benefit.

Two PRODs with matching inputs, software, actual roster and
scientific rules should produce consistent forecast content; do
not assume all record bytes, timestamps, report settings, status
or cohorts match. The same official draws and models are not
independent observations merely because two PCs computed them.
No pooling. A "made before" mark means before outcome on that
tree's accepted file; not necessarily before actual draw. For
genuinely prospective work install/freeze before actual draw, not
merely before next fetch. Preserve original archives.

TPC-07: local ENVIRONMENT.ini retains role, backup_root, transfer_root
and workers/spread (plus agreed instance identity only if needed);
names illustrative. Root derived from launcher. Multiple role
instances can use different parent folders or distinct prefixes with
role suffix; retain safe role validation, not fixed root path map.
Backup/transfer folders outside tree; owner chooses safe placement
outside all live roots. Keep local paths, settings and PyPI environment
separate from package. Full comments and examples suitable for both
PCs. No role fixed to a particular PC, no drive letter changes.
After relocation/restore to new root, recreate venv and install
supported dependencies using installed Python (global/per-user).
Do not use a moved old venv. No active jobs or tasks during move.
Check local paths, recreate dependencies, verify ordinary operation
without needless recalculation if science identity compatible.

## 7. Fingerprints and avoiding unnecessary recalculation (TPC-01)

Owner agrees in principle, conditional on simple reliable design.
Earlier consensus Q2 in turn8/entry649: complete software inventory
and approval identity must remain comprehensive; do not confuse it
with scientific invalidation identity. Actual old infrastructure_files
served BOTH purposes; just excluding files from it could omit them
from deployment or leave obsolete files behind. Recheck actual
post-multiprocessing code before proposing changes. Manual is included
in launcher fingerprint; example INI is not. Current DEV INFRA flag
stale deliberately after RAT-156; no reflag now.

Consider a separately named/versioned scientific fingerprint with
all engine code included by default except a very small explicitly
reviewed set of pure plumbing files. Earlier candidates settings,
lock, backup require current dependency/contract review, not automatic
exclusions. Full inventory/approval still covers all executable code,
including installation/bootstrap code if shipped. No broad directory
exclusion, user-selectable invalidation switch or dependency classifier.
If excluded code changes the selected inputs, method eligibility,
scheduling, numerical content, scientific state/persistence or isolation,
it belongs in scientific scope. A fault in plumbing can still affect
science; a hash is not proof of semantic correctness. Preserve strict
scientific identity checks, full version evidence and old backups.
Demonstrate excluded-file change alters approval but not science
identity; scientific file changes/new files still invalidate.
Use small proportionate existing tests, not an extensive framework.

If separation is not demonstrably simple and reliable, retain
the current broad scientific hash. Do not trade correctness or
KISS for saving a rebuild. Decide migration handling for old identities:
no silent translation/restamping, mixed identity interpretation or
pretence old calculations were prospective under new software.
A one-off rebuild may legitimately be required; preserve originals.
The earlier estimated 50 minutes per tree is stale. Actual T042
rebuild 872s at10 placed workers; production installs also include
reports and backups. Do not promise new timings before measurement.

## 8. Fresh establishment, migration and recovery (TPC-07/09)

Owner prefers considering **rename existing QA/PROD aside as legacy,
then create fresh replacements and populate from nothing** rather
than convert each live tree in place. Reviewer agrees this is a
valuable acceptance of fresh establishment. "From nothing" means
new destination, not necessarily discard reusable scientific records.
Decide which old backup(s) can seed new environments, whether legacy
backup format needs a simple transition path, and when compatible
science can be retained. Preserve original trees/backups; no automatic
deletion. Rename legacy folders so ordinary role guard refuses,
disable relevant owner Scheduled Tasks, confirm actual endings before
moves. Avoid ambiguous active tree or backup destination identity.

DEV transition is different: existing authoritative Git DEV remains;
no overwriting it from snapshot software, no routine second active
DEV. Preserve backups, approved flags, local settings and data.
Disaster recovery can re-establish one replacement DEV from Git and
permitted backup data after former DEV is inactive; reconcile authority
before further publication. Scope of restoration distinct from cloning.
For new QA/PROD, establish using agreed trusted bootstrap/release or
coherent PROD backup; local role, paths, environment ID and venv
written/recreated for actual target, not blindly inherited from source.
Owner assumes supported Python already installed. New tree need not
depend on DEV or any other project tree on its machine. Whole-tree
restore/rename from outside target; Windows may hold executable/CWD.
Preserve old tree on partial failure and follow explicit recovery;
no blind deletion, no automatic process termination.

Proposed transition sequence, NOT a task or GO:
1. Agree requirements/use cases, then reviewed specification,
   owner ratification and separate build GO.
2. Build/review in DEV; use small scratch Windows rehearsal to
   establish empty environments, update/retire/import, role refusal,
   relocation and recovery, using existing comparison checks as
   appropriate. Include multiple instances/same PC, different
   drives/depths, cross-PC archive naming and legacy input.
3. Preserve verified before-change backups and original science;
   owner chooses actual DEV transition and legacy QA/PROD names.
   Establish new QA/PROD using approved mechanism, ordinary checks;
   only necessary scientific recalculation on the 3900X. Do not
   demand a live PROD rebuild on i5 merely for proof.
4. Establish i5 PROD, and QA if owner chooses, with clean supported
   local venv, 4/auto; ordinary operational acceptance (TPC-08).
   Retain 3900X PROD service. No automatic cutover or copy.
5. Update actual manuals, examples, README, launcher inventory,
   tests, applicable method template interfaces, runner rulebook
   and handovers only as relevant. Separate real-tree GOs.

TPC-08 latest agreement: ordinary operational acceptance of i5,
using normal jobs and existing checks. No mandatory full scientific
cross-PC rebuild, special comparator or extensive new campaign.
Inspect any real discrepancy if it appears. Current wheel-only
trial entry646 installed four then-used third-party dependencies
but ended INCOMPLETE on unused pyahocorasick; prior import scan
is historical, not a current audit. Check present actual requirements
and use simple supported dependency installation; no unnecessary
compiler or unused dependency burden. Both PCs are Windows with
supported Python; platform portability is expected, not a guarantee
across arbitrary versions/dependency changes. Existing tests and
science checks remain. Distinguish actual tests from author claims.
C7 final i5 acceptance deferred until its real establishment.
Multiprocessing, workers/spread and all 3900X passes are retained;
no repeat qualification merely because new proposal exists.

## 9. Unattended operation (TPC-06; DISCUSS LAST before design)

Owner leaves the simple approach to the two AIs' eventual consensus,
subject to his review and approval. Existing lock prevents overlapping
same-environment jobs; no cross-PC coordination. Owner configures
chosen Scheduled Tasks, with actual local cwd, venv, captured stdout/
stderr, truthful exit codes and no automatic killing on overrun.
A normal no-new-result run may still make reports/backup; no promise
of zero cost or exact publication timing. No automatic repeated
fetch after STOP within a job. Existing updater safety/STOP semantics,
no lottery site/results search by AIs or runner, no automated retry.
Consider whether an unattended-only small persistent STOP marker
(Claude's entry649 proposal) is worthwhile or owner review/disable
of scheduled task suffices; define scope, clearing by owner and
behaviour for ordinary refusal/nonzero/STOP. Do not invent a daemon.
No unattended action authorised here. Discuss after other requirements.

## 10. Scientific and operational invariants

Keep simple scheme, N-1 including metadata/seed/digest, two separate
games, TOP/WORST from same frozen model, drawn-order and time-axis
rules, reporting measures and OV-1, no new holdout or pooled evidence.
Do not change method calculations to support ZIPs. RAT-140/141/142,
RAT-154/155/156 remain in force: owned workers only under approved
rule, no killing others, locks and honest endings, UTF-8 no BOM/NUL
CRLF living text incl JSONL, canonical LF hashes unchanged, default
workers2 (1 on one usable CPU), spread auto; 3900X10/auto and i5
4/auto local recommendations. Keep current thermal and lock safety.
Only owner runs real-tree commands; runner scratch-only under v0.10
and separate task GO. No real updater or lottery search by either AI.
Preserve source and destination backups and evidence; do not restamp.
Template impacts explicitly assessed, no needless interface work.

## 11. Reconciliation and invitation to Claude

Changes relative to v0.2:
- Single authoritative DEV with recovery; multiple independent QA
  and PROD anywhere, not two fixed PRODs or competing DEVs.
- QA-to-DEV data permitted; transfer matrix and restore distinction.
- Absolute no direct tree-to-tree access; external ZIP exchange.
- Multiple-instance provenance and local timestamp, identity OPEN.
- Package/use cases reopened, exact-standard replacement OPEN.
- Installer/bootstrap R10 explicitly REOPENED, including latest
  approved installer delivered with release as a legitimate option.
- Simple validation and fingerprint separation conditional on KISS.
- Mandatory venv recreation/PyPI dependencies and retained workers/spread.
- Fresh QA/PROD establishment with legacy preserved as preferred
  transition to investigate, authoritative DEV treated separately.
- No mandatory cross-PC recalculation/comparator; ordinary i5 acceptance.
- Unattended STOP discussion last. Historical timings and blanket
  equivalence claims withdrawn; current 3900X proof retained.

Claude: independently evaluate this proposal against the original
v0.2, turn8, entry649, relocation clarification and actual current
source where material. Identify missing or inconsistent requirements,
challenge over-engineering or under-protection, recommend concrete
changes, and propose options with reasons for package purposes,
fresh establishment/recovery, installer delivery and instance
identity. Especially consider owner concern that current-release
installer might be safest, and the case where no DEV or working
destination exists. Do not simply confirm agreement, nor jump into
a build/design commitment. Keep the owner-facing questions few
and meaningful. Resolve ordinary matters by consensus; reserve
material decisions for owner. Agree use cases before file formats,
then address unattended operation last. Recommend how to carry
discussion forward (new shared requirements discussion or continuation
of parked turn9 with this proposal as baseline). One writer per turn;
do not change old records. No new science, code, PC or install GO.

END.
