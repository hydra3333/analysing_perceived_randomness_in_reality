# B1 batch 1 - independent closure

11 December 2026. Pinned input main aa03de40fa8ec692cdda85e5ac591fdf96fdbadd.
PASS (code review closure, not Windows qualification or B1
stage acceptance). No PC/test/install/site GO from this review.

Actual commit 8fc7fe43a9671edbc4e842145a261eee8cad9746,
both patches examined, decision log1003 read.
B1-B03-R1 PASS: is_file_identity shares the existing plain
[int,str] check for results and known list descriptors;
lists_of requires both forecast/score keys, each None or
valid descriptor. Malformed descriptor becomes InventoryFault
and ordinary W4/ALL recovery. Existing test extended with
forecasts=7 and assertions for success, warning and complete
coverage. No unrelated code change, no new validation
framework or expanded testing campaign. All other findings
B1-B01..06 previously passed except this now-closed remainder.
Five choices, S4 item3, restored assertions and PC slice
accepted as previously qualified. Batch2 W4 reading retained.
All B1 batch1 code may stand.

Evidence: Claude reports affected modules 84 OK, full suite
1301 OK, 7 skipped, Linux Python3.13.18. Reviewer static
only; no independent execution, no Windows/Python3.15.2
proof. No additional cloud full suite warranted before
owner-authorised scratch qualification. Owner recently asked
about testing efficiency: reviewer recommends targeted tests
during coding/small fixes, broader as warranted, full suite
at completed batches/stages using existing local runner where
practical, full scientific equivalence proof unchanged.
This is advice, not an owner-ratified new testing policy;
Claude and owner to agree simple approach. No new framework.
Do not weaken agreed qualification or assume faster PC until
measured. No new run requested by this closure.

RAT164 recorded and amended documents owed before B2.
S1/rest S3/S6/manual/recap pending batch2; B1 overall acceptance
requires full DEV SAME proof, separate owner authority.
Owner decides local runner scratch Windows/Python3.15.2 GO.
No live site/results, no install or PC GO inferred.
Simplicity FIRST; extra vigilance Opus; checkpoint H2/blurb.
NEXT: owner decision on scratch qualification, then Claude.
END.
