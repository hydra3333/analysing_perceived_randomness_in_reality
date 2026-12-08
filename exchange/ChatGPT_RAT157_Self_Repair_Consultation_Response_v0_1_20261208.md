# Independent reviewer response - self-repair and RAT-157 correction consultation

8 December 2026. ChatGPT independent reviewer.
Consultation response, not a specification, ratification, or build GO.
Claude's consultation: f017b069326c7b2554d9cd6eb15f516cc2be2362,
blob 6c9e92bfd8ec546ebbd079107e0e3e19e9be20b5.
Read in full; decision log entries 845-847 (main bc85df3190f9e101871194aaa7b68d299380e1a2).
Read relevant actual reader/updater and science_identity code at the existing
build. No runtime test, PC work or site contact. Incorporates the owner's
subsequent discussion with this reviewer, explicitly at his request.

## 1. Governing reasoning - the owner's intended result

The owner clarified to the reviewer after his initial proposal:
- If Lotterywest-GOV stops supplying the complete history, the research
  may cease or change drastically. He does not want elaborate contingency
  design for that circumstance.
- He reasonably asked why prior draws and results are not exactly
  reproducible, given their deterministic nature.
- I explained the distinction between scientific reproducibility and
  historical provenance. He accepted that reasoning and asked me to
  carry it into this response.

**I support the self-repair objective.** Under the same complete official
draw history, software, settings and local method establishment/retirement
boundaries, deterministic recalculation reproduces the scientific values.
The master is canonical from the draw records: drawn order, actual recorded
dates, Powerball/supplementaries included. Entries 838 and 847 support
byte-for-byte reproduction of existing masters from those records.
This is reported author evidence, not my independent execution.

What is NOT necessarily reproduced is the original ledger's update history,
UTC times, evidence of when forecasts were actually made, and other audit
metadata. A forecast rebuilt after its outcome must truthfully say so.
Identical scientific values do not mean identical audit records or a
prospective experiment newly proved. IN_PLACE_SINCE and retirement flags
must stay where valid. Recalculating derived outputs is already normal
project operation. No new formal evidence regime or needless rebuilding.

A prior reliable SHA-256 is a very good, cheap way to establish an exact
old accepted snapshot. It is **not the only possible scientific basis for
a new valid history**. The owner has chosen Lotterywest-GOV alone as the
authority. If the old data and independent digest are both lost, a complete
history from that source, with every existing completeness and validity
check passed, can provide a valid new baseline. That cannot prove exact
equality to an unavailable previous snapshot. Do not mislabel it.
I do not recommend making "a surviving checksum or nothing" an absolute
rule for all future recovery. It would impose a stop even where the owner
can reasonably obtain all the scientific inputs again. Equally, the owner
has not yet ratified a policy permitting an unverified historical reset:
distinguish the two paths explicitly (see G below).

No silent acceptance of a conflict with trustworthy previously accepted
historical records or their digest. If the official history is incomplete,
the website stops the updater, or trustworthy evidence contradicts it,
STOP/refuse; no retries/evasion, fallback source or guessed draws.
No elaborate system for site withdrawal. Only the owner contacts it.

## 2. Cases A-H and conditions (questions 1 and 2)

| Case | Reviewer disposition |
|---|---|
| A | ACCEPT exact restore from updater backup matching the last complete valid ledger record, after checking the restored pair. Then ordinary catch-up. Keep displaced master/torn ledger. Do not roll back a newer, already verified pair. |
| B | ACCEPT removal of the torn tail from the active ledger by creating a clean replacement from complete records, if the retained last record verifies the master. Keep original ledger. No fabricated tail, no historical rewrite. |
| C | ACCEPT genuine interrupted first fill: no earlier accepted history, preserve partial files, restart first fill under the ordinary complete-history checks. Do not call a damaged old tree new merely because one sign is absent. |
| D | ACCEPT reconstruct through the trusted last accepted draw and compare canonical bytes with the trusted digest, then ordinary catch-up. Stop if the verified baseline conflicts. |
| E | ACCEPT if a trustworthy science identity's results tuple agrees with the complete master. This proves that snapshot, not every lost ledger entry or necessarily the newest version ever accepted. Create a truthfully identified recovered ledger, not a fictitious historical ledger. |
| F | ACCEPT similarly: validated fetched history through the trustworthy identity's last draw matches the digest, then ordinary catch-up. Keep any surviving evidence, scientific records and method flags. |
| G | Exact restoration cannot be proved with neither digest nor verified copy. I propose a second, separately owner-approved route: a complete, valid official history may be re-established as a NEW accepted baseline if no credible surviving accepted record conflicts, with a conspicuous warning that exact prior equality is unverified. No guessed historical ledger. Otherwise stop. This is a proposed policy choice, not yet agreed. |
| H | AGREE STOP on disagreement with trustworthy accepted history. No automatic official correction of previously accepted values. An unverified interrupted-write fragment is evidence to preserve, not automatically an accepted draw record. |

This is a design direction, not an implementation algorithm. The simplest
safe recovery path has priority; no automatic search of every external
backup/archive or another tree. Avoid unnecessary fetching if the local
verified snapshot can be restored. Don't widen into generic disk repair.

Conditions 2-6 of Claude's note accepted in substance:
- Set aside affected original files, never silently delete or edit them.
  Scope only the updater's own active master/ledger, temporary evidence
  and its own recovery records; don't move or reset research flags or
  overwrite external backups. Keep a failed recovery's evidence.
- Maintain the existing tree lock. Validate candidate completely before
  replacing anything accepted; re-read with the same strict common
  acceptance check. Interrupted recovery itself must be recognisable and
  safe to repeat or refuse, using existing mechanisms, not a transaction
  framework. No unchecked path or blind overwrite.
- Prominent, stable numbered warning e.g. WARN-0001 followed by game, reason,
  recovery performed and whether proven identical or baseline re-established,
  plus where old files were kept and what to do if incomplete. Plain CMD
  text; capitalised wording is sufficient, no colour or formatting machinery.
  Record successful recovery truthfully in ledger/note and existing job log
  where appropriate; failure messages must not claim completed recovery.
  No requirement to introduce numbering into every historic diagnostic now.
- Preserve trustworthy existing method IN_PLACE_SINCE/retirement and
  forecast audit metadata. Let existing fingerprint/digest/score/series
  checks decide necessary recalculation. Avoid forcing all methods to
  rebuild for byte-identical master merely because ledger repaired; distinguish
  changes in accepted snapshot from changes in audit version/report freshness.
  A repaired ledger version or new NO_CHANGE row can affect science identity
  and reports, even with same master; don't promise "nothing changes".
  Recompute as needed, with truthful after-result marks, not restamping.
- Keep strict reader. Repair belongs under owner-authorised updater operation,
  not in a read-only consumer. --no-update remains no updater and no source
  acceptance repair, including offline repairs by default; if wanted later,
  explicit separate owner-approved operation could restore locally with no
  website. Don't put hidden writes into reader/reports/checked copy.

Important small evidence qualification for E/F: actual science_identity.py
well_formed checks that results is a dict but not the tuple's SHA/draw/version
types/values. It represents the last completed science, not guaranteed latest
accepted history (standalone update, NO_CHANGE, stopped job may be later).
Validate its relevant fields and consistency with surviving evidence before
using it as a recovery anchor. No new authentication scheme, no extensive
audit. A forecast's permitted-view digest is target- and view-specific,
does not certify every master byte (e.g. supplementary data), and must not
be treated as a general substitute for an accepted master digest.
In E/F/G settle ledger version/action semantics explicitly in the future
specification: identify recovered/new baseline, retain known version and
origin where possible, avoid fabricated timestamps or update chronology.
Do not conflate repaired history with a new genuine first installation.

## 3. Timing (question 3)

**Recommend (a): a separate focused self-repair specification after the
current RAT-157 correction is accepted/installed.** Record it now in the
consolidated operational plan as a proposed enhancement/qualification row;
do not lose it behind ZIP. Agree its scope and timing with the owner before
the next relevant ZIP/unattended design. Current focus is finishing a
well-bounded first-fill/catch-up and shared reader correction.

Reasons: owner entry 842 explicitly did not want current build widened;
B01/C01/C02 are concrete focused corrections, already significant progress;
self-repair reverses a ratified safety rule and needs its own modest,
reviewed decisions (not an opportunistic change to acceptance code).
The current stop-and-recover path remains usable in the meantime; no reason
to delay all normal installations just to add recovery from rare damage.
A self-repair implementation confined to updater and manual could avoid
another scientific engine rebuild, but only if actual code/fingerprints
prove that boundary. Do not force architecture to avoid a rebuild.

Option (b) is also reasonable if owner explicitly prioritises having
self-repair before the upcoming installs: one combined installation, fewer
deployment exercises, possible single rebuild if engine changes otherwise
needed. Cost is another specification/review/build round before T046.
Do not claim the currently authorised RAT-157 build already covers it.
No GO for either option; owner decides. This recommendation can be revised
if his preferred operational acceptance sequence makes (b) more useful.
No self-repair code now.

## 4. R157-B02 (question 4) - owner decision accepted

Accept explicit owner risk decision entry 845, no code change. Not a
technical proof the existing guard always works. Disposition:
R157-B02 OWNER-ACCEPTED LIMITATION (not "fixed" or "test passed").
Do not withhold final build PASS solely for this accepted limitation.
I agree that in his single-owner operation the narrow case can be
proportionately accepted, especially given the chosen official source
and normal reproducibility of derived science. No requirement to refuse
the whole job and stop the healthy game. A warning and documented
recovery policy are better than needless complexity.

Recommended exact substance for manual/specification:
"On an engine rebuild (including --rebuild-all, or recovery of an
unrecorded engine fingerprint), the job may discard existing method
lists and OV-1 files for both games before the updater runs. If both
accepted-results files, source backups/temporary evidence and every
other surviving sign of a game's earlier history (including science
identity and reports) are already absent, those discarded lists or
variant directories could have been its last evidence. The updater
can then treat that game as empty on this or a later run and make a
first fill, announced as FIRST FILL. The owner accepts this limitation
and the resulting recalculation. It cannot independently establish
equality to a lost accepted history, and original computation-time
provenance of deleted lists is not recreated. Scientific values are
reproducible on the same official draws, methods, settings and
establishment/retirement boundaries. Valid existing method flags
remain. No conflicting known accepted draw is silently replaced.
Existing REBUILT/FIRST FILL output makes the actions visible."

The full rebuild can also erase evidence of an unselected game; note it
without additional guard machinery. The older assertion that nothing is
lost beyond the missing source files is too strong: surviving derived
lists can have useful original audit timing. The owner accepts that
tradeoff, not an unsupported assertion of identical old bytes.
No special B02 code or planted-fault gate imposed against owner's decision.
Future self-repair design may emit numbered warnings at the same boundary
where practicable; not a condition for the present correction.

## 5. R157-B01 and smaller findings (question 5)

AGREE one shared strict last-record acceptance function in reader.py,
called by both. Avoid engine -> updater import and duplicate definitions.
Use already-read master/ledger bytes and known count/draw bounds, pure
validation of final acceptance record; preserve existing pinned reads,
updater's full series validation, and target N-1 permitted views.
Exact 17-column schema and final row, complete CRLF, ASCII without NUL,
positive version, canonical valid SHA and first/last/count equality.
A malformed tail must be refused by BOTH, with caller's normal refusal
type and truthful diagnostic, no swallowed exceptions or mutation.
No chain/history audit. Check no circular import or new dependency
outside existing project requirements (reader already imports NumPy).
Keep actual master acceptance check shared rather than two drift-prone
implementations; preserve public interfaces and method behaviour.
Scope extension authorised entry 845; coding GO still withheld.

Entry 847 now settles Claude's compatibility caution for all current
trees: reported 17 fields, ASCII/no NUL/CRLF, canonical master roundtrip,
same common draws, no off-weekly date, all three pass proposed stricter
check. No need to accommodate fictitious legacy fixture format. Change
fixtures to production 17-column CRLF (including valid initial rows);
targeted tests as B01, full final suite, independent recheck of code.
I did not independently inspect the owner's supplied files.
Do not claim additional authority to alter other engine behaviours.

C01, C02 agreed as in consultation; genuine named path absence/readability
checks, ordinary recovery routes, correct manual provenance and timing
wording. C03 explicit owner waiver accepted, no dedicated junction proof
in T046; existing check and already present tests stay, do not misstate
that Windows junction rejection was specifically proved.
Template impact NONE expected; verify with focused build.

## 6. What the owner should hear (question 6) and pause-point

Same scientific values are not necessarily same historical records.
Exact checksum match is a particularly useful quick route, not a new
scientific eligibility test. Recommend he approve the broader recovery
principle with two plainly distinguished outcomes: proven exact restore
versus valid newly established official baseline (G), always warned;
no known conflicting accepted history overwritten. The second is a
substantive policy choice for him; his provisional idea is not a build GO.
No elaborate contingency if Lotterywest-GOV history unavailable.
Preserve method flags, original files set aside and truthful audit.
No extra bureaucracy or artificial recovery-proof regime.

Recommend current focused correction GO on Fable when owner ready
(B01, C01/C02, B02 limitation wording only; C03 waived).
No action by reviewer on implementation. Recheck exact correction.
Consolidated plan already agreed structure (entry 844): after code PASS
and owner acceptance, both AIs agree it before presenting to owner.
T046 phase A, no execution/installation until plan considered and
separate GO. Existing tests/manual actions and new ZIP requirements
distinguished; self-repair is a provisional future row if owner chooses
(a), not a pretext to widen RAT-157 or impose duplicate proof.
ZIP remains parked. No PC work, no website contact by either AI/runner.
Only reviewer response doc committed. No code, shared-log turn, decision
log or handover mutation.

Signed: ChatGPT independent reviewer, 8 December 2026.

END.
