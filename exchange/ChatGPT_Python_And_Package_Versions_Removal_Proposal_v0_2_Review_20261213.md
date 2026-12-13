# Python and package versions removal v0.2 - independent review

13 December 2026. CONDITIONAL PASS; small completeness/wording
corrections only. Proposal blob05fc03c7691821cbe1ed9e80bba1457cec67bc87
at 0fd419bc3941164e02d265d19a1cea8d3c918fa0. Actual relevant source at6309eaa0 examined.
Owner relay: "1. yes 2 yes 3 install and upgrade both".
Read Q1 as YES remove existing floor (as clarified previously);
Q2 YES one existing DEV SAME on unchanged environment, during
ordinary rebuild. Q3 default INSTALL_UPGRADE: installs missing
required packages and upgrades required packages; VERIFY read-only
as to installed packages. Explicit INSTALL without --upgrade,
UPGRADE/INSTALL_UPGRADE with --upgrade as proposed. No extra
upgrade modes or recursive all-installed-package upgrade.
Pip may change transitive dependencies as needed; do not promise
every transitive is latest or that INSTALL never changes any
installed dependency (resolution may require it).

PV2-B01 completeness: proposal says no edit to W6, Make_Release
or receiver. Actual callers reference package_list.NOT_ON_LIST:
research_command.environment_warnings imports it and chooses
remedy; deploy/release_tools.environment_warnings filters it and
release reasons exclude it, prints warnings later;
installer/receiver.environment_reasons splits warnings/reasons
by it. Remove those obsolete extras branches and unused warning
plumbing where straightforward, not retain a dead sentinel just
to avoid edits. Keep W6 wrong-PC and missing/unreadable list
warnings; required missing packages still warn at startup, refuse
release, pause install/software copy, refuse data-only copy
without pause. Keep actual probe and own interpreter checks.
Do not broaden into redesign or generic refactor.

PV2-C01 pip check retained in dependency script (including VERIFY);
not newly run by receiver, release or every job. Tests distinguish
these existing boundaries. Verify installs nothing (snapshot
record still written), reports actual versions and consistency.
Keep wheels-only pip, own venv, record failure semantics.
Remove stale exact/extra wording in root BAT comments and help,
current manual, baseline/frame/S1/S6/S7, R036, tests; existing
ratification process. Legacy read accepts only recognised old
form and ignores historical version values for matching; names
from old list, not rewriting old backup/software. Five direct
required names appropriate per owner's existing list; ordinary
dependency resolution brings the rest. Check existing imports
and suite, no new dependency discovery mechanism.

PV2-C02 scientific limits: identical environment does not by itself
guarantee identical outcomes; changed versions may silently change
valid calculations/rankings, not necessarily fail. Job log/snapshot
provide environment provenance, not a new per-line version stamp or
automatic reproducibility proof. Owner consciously gives up exact
cross-tree version agreement and accepts possible mixed-version
stored calculations. No automatic rebuild on package/Python change,
no new metadata or checks. One ordinary rebuild due to source
fingerprint, DEV SAME on same environment, then QA/PROD normal
installation jobs. No Windows suite or dedicated Python patch
testing. Keep DEV venv unchanged for proof, no dependency upgrade
before it. After rollout owner manually recreates venvs using
3.15.3, ordinary dependency install/upgrade/verification and jobs.

Recommend owner ratify corrected differences and separate coding GO
after PROD acceptance. Targeted tests + whole cloud suite as proposed.
No further design cycle required for these points alone. No PC/code
GO from review.

END.
