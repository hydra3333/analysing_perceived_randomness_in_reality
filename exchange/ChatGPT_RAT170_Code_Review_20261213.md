# RAT-170 code review - PASS

13 December 2026. Independent static review of code commit
44910edaa7e2f4afa3e94de051ac0521eb2ff53b and the RAT-170 amendment/index.
Compared against owner clarification entry1096 and ratification1097.
No blocking findings in the inspected paths.

* create_venv.py: deleted AST/list read, prescribed-version refusal
  and exit9; uses PC's Python, reports actual version; existing
  safety/ownership checks kept.
* dependency script: five names only, no pins, no version match,
  no extra-package warning. Default/INSTALL_UPGRADE/UPGRADE use
  --upgrade; INSTALL uses ordinary pip install without --upgrade;
  VERIFY no install. Wheels-only; missing required package, pip
  failure, pip check failure, freeze/record failure remain failures.
  Actual version shown at start and recorded; no end version print.
* package_list: narrow old-format reading returns names only,
  no prescribed version comparisons; presence-only differences.
* startup W6, release_tools, receiver and copying: inspected actual
  removal of NOT_ON_LIST plumbing and Python matching. Required
  package presence retained. Receiver probe discards actual Python
  version for decision. Pause no longer reads python key.
  Data-only copy refuses missing package rather than pausing.
* Both release entrypoints and release_check: removed floor and
  its refusal. stage_two_python_problem compares actual sys.prefix
  with target .venv path, not version; retain this ownership check.
* Provenance: existing job log/environment snapshot unchanged;
  compare_science_with_backup.say_environments reports actual
  differences as information, no part of result. Fingerprint
  is file-based; no automatic rebuild on environment version change.
* Tests inspected: positive/negative package presence, old list,
  default/INSTALL/VERIFY, pip check failure, W6, Make_Release,
  receiver, data copy with arbitrary versions/extras. Author reports
  cloud suite 1336 OK (5 skipped),636s. Not independently executed.
* Amendment/index, manual and R036 inspected. Superseding amendment
  governs historical exact-list wording, acceptable without
  rewriting historical design. Minor stale installer/start_programs.py
  docstring "checks the Python running" refers to removed stage1
  floor; clarify at next ordinary edit, no release blocker or
  extra commit required. No enforcement in that docstring.

Scope: reviewed actual changed files/diffs and principal unchanged
ownership/provenance/fingerprint paths; not exhaustive execution
or full repository-wide search. No new tests or safeguards requested.
Old releases/restored old software still carry their historical
requirements; use RAT-170 release to obtain new behavior.
Pip's dependency compatibility and wheel availability still apply;
not a project version policy.

Recommend proceed to owner's agreed operational acceptance, not
another test campaign. Keep current DEV .venv unchanged until one
ordinary recalculation and existing SAME comparison complete.
Approve INFRA/make release as usual; same release to QA and PROD,
normal installation jobs once each. Only once accepted, owner
manual Python3.15.3 and dependency upgrades, no release, forced
rebuild, dedicated suite or SAME for those version changes.
No PC operations performed or authorized by reviewer.
END.
