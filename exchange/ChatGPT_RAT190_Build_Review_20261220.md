# RAT-190 build review | 20 December 2026

**CONDITIONAL PASS overall. F1 in study_e68.py passes. Hold the
transition and deletion pending correction of the external checker.**
Independent source and evidence review of a285e42e through 5737354e,
entries 1319-1320. No execution, live data access or operational authority.

## R190B-C01 | Same-range CSV must be equal in full

compare_e68_transition.py, compare_game, lines 95-140. The loop proves
that the scored lines it encounters occur in the reference and that
one NEXT law matches. Section 6 requires the disputed same-range CSV
byte for byte. The code never compares those complete files or checks
the kept CSV against the digest in its TXT.

Counterexample by inspection. Start with the passing demonstration.
Swap two scored rows in a moved CSV, leaving both TXTs alone. Each row
still finds its match by draw. Counts, NEXT and the TXT comparison
all pass. Alternatively remove a scored row, or fill an empty factor
on NEXT. The latter is outside the 17 law columns. The study itself
would refuse a different CSV. The transition tool could print PASS.

For equal last draws require direct equality of both CSV byte strings
including the header and terminal CRLF. Keep the strict TXT comparison.
Check each CSV against its own TXT digest to catch damage to the pair.
For an older prefix verify ordered consecutive rows through the named
last draw, then exactly one final NEXT at last + 1 with the expected
column count. Retain law-only comparison when that target is now scored.

## R190B-C02 | Require the disputed inputs and distinguish unresolved pairs

Lines 87-96, 131-160. Two empty glob results compare equal even for a
mistyped or nonexistent moved folder. With fresh outputs and DONE log
entries the checker can print PASS having compared zero pairs. An older
disputed pair can also pass against a later reference without its TXT
ever being compared. Section 4's prefix check is useful. It cannot
resolve a disputed pair under sections 3 and 6 by itself.

Require an existing moved folder and at least one complete moved pair
overall when this checker is invoked. A tree with no dispute needs no
checker. One game alone may have a moved pair. Require both new pairs.
Reconcile the displayed names against the pre-move inventory and log.
Require every identified disputed game and draw to have a same-range
reference and successful full comparison. A small explicit expected
list, or a mandatory documented inventory check plus a distinct
PREFIX ONLY / UNRESOLVED result, will do. Never turn a prefix-only match
into authority to discard a disputed TXT. Keep unresolved pairs.
Missing or malformed input should end DIFFERENT with a reason, not a
traceback. The existing DONE check cannot establish inventory coverage.

## R190B-C03 | Tighten one README statement

The paragraph headed "The same draw range from another version" says
a copy for the same last draw produces differences only in the two TXT
values. That is not guaranteed. Say a copy *may* produce that outcome.
If it changes the E_68 CSV, the existing refusal stands. State one or
both values explicitly. This is wording only.

## Evidence and disposition

The ratified document contains v0.4 unchanged below the status block.
The two amendment references reflect the accepted addition. The
installed study's byte substitution, old SHA and positive decimal
validation, same-name ordinary CSV prerequisite, untouched continuity
check before success, logging and mixed-game behaviour agree with F1.
No change to the scientific calculation indicated.

I reviewed the 12 added tests including the five fault substitutions,
the author's 202-test output (0 skipped), and the demonstration script
and output. Both programs first wrote their own pairs. On NO_CHANGE
the old program refused both and the new left both untouched, with
identical scientific CSVs across builds. The transition negative test
alters a TXT summary only. It cannot expose C01 or C02.

Extend that invented demonstration with a reordered or missing scored
line, a changed non-law NEXT field, empty/wrong moved folder, a missing
expected pair and a disputed older pair with no same-range reference.
Include a valid one-game moved inventory and keep the current positive
and damaged-TXT controls. Show the results and nonzero failures. No
new installed mechanism, full suite or BAT task requested. Return the
checker, README and evidence for focused recheck before rollout.
