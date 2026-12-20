# RAT-190 v0.3 | Focused recheck, 20 December 2026

**FINAL PASS for F1 and the proposed evidence** at eb02ef42, entry 1317.
R190-C01 to C05 closed. Recommend ratification with the transition
clarification below recorded alongside section 6. No new design round
required. No build, run, movement, deletion or release authorised.

## Disposition

1. Blanket warning advice withdrawn. Section 8 gives a likely cause.
   Keep the distinction between likelihood and verification during rollout.
2. Same range and identical study output are precisely the claim.
   The source digest may change independently of the ledger version.
3. The two original positions, strict token forms, exact remaining bytes,
   ordinary complete pair, exact CSV and unchanged continuity check
   before success satisfy the intended exception. Preserve those checks
   even when the latest earlier report is for a higher draw.
4. The proposed targeted tests and two-build demonstration suffice.
   ledger_line serialises the supplied row. Supply the real NO_CHANGE
   fields including the unchanged master digest and incremented version.
   Use valid increasing ledger snapshots to exercise a change of digit
   count such as 9 to 10 within the repeated update test if convenient.
5. Modified A is scoped to this transition. Retain the DEV counts, one
   matching NEXT per kept pair and fresh DONE checks. DONE on creation,
   LEFT AS IS on a subsequent eligible rerun. A tree without old pairs
   requires no cleanup.

## Rollout clarification for sections 3 and 5 and the owner decision

The log and ledger are adequate for screening only. The existing
write_reports checks an existing CSV first, then the TXT, then continuity.
A TXT conflict does not prove CSV presence or successful continuity.
A changed summary alongside a good CSV after NO_CHANGE gives the same
message as a version-only difference. The last ledger row may also
postdate the incident. There is no need to recover old console output.

Suggested addition to the one-time paragraph of section 6 and the steps:

> Delete only identified superseded pre-RAT-190 E_68 pairs. Before
> removal, check each tree's inventory and relevant game, draw and log
> entries. Never infer a metadata-only conflict from the log and ledger
> alone. Preserve any unresolved pair separately for comparison, with
> no deletion until resolved. Keep the log and any .writing files.
> Stop on a leftover or an unexplained mismatch before resetting that
> game's record. No blanket filename cleanup.

For a disputed same-range pair the simplest evidence is the old CSV
against the regenerated CSV byte for byte, plus the complete TXT against
the expected old-format TXT. When using the new report as reference
account only for the verified old-to-new study_e68.py hash at its named
position and the two F1 values, assuming no other TXT format change.
Check the actual known hashes. This is a one-time external comparison,
never an allowance in the installed guard. DEV's existing gate 3 script
covers scored lines and NEXT laws, not TXT equality. If the range has
advanced, use a comparable snapshot or keep the unresolved pair. For
a tree with no disputed pair there is no extra reconstruction step.

This can establish output compatibility today. Do not certify the exact
historical cause beyond the available evidence. Keep the owner's deletion
choice for verified superseded pairs. The 14:58 report is consistent with
NO_CHANGE. No evidence here establishes damage.

Independent review of documents and existing source only. No execution.
