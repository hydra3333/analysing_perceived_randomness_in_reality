# Independent review - phase C owner steps r0

9 December 2026. CONDITIONAL PROCEDURE PASS.
Reviewed main 131a900d2fd7a4b9f2ee3af60b5dd3a82516938e:
exchange/Claude_PHASE_C_Owner_Steps_r0_20261209.md
blob 6caa9d2829868c251d5f543c1b153d393d825dd4;
exchange/CLAUDE_WEB_TOOLS/phaseC/phase_c_check.py
blob 996946fc268a8281debb9a751e19d21e5b9ba9c4.
Reviewed actual pinned 14bfffff updater, reader, launcher and
command dispatch. Static review, no site or PC execution.
Author's simulated trial noted. No PC GO.

Approach ACCEPTED: owner only, two sequential actual standalone
updater runs, read-only third check, preserved evidence, no
research, no site bypass, no retry, correct phase order and
Python3.15.2 retention. The updater's split_windows begins one
day before anchor, ends today; update_game filters at anchor,
so expected May27/May25 search starts and one matching overlap
are correct for this planned date. Expected FIRST FILL/CATCH-UP
and summary messages checked against code. Identical masters at
same horizon, distinct ledgers; PROD common draw records exact.
No new production code, no extra real fetches, no full suite.

C-B01 - Preflight exact initial state and command identity.
P3 pairs prints truncated master hash and no ledger hash. C3
detects altered test ledger or cut only after actual fetches.
Before either real run, use four Get-FileHash/certutil checks
(or one short read-only helper preflight) against T047 step59
full master AND test ledger hashes for both games, as in
988f28c1 and H-2 v50 6AF.3. Any difference STOP for review.
Pin T047 gate and helper via git rev-parse HEAD:path with
expected exact blobs from T047 r2; also confirm latest DEV
living commit 14bfffff (if changed STOP, not presume defective).
P1 pull can write Git/DEV if unexpected changes arrive: qualify
"nothing written" as no test writes to real trees, except
authorised git pull. Confirm pull success before any test.
Keep simple: existing gate checks/commands, no new framework.

C-B02 - Complete structural coverage in C3.
accepted_last_line explicitly checks first/last/count and hash,
not internal consecutive numbers or game header. lines_by_draw
uses dictionary that can overwrite duplicate IDs and common
intersection can be contiguous while a file has a missing
prefix/suffix or duplicates. Existing research.reader.
check_results_bytes(master, game, where) checks correct header,
ASCII and every successive ID from game's first; call for each
of three masters before constructing dictionaries. For actual
new canonical files ensure CRLF (e.g. require all lines end
CRLF or use exact split with validation). For PROD use existing
reader accepted format; no new requirement on old bytes beyond
agreed common-record equality. Then common extent from game's
first to min(last) automatically follows. No need to duplicate
updater's per-number validator: actual updater validates on
readback and full console verifies both successful executions.
No claim this checker is independent full scientific audit.

C-C01 - small ledger evidence refinements.
Check INIT added_first/added_last, backup fields empty; UPDATE
added_count == max(catch_draws)-cut.last_draw and expected
note (1 overlapping draws matched; 0 date warnings for clean
pass). Verify grab SHA against ledger in both branches, not
merely existence, as backup already checked; for first fill
grab should equal master (same bytes written by first_fill),
and match console SHA where printed. These are direct checks
of the stated ledger/provenance evidence, not a general audit.
No need for a new tool-version registry or arbitrary path
hardening; fixed owner-operated known trees and trusted
software. Record expected warning counts explicitly for both
C1 and C2; if nonzero pause for both AIs, retain successful
game, do not proceed to qualification or rerun. C3 may be
read-only evidence only after agreed review. Distinguish that
pause from generic STOP wording.

C-C02 - date/horizon and owner-readable procedure.
The 10/5 and 1/1 counts and 1594/1712 expectations are for
planned Dec9, not permanent. Specify run C1/C2 same stable
non-draw calendar day (today's planned date 9 Dec); if later,
refresh expected search counts/horizon and confirm cut still
behind usual window before GO. No artificial change to PC
date. If horizons differ despite that plan, STOP for review;
use plan's common-record comparison if owner agrees separate
case, not automatic byte-SAME or rerun. PROD different horizon
already treated correctly. Do not claim independent knowledge
of latest official draw beyond approved owner evidence and
updater coverage. P0 no project jobs during whole C, not only
at start; no new start elsewhere before C3. Add simple explicit
EXIT checks after preflight Python commands or require PASS
and immediate exit0; check the exact script hash not only
path's last log commit. Retain all console including warnings
and final lock lines. Owner always may stop/shut down PC.
No obligatory Ctrl+C; never prevent emergency shutdown.

All changes are to owner sheet/read-only evidence helper, not
production code. One focused r1 review; no broad repeat trial.
A small invented/author fixture test of duplicate/gap/header
and added_count/grab mismatch if code changed, sufficient.
No need to rerun T046/T047 or official site. No new science GO.
C then B (three sheets in one review), D lean mandatory through
installs, E joint, research/Python3.15.3 only after E per
877/878. Contingency R-037 not activated. ZIP parked.
END.
