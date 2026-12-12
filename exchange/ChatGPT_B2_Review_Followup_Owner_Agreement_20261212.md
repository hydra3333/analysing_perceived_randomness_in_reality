# B2 review follow-up: owner/reviewer agreement, 12 December 2026

Read with the consolidated review:
exchange/ChatGPT_B2_Consolidated_Review_20261212.md
commit cbdf3e2f04e7756043770905c0ccd2811b358722,
blob a2872c52e470117e729af3d91962279812631bc9.

CONDITIONAL PASS remains. B2 corrections not yet reviewed or accepted;
T051 is not authorised. This follow-up supersedes only the double
extraction recommendation in review section5 and the related
implementation suggestion in B2-B01. All findings B2-B01..B05,
C01..C03, other qualifications, and proportionate review/test plan
stand, subject to Claude's critical review for overengineering.
The owner asked for discussion first, then agreed and requested
this consolidated relay and reviewer handover update. No code GO.

## 1. Operational use cases, clarified with the owner

A1 fresh install and A2 update: KEEP the RAT-164 arrangement.
DEV Make_Release creates one ZIP with approved software, installer,
start programs, RELEASE.json; never a DEV data backup. Owner transfers
it as needed and unpacks the WHOLE release once into a new folder
outside every tree (not selective installer extraction or overwrite).
This permits the existing file-based fingerprints, planner and
reader modules to be reused. Run Install_Release.bat from there
with the full target path; no ZIP-path argument needed. Fresh empty
target folder is made by the owner and ends QA or PROD. Existing
target uses its own settings and role; keep current checks, lock,
backup, environment pause and own job rules. No extraction of the
safety backup made before an update. No change to A1/A2 functionality
apart from better user instructions.

B Copy_From_Backup: KEEP the external approved DEV release as the
source of the copying program (entry1036/1037, RAT167 list line5).
The separately nominated backup is the data/software snapshot;
never execute code from it, never install receiver into a target
or overwrite a running receiver. Existing scope table unchanged:
PROD -> QA data/software/both; PROD or QA -> DEV data only;
PROD -> PROD both only (established or empty replacement).
Own target job --no-update, borrowed existing lock, unchanged.
Backup check-only, manual restore, relocation, optional seed remain
as agreed. No extra use cases or new commands.

Owner prefers latest approved DEV release in normal use, pristine
whole extraction outside trees; older valid releases deliberately
retained for recovery. Owner keeps release ZIP(s) in a convenient
transfer folder on each PC. Existing optional transfer_root or
explicit Make_Release output folder suffices. No latest-release
scanner, automatic distribution, mandatory deletion or new setting.
A checked release is not proof of absence of latent coding defects.

## 2. Agreed changes to present B2 arrangement (plain difference list)

D1. Backup extraction ONCE per invocation, shared by both stages.
Was: stage1 temp extraction, stage2 second extraction (and another
path/CRC pass); original reviewer proposed sequential two extractions.
Now: stage1 performs the existing whole ZIP path/CRC check, stages
once outside trees, and uses the staged files for its checks. It
passes that extraction's path when starting stage2, retaining the
folder for the duration of the call. Stage2 may rely on the checked
extraction from its own stage1, without independently reopening
and re-extracting the original ZIP or repeating its ZIP path/CRC
check. Stage2 still checks the release, source content, scientific
pairs/records as applicable, scope, actual interpreter, target
environment and target-dependent conditions before changes, including
the required under-lock recheck. It never executes backup code.
One transient path argument or equivalent simple handover; no
persistent record, extra lock, manifest, token, checksum or
authentication protocol. Explain how normal start-program path
ensures it uses its own checked staging folder, not an arbitrary
unchecked extraction. Keep the internal stage selector internal;
do not create a public unchecked-folder copy command.
Owner accepts ordinary trusted local workflow reliance on the
stage1 extraction; no new protection solely for theoretical
external modification between stages. New invocation after
environment pause checks/extracts again, no pending state/resume.
Apply same one-extraction principle to named-tree --check;
backup-alone check already single. No change to what pairs checked,
truthful not-completed outcome, or archive check rules themselves.

B2-B01 remains binding: --show and --check must leave no persistent
extraction or tree changes, including ordinary refusals. Use
temporary staging with cleanup for read-only operations. Normal
copy can retain the one STAGED_ folder beside release for owner
deletion under existing S7 convention; keep pause/cleanup simple,
no new cleanup policy for owner's retained ZIPs or trees. Explain
actual lifetime/location. Do not mandate a second extract just
to preserve a particular directory name or ownership convention.
Reviewer's earlier request to release stage1 temp before handover
is WITHDRAWN for the shared single extraction; stage2 needs it.

D2. Useful refusal instructions for A1/A2/B (and Make_Release/
check-only where applicable): not merely a syntax line or advice
to fix omitted parameter. Explain the particular fault AND give
a concise NUMBERED sequence of steps to successfully perform the
intended operation, including a complete command example.
Applies to missing/incorrect parameters and unmet prerequisites
such as missing source/target, damaged release, unready .venv.
For A/B distinguish release ZIP from backup ZIP, location,
whole release unpacking, required target/scope, what to run.
Include recovery choice and relevant lock/backup constraints
where applicable; do not imply permission to overwrite live tree,
delete owner files, ignore STOP or bypass checks. Existing pause
instructions remain; extend practical help, avoid generic walls
of text or a separate help subsystem. Reuse short shared wording
where useful. Owner explicitly endorsed both the specific fault
and full operation steps, not just immediate remedy.

D3. Operational wording: normally use latest approved release
and retain ZIP on each PC in convenient transfer folder. Was any
valid unpacked release; this is a human operational recommendation,
not an automated enforced latest-version test. Existing intentional
older-release permissions and recovery choices unchanged.

These are the only new design/operational changes agreed in this
discussion. Owner and reviewer concur in principle. Claude should
critically examine feasibility and simplicity and list any actual
departure from this agreement or previous decisions for the owner
(entry1036 rule). Update the affected ratified documents through
usual approval/version/index process, with a short difference list;
no silent redesign. Do not treat this review follow-up as authority
to change accepted B1 code or to start coding without owner GO.

## 3. Remaining review and next step

Review findings B2-B01..B05 and C01..C03 remain for response.
Keep B2-B02 own-Python check and clear refusal; B03 relevant
target checks under existing lock; B04 backup before record-only
change and verification; B05 required facts/unknown handling.
C01 warning-only extra packages; address consistency requirement
simply or bring any actual design choice to owner; C02 controlled
job-start failure; C03 truthful manual/README/plan messages.
Remove obsolete reasons argument and stage2 pause branches in
show_plan/plan_lines, no general tidy campaign.
Test one extraction, reuse through real handover as planned,
--show/check no persistent writes, refusal/no backup, pause rerun
fresh checks, and existing accepted protections. Focused tests
only until reviewer PASS; one Windows regression T051 on owner
GO. B3 real stage2 own-venv handover before live operations, no
claim that mocked Popen is native proof. No live Ctrl+C test.
No engine changes expected; no new SAME proof if src unchanged.
Accepted B1 and B1 fix23e50700, T050 recorded STOP, P3 exception
and previous acceptance untouched. If correction needs accepted
code changed, flag BEFORE change and obtain decision. No new
scientific method/template impact (NONE). No PC actions.

Normal roles agreed at owner-reported21% Opus before coding
(entry1057); both B2 pieces coded, latest allowance unknown.
R-037 contingencies available but inactive. Request Claude's
assessment of this consolidated response and any material issue,
then owner separate correction GO. No automatic coding authority.

END.
