# R-052 stage 4, slice 5, for the reviewer: working in a results database (24 December 2026)

From the Claude web chat, for the project owner to relay when it suits him. **It asks for no approval and holds
nothing:** the build goes on under the owner's GO (entry 1413). Decision log entries 1428 and 1429. Nothing here has run
on Windows or in a tree of the owner's; every figure below is from the cloud, on invented data.

## 1. What exists

| File of `a_p_r_i_r_DEV/DB/` | What it does |
|---|---|
| `system/db_find.py` | Which file `<database>` means: a game's name (the latest by the stamp in its name) or a file; what its build row says; a new stamped name for a copy |
| `system/db_status.py` | The lines at every opening: the file, the build that made it, the five comparisons |
| `system/db_session.py` | The connection, on the file or in memory; the size check; saving back. Also the helper for the owner's scripts |
| `system/db_query.py`, `DB_QUERY.bat` | A file of his SQL run whole or not at all; the answer printed or saved as a CSV |
| `system/db_save.py`, `DB_SAVE.bat` | The schema, a table, everything, or his own work alone (`MINE`) |
| `system/db_open.py`, `shell_start.sql`, `DB_OPEN.bat` | How a database stands, then the shipped shell on it |
| `system/db_python.py`, `DB_PYTHON.bat` | One of his own scripts, with the supplied modules found first and his own folder last |
| `examples/` | Twelve worked examples: nine `.sql`, two `.py`, one `.bat` |

`system/db_software.py` gained one function (the fingerprint of the software as it lies in the tree now);
`system/db_build.py` sets its output to UTF-8 and CRLF at its start, as every other entry point does. The project's
list names the four launchers and the folder `examples`. Tests: `test_research_db_session.py`, `_query`, `_save`,
`_open`, `_examples`, with `db_fixtures.py`. Evidence: `exchange/CLAUDE_WEB_TOOLS/r052_build/` (`run_slice_5_checks.py`,
`plant_db_working_faults.py`, `time_the_working_tools.py`, and their outputs): 71 tests, two of them for Windows alone;
112 planted faults, each caught (three were not at the first run, and three tests were made stronger for it; so with
three more of the second part).

## 2. Readings taken where the papers leave the detail to the build

1. A file's name with no folder is looked for in the folder the command was started in, and then in `DB`.
2. A file without the facility's mark, or whose build row is gone, is refused by every supplied tool, with the reason;
   the SQLite shell can still open it directly.
3. "Not loaded" is said of the inventory whenever the build read none, whatever the tree has now; an inventory that
   was read then and is gone now is "not checked".
4. When the tree is busy, all five comparisons are "not checked", with the reason in brackets.
5. In a QA or a PROD the database software is compared as its files lie there now, so an edited file gives "differs"
   and a missing one "not checked".
6. Before the commit, `foreign_key_check` is made on the whole database, and only when the file changed something. A
   reference already broken by another program (one with foreign keys off) would therefore stop a file that changes
   something, naming the table, and never one that only asks. On 1.4 million rows the check took half a second.
7. A view the file makes again under an old name counts as one the file made, and is tried.
8. The settings refused in a file because SQLite cannot change them inside a transaction: `foreign_keys`,
   `journal_mode`, `synchronous`, `page_size`, `auto_vacuum`, `encoding`, `temp_store`, `locking_mode`; and `query_only`
   with `--readonly`. Reading any of them is allowed.
9. In a CSV a blob is the quoted text `X'..'`. The file has no UTF-8 signature, as the project's other CSVs have none.
10. If the original cannot be replaced because another program holds it open, `--save` goes to a new stamped file
    rather than losing the work.
11. Every copy written is put into the ordinary journal mode, also when it was made from a file in WAL mode.
12. `MINE` is refused whole, and ALL offered, when the owner has a virtual table (full-text search, for example): its
    rows lie in tables SQLite keeps for itself.
13. In the file of `MINE`: a text with control characters is written with escapes (`unistr`, which needs SQLite 3.50 or
    later: every Python and the shell here have it); one with a NUL, or that is not UTF-8, as its bytes; each decimal
    is tried against SQLite as it is written. Rows go in by their hidden order, and the last number an AUTOINCREMENT
    table used is carried. The hidden row numbers themselves are not, and the file says so.
14. `DB_SAVE ... TABLE` also takes a view.
15. A file made with no name given goes into `DB`, with the time in its name.
16. The exit codes: 0 done; 2 refused before anything; 3 a fault and nothing kept; 4 (`DB_QUERY` alone) the file was run
    whole, and the CSV could not be named or the save from memory failed.
17. The examples' "complementary group" is one simple meaning (each next member wins where the earlier ones did not),
    and says so. No example starts a study or needs an approval.

## 3. What the build found

- **Python's own way of dumping a table cannot carry a table as wide as the reports'** (it joins the fields in one
  expression, and SQLite stops at a depth of 1,000). `MINE` reads the rows and writes them itself; a table of 700
  fields is a test.
- **SQLite keeps a comment that ends a view's text.** A semicolon added after it would be inside the comment, so that
  statement gets its semicolon on a line of its own.
- **Ctrl+C is not seen during one long SQLite statement** unless Python is given a turn; it now is, and the command
  stops with nothing kept.
- **DEV's form checker did not know `.exe`.** It does now (entry 1428).

## 4. Questions, none of which holds the build

1. Reading 6: is the whole-database check before each changing commit what you meant by "no foreign key is broken", or
   should a reference that was broken before the file ran be passed over?
2. Reading 12: is refusing `MINE` whole right, or should it carry everything else and name what it left?
3. Is any example of section 3.1 of paper B missing, or saying more than exploration should?

## 5. What was not tested here

The real shell and `sqldiff.exe`, the RAM figures Windows gives, the launchers, a CSV or a database held open by another
Windows program, and Ctrl+C at a Windows keyboard. There is a test for the first two that runs only on Windows; the
rest belong to the native tests of the build plan, section 4.
