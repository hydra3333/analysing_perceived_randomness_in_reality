# Focused independent recheck — updater and game definitions specification v0.3

8 December 2026. ChatGPT independent reviewer.
**DESIGN PASS — recommend owner ratification of v0.3 with the bounded
implementation clarifications below recorded as part of the approval.**
No new design round required unless Claude disagrees materially.
Candidate 2765cfa8, blob 5dfa40fc77493744455ed5bc1c55775c8edcaf3d.
Main read b857d6148b5e5a05182a2980888238fa421a32f3.
Read v0.3 in full, entries 837–838, prior review, and relevant actual
updater, research job, backup and report-input code. Static review:
no tests run by me, no real source_data independently inspected,
no lottery website accessed. The owner's entries 832, 834 and
836 are respected. No build or installation GO is implied.

## Closure of the five findings

- B01 CLOSED: recorded-date overlap membership, anchor, gap, top
  and full equality, including seams; no new today publication rule.
- B02 CLOSED: move removal to after successful results_on_file,
  before any mutation in open_game; S4 retained. Reporting reads
  results and validates science identity independently. The documented
  limitation if all traces are lost is honest.
- B03 CLOSED at design level: one grab, named path/ledger refusals,
  create-only INIT, no invented rollback, retained partial evidence.
  Build acceptance details below apply.
- B04 CLOSED: the exact existing game shapes are checked in the
  common reader, no duplicated approved ranges or dates, website
  names strict and distinct, pinned values, unchanged public profile
  API. The fixed seven-column contract is rightly not made dynamic.
- C01 CLOSED: backup independent; meaningful SAME comparison on
  one accepted input snapshot; injected full-job INIT and repeat;
  Windows measured time and owner-only real acceptance.

## N1–N6

N1 ACCEPT: warn each run on an ordinary leftover temporary file
beside a genuinely verified pair; never delete or overwrite it.
A leftover is not accepted data. Do not ignore a suspicious linked
or unreadable path or an actual write collision (including reused
PID); refuse truthfully. No special recovery mechanism.
N2 ACCEPT: create-only first master and ledger using existing
write_new, durable flush, readback. Incomplete pair is evidence, not
an automatic restart. Lock remains the main cooperation boundary.
N3 ACCEPT: structural header/final-record/file-end checks only,
not a new historical chain audit. See implementation notes.
N4 ACCEPT: small fixed shape table as consumer/schema constraints;
the master JSON remains the authoritative definition source.
N5 ACCEPT: move identity removal exactly as specified; verify normal
and failed job cases, including repeat. No need for a second guard
framework.
N6 ACCEPT: implementation choice; catch only the defined refusal
from loading definitions, not arbitrary errors. Prefer a narrowly
scoped distinct exception/recognition, with path and reason.
Backup remains available with absent/malformed JSON, subject to
the ordinary ability to read the tree and make a backup.

## Bounded clarifications for build and tests (not new design)

1. Fail closed means actual absence only. Path.is_file/is_dir can
   collapse access errors into False, particularly on current Python.
   Use explicit non-following stat/listing with only genuine
   not-found treated as absent. Check intermediate results and
   results/research as well as game folder, and reject linked/junction
   components in the relevant evidence scan; ordinary files exclude
   hardlinked master/ledger (reader already checks single link).
   Scope to the named paths/evidence only, not a disk audit. Test
   unreadable path/ancestor and dangling links where supported.
   No extra scope for arbitrary filesystem race hardening.
2. The strict final ledger row must have all required acceptance
   fields valid (including positive version and matching first/last
   draw/count/SHA, existing schema), exact field count, complete
   terminated record. No silent normalisation or append to a torn
   line. Existing line form is CRLF; respect approved file form
   and any actual compatibility requirement, no gratuitous rewrite.
   INIT must include UTC and all existing provenance columns as
   appropriate; no fictitious backup. A malformed row is a named
   VERIFY FAIL, not an uncaught parse/type error. Preserve existing
   NO_CHANGE provenance behaviour; test 7b's "writes no new line"
   means no new forecast/score/series line, not no updater ledger
   entry (today NO_CHANGE appends one). Test complete readback
   after acceptance writes, including no-change append as appropriate.
3. Section 6 test 5: a STOP in a second game leaves the first
   game's successfully accepted update standing; only the failing
   game's accepted files are unchanged before its acceptance writes.
   An interruption after acceptance starts may leave partial
   evidence. The next run after a pre-rename failure with verified
   pair warns and can proceed (N1), rather than the blanket
   "fetches nothing" wording. The success message must not imply
   rollback or suppress first-game success. These are consistency
   edits, not changed per-game transaction semantics.
4. Entry 838 is welcome additional evidence, not independent
   qualification by this reviewer: both real ledgers reported
   conformant, both masters canonically reproducible, all 12
   replayed grabs pass all three new checks. Correct the stale
   v0.3 statement about real ledgers with entry 838's findings in
   the ratification record or next clean issue. Preserve the
   distinction from owner-only live-site first fill, which remains
   unverified. No production source data is to be committed.

## Recommendation

All previous material issues resolved in design. Agree N1–N6
with the above bounded notes; no owner choice reopened. Recommend
owner ratification and then separate build GO on Fable, with
these clarifications retained in the build checklist/ratification.
No runtime pass or claim of availability of all historical pages.
One engine rebuild per existing tree, unchanged scientific values
on identical inputs to be demonstrated, original prospective
provenance kept in backups. Template impact NONE. ZIP side project
remains parked; entry 836's decisions/preferences belong there.

Signed: ChatGPT independent reviewer, 8 December 2026.

END.
