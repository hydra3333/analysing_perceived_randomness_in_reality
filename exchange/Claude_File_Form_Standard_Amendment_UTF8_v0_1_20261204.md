# The file-form standard: amendment for UTF-8 (candidate v0.1)

4 December 2026. Written by the Claude web chat (on Fable) for the reviewer's review and the owner's ratification. It
amends `doc/FILE_FORM_STANDARD_v0_2.md` (RAT-49) as the simple scheme already changed it (decision log entry 344).
Basis: the owner's direction of 4 December (entry 655) and his decision D3 (entry 657): a separate short amendment,
its few code lines built with the multiprocessing design so that the trees recalculate once. **It authorises nothing
by itself: no conversion, no code, no PC work.**

## 1. What is already true, and what changes

- **Already in force, restated:** every text file of the living project ends its lines CRLF, the line-record files
  (`.jsonl`) included. The simple scheme removed the old LF exception; `deploy/file_form.py` and
  `research/variant_lists.record_bytes` carry it out. Nothing is chained, and every content digest is taken over the
  canonical bytes in memory, not over a file's line endings. **So there is no line-ending migration and no hash
  changes.**
- **The change:** the standard's encoding rule moves from "ASCII" to **UTF-8 without a byte-order mark**. Every ASCII
  file is already valid UTF-8, so no existing file is converted.

## 2. The rules

1. **Encoding.** Every text file the project controls, and every text a project program writes, is UTF-8 without a
   byte-order mark. It holds no NUL byte.
2. **Line endings.** CRLF for every project text file, `.jsonl` included. A Linux shell script (`.sh`) is LF. A binary
   file (a workbook, a ZIP, any other binary the project makes) keeps its own form.
3. **Reading.** A program decodes project text strictly, naming the encoding: never the platform's default, never
   `errors='replace'` or `'ignore'`. Bytes that are not valid UTF-8, or a byte-order mark, are refused with the file's
   name and the place.
4. **Writing.** A program names the encoding and the line ending of everything it writes (the standard's section 4,
   kept), and never writes a byte-order mark.
5. **The canonical encoding does not change.** `canonical_bytes` stays exactly as it is: ASCII with `\u` escapes,
   sorted keys, no spaces, one LF, hashed in memory. A record line on disk is those bytes with the LF replaced by
   CRLF, so every line of a `.jsonl` file stays pure ASCII, which is valid UTF-8. Where a format is ASCII by
   definition (the canonical lines, the fingerprint texts), decoding as ASCII stays, as the stricter check.
6. **Messages and batch files stay ASCII by habit.** The programs' own console messages and every `.bat` file keep to
   ASCII characters, so their bytes are the same in any Windows code page. The rule allows UTF-8; it does not ask for
   non-ASCII text anywhere.
7. **Console and redirected output.** Each program's entry point sets its standard output and error to UTF-8
   explicitly, so the bytes do not depend on the platform or on `PYTHONUTF8`. A character that cannot be encoded is
   written as a visible backslash escape, never dropped or replaced by a question mark: this is the one place where an
   escape is preferred to a refusal, because a message that cannot be printed must not stop a job. A pipe that carries
   text between two project programs names UTF-8 at both ends; the worker pool's pipes are binary and carry no text.
8. **What the project does not control keeps its bytes.** The official pages and grabs the updater keeps, third-party
   files, the frozen history, `results/`, the sealed records and `GAIS/` are not converted or rewritten. The updater's
   own handling of what it downloads is not changed by this amendment.
9. **Git** keeps doing no conversion, as now.

## 3. What changes in the code (expected; settled in the build's slice S6)

- `src/research/reader.py` (an engine file): one decode of the results header uses `errors='replace'`; it becomes
  strict with a plain refusal.
- `deploy/compare_science_with_backup.py` (in no fingerprint): two decodes with `'replace'` become strict.
- `src/research/windows_text.py` (an engine file): its header still calls `.jsonl` the exception; corrected.
- The 24 places that name `ascii` are each classified: canonical or protocol text (stays ASCII, rule 5) or ordinary
  project text (becomes UTF-8). Few are expected to change.
- `deploy/file_form.py`: the checker also refuses invalid UTF-8, a byte-order mark and a NUL in a text kind, and knows
  the binary kinds.
- Each entry point (`research_command.py`, the reporting and deploy commands): rule 7.
- The words "CRLF and ASCII" in the coding practices, the handovers and the manual become "CRLF and UTF-8 without a
  byte-order mark".

The engine lines ride the multiprocessing design's one rebuild. They change no forecast, score or digest.

## 4. Tests

- Text with non-ASCII characters written and read back through each writer and reader of project text: the exact
  bytes, CRLF, no doubled carriage return, no byte-order mark.
- Invalid UTF-8, a byte-order mark and a NUL are each refused, with the file and the place.
- A record holding a non-ASCII value: its canonical bytes and digest are what they are today (escapes), and its line
  on disk is ASCII.
- On Windows (the owner's PC, at the qualification of the multiprocessing design): a program's output to the console
  and redirected to a file, bytes compared; a path with a non-ASCII character in a message.

## 5. A note on Excel

A CSV file without a byte-order mark that holds non-ASCII text can be misread by Excel when opened by double-click.
The project's CSV reports are ASCII today, and the workbooks are unaffected. No exception is made; if a non-ASCII
character ever reaches a CSV report, Excel's own UTF-8 import shows it rightly.

## 6. For the owner and the reviewer

- **For the reviewer:** rule 7's one escape (console output) against a strict refusal there; the list of section 3;
  anything the direction of entry 655 asked for that is missing.
- **For the owner:** ratification of rules 1 to 9 as an amendment of RAT-49, with the multiprocessing design or apart
  from it.

END.
