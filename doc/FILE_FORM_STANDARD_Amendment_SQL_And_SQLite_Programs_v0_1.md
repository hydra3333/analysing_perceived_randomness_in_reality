# The file-form standard: amendment for SQL and for the two SQLite programs (v0.1)

24 December 2026. Written by the Claude web chat. It amends section 3's list of `doc/FILE_FORM_STANDARD_v0_2.md` (RAT-49,
as amended by RAT-142). **Status: RATIFIED by the project owner, RAT-196 (decision log entry 1439).** Its words are those
of part B of `exchange/Claude_R052_Slice_7_Three_Matters_For_Ratification_20261224.md`. `deploy/file_form.py` has carried
it since R-052's first slices; no file is converted by it.

- **SQL (`*.sql`), the project's own:** project text like Python code: UTF-8 without a signature, no NUL, **CRLF**.
- **The two SQLite programs shipped with the results database's software,** `DB\system\tools\sqlite3.exe` and
  `DB\system\tools\sqldiff.exe`: **binary,** by those two exact paths. There is no general rule for `.exe`: any other is
  refused and named, as before.
- The checker covers the project's files. The owner's own files in `DB`, and every database, are outside this standard.

**What "binary" means here:** the file is left exactly as it is. The checker neither reads it nor changes it.
