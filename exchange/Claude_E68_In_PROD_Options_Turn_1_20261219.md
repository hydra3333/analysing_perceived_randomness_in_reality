# E_68 in PROD and QA: running the study automatically after each research job - options (Claude, turn 1)

19 December 2026, 23:38. Written by the Claude web chat **on Opus** (the owner's Fable allowance is nearly spent):
by the owner's rule, **the reviewer is asked to be extra vigilant**. An options paper toward a joint
recommendation for the owner's formal decision. Nothing is designed in detail, built, released or run by it.

## 1. The owner's aim (23:32 to 23:36)

E_68's study (RAT-127; built in DEV, entries 1289 to 1291; first readings entries 1296, 1297) runs only in DEV,
and only when the owner remembers: "it's no good wasting away in DEV unremembered to be run ... I will forget to
run it if we don't make it auto run." He leans to **running it in PROD (and QA) automatically after each research
job, with something useful in plain English he can read**, and asked whether that is only one more line in
`Run_Research.bat`, and whether studies should be a new shipped part or be declared infrastructure.

## 2. Facts (checked in the code at `28684442`)

- **Only the engine's fingerprint makes a tree recalculate.** `installer/layout.py`, `approval_fingerprints`: the
  parts are engine, updater, reporting, root, installer; "Only the first is the engine's: a change to any other
  makes no forecast or score again."
- **Anything under `src\` outside `src\methods` (but `_common`), `src\updater` and `src\reporting` IS engine**
  (`code_identity.infrastructure_files`). So moving the study under `src\` ("declaring it infrastructure") would put
  it in the engine: every tree recalculates everything once at its install, and again at every later study change.
- **The study refuses any tree but DEV** (`enter_tree(must_be='DEV')`), as RAT-127 section 5 requires; section 10
  keeps `studies\` outside every release and fingerprint.
- **The study takes the tree's own lock for its whole run** and refuses if it is held. `Run_Research.bat` runs one
  Python program and returns its exit code; the job releases the lock when it ends.
- **Cost of a run:** about a minute for both games on the cloud machine; somewhat less on the 3900X; the i5 slower.
- **Reports:** a study's TXT already ends each reading with a plain band sentence ("Band: Did not reach the noting
  band."). The console prints only `DONE` / `LEFT AS IS` / `REFUSED` per game.
- **The forward test's validity does not depend on the tree:** the rule was frozen before the forward draws; any
  tree holding accepted results computes the same lines (DEV's after a data copy are byte-identical in the CSV).

## 3. How it would be started

- **R1 (recommended): one more line in `Run_Research.bat`, after the job.** The BAT keeps the job's exit code,
  then calls the study's own launcher (or program) and ignores the study's code. The job has released the lock by
  then, so the study takes it in the ordinary way. Within the owner's rule for BATs (10 December: minimal logic;
  a one-line call is minimal). The study's failure can never change the job's result. Questions: should it run
  only when the job ended cleanly (0), or always? (Claude: only after 0, so a failed job is not followed by more
  work; a plain line says it was skipped.) Should `--game` pass through? (Claude: the study runs BOTH always; it is
  cheap and each game is independent.)
- **R2 (not recommended): the job calls the study inside its own run, under its lock.** That is engine code: every
  tree recalculates everything once, and the study's code would sit inside the engine's release cycle.
- **R3 (rejected by the owner's aim): a root launcher run by hand.** He would forget.

## 4. How it would be shipped

- **S1 (Claude's lean): a new release part, `studies`** (the folder `studies\` with each study's files), its own
  fingerprint, carried by `Make_Release`, checked by the release check and copied by `Install_Release` and by a copy
  of `software` / `both`; recorded in the installed record. A study change then moves only that part's fingerprint:
  no recalculation. The cost: `layout.PARTS` and the code that lists, checks and copies parts (`release_check.py`
  requires exactly the named parts; `copying.py` copies `src\` and the root files by name), the installed record's
  form, their tests, and a manual change. Generic for future studies.
- **S2: studies ride inside the root part** (the root fingerprint widened to cover `studies\`). Fewer names to add,
  but the root part is defined as named files at the tree's root; widening it to a folder muddles a clear rule and
  touches the same copying and planning code. Claude: no simpler in practice than S1, and less clear.
- **S3 (not recommended): under `src\`, as engine** (the owner's "declare as infra"): a full recalculation in every
  tree now and at every study change; exactly the cost he named as not ideal.
- **Uncertainty:** Claude has not measured how generic the part handling is; if the reviewer finds adding a part is
  mostly a list entry plus the copy step, S1 is clearly right; if it is spread widely, S2 may be cheaper. The
  reviewer's reading of `installer/` and `deploy/release_tools.py` would settle it.

## 5. What else changes

- **RAT-127 amended** (the owner's ratification): the study runs in every tree (or in PROD and QA as well as DEV),
  each tree keeping its own reports, log and continuity under its own `results\studies\E_068\`; the forward test's
  first draws, the law and the bands unchanged. Which tree's reading is the project's: **PROD's** (Claude; the
  others are rehearsal or development). DEV keeps its present reports.
- **The study's code:** `enter_tree` accepting any role; after its run, one plain-English line per game on the
  console, for example: `E_68 POWERBALL forward test: 7 draws scored, mixture -0.4 bits (peak 0.1): did not reach the
  noting band.` and the same for the past reading. Its tests extended. (A study file change makes DEV's next run
  CONTINUITY UNCERTAIN until its old reports are moved aside: expected, and the README already says what to do.)
- **The job's own summary is untouched** (no engine change); the study's lines follow it on the console, and the
  study's TXT stays the record.
- **A release into all four trees**, through the owner's helpers; no recalculation. The i5's PROD runs it too.
- **Backups and copies (the owner, 23:38): a copy of `software` or `both` into QA must carry it too.** So the
  tree backup (`Backup.bat` and every backup a command makes) holds `studies\` with the software, and
  `Copy_From_Backup` brings it with `software` and `both` (its plan says so); a copy of `data` alone leaves it
  alone, and leaves `results\studies\` alone as it does now. The owner's helper 3 (PROD into QA) then needs no
  change of its own. The study's reports under `results\studies\` stay each tree's own: never copied between
  trees (each tree computes its own from its own accepted results).
- **The manual:** `Run_Research.bat` now ends with the study; where the reports are; how to read the line.
- **R-051** (commands that are hard to find) stays a separate assessment; this question could be answered first
  because it is narrower and the owner wants it.

## 6. Claude's recommendation

**R1 with S1**, and RAT-127 amended to let the study run in every tree with PROD's reading the project's; a plain
line per reading after each job; the study's failure never changing the job's result; nothing in the engine. If the
reviewer finds S1's code spread wide, S2 instead. Simplicity check: this adds one BAT line, one part and a few
printed lines; it adds no automatic scheduling, no new command and no recalculation. Until it is built, the owner
can run the study in DEV after helper 4 (decision log entry 1295).

## 7. Differences from what the owner decided or was shown (one line each)

1. RAT-127 (DEV only; `studies\` outside every release) would change: the study ships and runs in every tree.
2. `Run_Research.bat` (RAT-163's launchers) would run the study after the job, ignoring its exit code.
3. A new release part (or a widened root part) would change RAT-163's part list and the installed record.
4. The study's console would print plain-English reading lines (new; its TXT is unchanged in form).
5. Earlier tonight Claude recommended a one-click DEV helper instead; the owner prefers automatic running in PROD.
