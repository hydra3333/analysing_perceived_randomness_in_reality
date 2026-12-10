# Independent review of CP-1 - a release is one ZIP

11 December 2026. Pinned main 87f91930977a839d7311ee6b94242fe0b2cfe87e.
CONDITIONAL CONCURRENCE with CP1's simple approach. Recommend
owner YES to both changes under RAT164 after the bounded wording
clarifications below. RAT163 remains in force until owner decision.
No code, test, install, website or PC GO.

## 1. Evidence and recommendation

Read actual CP1 v0.1 3a54b1e6, ratified S7 v0.5 1558d65d,
baseline v1.2 ee6e93de (REQ16..19,23,33 and appendix references),
ZIP v0.9 ae5188cf Z01..04/08, actual decisions938/950/993/999,
prior SF-B02/B03 and WD-B04/B12 readings. Static document review,
Git blobs checked; no supplied SHA256 recomputed. No extraction
or tests on owner PC. Microsoft Learn confirms Windows tar is
libarchive bsdtar and supports ZIP extraction:
https://learn.microsoft.com/en-us/windows/tar/
That is not proof of CRC/error behaviour of the owner's actual
Windows binaries. No reliance on such a claim.

Recommend one DEV-made release ZIP, one complete ordinary extraction
outside every tree, one external receiver, no SHA sidecar, no
external launchers beside ZIP. Backup ZIPs unchanged. No new
prepare option, environment manager, checksum catalogue, signatures,
key system, or release-specific extractor. Existing seven steps
and exact approved software, scopes, statuses, installed record,
owner maintenance/pause, lock/backup, no-fetch job and outcomes
all stand. No B1 production changes necessary. B2 has not begun.
This is a useful simplification at the right point.

## 2. What is genuinely lost; owner accepts explicitly

The old independent comparison of WHOLE archive bytes against a
separate DEV digest happened before extraction or execution of
ANY archive member. The separate starter was trusted but not
itself checked; that does not make its check equivalent to
self-checking code from an archive. CP1 loses that independent
archive-level check, including protection for its bootstrap and
RELEASE.json itself (identity, status/reason table, included flags
and expected fingerprints). A well-formed but wrong manifest or
complete wrong release could pass its own checks. Manifest
consistency plus existing approval fingerprints catches ordinary
missing/changed software, not every possible alteration of ZIP
metadata, archive member list or manifest. A checksum inside
the same archive is not independent. Do NOT call CP1 strictly
stronger overall or promise it detects every damaged/half-copied
ZIP. ZIP stream readers may sometimes recover files despite a
damaged/missing directory; extraction tool success is a necessary
owner step, not a proof of exact original ZIP bytes.
Also lost: project's own pre-extraction relative-path/duplicate/
Windows alias/link checks for release archives. A post-extraction
walk cannot undo an escaped write or detect every collapsed
duplicate. The old scheme did protect those cases, regardless
of hostile archives being out of scope. Ordinary trusted
DEV-created releases, clean external extraction and checked
payloads are a proportionate boundary for this home project.
Do not add machinery for malicious/self-consistent modifications.
DEV creates only its known approved ordinary files with normal
relative names; retain existing no-link/own-source rules and
normal no-clobber whole publication. No new special release
security scheme. Backups retain their full existing path/CRC
checks and staged extraction; never execute backup code.
Wrong complete valid release: plan names actual identity/time,
owner selects, older/uncertain refusal/--older unchanged.
The previous external SHA comparison also only detected a ZIP
that did not match its paired digest, not a whole valid wrong
release with its matching digest. No new identity registry.

In my judgment these losses are acceptable given the owner-only
trusted local workflow, modest accidental-damage risk and
recoverability (discard extracted folder and re-extract or
obtain new release). This is a changed risk choice, not a claim
that the new approach is mathematically equivalent. Owner alone
amends RAT161/REQ17/18. No third owner question necessary.

## 3. Bounded corrections before RAT164

CP1-B01 - truthful integrity/check-only wording (sections5/8/9,
REQ17/18, WD-B04). Replace "stronger than before"/"catches a
wrong, damaged or half-copied ZIP" guarantee with the above
specific limits. Manifest is read/validated as ordinary project
data, not a claim it authenticates itself. Existing approved
part/method fingerprints cover all shipped executable files,
both BAT/Python starters, installer helpers, manual/examples
(WD-B12), expected approval marks and exact intended relative
file membership, including extra-file refusal. RELEASE.json
itself is the expected manifest, NOT expected to contain its
own hash; no recursive hash or second manifest/file hash
registry. Check valid identity/status/included flags and their
ordinary consistency with included parts/approvals, no promise
to reconstruct omitted statuses independently. Reuse existing
part fingerprint/path enumerations rather than invent a parallel
per-file hash list if they already cover exact names and bytes;
only add names where needed for exact membership. Read/check
whole release before target checks for install AND copy,
including check-only calls; no unapproved extra software accepted.
Run starters without writing caches into source (existing -B
or equivalent, no new cache subsystem). No self-check security
claim: bootstrap code necessarily runs to check itself, trusted
owner-provided release only.
Install_Release --check now checks THIS UNPACKED release, no
target: reports manifest/approval/membership/fingerprints and
explicit "original ZIP SHA-256 and path/CRC not checked by this
program; unpacked contents checked". Copy_From_Backup --check
continues checking the named backup ZIP (with role/facts and
both accepted-pair results; no requirement for current science
for restore). It validates its own unpacked release first.
Do not say a raw release ZIP passed or preserve obsolete
arbitrary-raw-release --check syntax just for backwards
compatibility (not built yet). Manual/requirements/cross-check
state this exact change.

CP1-B02 - one clean extraction, no target bootstrap bypass
(sections4/5/7; REQ18/19/21/23). Owner extracts WHOLE into
a new/empty short external location; no extract over a previous
release folder or into an existing tree; stop on extraction
error/nonzero return, discard partial extraction and start
again or obtain another ZIP. The two-line example is fine if
parent is short and intended top-level folder does not exist;
quote paths as in ordinary CMD. Do not assume "tar or any
tool cannot open half-copied ZIP". No extra BAT or extraction
command required. Check actual resolved source/target locations
for overlap (either contains the other, including --show before
writes); nesting an intact release folder inside established
target would not itself introduce extra source files, so the
unlisted-file check alone cannot establish outside-tree rule.
Owner keeps outside ALL other trees too, no whole-machine scan
or persistent tree registry. Refuse nonordinary source entries
where existing simple membership check encounters them; this
is not pre-extraction path protection. Don't add new junction/
symlink scheme beyond existing agreed scope.
Fresh tree uses ratified empty/recognisable paused-target
procedure. Installer checks release first, writes only four
environment pairs and two examples, owner creates settings/
venv, same command again, then ordinary first job; manual
pre-copy order is unnecessary as a second supported workflow
and must not imply running unchecked environment scripts.
Recommend document only existing pause; if owner deliberately
prepares the same fresh layout after successful --check,
existing paused-target recognition suffices, no new option,
marker, branch or tests. If someone wants to extract the
installers into an empty target itself, decline as CP1 does;
one procedure for fresh/established, no cleanup of installer
files from tree/backups. Keep REQ23 hand seed after software
complete, accepted pairs, no fallback, no copied science.

CP1-B03 - bounded document/test consistency (section8).
Reissue baseline v1.3 and affected frame/S6/S7/S8, cross-check
and RAT163 index/superseding CP1 index only upon owner RAT164.
Correct all affected requirement/risk/appendix references to
the former pre-extraction check, especially S7 section0/7/8,
S8 tests and final cross-check walks/count, not just the
named paragraphs. Historical decisions and prior reviews
unchanged, explicit supersession of WD-B04 only as to release
sidecar/raw ZIP checks, backup protections stand. No change
to S1..5, ordinary software approval, scientific rules or
already-built code. No broad redesign or re-review.
One ordinary B2 scratch release created/extracted by Windows
tar with actual supported Python/short path on authorised
Windows qualification, then installer checks and fresh pause/
established install tests already planned. Cover missing,
changed and extra actual unpacked files including starter/
installer or doc, invalid manifest and source/target overlap,
existing backup unsafe ZIP/CRC tests retained. Reuse existing
planned cases rather than add separate campaigns. No need
fault-inject all ZIP corruption cases, prove all tar versions,
or build tests of an intentionally removed independent check.
If tar fails with path length or not installed on the old PC,
use short external folder or ordinary Explorer ZIP extraction,
no new external dependency, no path length registry. Do not
promise all archives extract on all Windows versions. The
payload check and explicit extraction-success requirement
matter; no assumption about CRC implementation necessary.
No test authorised here.

## 4. Proportion, standing and next

CP1 eliminates release sidecar/paired folder/pre-extraction
starter/extraction logic (not external unpacked working folder,
still necessary). Exact source check is the existing installer
approval check plus expected membership, not a new verification
architecture. The no-unlisted-file rule is proportionate for
a freshly extracted working folder; don't create exception
catalogues for incidental files: use -B, clean extraction again.
No per-file hashes duplicated where approved part fingerprints
already give required coverage. No signing or external metadata.
Accept owner two decisions only (single ZIP external extraction;
remove independent SHA/path check for releases with stated
residual), recommend YES to both. Clarifications above before
ratification; no new owner choice/architecture. Once amended
wording confirmed, owner RAT164; exact limited document delta
review, then retain B1 and separate B2 checks. Nothing built
needs undoing. No broad re-review.

Log999: owner asks Claude and reviewer to critically assess
each other's findings for overengineering; binding. B1 batch1
six corrections accepted by Claude, not yet made; derived
made_times.csv agreement unchanged. Owner pause while CP1
considered; do not proceed without his resumption. Await
actual corrected code on Opus High and focused recheck, owner
scratch GO later. Coding-only GO remains subject to pause;
no inference of PC/test/install/site authority. H2 checkpoint.
END. NEXT TO WRITE CLAUDE.
