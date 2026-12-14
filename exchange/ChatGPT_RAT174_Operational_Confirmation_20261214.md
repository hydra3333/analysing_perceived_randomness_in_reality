# RAT-174 operational confirmation - PASS

14 December 2026. Recorded evidence entry1138 (af965ef), owner
acceptance1139, code review1562d5af. Reviewed actual comparator
blob28e8e3df60529b8c99b916ce63cd94fa918fc1af again.

All reported counts reconcile exactly. Three establishment files,
12 headers, 1559 forecast lines and 1553 score lines sum to3127
findings; none missing/unexpected. PB1099/1096, OZ460/457 as
predicted. All four signatures match the review's expectations.
No scientific field differences beyond configuration fingerprint
and its digest references. Both OV1 series unchanged, same engine
1aa985112c27, same accepted results version9. Other methods untouched.
Actual full comparison output classified by Claude; reviewer has
read the recorded evidence, not independently accessed the native
comparison log or the two DEV backup ZIPs.

Claude's observation confirmed from actual differences():
    return not_allowed, used if not not_allowed else []
compare_list() updates findings.allowed from returned used.
Thus TIME and other allowed differences on lines with a remaining
disallowed difference are not counted. This explains "none";
does not hide scientific differences. No comparator change needed.

Measured worker-summed E033 calculation PB1414->351s (4.03x),
OZ492->101s (4.87x), combined1906->452s (4.22x).
Separate from overall job/report regeneration. Owner's conditions
met; concur RAT174 operational acceptance already recorded1139.
Performance reminder answered. No route1 optimisation warranted.

Owner1139 deferred release. Eleven accepted variants awaiting
release: E011 two, E033 three, E037 six. No new GO. Complete
remaining small boundary/refusal tests at consolidated acceptance
(E033 multi-number exact agreement now covered by RAT174).
Update manual and reflag INFRA root approval when preparing
eventual release. Continue research on separate owner authority.

END.
