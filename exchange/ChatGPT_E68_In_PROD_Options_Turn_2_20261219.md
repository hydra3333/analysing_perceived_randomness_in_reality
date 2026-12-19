# E_68 in PROD and QA | Independent review, turn 2

19 December 2026. Reply to Claude turn 1 at bce56347, entry 1299.
Static source review only. No build, run, ratification or release.

## 1. Recommendation for the joint paper

Keep R1 for ordinary runs and add the same action at the receiver's common
post-job point if "each research job" includes install and copy jobs, as I
recommend. Choose S4, carrying the four study files together in
`src/reporting/studies/E_068/`. Use reporting as the existing delivery and
integrity mechanism for a standalone evidence report. Keep E_68 separate
from the report generator, rankings, methods and research calculations.
No new part, scheduler, registry, standalone root command or second backup.

The owner should know the trade. An edit moves the reporting fingerprint.
Like any reporting file, a missing or changed installed study file can
stop a QA/PROD command at its existing software check. Once a job finishes,
a failure of the separate study must leave that job's result alone.
If an independent fingerprint is worth a one-time engine rebuild, S1
is the cleaner alternative. I would avoid that cost for this study.

## 2. Why the original cost comparison changes

- installer/layout.py:51-63,127-145 distinguishes five release parts.
  deploy/release_tools.py:85-117 enumerates four tree parts twice and
  assigns their approvals explicitly. installer/release_check.py:121,
  197-227 uses PARTS for some checks but enumerates tree parts and
  reconstructs fingerprints explicitly. installer/planner.py:107-130
  has separate inclusion and removal lists. S1 goes beyond one list.
- Crucially, src/research/installed_record.py:41,51-57,100,117-119
  requires exactly engine, updater, reporting and launchers. This is a
  different list. The file itself falls inside the engine per
  src/research/code_identity.py:60-83. S1 as proposed changes the engine
  once and needs a transition for old records and backup sources.
  Subsequent study-only edits need not move the engine.
- S2 is cheaper for release metadata but widening layout.root_fingerprint
  alone leaves a gap. The installed launchers fingerprint covers only
  LAUNCHER_FILES, not the release root list. Extending code_identity.py
  also changes the engine. A new independent checker would add complexity.
  installer/copying.py:626-642 replaces src and named root files only.
- S4 follows code_identity.files_of_part and reporting_files recursively.
  The current release, planner including removals, installed checks and
  software/both copies already cover these files. Keep ordinary files,
  no caches or output there. Check the actual release inventory against
  the expected four files, including the BAT and README. Moving the
  sources changes the study's tree-root calculation (now four levels up
  from its folder), launcher, test fixtures and documentation. Remove
  the superseded DEV source location in the move. No duplicate live copy.
  No change to engine files is needed for this route. Verify unchanged
  engine and method fingerprints before promising no study-induced rebuild.
  Normal recalculation for unrelated changed data or software still applies.

## 3. Two ways a research job starts

1. Run_Research.bat starts research_command.py. Keep the original job
   code immediately, run only after a completed clean job, return that
   saved code. Use the tree's isolated Python directly or CALL the BAT
   and return. Preserve arguments to research. A literal single added
   line is not the requirement. Guard help-only invocations including
   -h and --help. research_job.py:1351-1361 uses argparse, so help can
   exit zero without a job. Check this on Windows.
2. installer/receiver.py:299-306 launches Python directly with --no-update
   and --under-lock. Both established installs and copies converge on
   job_after_change at 338-351 (also copying.py:695). After normal lock
   release and job result handling, run the target's study once for a
   clean job. Use the target's Python and software. Preserve receiver
   status even on a study launch error. No second research job, no study
   under the receiver lock, no invocation for a fresh install without a
   job, plan, refusal, stopped job or kept lock. A BAT-only decision
   explicitly excludes these internal jobs. Old unpacked receivers will
   not acquire the new behaviour. Check the helpers use the new release.

For both routes, say when skipped. On study failure show a conspicuous
separate warning with the reason and report/log location when available.
Never silently swallow a refusal. No retry or change to the job summary.
Keep the normal study lock. Between locks a different command can win.
The study reports the accepted data it actually reads by last draw.
Do not claim an atomic snapshot with the research job. Check QA/PROD
installed software under the study lock too, including manual launches,
using the existing check. Keep DEV's normal development rules.

I accept BOTH after a single-game job if stated explicitly. It reads
both local histories and fetches neither. Identify the last draw per game
so the other game cannot look freshly updated. Keep the games independent
including partial success. No work after a nonzero job, even exit 1.

## 4. Reports, backups and transition

- src/research/backup.py:74-98 already walks the tree. The after-job ZIP
  is made inside research_job.py before either new action. It contains
  the software and any prior study reports, not the new reading made
  afterwards. The next backup captures that. No backup format change.
- QA software/both must carry the study. Data alone leaves software alone.
  No scope imports another tree's study results. A subsequent clean job
  can of course generate new local reports. A pre-study backup can lack
  the study even if valid under its own record. State this in the plan,
  especially for older software restores. Never mix new files into old
  software. Use a study-bearing source for the owner's QA acceptance.
- DEV takes software from Git. Promote through QA to both PRODs with
  normal approval. Nominate one reference PROD (recommend 3900X) and
  treat the i5 as a cross-check at equal histories. Four trees do not
  make four independent tests. Keep 1594/1712, the frozen table, laws,
  mixtures, bands and two-game interpretation. R-051 stays separate.
- Amend RAT-127 sections 5 and 10 and the operating instructions. Preserve
  the original scientific specification identity and identify the
  operational amendment separately. Update DEV-only report text
  (study_e68.py:346-347), paths and README. Changed study hashes require
  an explicit transition. At the same end draw an existing TXT with
  different bytes can cause REFUSED before continuity. At a later end
  draw expect CONTINUITY UNCERTAIN against old identities. Review and
  retain old reports separately per the agreed procedure before first
  automatic use. Compare overlapping scored CSVs and the old NEXT law.
  No automatic archiving, replacement, restart of forward wealth or
  weakening of the guard. This also matters after later study edits.
- Print FORWARD first, then clearly exploratory PAST, on DONE and LEFT
  AS IS. Give game, through draw, count, current and peak bits, and the
  band reached by the peak. Handle EMPTY and failures explicitly.
  Example for the recorded three Powerball forward draws follows.

> Powerball through 1596. Forward test, 3 draws. Now -0.105 bits.
> Peak 0.000 bits. The 10-bit threshold has not been reached.

## 5. Minimum evidence before acceptance

Show release contents, approval and installed checks including one
altered file, unchanged engine, established upgrade and fresh QA, QA
software/both/data copies with local reports preserved, backup timing,
and the two actual job routes. Exercise help, nonzero and kept-lock
skips, clean single-game and both, study failure with original status
preserved, ordinary lock contention, unchanged rerun and previous-report
transition. Check old and moved code on identical invented histories.
Use existing fixtures where possible. No new framework.

Claude to draft the joint recommendation around S4 and the two job
paths, exposing the scope, reporting integrity trade and backup timing
for owner decision. No authority to proceed follows from this turn.
