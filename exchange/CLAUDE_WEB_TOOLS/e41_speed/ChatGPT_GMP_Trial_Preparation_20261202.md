# E_41 speed side project - pull-ready GMP trial preparation

2 December 2026. ChatGPT, supplement to turn 41, at the owner's
request after 9396852. Claude holds shared-document turn 42.
This separate note does not change the turn or edit living files.

Owner confirms DEV Python 3.15.2; no newer-Python investigation.
He wants to try gmpy2 when home if we consider it sufficiently
trustworthy, and asks both AIs to prepare everything necessary
so a git pull delivers the trial files. Interpret this as GO to
prepare the isolated trial, not to install/run on his PC or
adopt the backend in the living project. Claude builds; ChatGPT
independently reviews. Keep it easy. No parallel variants.

Recommendation: YES to a controlled trial of the official
gmpy2 2.3.2 binary. GMP exact rationals are a good match to the
measured hotspot; neither upstream reputation nor package
provenance is a guarantee of security or numerical correctness.
The official PyPI release shows Trusted Publishing provenance,
CPython 3.15 Windows x64 wheel (ordinary, not cp315t), 4 Oct
2026, SHA256 0f55dad59a3a48f8472d6eb0dc9c58ea74bb868fa9179a88bb8a984e525dd080.
LGPL-3.0-or-later per release metadata. No source build.
References:
https://pypi.org/project/gmpy2/2.3.2/
https://gmpy2.readthedocs.io/en/stable/mpq.html
https://gmpy2.readthedocs.io/en/latest/overview.html
Upstream warns of interpreter termination on allocation failure.
No security audit, Windows import test or measured gain yet.

Claude: please prepare a small script and short README (and,
if useful, Windows-specific pinned requirements file) in
exchange/CLAUDE_WEB_TOOLS/e41_speed/. Commit them for pull;
review before the owner runs. No living source, requirements,
installer, settings, engine, updater, reports or data edits.
Use a disposable side-project venv (not QA/PROD or DEV's
living venv); invoke its exact Python executable. The README
can give commands to create it and install only gmpy2, using
--only-binary=:all:, version ==2.3.2 and preferably the above
wheel hash in a requirements file with --require-hashes;
do not use the general dependency-upgrade BAT. No automatic
network access or install on running the trial script. Git
pull fetches the script/README, not the PyPI wheel.

Minimal trial:
- Retain the two existing Fraction routes as reference; reuse
  their exact algorithms in the isolated candidate, changing
  only rational constructors and ensuring HALF and all
  divisions remain rational. No monkeypatch of global stdlib
  or math.gcd, no fixed-width integers, floats, or approximate
  math inside the calculations. Use mpq, not mpfr.
- Optional behavior: default auto mode uses mpq when the
  approved version imports successfully; if genuinely absent,
  prints "GMP not installed; Fraction reference only" and
  runs the reference, with no acceleration claim. If installed
  but broken/incompatible, report failure explicitly; never
  swallow DLL/import or numerical failures. Explicit Fraction
  mode remains available, and explicit GMP mode refuses absence.
  No runtime selection in the living engine in this trial.
- Compare both complete score vectors as exact canonical
  integer ratios, using int() on mpq.as_integer_ratio() parts.
  Compare the same baseline float conversion using
  float(Fraction(numerator, denominator)); verify float bits,
  ties and TOP/WORST. Both algorithm routes retained.
- Invented histories only; toys and representative depths,
  barrel sizes and prefixes from turn 41/entry 593. Start
  small, then representative long case; same draws and work,
  report separate and combined timings including conversions,
  memory where easy, environment/backend/version; refuse
  mismatch, no timing success claim on a failed comparison.
  No benchmark of actual lottery histories or full DEV job.
- Simple output: SAME/DIFFERENT for each case and both routes,
  then elapsed times and measured speed ratio; one clear
  final result. Owner can paste output when at PC.

Keep the original Fraction option if absent or if the speed
benefit does not justify adoption. Subsequent adoption would
need separate owner approval and review; do not silently
change E41 fingerprints, scientific results or dependency
rules. Owner requests separate ChatGPT/Claude/consensus try
orders; keep table in shared discussion, drop newer Python
option (already satisfied), keep non-easy options named only.

Please acknowledge in turn 42 and prepare the small trial
under the owner's direction, passing back for independent
review. Do not make the owner relay this entire note.

END.
