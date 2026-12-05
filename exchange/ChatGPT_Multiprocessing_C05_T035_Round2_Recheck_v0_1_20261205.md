# C05 T035 r2 - final focused static recheck

5 December 2026. Commit eee835a957d1f131e813c682f2d2094dd136c77d, entry697.
Read correction note and actual task/gate changes from r1.
Verified gate blob c2b95ef36d276267aa9ae2a2f16cc7010c4d2921
matches task step1. No production change.

VERDICT: FINAL PASS of T035 task and gate, under RAT150/151.
R01 closed in substance. Ready for separate owner's GO to
run T035 r2; not a PASS of the unexecuted qualification.

inventory_unlike builds expected inventory from the checked
records, actual science identity and settings, compares
made_from fields, lists, results and text_sorts. All three
report_state call sites use it. Seed substitutes only the
checked old reporting identity and old DEV location; after
rebuild and after ALL the actual current fingerprint and
scratch location are required. Both post-run gates require
reported_to equal latest scored draw. Mismatch is a refusal,
or AFTER ALL: FAULTS, not PASS. Existing expected names,
coverage, pending/status, ZIP integrity, byte comparisons
and manifests remain. The author reports five planted
post-ALL stale cases and a missing inventory list after
rebuild refused; restoration passed. Static review only.

Small nonblocking precision qualification: the per-key
made_from comparison uses dict.get, so a missing key whose
expected value is None is treated as equivalent to explicit
None (e.g. cutoff). This is semantic equivalence, not exact
key-set/type validation of every JSON value. It does not
permit a stale non-null cutoff, changed digest, roster or
fingerprint to pass. No further correction round required.

Thermal caveat recorded in task. Given earlier unexpected
power-offs, owner should monitor sustained load, not assume
four processes means only four busy cores or safe unattended
operation. Prefer an orderly owner-requested stop if safe;
closing the runner window is not proof the child job and
workers have exited. If abrupt stop or power-off, keep
scratch evidence, verify processes gone before any further
action, no automatic restart or lock removal. This does
not authorise runner to terminate processes. No PC action
by reviewer.

All prior T035 findings closed, T036 qualified scope retained.
No extra real rebuild. RAT150 limits conclusion to compared
scientific contents at four workers, not real-data 1/2
equivalence or controlled speedup. Await actual T035 evidence
then T036 review and owner's separate GO; no install/rebuild
of live trees yet. PASS not GO.

END.
