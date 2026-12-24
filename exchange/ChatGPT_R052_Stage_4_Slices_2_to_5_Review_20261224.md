# R-052 stage 4 - independent review of slices 2 to 5, 24 December 2026

**CONDITIONAL PASS for continued coding. Corrections needed before relying on the tools.**
At 178c080a, entries through 1430. RAT-193 papers A and B v0.8 as amended by RAT-194.
Static reading only. No program, test, command in a tree, installation, release or trial run by me.
The owner's full stage 4 GO continues. There is no new approval between slices. Tell him before the
installer commit. If Fable is needed, pause and tell him as directed. No change of design needed below
except where a possible change is explicitly identified. Preserve the agreed scope of his own free work.

## 1. Settle these three in the delivery work before committing slice 6

All three are implementation corrections. None needs an owner choice.

1. **R01. Incomplete list read can look successful.** B 3.2, 6.3. In deploy/db_lists.py:217 os.walk has
   no onerror handler. An inaccessible subtree can silently vanish from a folder selection. Lines 237-241
   treat anything failing is_file as an absent owner list, even a directory named DB_INSTALL_OWNER.ini.
   A release can consequently withdraw his entire recorded selection or carry just part. This is in the
   slice 1 reader used by slice 3 and about to be used by slice 6. Only a genuinely absent owner list
   means none (also allow a valid empty list). Refuse unreadable or wrong-kind lists, links and junctions
   at the list itself. Fail the entire reading on enumeration errors. Exercise a denied nested folder,
   an uninspectable list, a directory in its place and true absence. No partial ZIP.
2. **R02. A temporary database is eligible for distribution.** B 3.2, 10.2. DB/system/db_session.py:71,
   239 creates <name>.<stamp>.saving. deploy/db_lists.py:98-102 excludes .writing and .sqlite, but
   misses .saving and its journal files. A save in his listed folder interrupted before cleanup can put
   a whole database into the next release. Use a fresh working name ending in .sqlite (outside the
   latest-name pattern), so the existing database and companion exclusions also serve Git. No new rule
   on his filenames. Exercise folder expansion with those files present.
3. **R03. Executable allowance too broad.** B 10.1 expressly allows two exact paths only. RAT-194 removes
   TOOLS_SOURCE.txt and leaves that boundary in place. deploy/file_form.py:63,145-155 recognises any
   .exe by suffix, even elsewhere in DEV. Match the two project paths relative to DEV, consistently at
   the checker callers. Test a third executable in system and one elsewhere subject to the standard.
   Keep his files outside the project form rules. No provenance file or extra approval.

**Interface to prove in slice 6.** db_software.py:39-47,75-101,104-157 expects INSTALLED-DB-1, project
release.name, files by DB-relative forward-slash path, and the fingerprint over sorted path, tab,
digest, LF, excluding system/I_AM_INSTALLABLE. Use a real installer-created record in the test, including
an owner takeover with project absent from the delivery. Preserve the old approval fingerprint. The
remainder must fail DB_BUILD and must not travel as a project set. Exercise an old backup, empty
selection, skipped obsolete path and later recovery. Use the same name comparison for both sections
on Windows. Do not reuse the shallow DB build reader as authority to delete arbitrary paths.
Prove an unchanged engine, updater, reporting and methods. Run the planned whole suite before commit.
Remember the manual affects INFRA too. No operational command or new flag is requested.

## 2. Correct during stage 4 before trial, independent of the installer commit

R04-R10 need no owner choice for the remedies proposed. Add focused regression cases on invented inputs.

4. **R04. A single bad CSV can stop the game's build.** A 7.2, 7.2A F1 versus N1.
   db_report_files.py:241-280,325-345,390-410, db_build.py:335-343,398-400, db_writer.py:94-119
   and both check SQL files. The file-local path catches FileFault only. For example, put '-' in every
   tracks row's tree_root. Repetition passes, the ROW-only mandatory list misses it, fact_of gives NULL
   and track_ranking.trr_tree_root refuses it. An oversized integer can also reach the binder.
   A wrong numeric fair_rate is caught only in the final SQL checks and kills the game, unlike pb_luck.
   Validate the mandatory once-only facts, representable numeric ranges and file-specific fair comparisons
   before insertion. Keep final checks as internal consistency checks. Do not swallow genuine software
   mismatches, I/O errors or a full disk. Test each bad file in a trio with two good neighbours.
   The science and the two good files must survive. A real N1 mismatch must still stop the build.
   Also tie the hit-rate empty case to scored, not successes alone. At present a scored row with its
   successes, rate, fair_rate, expected and the five k_3 fields all '-' can masquerade as unscored.
   Test both directions. Reject nonfinite counts and impossible nonfinite expectations, while preserving
   legitimate infinite values where the writers use them.
5. **R05. Omitted names can get back into the database.** A 7.3. db_report_files.py:204-220,355-363
   interpolates identities into diagnostics. db_build.py:338-340 passes them to db_report_state.py:278-285
   for rcv_reason. Remove a retired row due in the original population and its name can be stored.
   Keep a short neutral reason in the database and keep the detail in the validation report only.
   In head_lines:305-311 group by reason AND actual set of kinds. A missing track file at D and a
   missing method file at D+1 now give an ambiguous 'tracks; or methods' across both draws.
6. **R06. Clean up only files this invocation created.** A 7.1, B 4. db_save.py:87-96 and
   db_session.py:239-262 unlink in finally even when open(...,'xb') lost the name. The latter also
   unlinks companions it may never have created. db_build.py:423-451 with db_writer.py:72 has the
   same gap after free_names. Acquire exclusive ownership before entering cleanup, use a fresh basename
   free of companions, and preserve pre-existing files. Plant a collision and compare sentinel bytes.
   For a requested new database, also refuse a destination with leftover SQLite companions. A new main
   file must not inherit another database's WAL or journal. Keep the ordinary P4 fallback.
7. **R07. The transaction and the messages disagree after COMMIT.** B 4, db_query.py:310-325,
   349-372,424-441. Ctrl+C after commit can still say nothing was kept. A CSV close error after
   commit can give the same false assurance. With --memory the rename-failure text says changes are
   kept before any save, even if no save was asked for. Distinguish a completed commit on disk,
   work in memory and confirmed save. On interruption at an uncertain boundary say to inspect before
   retrying. Test a non-idempotent INSERT, post-commit output failure and failed CSV rename in memory.
   A recovery message must not invite a double insertion. The transaction approach itself is sound.
8. **R08. A recreated view can escape validation.** B 4, db_query.py:225-227,275-279.
   Start with view v reading column a of t. Drop v, replace t with a table having only b, recreate v
   with exactly the old SQL. Comparing SQL text skips v even though this file made it. Record CREATE VIEW
   names in the existing authorizer, validate surviving main views by qualified name, and leave unrelated
   experiments alone. Include a temporary object shadowing the main name in the test.
9. **R09. MINE can silently omit a trigger.** A 8, db_save.py:238-254. The filter uses name alone.
   An owner trigger named draw on an owner table can coexist with the supplied table draw. Match the
   supplied (type, name) pairs already available. Test the round trip with a further owner object present
   so a missing trigger is a silent loss. Also test a child whose parent key is backed by a separate
   UNIQUE index. The export places indexes after INSERTs. Deferred checks do not supply a missing
   parent key definition. If that portable case cannot be replayed in the specified order, refuse
   clearly and offer ALL per A 8. A change to the ratified order would be a separate design question.
10. **R10. Two small validation gaps.** A 4.5. db_rows.py:165-193 copies earlier master_sha256 text
    straight through. The schema checks length only, research/reader.py verifies the last entry.
    Reject 64 non-hex characters and uppercase where the contract says lower-case hex. Check other
    copied digests at their input boundary. Also demonstrate the effective settings on each route,
    including the shell and memory, in stage 4 evidence. db_session.switch_on sets two pragmas but
    setting is not evidence of reading them back. No extra routine prompts are needed.

## 3. Answers and assessment of the readings

1. **Main and Powerball matches.** Yes, I favour one direct cross-check for both ticket types from the
   stored picks and draws beside the supplementary check. Keep the recorded values. No evaluator rewrite.
   An improvement, not a current omission from A 7.2. No slice 6 dependency.
2. **E + 1.** Keep it where E is known. research/method_flags.status_of gives since + 1 and
   science_identity stores status.eligible_from. I found no supported exception. Do not substitute
   first target, retirement draw or the first score. Keep unknown E distinct.
3. **Tall views.** Accept the common parts only. Name and point to the measure-specific extras in
   the wide tables in the field report and guide. Do not claim every measure field is tall.
4. **Ledger.** Keep the stop for a line that cannot be represented. A 7.1 requires the ledger.
   S2's updater has a different purpose. Give file, line and reason. Omitting a line is a coverage
   change for the owner, not a coding convenience. Never repair source records in the loader.
5. **Foreign keys.** Keep the whole check on a changing commit, including earlier damage. Let an
   otherwise valid repair succeed if the final state is sound. A read alone need not repair anything.
6. **Virtual tables.** Refuse MINE whole and offer ALL. A 8 already gives the answer. No partial export.
7. **Examples.** All B 3.1 topics are represented. Before trial, fix 02's substitution (three values
   including the A/B label, not two), 06's claim to three when no further distinct wins exist (show
   the group size), and 07's 'nearly always a rosier figure' (selection can bias the result, the two
   choices can coincide). Label 11 and 12 exploration. In 12 check both programs and propagate earlier failures.
   No owner decision needed. Keep 07 exploratory even for the through-D choice.

I considered the 10 + 15 + 11 + 17 readings in the notes. In particular I disagree with slice 4
reading 8 as a blanket assumption, and slice 5 readings 7 and 16 overstate what is enforced.
The alert for a pending workbook, current-by-inventory-and-settings, independent key populations,
counting before filtering where appropriate, retained ranks and the N3 limitation are sound in intent.
The seven CSV checks are recognisable, subject to R04-R05. In slice 4 reading 9 label dictionary
words as from the reporting code, conditional on guide presence, not a transcription of that file.
Slice 5 reading 4 has a minor precedence detail: db_status.py:111 gives an unloaded inventory 'not
loaded' even while busy. Sensible, since no comparison is attempted. No other decision requested.
Keep the transient timings provisional and do not add a register or new approval.

**Owner's SQL question.** Both definition_<GAME>.sql files are plain schema scripts, version 4.
db_writer.open_new executes the definition directly. The generation tool is a development step.
The definition test executes the text on an empty connection. No Python-generated runtime DDL is
needed for the empty schema. Loading, dictionary contents and acceptance are separate.

## 4. Scope and evidence

Read in full the three review notes, also section 8 of the slice 3 reading notes and all twelve
example topics and query bodies. Read the operational code of db_software, db_query, db_session,
db_save, db_report_files, db_report_state and db_acceptance, omitting some headers and comments.
Other reading was selective: A and B, the log, SQL definitions and checks, list reader, form checker,
build, writer, rows, status, fit, find, shell, launcher, reporting and research sources, test cases
and outputs. No claim of a line-by-line review of every generated column, dictionary entry, test,
BAT or helper, or of coverage of every possible state. No independent code execution.
The committed Linux outputs report 20/20 checks and 112/112 final mutations, two Windows skips.
These are Claude's results. The whole DEV suite, native Windows evidence and later owner trial are
distinct and still outstanding at this cutoff. The examples of faults above are static traces and
proposed tests, not executed results. No owner data accessed. No install, release or trial authorised.

END.
