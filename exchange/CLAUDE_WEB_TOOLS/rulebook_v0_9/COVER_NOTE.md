# The runner's rulebook v0.9: candidate (the tidy's step P4a)

1 December 2026, the Claude web chat, for the reviewer's reading and the owner's ratification. **Not in force:**
v0.8 (`CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md`, RAT-66) governs until v0.9 is ratified and installed. The owner
deletes the first system's untracked leftovers (P6) only after that, because v0.8 tells the runner to use the old
top-level `.venv`.

## What changes (`CLAUDE_v0_9_CANDIDATE.md` against v0.8; 22 changed lines, all in place)

- **Header:** the version line and the history of the changes.
- **Section 1:** the first system is retired (RAT-108), held in the history under `before_tidy_20261201`; its
  `results\` stay; any leftovers on the owner's disk are not the runner's to use or touch.
- **Rule 6** (the first system's orphan marker) ends; in its place: nothing of the first system comes back. No
  restore, checkout, extraction, copy or run from the tag, another commit or a leftover; no program, launcher or
  environment script in a leftover top-level folder. Printing history (`git log`, `git show`) only where a task asks,
  within rule 5.
- **Rule 7:** every never of kind (a) stays, the first system's programs included (named so no copy is ever run);
  `deploy\compare_updater_with_frozen.py` marked retired. Kind (b) loses `deploy\compare_with_frozen.py` (retired),
  and its environment scripts are those of any real tree.
- **Rule 8** (the science switches) ends; the number is kept so that rules 9 to 12 keep theirs.
- **Rule 11 and section 2A item 7(b):** TASK_T031's exception becomes the general rule of section 5 for scratch
  work, with the same limits (`-I -B`; working folder, `TMP`, `TEMP` and outputs under `D:\DELETE_ME\`; no `pip`, no
  install, no command of rule 7 against a real tree, no updater). Item 5 loses T031's frozen-engine tree. Item 7(c):
  never run a real tree's environment scripts or any left in a leftover folder; never change a real tree's `.venv`
  or the old top-level one.
- **Section 3:** the read-only list names what exists now.
- **Section 5, the one real change:** the runner's Python is the real DEV tree's,
  `...\a_p_r_i_r_DEV\.venv\Scripts\python.exe`, as an interpreter only: full path, `-I -B`, no activation, `pip`,
  install or upgrade, never DEV's own programs against DEV, nothing of DEV changed. Helper programs
  (`tools\cc_clone.py`) run with `-I -B`.

Every prohibition of v0.8 stays (rules 1 to 5, 7(a), 9 to 12; sections 2A, 3, 4, 7).

## Checked, and not changed

- **The root `CLAUDE.md`** names no `.venv` and nothing of the first system: no change.
- **`.claude\settings.json`:** it names the top-level `.venv` once, `Edit(/.venv/**)`, a deny that stays harmless
  after P6; its denies on `/src/**`, `/tests/**`, `/review/**`, `/source_data/**` and `/transitory_data/**` are now
  of folders that do not exist, and still stop their being recreated. No rule allows anything of the old `.venv`, and
  none blocks DEV's Python. **No change is needed.**
- **One optional addition, for the owner (Q1):** the settings have no deny for editing `a_p_r_i_r_DEV\`; the
  rulebook (rule 11, section 3) forbids it, but the settings, the second fence, do not. Adding the one line
  `"Edit(/a_p_r_i_r_DEV/**)"` would close that. Claude recommends it. `.claude\` is the frozen top level, so it needs
  the owner's specific authority. **The owner said yes (entry 544):** `settings_v0_9_CANDIDATE.json` in this folder is
  the installed file with that one line added.
- `tools\cc_clone.py` needs no change: it is started by whatever Python the task file names.

## Installing it, once ratified (Claude)

The candidate's text, with its status words changed to ratified, copied over `CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md`
in one commit (and the settings line, if Q1 is yes). The runner reads it at its next session.
