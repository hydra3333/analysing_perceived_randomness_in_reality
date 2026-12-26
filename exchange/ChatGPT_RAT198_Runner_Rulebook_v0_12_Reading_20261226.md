# RAT-198 — local runner rulebook v0.12, 26 December 2026

Read the full `CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md` at 1185c06b and compared with v0.11 at 11813559. The version history, rules 5 and 11 and section 2A item 3 changed. Entry 1485 records the owner's pre-ratification. The permission to reuse a completed DEV results database by copying it to scratch is sensible. One operational clarification belongs in the first task using it.

A section 2A task may select the named DEV build or latest matching build by filename stamp, copy it whole into the scratch tree's DB folder and use only the task's commands there. Record which filename was selected. Opening DEV in SQLite, writing to DEV, touching real QA or PROD, a free session and exporting raw data remain outside the permission. Scratch work is a rehearsal. No routine rebuild is necessary.

**Before the first copy** say in the task that the selected source is closed and will stay unchanged throughout the copy. The owner can simply leave that database alone until copying finishes. Stop on uncertainty or a matching SQLite companion file. A check for -journal, -wal or -shm is a conservative stop signal. Absence at one instant cannot exclude a write starting during the copy, and a journal can persist after closing. No new utility or live database access is needed.

**Wording to clarify before use.** Item 3 ends by grouping companion files with named extras. The preceding STOP is unconditional and takes precedence even if the task names a companion. Suggested wording for Claude to reconcile with the owner if revising the text follows.

> If any matching -journal, -wal or -shm exists, STOP. Never copy, change or delete a companion file. Copy a build report or an owner's own file only if separately named and permitted.

Keep reports to authorised counts, checks and timings. A copied DEV database may contain the owner's additional research. A named script should select only what its task needs. The approval for copying is separate from permission to undertake an investigation.

SQLite's official guidance on [copying during a transaction, section 1.2](https://www.sqlite.org/howtocorrupt.html) and [journal handling, section 5](https://www.sqlite.org/lockingv3.html) supports these qualifications.

Independent document review only. The rulebook and task files remain unchanged. No database was accessed or copied, no commands run against any tree, no Windows trial or new approval claimed.
