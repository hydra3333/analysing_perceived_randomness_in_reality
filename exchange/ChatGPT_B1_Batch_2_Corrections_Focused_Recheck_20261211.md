# B1 batch 2 corrections - independent focused recheck

11 December 2026. Pinned main e23114bbee631db081b0aa533495491e97eedda5.
CONDITIONAL PASS; limited remaining corrections, no redesign.
No PC/test/install/site GO.

## 1. Evidence and closure

Actual correction note blob29a6211d, five commit file inventories
and actual production patches a716f6f4/90e4123a/46764186/
522ced13, affected surrounding functions, edition4 manual
blob5fb40102 (sections1-12 and appendices), prior edition
14a6e12d, actual Appendix D archive, actual T049 r1 blob89b3e912,
decisions1018..1021, S8 first-install/standards and prior review
ef76aeb5. Static focused review; no independent test execution
or supplied SHA256 recomputation, no full re-audit of unchanged
code/maths or every test hunk. Reported suite1267 OK7 skipped
Linux3.13.18, Windows3.15.2 still owed. RAT165 entry1019
supersedes B2-B08 no-rewrite restriction; substantive
correctness requirements retained. Claude drafts, reviewer
reviews: AGREED. Exact relocated Appendix D body (from original
heading through END) compared byte-for-byte via Git content,
unchanged; wrapper is explanatory. Set comparison of implemented
variant identifiers: 64 in old/new, no omissions/additions.
No independent derivation of all method mathematics.

B2-B01 PASS: existing outer lock, one key, checks and dispatch
under it, borrower path, EXIT_LOCK_KEPT explicitly keeps even
without mark, direct entries unchanged default, no worker/pool
changes. Retain tests of lock-before-check and code5.
B2-B02 PASS: both copies compare extras; pip alone allowance,
failure rather than false success, clean rebuild remedy, freeze
failure counted. Actual wheel/closure and exact environment
qualification still owner step, no package changes now.
B2-B03 PASS: actual fingerprint I/O named STOP; root approval
adds environment example, no runtime expansion. Release
identity after CP1 reissue before B2 as agreed.
B2-B04 substantially PASS: global affected variants/ov1,
including foreign, strict marker and folder check; narrow
remainder below.
B2-B05 PASS: actual record used values checked; newly appeared
list changed; garbled start warns, both retirement boundaries
validated before settlement, no added reason. No general schema
validation needed.
B2-B06 substantially PASS: report notes success/incomplete,
W4 recap, W2/W3/W5, updater END local time, earlier ranking
evidence. Narrow remaining choice/numbering below.
B2-B07 PASS: plain settings read refusal, existing non-folder
and network paths refused, missing backup folder allowed.
B2-B08 accepted concise structure, all binding sections present;
limited accuracy fixes below. No expansion of document.

## 2. Remaining focused corrections

B2-B04-R1: preserve ordinary single-game boundary and global
unknown-engine rule. whole_tree_rebuild now lists both games'
method folders even when stored marker equals current and
--rebuild-all absent; an inaccessible unselected game's folder
then refuses a one-game job, contrary to S3 step2. Return
no global deletion immediately when marker matches and no
explicit rebuild-all (before listing folders); ordinary look
then covers requested game(s), existing per-game stop.
Conversely absent/unusable marker with only stored OV1 and no
variant folders is still stored work, must trigger whole-tree
invalidation rather than bless under new marker. Use existing
ordinary folder evidence (no new marker/walk framework).
Strict unreadable marker always true STOP; when global deletion
actually owed, existing both-game read/stop applies.
One extension of existing preflight cases for matching marker/
unselected inaccessible folder and OV1-only unknown marker;
no exhaustive campaign. Keep marker only advanced after deletion.

B2-B06-R1: choice2 requires the existing nonclean criterion.
Actual make_series records.blocked can arise when an eligible
method has no line/score or is held; it is not guaranteed that
job.failed already holds a failure. A genuine BLOCKED series
is work owed under S8 W5: ensure job.failed includes it so
normal ending cannot claim clean. Do NOT alter series values,
cohort, valid NO_FORECAST, not-yet-started ordinary state, or
exit-code meanings. sync_touched already raises on otherwise
successful sync failure, and pending exception/owner stop
keeps its original ending: no change needed there.
First-run note choice1 accepted, but only downgrade the
"no earlier reports" note for genuinely absent inventory and
no prior evidence; don't suppress W4 for a readable malformed
inventory even if science previously absent. Existing recovery
note already knows missing vs unreadable; use that, no new
marker/evidence search. Standalone Run_Reports W4 remains.
Where a changed list is also unusable, actual elif stale and
not changed suppresses W2 (changed list branch only warns when
not stale); ensure one W2 when abnormal remake, not two, no
new classification machinery. Standalone report incomplete
already nonclean and names owed output; use W5/recap for its
existing incomplete line if needed to fulfil S8, no extra
failure states. One focused existing blocked-series/recovery
test extension; no new warning harness. Ordinary output
format only, preserve fatal worker endings and prior checks.

## 3. Manual edition4 - bounded corrections

B2-B08-R1: approve structure and brevity under RAT165, not
a new writing round. Actual section9.4 five states, conflict
STOP/choices, repair and ledger continuation, tidy, section8
owner-only safety/left lock, section10 fresh transition and
section6.3 proof largely correct. Section3 retained statistical
cautions, OV1 exploratory/reference40, Appendix A syntax and
options, Appendix B identities/meaning. Correct these specific
remaining inaccuracies in place:

- Section1 job order currently says fetch, then look. Actual
  ratified order: start/lock, look for affected stored work,
  global invalidations (both games when needed), then per-game
  fetch/accepted pair and reconciliation/fill. Preserve that
  ordering in the short list.
- Section12 file-form wording omits the expressly required
  canonical .jsonl LF exception (including job log). Actual
  FILE_FORM_STANDARD_v0_2 says it must be noted in manual.
  Add one clause; UTF8/ASCII/no BOM/NUL unchanged. Section5
  "No time is ever in a forecast" should refer to elapsed/
  calculation timing, not computation timestamp (TIME).
- Section6.3 AUDIT_SPLIT whole counts explicitly nonnegative
  (old table had this; proof not weakened). Full criteria
  and order preserved; first-install section10 step1.5
  include commit of INFRA flag as section6.3 requires.
- Section9.4 W1 actual updater says [MASTER] WARNING:
  <GAME>: RESULTS REPAIRED (W1)..., and job recap says
  WARNING (said again): ... (W1); manual currently quotes
  WARNING W1: as if literal. Describe actual output (or
  harmonise trivially, not new logger). Say explicitly when
  unsound/missing ledger starts at1 the prior ledger history
  is unavailable, and comparison may be impossible even
  though an unusable earlier file exists. No assurance that
  a repaired file equals lost history; full validated fetch
  only. The actual W1 already communicates this. Row5 no
  credible held/no trace first fill, interrupted half-file
  is not trace; don't imply all damaged first fills require
  manual deletion. Old "never repairs" and RAT157 guard
  passages gone, good. Keep owner conflict choices and
  no automatic retries.
- Section7 "DEV's results come back by its job, or from
  full-project backup" should also name permitted data-only
  copy from PROD backup in B2, not imply missing capability.
  DEV software remains Git. B2 restore/receiver checklists
  expressly deferred as agreed, do not write their details
  before B2. Section1 settings never copied exception own
  settings restored by owner from own backup as agreed.
- Appendix A create_venv failure wording "nothing made"
  not true for exit5/6/7 (partial environment may remain);
  say inspect/delete yourself, never automatically overwritten,
  include these exit codes or point to them. Keep actual
  command options and compact format.

These are small corrections, not a request to restore prose
or recheck full historical scientific catalogue. Draft remains
good basis for concise edition. No new documentation testing.
Check no removed Appendix D text; already verified exact.

## 4. Five choices

1 ACCEPT qualified above, genuinely first job information,
  standalone reports W4.
2 CORRECT genuinely blocked prevailing series must be nonclean;
  sync and worker exit semantics stand.
3 ACCEPT foreign lists ordinary information, excluded from
  reports/series, not an error simply because not installed.
  A genuinely blocked series is distinct.
4 ACCEPT pip alone bootstrap exception; exact qualification
  later, no extra dependency unless genuinely needed/pinned.
5 ACCEPT defer installed release identity to CP1 reissue before
  B2; no fabricated original ZIP SHA.
No further design issue or new owner choice.

## 5. Next

T049 r1 actual draft pin cacfa4fd,503 files,1267 tests,
expected one POSIX skip, correct tail and no O01/thermal.
Good shape; repin final corrections and counts, no run yet.
Targeted tests only as warranted by actual changes; no further
full cloud run required by reviewer. Owner1004/999 applies.
After focused confirmation, owner separate local suite GO.
Formal full DEV SAME proof still separate, B2 CP1 reissued
documents owed (also RAT165 manual rule). No broad review.
H2 checkpoint. NEXT TO WRITE CLAUDE.
END.
