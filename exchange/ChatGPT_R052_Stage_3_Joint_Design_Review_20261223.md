# R-052 stage 3 | Joint review of papers A and B v0.2 | 23 December 2026

**CONDITIONAL PASS. Revise together before ratification.** I support route B, the one-file working
arrangement and a fresh file at every build. Keep the full RAT-192 scope. The most consequential gap
is that a file can pass the proposed row reconciliation even if a whole track is missing from the CSV.

Static review of main 183b96c6, entries 1379-1385, both v0.2 papers, field report and sketch v0.1,
Claude's four demonstrations and outputs, R-052-DMD, position v0.4 as amended, notes 0.12, owner's
draft and coverage v0.5. Code references below are to a_p_r_i_r_DEV at d59029c4. No reviewer execution,
rendering, tree data access or test claim. No authority to build. B1-B8 need design answers before
ratification. Stage 4 supplies implementation and proofs. N items are non-blocking.

## 1. Corrections to the joint design

### B1. Restore the owner's full research scope (A 4-7, coverage 2.2-2.5)

Remove "inspection only" from A6. RAT-192 expressly permits exploratory pattern research on all three
Oz supplementary labels, prize analysis and inspection. Store in recorded order separately from mains.
No feed into forecasting, including seeds, inputs and tie decisions. Label main order operator drawn
order assumed by owner decision. Restore wins by division per track and a join showing supplementary
matches for every forecast label as well as ticket picks. Include never-picked numbers. Pending hits
are unknown. A supplementary is not a main hit even though both use MAIN. Join Powerball by barrel too.
Keep the stored result Boolean. Complete v_draw_wide for both games, including pending NULLs.

Supply a compact coverage-to-field crosswalk for both games. Gaps in the sketch include forecast seed
(even empty), supported games and their minima, IN_PLACE_SINCE fingerprint and per-game markers,
science counted-from versus first target, header formats and identities, block check and ledger links.
Keep the facts or show exactly how validated common values are represented once. No omitted identities
in paths, free-text job messages or inventory projections. The old OV-1 cohort exception stands.
A7.3's "only place" needs that exception. Preserve the entire series, including factor-one lines with
six log entries, exact text, audit and legitimate header-only cases. Check child counts against source.

### B2. Decide what makes a CSV usable (A 4.6, 7, SQL report_coverage)

Define the rule by draw AND kind. Preserve held, pending, present, currency, validity and loaded
independently, including unknown when evidence is absent. Give a reason for exclusion. Include
reported_to, complete, workbooks_asked, effective settings now, relevant made_from facts and
made_times status without times. Current settings do not reconstruct past settings. Use the applicable
reporting/inventory.staleness table limit with the checked inputs. A pending workbook alone cannot
disqualify a CSV. Show uncertain evidence as uncertain. Include endpoints where nothing was retained.
Never infer eligibility from the count's comparison span. Preserve each column guide where available.

A7.2's file row equality misses truncation. Independently derive the writer's expected keys, including
unscored hit-rate rows and every applicable event. Reconcile source keys both ways before filtering,
then retained keys both ways. Check duplicates, wrong endpoint/game, repeated file facts, structural
rank bounds against the original population, ties and gaps allowed. Never rerank. Map all three sets
of physical headings by name, including hit_rates.columns(), reject duplicates, and reconcile every
column, foreign_lists_ignored validation only. A missing variant row need not mean an absent file.
Keep all statistical values, tested flags, separate sort ranks and tags. Give tall access to rankings
with the full sort key as well as measure values, without multiplying measures when counting tests.

Specify outcomes. I favour excluding a demonstrably stale, missing or malformed report with reasons
while preserving independently valid science and other reports. Stop on incompatible new definitions
or mapping failures rather than silently losing columns, and always stop on science or required CALC
failure. Make the boundary explicit for owner agreement. With load journaling OFF, validate a file
before inserting or discard the whole working build on insertion failure. Do not rely on rollback.

### B3. Finish the loader contract (A 7, B 4)

Retain coverage 6 verbatim by reference, including latest local job, discovery, backup-only and
report-only exceptions. report_inputs.load_game discards discovery refusals and skips FlagFault.
Independently reconcile the roster first. Invalid retirement evidence fails. Omit valid retirements
from both games, no software and unsupported variants. Preserve original report populations and ranks.
Check the prevailing block directly. Mixed BOTH outcomes need per-game reasons and a nonzero overall
exit on failure, leaving the good game's new file usable.

Keep F from the forecast header and check it independently. Extend v_target_coverage to include
not-yet-due and contradictions. Today the join deletes pre-F draws and CASE can call a scored pending
draw scored, or hide a score on NO_FORECAST. A failed build leaves diagnostics in its report.
Require zero number/ticket/score children on NO_FORECAST, full children on FORECAST, no scoring
at N+1, exactly two results per scoring and game-appropriate match fields and divisions. Check draw
roles, positions, counts and ranges. Compare D8 by equivalent sorted mains, preserving recorded order.
readout.py takes WORST from the back in REVERSE order. Check stored ties without breaking them again.
Keep the reviewed MethodHistory figures and all three variances physically stored per scoring/barrel.
Check means with the producer's conversion and identify the variance of the total as such.

### B4. Bring the DMD to design standard (A 4.1-6 and field report)

**The Mermaid text does not yet meet R-052-DMD.** The split and legend are useful. Show keys for all
entities including standalone and OV-1 tables, ordered PK/FK and relevant alternate groups, and both
ends of each join explicitly. Include tkn_number as FK. evt_same_test_as_mea_id is NOT NULL, so the
event requires one measure. A retained ranking header can have zero included rows if all were omitted.
Separate SQL constraints from loader cardinalities, including exactly six log entries. Add the supplied
view dependency diagram and logical keys, including sort where applicable. No rendering claim.

make_field_report.py loses multiple references on one field. ovg_ovs_id also joins ov1_lambda.ovd_ovs_id.
Group FKs by id and sequence and show each unique key in order. A lone U is insufficient. SQLite view
metadata marks vtc_state nullable even though CASE always supplies text. Give logical type, nullability,
units, domains, defaults, examples and meanings rather than relying on metadata. Prefix v_draw_wide's
first two columns consistently. Supply design-time mappings and view contracts now, grouped repeated
fields plus an exact heading list are fine. The remaining SQL implementation can wait. Include sources,
grain, zero/NULL/dash and infinity semantics, denominators, population, direction, tie and benefit rules.
A dictionary coverage test alone cannot prove the meanings. Fix the field report's section pointer to 4.4.

### B5. One opening contract and a safe way to ask a question (A 7.4, B 4, 7-9)

B omits A's reporting fingerprint. Keep five comparisons including reporting even without CSVs.
Store the facility identity actually compared, definition and loader versions, SQLite version, stamp
and release context where available. Distinguish the last software release from DB's separately installed
one. Keep source keys and digests. A changed inventory does not prove why it changed. A copy or an
installer-only edit need not change any marker. Use the four agreed words per marker. Busy or missing
evidence cannot certify a match. No claim about owner edits or the integrity of the database now.

Restore R2's explicitly read-only route for owner-inspected AI SQL, alongside normal writable SQL.
Open existing inputs without accidental creation. Name the database explicitly. Listing by game and
running a personal Python script are separate cases. Keep the facility mark and build row for identifying
a file, not for claiming it is unchanged. A8 and B7 must acknowledge that user SQL can alter supplied
rows. No authorisation register or policing of personal research. A study needs fresh or verified data.

### B6. Protect the owner's work without a second database (A 8, B 3-5, 9, 12)

A tree backup walks ordinary files. It cannot promise a coherent live SQLite snapshot during a write.
Sessions have no tree lock. Keep E4, explain single-user timing including scheduled jobs, close writers
during tree backups and use SQLite's own consistent ALL copy for important work. Preserve automatic
backup inclusion. Test restore of a closed file and a large ZIP. Do not add an engine change.

MINE needs the supplied object names for THAT build. Derive from its versioned definitions or retain
those names with the existing dictionary. Exclude SQLite internals such as sqlite_stat1 after optimize
and sqlite_sequence. Include user triggers. Quote identifiers, handle NULL, empty strings and blobs.
Restore in one transaction with FK enforcement and appropriate ordering or deferred checks. A name
collision, changed schema or now-retired referenced variant must leave no partial import. Explain that
a carried result is historical and a view can read new data. State limits and offer ALL for unsupported
objects. The sample's simple quote() loop and current SUPPLIED set cannot establish general fidelity.
CSV is an interchange export. Define NULL versus empty string and multi-statement output behaviour.

For memory save-back require single access throughout, explicit save, successful SQL and committed
changes first. Never save on error. Reconcile A's save-to-new option with B's syntax. Keep disk mode.
Test changed values, FK behaviour, triggers and saved research after reopen, beyond row counts.

### B7. Close ownership and collision gaps (B 3, 7, 10-11)

A personally obtained sqlite3.exe in system conflicts with shipping, verifying and tracking that entire
folder. Prefer an optional owner copy directly in DB, ignored and outside the supplied list. Avoid an
unrelated PATH executable by default. Retain the portable shell delivery option for later decision.
Only its interactive RAM route was tabled. Keep the startup file. E3 changes the position's supplied
shell recommendation and deserves its own explicit choice.

Use one supplied set for release, checks and approval. Protect unowned files even under managed paths.
Reject unsafe relative names, redirects and Windows case collisions. Missing or broken prior DB record
with overlapping files cannot silently confer ownership. Explain recovery. Collision checks include
working, final, report and export files. A fixed DB_POWERBALL_FAILED.txt conflicts with repeated failures
and the no-overwrite rule. Use fresh failure reports. Reserve new names without clobbering, including
same-millisecond builds, and remove only this attempt's scratch files. Never use DB_* as ownership.

### B8. Define compatibility after software copy (B 6-9)

Two individually matching records cannot establish that the DB loader fits a copied reporting API.
Keep E5 if the loader checks the required input formats, reviewed callable contract and compatible
reporting version before loading, with a clear remedy. Test mixed releases and older restores.
An older installer also knows nothing of DB. An empty target populated by a software copy may have
no DB tools at all. Say how to obtain them. Do not block owner access to old databases.

## 2. Reviewer side of the shared software assessment (14 December rule)

**Recommend route B/P3 subject to B7-B8 and owner ratification.** A couples DB changes to report
currency. C changes engine boundaries and raises record migration issues. B keeps DB and its commands
outside src and root launcher lists. code_identity.infrastructure_files excludes flags via
method_flags.PASSED_OVER_NAMES. No method, engine, updater or reporting fingerprint should move solely
for B. INFRA approval and installer/release identities will change. Root approval can change with
the manual without changing launchers. No unconditional promise of zero work. The normal follow-up
job still deals with anything owed. A DB-only change should create no new science or report debt.

Concrete checks against today's code and required stage 4 evidence:

1. layout.PARTS includes installer. installed_record.PARTS is a different exact four including launchers.
   Keep the latter. The form and reader survive. B7's "or content" is wrong literally. receiver writes
   a new release identity even if science is identical. Retain check_older and old backup readability.
2. layout.part_files and approval_fingerprints, release_tools.members_and_document and release_check.check_parts
   have explicit lists or maps. Extend every one, including the separate file loop and recomputed hashes.
   method_flags.installable_state compares supplied keys. dev_tools passes those keys. Prove the old flag
   fails until INFRA approval, a changed SQL fails verification, and personal files never enter a release.
   deploy/tree_parts.infrastructure_paths hardcodes four groups. Audit callers and the file_form walk.
   Adding .sql alone does not select DB files. Select managed assets plus named BATs and guide only.
3. planner's infrastructure list and removals do not establish DB ownership. Include DB-only deltas in
   Plan.anything, display and application. receiver compares the repeated plan under lock. Include the
   DB record and file plan in that comparison, meaningful backup decision and post-copy verification.
   Verify before writing the record. Test --show, fresh pause/resume, established, repeat, older, repair,
   removal, collision, changed plan, failed backup and partial install recovery. Keep a paused target free
   of DB until stage two. Prove personal bytes unchanged. No blanket directory replacement.
4. copying stages the whole archive even for limited copies. copy_software replaces src and named roots.
   copy_data does not refresh DB. Test software, data and both with pre-DB and DB backups. Measure staging
   space. backup.files_to_back_up excludes root .venv, the lock and cache folders. See B6.
5. E_68 is a good launching precedent. tree_lock.enter_tree reads settings and checks folders. It does
   not itself verify the interpreter. The BAT selects it. Say where any explicit Python check occurs.
   Verify tree lock release, installed checks in QA/PROD, no DEV record requirement and independent
   failure exit. Test BOTH. Compare all four fingerprint categories before/after and C7 byte equality
   with absent, empty and arbitrary DB contents. Exercise unchanged inputs with nothing owed.

## 3. Choices for the owner

All names provisional. These recommendations include the corrections above.

| A | Recommendation and reason |
|---|---|
| D1 | Yes to stable text identity. Keep fingerprint for version. Measure repeated key cost. |
| D2 | Yes to wide per track and method plus tall views. Retain every sort separately. |
| D3 | Yes to ordered rows plus a complete one-line draw view. No second stored copy. |
| D4 | Yes as a proposal. Prefix all view fields and check transformed names case-insensitively. |
| D5 | Yes for exact producers. Keep p/q authoritative. Never manufacture exactness from CSV floats. |
| D6 | Yes to the exact filename stamp inside. Tree, PC and game give context. Draw alone orders science. |
| D7 | Settled. One file per build of a game, research inside. Never replace on build. |
| D8 | Yes to a checked common copy. Give the sorted scoring projection so no recorded meaning is lost. |
| D9 | Yes to a queryable dictionary. Generate structure and maintain meanings once. No second manual schema. |

| B | Recommendation and reason |
|---|---|
| E1 | B with its own record. Limits coupling. |
| E2 | Existing INFRA approval. No extra approval word needed. |
| E3 | Accept optional portable shell initially if owner agrees. Keep supplied SQL runner and startup file. |
| E4 | Include DB in tree backups with B6 qualifications. Measure size and elapsed cost. |
| E5 | Leave DB software alone on copy subject to B8. |
| E6 | Explicit filename. No automatic newest selection. Support renamed files. |
| E7 | Yes to scratch i5 timing. Include the example itself, both games and a no-tree helper mode. |
| E8 | Yes in principle with explicit owner ratification. No implied permission for personal data or scripts. |
| E9 | Accept as working names with B7 changes. Keep one working directory and optional archived folder. |

Entry 1384 accepted. Check before every supplied RAM clone including Python helper and trial, using
installed physical RAM on that PC. For example GetPhysicallyInstalledSystemMemory via ctypes returns
KiB. Convert to bytes and compare 4 * file_bytes > 3 * RAM_bytes. Equality passes. If unknown or too
large decline RAM only, show the reason and disk option. Test below, equal, above and API failure.
A live WAL can make the main file alone an underestimate. Prefer a closed, settled source for trials.
This check cannot cap peak process memory. Measure peak on both PCs including the save path, query
times and cold load. If refused report it, do not bypass. Keep interactive shell RAM tabled for later.

## 4. Owner's starter, in A9 order

1. Separate games as decided. No pooling.
2. Draw is the scientific key. A draw need not lead every physical index.
3. One parent through N+1 so predictions never require dummy results.
4. Stored non-null Boolean set at import as decided. Validate actual continuity against N.
5. Expose numbers together by view. Avoid two stored versions drifting.
6. Authoritative ordered child rows by role and position preserve label research.
7. Text identity plus fingerprint distinguishes a name from a version.
8. Both descriptions and declaration metadata aid discovery.
9. Forecast parent by draw and variant. Ticket picks add type, barrel and position. A prediction
   exists before ticket_result. Give a ticket projection keyed by draw, variant and type if useful.
10. Distinguish pending, NO_FORECAST with reason and missing. They answer different questions.
11. Outer joins give NULL on the absent side. Test a non-null key to recognise absence.
12. Demonstrate inner/outer totals but validate missing and unexpected keys individually.
13. Abort and explain a mandatory hole with remedy. Keep optional history gaps queryable.
14. Disk primary, memory and explicit return in one process. Test persisted research on reopen.
15. Project five years per game using measured sizes, growth in variants and retained whole copies.
    Include backup growth. Source CSV bytes alone cannot predict RAM.

## 5. Other findings and evidence limits

- N1. A4.3 mixes normal form with convenience. Identity and family/name are candidate keys.
  Frozen place is an alternate key component, not determined by score alone. Z need not follow
  from logs for approximate measures. hit_scored repeats across events and role determines barrel.
  Document those dependencies and consistency checks. No need to split every useful repeated fact.
- N2. Claude's model demonstration shows sample shapes. Its refusal loop catches any sqlite3.Error.
  Check expected causes in stage 4. Some checks print only. Prefix checking covers tables only.
  The 616-field and 38-part exercises do not prove real mappings or timings. Cite reproducible
  evidence for A3's transformed-name claim or defer it. The Git example covers a subset of names.
  One-file examples support the basic choice. They establish no guarantee for arbitrary exports.
  Keep the declined arrangement as historical evidence only.
- N3. Entry 1378 is the earlier PROD state. The owner subsequently supplied a post-ALL 3900X PROD
  count in chat, 452/452 Powerball and 240/240 Oz endpoints with all three nonempty. Update A10
  and the log with the sequence. Presence only. Keep sparse history as a test, never assume ALL.
- N4. Retain worked examples for missing history, common draws, unique picks, a historical ranking,
  leaders versus a complementary group, and selection through D before reading later performance.
  Label exploration suggestive. Keep Mode H out. No automatic study or approval process.

## 6. Plain differences for the revision

- Owner decisions stand, including new timestamped files, research inside, the RAM check and shell deferral.
- Correct the supplementary wording and missing coverage, diagram and field mappings. No new science.
- Recommend D8's single checked representation and D6's stamp. Make E3's delivery change explicit.
- Add a read-only query option, clarify how MINE travels and when tree ZIPs are reliable.
- Route B remains preferred. Specify ownership, compatibility and verification without a new engine part.
- Correct the historical PROD statement. Carry both papers and one reconciled differences list back for review.

Reference notes for B6, B2 and the RAM check
- https://sqlite.org/howtocorrupt.html (backup during a transaction)
- https://www.sqlite.org/pragma.html#pragma_journal_mode
- https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-getphysicallyinstalledsystemmemory

END.
