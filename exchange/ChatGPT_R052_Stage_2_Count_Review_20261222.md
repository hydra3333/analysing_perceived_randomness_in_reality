# R-052 stage 2 | Ranking CSV count review

22 December 2026 | ChatGPT independent reviewer | CONDITIONAL PASS

Static review at 94c50bbd, entries 1371-1374. Read exchange/CLAUDE_WEB_TOOLS/r052/
count_ranking_csvs.py, test_count_ranking_csvs.py and the saved Linux output against
a_p_r_i_r_DEV/src. No execution, independent hash check, native Windows test or operational
data access claimed. RAT-192 stands, including storage of choice 6 figures and variances.
Please correct C1-C3 before requesting the owner's DEV run GO. No broader access is needed.

## C1. Blocking (B, C). The inventory does not establish which CSVs should exist

Lines 148-160 and 175-186. A first target is not necessarily a scored draw. The real endpoint
set comes from score_contents (reporting/track_table.py:210-213 and report_job.py:258-264).
A draw with only NO_FORECASTs is one counterexample. Even a scored endpoint may never have
been requested, or CSV may be switched off (report_job.py:182-199,314-357). DRAW can add a held
draw without advancing reported_to. With a first DRAW request, held can be nonempty while
reported_to is null. Recovery can set complete without an explicit ALL (364-405).

Keep the useful arithmetic as an estimate if wanted. Change "due" throughout, including the
header and tests, to "comparison span only: earliest first target through reported_to".
Say "no file in span" and "outside span". Print unavailable if either endpoint is absent or
the interval is reversed. Print the inventory's complete flag as such. Display held and pending
independently. State "Actual scored endpoints, CSV settings, currency and validity not checked."
A missing file is an observation, not an instruction to run ALL.

## C2. Blocking (A, D, E). Distinguish absence from failed access

Lines 65, 85, 170, 209 and 212. lexists is a yes/no probe. Failure to inspect a path can
look like absence, bypassing the lock refusal or returning an empty folder before os.walk
can call stop. is_dir can give a misleading reason. Use lstat with only FileNotFoundError
meaning absent. Refuse on other lock lookup errors (2), fail the affected game on unreadable
input (1). Existing os.walk onerror handling is useful once walking starts.

Read only an ordinary inventory, as reporting/inventory.py:147-165 already requires. read_bytes
alone follows a redirected inventory and a broken link can look missing. Refuse redirected
paths in the inputs being traversed, including Windows junctions, rather than following them
or silently skipping a subtree. Use non-following metadata for ordinary files. The project
expects ordinary local directories. No general-purpose filesystem scanner needed.

One lock check before reading is proportionate for this owner-run estimate on idle DEV.
Do not acquire a lock or start another tree command during the count. Discard and repeat if
there was overlap. A second check cannot prove no overlap. State this when giving instructions.

## C3. Blocking (E). Protect counts from malformed inputs with small local checks

- Lines 91-101. Check held, pending and methods are lists before conversion, and validate
  original elements before sets. For example held = {} silently becomes empty. A valid
  integer and an equal float can collapse in a set. Keep nullable reported_to. Check only
  the fields used. No full inventory validator. Do not echo arbitrary format contents.
- Line 180. A damaged but integer reported_to can allocate an enormous set before a game
  can fail. Either avoid materialising the span or reject an implausibly large span before
  allocation with a clear diagnostic. No need to estimate eligibility more precisely.
- Lines 40, 117-125. d01150/rank_POWERBALL_d01150.csv and
  d001150/rank_POWERBALL_d001150.csv both map to the same key. The last size wins silently.
  Require the exact producer spelling using the draw formatted as 05d, including ASCII digits.
  Treat noncanonical names as strays and never overwrite a duplicate draw/kind silently.
  On Windows a case-only deviation should be reported as noncanonical if not recognised.

## C4. Non-blocking (A, F). Evidence and portability

For ordinary project paths the count source imports only standard library modules, reads file
contents only at the inventory paths and contains no write to disk. Keep isolated mode and
bytecode suppression. Adding -S to the count invocation is a simple way to omit site startup
hooks too. Do not apply -S to the integration test that needs installed packages. Neither
the count nor its tests establish a host-wide guarantee about Python startup or OS activity.
No Windows-specific path separator defect apparent. Native Windows testing is optional here.

The committed output records 11 passing tests on Linux 3.13.18. Useful baseline, including
name compatibility and the real inventory reader accepting the fixture. The reader does not
check the nested method shape exhaustively. Test 83 actually encodes the unsupported "due"
claim. The missing-kind test checks a repeated string once, without tying it to the methods
heading. The no-argument helper defaults to the toy root, so zero arguments are never exercised.

The audit hook (138-154) filters opens by a root substring and collapses paths to basenames.
One inventory opened twice would satisfy the name assertion. It accepts r+ and mode None.
The comparison checks ordinary file paths, mtimes and content digests before and after.
It cannot establish no transient writes or outside-tree opens. Assert the two exact paths
and read-only mode and successful return. Narrow the evidence claim to what was observed.

Please add focused invented cases covering C1 (DRAW with null reported_to), C2 (mock denied
lock/folder lookup and inventory link), C3 (bad containers, excessive interval, alias name)
and a known size large enough to distinguish the formatted totals. Preserve the evidence
rule for any executed checks. No real-tree test or full project suite requested.

## C5. Non-blocking (G). Sufficiency for design

Aggregate sizes per kind suffice. Skip per-draw sizes. If adding one figure, report how many
inventory-held endpoints have all three nonempty CSVs. Current intersection counts zero-byte
files and files outside held. Label this physical presence only. With no inventory say unknown.
For the 12-run abbreviation say explicitly when the list is partial. State that list sizes
include excluded variants and the OV-1 folder total includes any extra files. These are source
volumes, not usable row counts, final database sizes or RAM requirements.

No new reader, settings access, data access, template change or shared code required.
Next is a focused recheck, then the owner's separate GO if passed. No count authorised.

END.
