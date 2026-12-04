# The file-form standard: amendment for UTF-8 (candidate v0.3)

4 December 2026. Written by the Claude web chat (on Fable). v0.1 (`c148bef`) had the reviewer's CONDITIONAL PASS with
FF-01 to FF-03; v0.2 (`65ffc1d`) answered them and was rechecked (turn 7 of
`exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md`, `be4c458`): FF-01 and FF-03 closed, one
narrow correction FF-R01, made here in rules 8 and 10, section 4 and section 5 (section 7 says so). It amends
`doc/FILE_FORM_STANDARD_v0_2.md` (RAT-49) as the simple scheme changed it (decision log entry 344). Basis: the owner's
direction (entry 655) and decision D3 (entry 657). **Status: RATIFIED by the project owner, RAT-142 (decision log
entry 662: "Ratified 1 2 3").** Its candidate is `exchange/Claude_File_Form_Standard_Amendment_UTF8_v0_3_20261204.md`
(`f702731`), which had the reviewer's FINAL PASS (turn 9, `072f4e4`); only this sentence differs. **It authorises no
conversion, no code and no PC work by itself: its code lines are built with the multiprocessing design, on the owner's
separate GO.** It changes no earlier ratified document except as it says.

## 1. What is already true, and what changes

- **Line endings, already in force and restated:** every text file of the living project ends its lines CRLF, the
  line-record files (`.jsonl`) included (`deploy/file_form.py`; `research/variant_lists.record_bytes`). Nothing is
  chained; every content digest is taken over the canonical bytes in memory. **No line-ending migration; no hash
  changes.**
- **Encoding.** RAT-49's section 3B asked only that a text file be readable as UTF-8. The simple scheme's words and
  code then narrowed it to ASCII (the coding practices' "CRLF and ASCII"; writers that encode ASCII). **The change:**
  the rule is UTF-8 without a byte-order mark, and the ASCII narrowing is lifted for ordinary project text.
- **Existing files.** An ASCII file is valid UTF-8, so a conforming file needs no change. Whether every existing file
  conforms is to be shown, not assumed: the checker is run over the living tree and its outputs, what it finds is
  reported, and any correction is separately authorised by the owner. There is no blanket rewrite.

## 2. The rules

1. **Encoding.** Every text file the project controls, and every text a project program writes, is UTF-8. It does not
   begin with the UTF-8 signature (the three bytes EF BB BF) and holds no NUL byte.
2. **Line endings.** CRLF for every project text file, `.jsonl` included. A Linux shell script (`.sh`) is LF. A binary
   file (a workbook, a ZIP, any other) keeps its own form.
3. **Reading.** A program names the encoding and decodes strictly: never the platform's default, never
   `errors='replace'` or `'ignore'`. Because a strict UTF-8 decode alone accepts a leading signature and a NUL, the
   reader checks for both itself. Invalid bytes, a signature or a NUL are refused with the file's name and the place.
   This applies to the project's actual readers, not only to the checker.
4. **Writing.** A program names the encoding and the line ending of everything it writes, and never writes a
   signature.
5. **Text that is ASCII by definition stays ASCII**, as the stricter check, and is valid UTF-8: the canonical encoding
   (`canonical_bytes`: ASCII with `\u` escapes, sorted keys, no spaces, one LF, hashed in memory; a record line on
   disk is those bytes with CRLF); the texts that fingerprints are taken over; the results master and its ledger,
   which are tables of numbers and dates written by the updater in ASCII. None of these changes, and no digest
   changes.
6. **Ordinary project text accepts UTF-8.** Reports and their side files (`printouts.ReportWriter.write`,
   `made_times.csv`, the tidy of times, the READMEs), settings files, the inventory and the report settings are
   ordinary text: their writers and readers move from ASCII to UTF-8. Their content stays what it is today, so their
   bytes do not change unless a non-ASCII character is really present.
7. **Messages.** Console messages and `.bat` files keep to ASCII characters by habit, so that their bytes are the same
   under any Windows code page. This is a habit, not a restriction: a path, a name or a message that really holds a
   non-ASCII character is written as UTF-8, not refused.
8. **Standard output and error.** Each Python entry point sets both explicitly: UTF-8, and the line ending CRLF named
   outright (`newline='\r\n'`), not left to the platform, so that the bytes are the same on the owner's PC and in the
   cloud. Programs give these streams lines ending in a line feed only; text that arrives already holding carriage
   returns (a traceback, a child's output passed on) is brought to line feeds first, so that no line ever ends with
   two. Only for these human-facing streams, a character that cannot be encoded (a lone surrogate from a file name) is
   written as a visible backslash escape; data and protocol writes stay strict.
9. **Pipes.** A pipe that carries text between two project programs names UTF-8 and its line framing at both ends, and
   a truncated or invalid message is refused. The workers' pipes are binary and carry no text; nothing pickled is ever
   stored.
10. **What the project does not control, and the launchers.** The Windows console, CMD and PowerShell, anything the
interpreter prints before a program's first statement, and third-party programs are outside a Python program's
control; the project does not change the PC's code page or any global setting. A launcher (`.bat`) therefore prints
only fixed ASCII messages that name files relative to itself, and never echoes the tree's path, the interpreter's path
or any other text that could hold a non-ASCII character (today `Run_Research.bat` echoes such paths when it refuses;
that changes). Python prints the real paths once it runs, in UTF-8. The owner's tree may lie at any valid path,
non-ASCII included. What is promised and tested is the project's own output redirected by CMD (`>` and `2>`); another
shell that re-encodes what it redirects (some PowerShell versions do) is that shell's doing, and is stated, not
hidden.
11. **What keeps its bytes.** The raw pages and grabs the updater keeps, third-party files, the frozen history,
`results/`, the sealed records and `GAIS/` are not converted or rewritten.
12. **Git** does no conversion, as now.

## 3. The updater

Read at main `3f9e120`: `src/updater/results_updater.py` writes the results master and the ledger as ASCII bytes with
CRLF and reads them back as ASCII. Those are tables defined as ASCII (rule 5) and conform. **No updater file is
expected to change, and its fingerprint stays.** If the build's inspection finds otherwise, the file is named to the
owner before it is touched.

## 4. What changes (settled file by file in the build's slice S6)

- **Code, about twenty files name an encoding today.** Each use is classed as defined ASCII (rule 5: stays) or
  ordinary text (rule 6: UTF-8). Known now: `src/research/reader.py` (engine), one header decode with
  `errors='replace'`, made strict; `deploy/compare_science_with_backup.py` (no fingerprint), two decodes with
  `'replace'` made strict, so that nothing replaced is ever compared as data; `src/research/windows_text.py` (engine),
  its stale header about `.jsonl` corrected; `src/reporting/printouts.py` and the other reporting text writers and
  readers (reporting part), rule 6; the entry points (`src/research_command.py`, the reporting and deploy commands),
  rule 8.
- **The launchers (root files and DEV's own):** their refusal messages made fixed ASCII text with launcher-relative
  names (rule 10). Root files are in the launchers' fingerprint: installing only, nothing made again.
- **The checker, `deploy/file_form.py`:** for a text kind it also refuses invalid UTF-8, a leading signature and a
  NUL, and it knows the binary kinds. Its search of Python source for a write that names no line ending is widened to
  a read or write of text that names no encoding. Nothing more elaborate.
- **Documents:** the coding practices, the operations manual and the handovers say "CRLF and UTF-8 without a
  byte-order mark" where they say "CRLF and ASCII". The method template is not affected (a method writes no file).
  RAT-49's own text is not edited: this amendment stands beside it.

The engine and reporting lines ride the multiprocessing design's one rebuild. They change no forecast, score or
digest.

## 5. Tests

- Fixtures made on purpose: invalid UTF-8, a leading signature and a NUL, each refused by the readers and by the
  checker with the file and the place.
- Ordinary non-ASCII text through each writer and reader of rule 6: the exact bytes, CRLF once, no signature.
- A record with a non-ASCII value: canonical bytes and digest as today (escapes); its line on disk ASCII. Every
  existing digest and fingerprint unchanged for unchanged content.
- A message cut short or with invalid bytes on a text pipe: refused.
- In the cloud and on Windows: a program's redirected output is CRLF once, in UTF-8, with no signature, a traceback
  included.
- On Windows, at the multiprocessing qualification, through the real launchers and not only Python called directly:
  output redirected by CMD to a file from standard output and from standard error, the bytes compared, launcher lines
  included; a tree whose path holds a non-ASCII character, with each launcher refusal (no settings file, no
  environment, no program) and a successful run; the console itself checked by eye for the right characters, since it
  is not a byte stream; a tree path and a diagnostic with a non-ASCII character; the visible escape.
- The checker run over the living tree and a tree's outputs before anything is called conforming.

## 6. A note on Excel

A CSV without a signature that holds non-ASCII text can be misread by Excel on double-click. The CSV reports are ASCII
today and the workbooks are unaffected. No exception is made; Excel's own UTF-8 import reads such a file rightly.

## 7. What changed from v0.1, by finding

| Finding | Answer | Where |
|---|---|---|
| FF-01 | the history told accurately (3B, then the ASCII narrowing); existing files inspected, not assumed, and no blanket rewrite; the signature defined, NUL and invalid bytes refused by the readers themselves; ordinary text (the report writer and its side files, settings) accepts UTF-8; ASCII by definition named and kept; the updater inspected and found conforming | 1, 2 (rules 1, 3, 5, 6), 3 |
| FF-02 | ASCII a habit, not a restriction; newline named for the standard streams, CRLF once; the escape only on human-facing streams; text pipes framed and strict; the console is not a byte stream; the launcher, CMD and start-up boundary stated; no global code page change; tests through the real launchers | 2 (rules 7 to 10), 5 |
| FF-03 | the checker's and the source search's coverage; which documents change and that RAT-49's text is not edited; the fixtures; hashes unchanged; outputs checked before any conversion; the proof tool strict | 4, 5 |
| FF-R01 (the recheck) | CRLF named outright for the standard streams, not the platform's translation; text with carriage returns brought to line feeds first; launchers print only fixed ASCII messages with relative names and never echo a path; what is promised is CMD redirection of the project's own output, other shells stated | 2 (rules 8, 10), 4, 5 |

**For the owner:** ratification of rules 1 to 12 as an amendment of RAT-49, with the multiprocessing design or apart
from it. A coordinated build and one rebuild; no migration is authorised by it.

END.
