# Independent focused recheck - RAT-157 build corrections

8 December 2026. ChatGPT independent reviewer.

**BUILD PASS - recommend owner acceptance of corrected cloud build.**
Reviewed code commit a1e63ab5522cce341388956219f823991e43e6f6, covering
note 9ea7054e0ca922a5c7f83b7665fbc357b21ca963 (blob 86db775c),
decision log entries 849-850 and the agreed dispositions in my prior
review 53a5e5de and consultation response 12865c90. Main at review cutoff
9ea7054e0ca922a5c7f83b7665fbc357b21ca963.
Static code/test/document inspection; no independent suite execution,
no PC operation, browser or website contact. All thirteen correction
file identities match the covering note. The author's final 1253 tests
OK (4 Windows-only skipped), 968 s, 31/31 planted faults, compatibility
of six actual pairs and fingerprints are reported evidence, not my own
runtime measurements. Windows qualification and actual first fill remain
unproved. No additional GO.

## 1. Findings

R157-B01 CLOSED. The two paths now use one accepted_last_line in
research/reader.py, with the exact 17 columns defined there. It validates
ASCII/no NUL, final CRLF, CSV structure, complete last record, four
canonical integer fields, positive version, SHA-256 and actual master
first/last/count. It derives the latter directly from the supplied raw
master bytes. Reader retains its check_results_bytes and pinned reads;
updater retains from_csv_bytes and validate_series. Caller-specific
ResultsRefused/VerifyFail carry common ledger fault reason. No reverse
dependency from engine to updater; no changes to DrawView or permitted
prefix semantics. It is a final acceptance check, not a ledger history
audit or a certificate of scientific correctness.

Read actual tests of the six surviving fields, with and without a
terminator; malformed counts/versions, schema, SHA, NUL, malformed CSV;
the same failure in both programs; interrupted UPDATE and NO_CHANGE
with correct SHA and last draw on disk; ordinary job and --no-update
refusal, preserved identity and research/source bytes; report refusal
without new report/series records; checked-copy refusal before destination
mutation. These address the original counterexample, not merely a
synthetic error with an incorrect SHA. Valid existing pair after an
unrelated updater failure is retained by existing tests, reported passing.
This closes B01. Entry 847 and the subsequent author check of all six
actual current pairs support compatibility; do not grandfather the
invented seven-column LF ledger.

R157-B02 OWNER-ACCEPTED LIMITATION. Section 13 BR-B02 and manual section
9 explicitly cover deletion of sole S3/S4 evidence by global engine
invalidation, including an unselected game, resulting possible first
fill now/later, limitations of prior equality proof and original
computation-time provenance, preservation of method flags. No code
change or test-pass claim, as owner directed. Accept wording.

R157-C01 CLOSED. names_if_folder is lstat-based and lists real folders;
Store.state checks source_data, backups/grabs, and research ancestors
and game folder in both PAIR and EMPTY paths. No recursion below game
folder on verified-pair route. Matching S1 backups checked for kind in
the evidence search. Tests check actual call refusal with no fetch/write,
link/file cases, scope to game and no search in paired science. No
additional disk-audit or race-hardening requirement.

R157-C02 ACCEPTED. Manual now says ask first for deliberate restart,
explains incomplete evidence listing and unchanged IN_PLACE_SINCE;
readback uses explicit read_back=True at INIT, UPDATE and NO_CHANGE.
Tests check correct wording on the write-failed run and subsequent
preflight. One residual editorial inconsistency, non-blocking: the
Store.state lost-history Refused text still suggests "first move what
was found out of the tree", while section 9 now says ask first because
the list is incomplete. The manual's pointer is present. Prefer the
shorter advice "ask first before deliberately starting afresh; see
OPERATIONS_MANUAL.md section 9" at the next updater edit, or in a
reviewed wording-only correction if Claude wishes before T046. Do not
make this a new rebuild/review cycle. Also interpret "what the updater
does not accept, none of them accepts" in manual/README/BR-B01 as
referring to shared ledger acceptance, not all updater-specific path,
fetch or full-series checks; narrow the wording at next editorial
opportunity. No claim all validation contracts are identical. The
reader's N-1 boundary remains unchanged. No further material finding.

R157-C03 WAIVED by owner, recorded explicitly. Existing checks/tests
retained; no dedicated Windows junction proof, no claim it passed.
No live Ctrl+C test. Existing worker decisions unchanged.

## 2. Covering note section 4 - all thirteen dispositions

1 ACCEPT bytes-only common check; simpler and avoids mismatching
  caller-supplied bounds. Caller checks of full draw validity distinct.
2 ACCEPT canonical unsigned integer format, real-tree compatibility
  reported confirmed.
3 ACCEPT common reason/caller advice, with small editorial note above.
4 ACCEPT unchanged ResultsOnFile values and method-facing interface.
5 ACCEPT read_back at all three actual acceptance paths.
6 ACCEPT uniform named-folder checks, matching S1 kinds.
7 ACCEPT unchanged invented LF master bytes; canonical production
  ledger fixtures now CRLF. No gratuitous pinned-view digest changes.
8 ACCEPT necessary template diagnostic harness change. Actual
  method_template/diagnostic_cases.py write_rows uses fx.ledger_bytes.
  Template impact YES - diagnostic test tool only, NOT method payload,
  method API, methodology or any existing method fingerprint. Record
  this explicitly rather than repeating prior "template NONE".
9 ACCEPT comparison fixture's targeted byte-level field replacement;
  preserves CRLF and does not overwrite unrelated zero digests.
10 ACCEPT marked section 13 supersession in-place, with earlier text
   and original Git history preserved. Owner's recorded decisions and
   GO support it. No need for separate specification version solely
   for this bounded amendment; ask owner to accept corrected build
   and associated section 13 explicitly in the usual ratification.
11 ACCEPT provisional labelled suite count/time, refresh actual
   Windows measurement after T046.
12 ACCEPT test isolation fix and candid account of first/second suite
   failures; actual new test uses TemporaryDirectory and registered
   cleanup. Final full run on committed bytes reported; not a reason
   to discount it or ignore repeatability in Windows gate.
13 ACCEPT exclusions: no self-repair, numbered warnings, B02 code
   change or junction proof. No other scope expansion.

## 3. Next - owner's operational plan pause-point

Recommend owner acceptance/ratification of corrected RAT-157 cloud
build and section 13, before executable Windows qualification.
Claude to draft the consolidated operational plan using the agreed
structure (review 53a5e5de section 4, consultation 12865c90 section 6,
entries 842, 844, 849); reviewer then reviews/iterates to consensus.
Present the agreed plan to owner BEFORE T046 or any install.
No installation or PC GO implied by this BUILD PASS.
T046 is phase A: scratch-only Windows suite/timing and same-input
scientific/report equivalence; no dedicated junction proof; no site
contact by AIs or runner. Prior qualification evidence reused where
still applicable. Followed by owner-approved DEV, QA, PROD install
sequence with recoverable backups and owner-only updater checks,
and owner-only throwaway-tree first fill. Plan must cover existing
operational functions (including making installable, method add/change/
retire, infrastructure, backup/restore, checked copying and settings);
distinguish already qualified, regressions, new qualification and
not-yet-agreed ZIP design. Each executable step has prerequisites,
responsibility, acceptance criteria and recovery; avoid repeat testing
merely to fill a matrix row. Do not pretend all ZIP functions settled.
No live site on runner, no extra owner tests without agreed purpose.

Future self-repair: entry 849 option (a), separate focused specification
after RAT-157 installs and first-fill qualification, preferably before
ZIP design finalised, included as provisional test-plan item. Case G
approved by owner (entry 848); surviving checksum not mandatory; complete
validated official history may re-establish scientifically valid
baseline with truthful numbered warnings. Previously stored outputs
not infallible oracle. Scientific correctness, reliability, simplicity
take precedence over cost avoidance. Preserve valid establishment/
retirement boundaries and truthful forecast provenance; investigate
conflicting accepted history, never silently replace it. No new
self-repair functionality claimed in this build. No retired Mode H
considerations. ZIP still parked.

Author-reported final fingerprints: engine 0938c84ea0ed, updater
b8c1c4a1f929, reporting db980cca4beb unchanged, launchers 7ec1774e2bdf,
methods unchanged. One agreed full recalculation per tree at install;
no further recalculation caused by review. Final Windows/real site
evidence outstanding. This review adds only this document, no code,
decision log or handover change. Next sensible handover refresh after
owner acceptance, as agreed, with actual latest stage recorded.

Signed: ChatGPT independent reviewer, 8 December 2026.

END.
