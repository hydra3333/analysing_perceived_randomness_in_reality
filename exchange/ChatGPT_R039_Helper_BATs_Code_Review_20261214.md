# R039 focused code review - CONDITIONAL PASS, corrections before live use

14 December 2026. Actual commit0651054, all five BATs read.
Compare parent..0651054: five added exchange/OWNER_SCRIPTS
BATs plus decision log and NOW, no DEV changes. Rule1119 PASS.
Reviewed against proposal34eb3ca, C01-C03 review292ac313,
manual11 and actual Make_Installable/Make_Release launchers
and release_tools archive member naming. Trusted owner-created
release ZIPs, fixed paths and already-established trees assumed.
Static CMD review, not native execution. No live operation GO.

Confirmed normal-path intent:
1 uses DEV only, pull/flag, owner commit/push, release.
2a targets G:\a_p_r_i_r_QA, 2b G:\a_p_r_i_r_PROD;
i5 targets E:\a_p_r_i_r\a_p_r_i_r_PROD, release only.
3 QA copies both from selected3900X PROD after-job backup;
never writes PROD through Copy_From_Backup. Checks named
QA pairs with human yes, plan with human yes. Sources frozen.
Initial N before pull/flag/tar/check; later N truthfully
leaves unpacked release/flags. CHOICE mapping good for
normal Y/N and unexpected codes. CALL existing commands,
exact args, nonzero exits stop except below. No auto
--older/delete/retry/kill/other tree. Reuse after --check,
not overwrite. Quoted fixed paths, delayed errorlevel in
tar block, normal GOTO out of FOR/F and regex structure
look correct; not executed. Do not assert ZIP integrity
from unpacked check. No new archive validation subsystem.

Required small corrections:

R039-B01 QA copy SHIFT loses %0. At :havebackup plain
shift copies %1 to %0, then later RERUN uses %~f0.
With explicit backup this is the backup ZIP path, not BAT;
without args it is empty or unusable. Windows SHIFT /1
preserves %0, or save absolute script name before shift.
Microsoft Learn shift documentation confirms. Test both
default and two explicit arguments by native safe trace
or mock, no real environment pause needed.

R039-B02 filename validation before initial consent uses
echo %~1| findstr ... (both validator labels). Filename
data substituted unquoted into a command; legal Windows
filename may contain ampersand, parentheses, percent etc.
A malformed match can be interpreted as CMD syntax instead
of refused. Even default wildcard enumeration may encounter
a malformed name. Keep names as data, not commands: e.g.
assign candidate into a quoted variable and pipe SET output
to findstr /r /x with fixed CANDIDATE= prefix (ensure
expansion safe for supported names); avoid unquoted ECHO
of unchecked data, CALL double-expansion of unsupported
metacharacters. Restrict supported paths to known ordinary
paths; no need universal filename support or extra parser.
Explicit argument must be file not directory. In normal
project-generated names regex fine; this is a guard against
accidental malformed names, not adversarial threat modelling.
Do not introduce complicated escaping logic; test normal
and one malformed name on disposable transfer folder or
safe N path only.

R039-C04 git status --short has no return-code test in1.
Capture immediately and stop if nonzero before confirmation/
release. Prefer git pull --ff-only (optional) to avoid an
unexpected merge, no automatic reset. Check transfer folder
before flagging if practical, but no new subsystem.
R039-C05 four receiver BATs after tar check folder first,
then RC. If tar fails before making expected folder, actual
tar RC is discarded and exit2 reported. Reverse order:
if not RC==0 goto failed, then missing folder diagnostic.
Stop already safe, but violates preserve actual exit.
Simplify redundant set STEP/RC in missing-folder branch.

R039-C06 Owner expressly assumes already-working targets:
these helpers are UPDATE/COPY for established trees only,
not fresh installs. Existing installer intentionally supports
empty/new QA/PROD, so typo/missing target folder may lead
to environment setup rather than refusal after owner Y.
Recommend one read-only guard before first confirmation
in each receiver: require existing TARGET\ENVIRONMENT.ini
(or existing established marker if readily known), otherwise
stop and tell owner use normal manual install/recovery.
Do not duplicate role/fingerprint/venv validation; existing
programs handle those. This is a narrow guard against
accidental fresh target, not change to installer. No need
computer name enforcement or elaborate path validation.
If owner wants fresh capability explicitly decide; current
review assumes established trees only.

CWD may change for caller on successful/failed BAT; harmless
with absolute paths, optionally use pushd/popd only if simple.
Existing release content can differ from ZIP of same name
if manually replaced; trusted immutable release convention,
check existing folder as agreed. No need hash sidecar or
compare ZIP for this convenience layer. No automatic cleanups.
No production files modified in review.

Before first actual use: focused check corrections, owner
runs all five initial N with default source (where available);
confirm right selected file/tree, no writes. In first receiver
run choose Y for check/show, review plan, choose N if any
surprise; only owner-approved intended E027 install/copy.
No deliberate failure/lock/venv destruction tests against
healthy trees. Native actual output needed, not claim
executed CMD in cloud. Existing manual commands available
if allowance low. No need full scientific suite or another
design cycle. Handover if Claude near limit.
Disposition conditional PASS, no use of current helpers
for PROD/QA until corrections confirmed. No release authority.

END.
