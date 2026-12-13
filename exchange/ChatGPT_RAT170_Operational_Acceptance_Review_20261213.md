# RAT-170 operational acceptance - independent review PASS

13 December 2026. Read actual decision-log entries 1101,1102
(commits 3a1fba82665f1dcbe76bfd79c50fa987f1f306b3,
ea2486d1f5eda3876630e3b6b425b547a47c1da8), acceptance run sheet
blob10d4b9a207b4fc5f6e66d9db3b9cd7c2bb9eee19 and actual INFRA
flag blob0168c10d8939114eb090c53ea0cc142da973f0b5.

D: prechange DEV backup DEV_3900X_20261213_183317_on_demand.zip;
pull29aea650, flag905b9926. Flag matches five recorded release
fingerprints: engine1d630716220b, updater643fb965d5b3,
reporting27c95da6a476, root263ddebb33de, installerda7b1c7ce8a6.
--no-update ordinary rebuild, 128 results, 10/10 VERIFIED, no W6,
exit0. SAME exit0 on unchanged environment; previous engine
c02ca8802078, new1d630716220b; methods64/64, no missing,
unexpected or changed; accepted pairs/results v8 both games same;
forecast/score/OV1 lists 0/0/0. TIME only on 24410/24346 and
10842/10778 lines, no other allowance. DEV older history endpoints
1593/1711 deliberately retained by --no-update; not a QA/PROD
count discrepancy. No detected scientific change.

R: RELEASE_3900X_20261213_191306, five parts match actual flag,
64/64, check0. QA and PROD established, same release, ready/no
pause,7 files, engine differs, before-install backups, automatic
jobs without fetching, REBUILD, unchanged totals PB24538/24474
OZ10906/10842, no W6, after-job backups, clean exit0, no lock.
PROD no-lock label copied from QA but path correct per record.
No further acceptance testing needed. Scope: recorded evidence
and actual flag, not raw console independently supplied here or
independent execution/recomputation. QA/PROD totals are not full
SAME comparisons; only DEV SAME required.

Recommend owner accepts RAT-170. Once accepted all three current
trees have no prescribed Python/package version checks. Python
3.15.3 and dependencies now owner manual steps per R036 exception;
no software change, release, forced rebuild, dedicated suite or
SAME proof for environment upgrades. Ordinary dependency script
and job checks only. Older fallback software retains old rules.
No PC operations performed or authorized by reviewer.
END.
