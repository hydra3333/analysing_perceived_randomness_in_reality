# Independent implementation review — RAT-157 updater and game definitions

8 December 2026. ChatGPT independent reviewer.
**CONDITIONAL BUILD PASS — two material integration findings (R157-B01/B02),
three bounded correction/qualification notes (R157-C01..C03).**
Do not accept or install the build yet. Focused correction and recheck.
Review target commit 8d6403796b22921ab9c39392439e613afad09796;
covering note 08ee3b17, blob 800fcfc99e94afe39b184f4e97c85125fb554d1d.
Evidence cutoff main 86420178b71a6b799a94a5076fe4663d412daa3b.
Authority RAT-157 (entry 839), RC1-RC4; build GO entry 841; entries
842-844, particularly owner's pause-point before installations.
This is a static independent reading, not an independent test execution.
No PC operation, browser or site contact. Author's 1246 OK (4 skipped),
772s, 57/57 planted faults, file form and fingerprint results are reported
evidence, not independently reproduced. Reviewed changed code and targeted
tests/fixtures, actual reader and rebuild/establishment paths; verified
all eleven named blob identities. No claim of exhaustive diff re-execution.

## 1. Material findings

### R157-B01 — updater and scientific reader disagree about a torn acceptance record

At new updater lines 530-611 (ledger_rows, load_verified_master), RC2
requires a complete terminated row of 17 fields and validates version,
first/last/count/SHA. At unchanged research/reader.py results_on_file,
the reader checks only the first six columns of the header, parses the
CSV with strict=True, zips the last row with the header and checks the
version, master SHA and last draw. It does not require row length or
termination, positive version or the first draw/count agreement.

Concrete counterexample, no site needed: interrupt an UPDATE after the
new master has been replaced and during the ledger append, leaving the
new row's first six fields complete (including correct new master SHA
and last draw) but truncating its later fields/terminator. The updater
now correctly refuses it. csv.reader(strict=True) accepts an unquoted
unterminated-at-EOF row with those six complete fields. The engine
reader therefore returns ResultsOnFile for the new master. The research
job's fetch_new_results (201ff) catches updater failure and continues
to open_game. A normal job can compute and certify science from this
incomplete acceptance; a --no-update job also bypasses updater checks.
Reports and checked data copying use the engine reader too. A NO_CHANGE
partial row is another instance. B02's identity test corrupts the master,
not this boundary. The updater's own partial-write tests prove only
that the next updater refuses, not that consumers refuse. A valid prior
pair after website STOP/ordinary fetch failure must remain usable.

The old reader was deliberately minimal, but RAT-157's new acceptance
contract says a torn ledger is not an accepted pair and must be
preserved for owner recovery; see 2.1/2.3/2.4, RC2. This is a material
integration defect, not a demand for a historical ledger audit.
Recommend the narrowest shared or equivalent final-record acceptance
check in the scientific reader (no dependence on Selenium/updater
execution and no revalidation of drawn-number suffix in permitted_view).
Align complete row, terminator, required acceptance fields and SHA
with actual 17-column production format, without changing accepted
draws, method-facing views, or scientific arithmetic. The existing
research_fixtures.write_results emits a synthetic seven-column LF
ledger, so assess affected invented fixtures and other tests; make
them represent the actual format where needed rather than weakening
the production check to pass tests. Verify production compatibility
from entry 838 and any legitimate legacy form before choosing.
Also reject NUL consistently: updater ledger_rows uses data.isascii()
(which permits NUL), whereas reader refuse_unless_ascii_text forbids
it. Test a ledger with NUL in note; no accepted new data or append.
Keep this limited to the existing last-record acceptance contract,
not a new chain/provenance-history framework.

Prove with invented interrupted UPDATE and NO_CHANGE whose first six
fields survive, no terminator/short row, valid prior pair with unrelated
fetch STOP, direct reader, --no-update and ordinary job, reports and
relevant checked-copy consumer. Assert no new science accepted on
torn row, old evidence not removed, no repair. Include valid full
existing pair, INIT, readback and no-new case. No unnecessary repetition.
The ratified section 4 explicitly leaves reader.py unchanged; obtain
owner approval for this tightly bounded scope extension and any
necessary fixture edits before coding. No additional rebuild cost:
this is already an engine-changing install.

### R157-B02 — pre-fetch engine invalidation can erase S3/S4

The move of remove_identity into open_game is correct and its tests
are accepted. But settle_infrastructure at research_job.py 236-263
is called in run_locked BEFORE run_game/fetch_new_results. It removes
both games' variants and ov1 folders on changed fingerprint,
--rebuild-all, or absent stored fingerprint with existing variant
directories. It does not require readable accepted results first.

Concrete counterexample: no master/ledger, no source backup/temp,
no report/identity, but actual empty variant directory under
results/research/POWERBALL/variants/<family>/<variant> (S4), or sole
OV1/variant file (S3). An engine change or --rebuild-all removes the
only sign, stores new fingerprint, then the updater finds EMPTY and
initiates fresh history. Even an ordinary job with no stored engine
fingerprint and a variant directory triggers the deletion. Also
possible for unselected other game: its evidence removed now and
first fill permitted on a later job. The stated residual limitation
("all traces already lost") must not be caused by the project itself.
The two-job test at 1028ff deliberately leaves only identity after a
normal job; it cannot expose S3/S4 loss during global invalidation.

Propose proportionate preservation before the existing destructive
settlement, e.g. if actual game evidence would be removed and its
accepted results cannot be verified, refuse the invalidation before
deleting evidence or changing the stored fingerprint; say why,
leave recovery to owner. Or equivalent simple change that preserves
the evidence and the existing global-rebuild contract. Do not
introduce new persistence/markers, alter scientific fingerprints
semantics or import/execute updater in --no-update. Consider actual
existing named research paths (no following a link before guard);
not a general disk audit. Preserve normal engine rebuild when
both games valid, true empty first fill, one-game selection and
other-game eventual rebuilding. Prefer smallest robust remedy.
Test S4-only and S3-only with missing pair and forced/changed/missing
fingerprint invalidation, repeated job, unselected game where relevant;
normal global rebuild and genuine fresh tree continue as intended.
No user-data loss or unapproved operation. In-scope research_job
correction; coordinate with B01. No revival of first system.

## 2. Bounded notes

R157-C01 (RC1 path checks). Store.state at 488ff validates backup/grab
folder kind, not ability to list them, and returns PAIR before checking
the named research ancestors/game folder; in the empty state the
research walk checks listability but S1 picks a matching backup name
without kind_of. Specification 2.1/RC1 explicitly says named folders
and unreadable/linked paths fail closed before fetching. A valid pair
with a backup/grab folder whose lstat works but listdir fails could
fetch then fail on write, instead of refusing in preflight; a linked
matching backup in an empty game currently counts as a sign/refusal,
not named VERIFY FAIL. Preserve no recursion into existing science
when pair verifies, but check the named paths/folders and applicable
evidence; simple checks only, no new disk/race audit. Test representative
PAIR and EMPTY permission/link cases, no fetch on refusal. Keep
classifications and owner messages truthful. This is bounded conformance,
not a new architecture.

R157-C02 (manual and owner recovery). The new section 9's deliberate
fresh-start-in-previously-used-tree recipe says move what message
names plus research folder, then "the tree counts its methods from
that day." In fact settle_in_place (method_flags.py 159ff) preserves
a valid existing per-game key for the same method fingerprint;
moving research/source evidence does NOT reset IN_PLACE_SINCE flags.
The second OV-1 series could start from its old establishment, not
today. Do not tell owner it resets, or introduce automatic restamping.
Prefer the already safe "ask first" for deliberate restart of an
existing game, with paired files, all backup/temp evidence (one named
sign of each is not necessarily all) and local scientific provenance
considered separately; no manual file editing. Genuine first fill in
fresh tree distinct. Correct the VERIFY FAIL message table's blanket
"nothing was fetched" for a file that appeared mid-fill or readback
failure: after fetch/acceptance starts evidence can remain. Similarly
avoid implying that other game's success is rolled back or an ordinary
Install can necessarily repair any arbitrary corrupt tree. Existing
checked recovery routes and backup-before-operation are good; clarify
owner-only procedure, preserve files, do not broaden automatic recovery.
The old five 49-minute estimates may be updated at later editorial
pass or with T046's actual time if owner wishes; not a blocker.

R157-C03 (Windows proof, no repeat of completed workers). Existing
test uses make_folder_link which tries symlink first, then junction;
some cases silently skip when links unavailable, checked>=3 only
proves the three ordinary cases. Thus a Windows suite with no skipped
test methods is not itself proof a junction was actually made.
T046 should explicitly make and identify a real scratch junction
and demonstrate refusal without any site contact, preserve outside
target, include named output/evidence (or report not proved).
No live Ctrl+C experiment; owner's prior decision stands.
Manual final test count/time to be updated with measured T046, as
already ratified. No need to rerun prior processor investigations.

## 3. Dispositions of covering note points 1-15

1 ACCEPT the replacement of prior contrary test with the two new
  tests. Correct B02 identity move, but extend to above global
  invalidation and torn-ledger consumer regressions.
2 ACCEPT narrow class+module name recognition; other faults re-raised.
3 ACCEPT runtime ASCII/no BOM/NUL; CRLF via installed file-form checks
  and independent test, no need for separate runtime CRLF JSON parser.
4 ACCEPT canonical game order.
5 ACCEPT Era derived fields, unchanged gov_url/authorised host; exact
  values and independent pinned tests. No evidence of real-site availability.
6 ACCEPT fixed file-form/shape constants and game order.
7 ACCEPT only create_ledger creates; append does not invent history.
8 ACCEPT NO_CHANGE readback; B01 and NUL consistency apply.
9 ACCEPT bounded first sign for diagnostics, not proof all evidence
  named; see C01/C02.
10 ACCEPT ordinary CSV interpretation, no extra quote grammar or full
   historical audit. B01 requires complete accepted final record.
11 ACCEPT clamp to first date; B01 coverage of accepted dates, anchor,
   gaps/top implemented as specified (today not required).
12 ACCEPT distinct fixture timestamps, unchanged create-only name
   collision refuses; no new naming system or automatic retry.
13 ACCEPT checked recovery routes and backup independence, C02 wording.
14 ACCEPT deferred unrelated timing editorial cleanup, no new gate.
15 ACCEPT provisional labelled count and earlier Windows time, update
   to actual final suite after T046 (as agreed).

Definitions reader/profiles: actual JSON values and shape match ratified
ones; load own directory once; distinct source names, fixed authority,
strict keys/types. Backup remains independent. Source URL generation
unchanged; no external contact. No finding on B01 coverage implementation
(check_coverage) or duplicate-heading test; review included actual source.
No method, report algorithm or worker policy change required.
Template impact NONE (method-facing API unchanged); assess again in
focused correction. Preserve changed-scope and coding practices.

## 4. Owner pause-point and operational test plan (entries 842, 844)

Agree the owner's clarified order. After focused code recheck/acceptance,
BOTH AIs agree one consolidated plan and present to owner BEFORE
T046 is run or installations requested. T046 is the first executable
phase, not a separate ahead-of-plan exercise. No additional PC GO
exists. Do not treat review as plan ratification or run authorisation.

Plan as living matrix: function/use case, applicable current vs future
ZIP implementation, previous evidence with reference, status
(already qualified / regression affected by current change /
new qualification / requirements not yet settled), prerequisites,
responsible actor/allowed tree, expected results/acceptance, recovery,
and sequence/dependencies. Distinguish software test vs manual
operator procedure vs actual owner-only source verification.
No re-run solely to fill a matrix row; leverage T042-T045, earlier
deployment/restore/retirement/backup/test evidence where appropriate.
Existing command names Make_Installable, Install, Retire, Copy_From_PROD,
Restore; manual operator invocation rather than imply Restore is just
manual file copying. Verify actual current contracts/evidence before
labelling a function already qualified. Fresh no-data installation
distinct from current Create_Tree (copies accepted data).
Recommended sequence:
A. reviewed cloud correction evidence; T046 named scratch-only Windows
   suite/time + same accepted DEV snapshot scientific/report equivalence,
   RC1 junction proof, no live updater, --no-update.
B. owner installations DEV, QA, PROD, pre-install backups, correct
   flagged INFRA, correct fingerprints and settings, expected rebuild
   and scientific provenance, owner-only ordinary update as appropriate.
C. owner-only throwaway-tree first fill (both games, compare PROD same
   last draw SHA or common rows); no circumvent if history unavailable;
   test/report failure and recovery without disturbing existing trees.
D. inventory current operational functions and any remaining justified
   regression/qualification: venv setup/install/update, create/install,
   make installable, INFRA vs method changes, retire, backup/restore,
   Copy_From_PROD software/data/both, reports/research, locks, stale lock
   owner procedure, failure/STOP and recover, safe tree identity,
   settings, backups and provenance. Sequence safe scratch before
   real operations; avoid new repetition of passed proofs.
E. provisional ZIP rows as not settled; include packaging/validation,
   fresh bootstrap, relocations/venv recreation, independent i5 PROD,
   releases vs backup/data, transfer/install/retire, owner-approved
   dependency script Q4, scheduling and STOP only if subsequently
   agreed. Do not prematurely design them or pretend v0.4 ratified.
   Revise plan jointly as requirements/design settle, later qualification.
Existing owner decisions 832-839, 835/836 preserved; ZIP still parked.
RAT-157 fixes not an excuse to enlarge the ZIP scope or start ZIP builds.

## 5. Recommendation

Request owner agreement to narrow B01 scope extension (reader + needed
fixtures, no new scientific change) and focused corrections B02/C01/C02
on Fable if available per owner's preference. C03 belongs in T046.
Focused review of exact changes and targeted tests; full suite appropriate
once in corrected final build per existing gate. No install/PC GO.
No claimed independent runtime results; owner-only live history unknown.
Agree consolidated test plan before T046 and installations, not after.

Signed: ChatGPT independent reviewer, 8 December 2026.

END.
