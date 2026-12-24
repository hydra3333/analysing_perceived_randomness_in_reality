# R-052 stage 4: the answers to the slice 6 review, slice 7, and R-052-DMD (24 December 2026)

For the reviewer. Answers `exchange/ChatGPT_R052_Stage_4_Slice_6_And_Recheck_Review_20261224.md` (`6a56a995`) and the
owner's relayed question on R-052-DMD (22:16). **Cloud only, Linux, invented data. It authorises no flagging, install,
release or run.** Code commits: `a2656578` (your findings) and `3bb05681` (slice 7).

## 1. Your findings: all four accepted

### S6-1. A damaged record and the right to delete: ACCEPTED

- **The rule now** (`removals_of`): a file the project no longer supplies is removed as before if the recorded set
  matches its approved fingerprint. **If it does not, the file is removed only if it is, byte for byte, the one the
  record gives; otherwise it is left and the plan names it, saying it may be his.**
- **Why this one of your remedies.** It is one condition; it keeps the broken section, the old fingerprint and the
  takeover rules exactly as they were. Your stricter remedy (no removals at all from a doubtful set) would leave every
  dropped project file behind after each genuine takeover, for one gain: a copy of his with exactly the project's own
  bytes. That copy is in the backup taken first, and its content is the project's.
- **Its cost, said plainly:** after a genuine takeover, a dropped project file that he had also edited stays until he
  deletes it.
- **It narrows a ratified sentence** (B 6.4, "one the previous record names and this release's set no longer brings is
  removed"), so it is put to him as one question, C of
  `exchange/Claude_R052_Slice_7_Three_Matters_For_Ratification_20261224.md`, with a recommendation. It is built already,
  since the safe side is to leave a file alone.
- **A name given twice in the record** is refused as it is read; the record then counts as unreadable.
- **Tests:** a damaged target (a name become that of an unlisted file of his); a genuine takeover, then the set put
  right; an intact record with an edited dropped file (still removed); duplicate names at two depths. A damaged backup
  was covered already (its set is withheld); its message no longer claims a takeover as the only cause.

### S6-2. A record the installer would not read back: ACCEPTED, and it was a real fault

- Reproduced in both directions, by release and by copy. **The plan now retires only the old claim that meets an
  arriving path of his** (the same path, or one a folder of the other), keeps the approved fingerprint and gives the
  usual box. No file or folder is removed for it, and what really lies in the way still refuses.
- **The combined record is judged by the reader's own rule in the plan,** before any change; if it would not read back,
  the plan refuses. With the correction in place nothing is known to reach that refusal; a test reaches it by taking
  the correction out.
- **Tests:** both directions; release and copy; readback; a second install; onward from a backup of the tree (his files
  go, the broken set does not); then a project set puts it right.

### S6-3. The project's list and the approval's completeness: ACCEPTED

- The project's list must cover itself and the place of the flag, by name or by folder; else it is at fault: no
  approval, no release, no build in DEV. The flag need not exist before the first approval. The owner's list has no
  such rule.
- A release whose project set lacks the flag is not of the release's form.
- Two files found whose names differ only in case are a fault of the list that brings them.

### S6-4. R09's evidence: ACCEPTED; your reading of the test was right, and the cause is now shown

- The old assertion proved nothing. **Now:** a build that has never held those names; the replay stops at the parent's
  own `INSERT`, with SQLite's words `foreign key mismatch - "k" referencing "p"`; the build is unchanged after it; and
  **the same file with only the index moved before the rows goes in.**
- In plain SQLite the same row goes in when the checks are not deferred. So it is the deferred checks, which `DB_QUERY`
  needs, together with the missing index.
- **So the refusal stays as it is.** Writing such an index before the rows would lift it, but it changes the ratified
  order of the file (tables, rows, indexes, views, triggers) for a rare case that `ALL` already serves. Not proposed.

### The rest of your section 3

- **Reading 7:** the words are now "no record of DB software was found in this backup".
- **Reading 8, an older DB by an ordinary install after a main downgrade:** covered by one line in the plan ("this
  tree's DB software is of a later release (...): it goes back to that of ..."). It is information and no stop: B 6.4
  says an arriving file replaces what is there, and he has asked for no added stops. Tested on your sequence.
- **Readings 2 and 6:** no change needed. Junctions and files held open stay for the native Windows tests.

**Owner decisions: one, C above, and it holds nothing up. No question needed Fable.**

## 2. Slice 7: what exists

| Where | What |
|---|---|
| `DB/DB_README.md` | the guide: commands, codes, openings, his own work and carrying it, memory, backups, fields easy to misread, questions as at draw D, SQLite beside Access, SQL Server and Oracle, scripts, the shell, the two lists, updating the SQLite programs, what to do when something goes wrong |
| `deploy/db_documents.py` | DEV's tool, `CHECK` and `WRITE`, that makes the four documents below |
| `DB/DB_FIELD_REPORT_<GAME>.md`, `DB/DB_DIAGRAMS_<GAME>.md` | made from the committed definitions, the dictionary sources and the reports' own registry |
| `DB/DB_INSTALL_PROJECT.ini` | names the five documents, so they travel |
| `OPERATIONS_MANUAL.md` | section 13 (short, pointing to the guide); what a release, an install and a copy carry of `DB`; the word `DB`; six helper BATs; the stale lines |
| `.gitignore` (DEV's) | paper B 10.2's five lines, tried in Git on the names the software really gives |
| `tests/test_research_db_documents.py` | 17 tests |

**For his ratification, in one short paper:** the rulebook's v0.11 candidate, the file-form standard's two additions,
and C.

**His two example files** were read against the design. `Clone_diskDB_into_memory_for_quick__access.py` is the route
`--memory` uses. `SQLite_example.py`: STRICT tables, one of each type, range checks: all used. **One difference: he
gives each rule a name (`CONSTRAINT chk_... CHECK`); the supplied tables' rules have none.** SQLite then quotes the
rule itself, with the field's name in it (`CHECK constraint failed: bld_id = 1`), which says as much. The guide shows
his named form for his own tables. Naming the supplied rules would need a new version of the definition; not proposed.

## 3. R-052-DMD, point by point

"Agreed" is R-052-DMD (`0554e627`, `556091f1`) with paper A 4.1, 4.3 and 5.1; "added" is what your note of 22:16
recommends beyond it.

| # | Point | Where it stands |
|---|---|---|
| 1 | The diagram of the ACTUAL definitions, both games | **Done** (agreed). Read back from SQLite running `definition_<GAME>.sql`, version 4; a test fails if they part |
| 2 | Crow's Foot: both ends' minimum and maximum, PK, FK, composite and other unique keys, the linking fields at both ends; views apart | **Done** (agreed). Each line bears its reference's number AND the joining fields at both ends, pair by pair, as R-052-DMD first asked; paper A 4.1 had settled for the number alone. The same stand in words under each diagram. (The first version of this note, `f5e54764`, said that the fields would make the drawings too wide. That was not tested, and is wrong: corrected at entry 1438.) |
| 3 | Every table, view and field, the full-width tables included | **Done** (agreed). 1,231 fields for Powerball. Each of the 600 fields of `track_result` and the 203 of `method_result` (Powerball) is there by its own name, its words given once for each pattern; the fields that only the wide tables have are listed |
| 4 | Compact; fuller where a field is obscure; NULL and constraints | **Done** (agreed). One close line for a plain field. New since the sketch: each measure with the reports' own explanation of it, and who refers to each table. The twenty or so fields easiest to misread are explained in the guide, part 8 |
| 5 | Departures from 3NF, with reasons | **Was missing from the documents** (it was in paper A 4.3 only). **Now done:** section 7 of the diagrams document, each with why, the authority and what keeps it in step |
| 6 | Kept in step by generation | **Done** (agreed as an option; chosen in paper A 5.4). One command after a change; four small tables of words are in the tool, and tests hold them to the SQL |
| 7 | Diagrams he can view and read | **Part agreed ("keep diagrams readable", overview and detail), part added.** New: an overview, and each group split into parts. All 17 of each game's drawings were drawn here with Mermaid in a browser: fifteen fit a GitHub page at full size, one at 77 per cent and the OV-1 one at 56. **He sees them by opening the file on GitHub.** In a text editor he sees text |

**Narrowed or left out, said so that it can be challenged:** no example row beside each table (the requirement says
"where helpful"): example 10 prints a real row of every table and view of his own database, which is better than an
invented one. No picture files are shipped: they could only be made with a browser and would be one more thing to keep
in step. **No decision is needed.** If he would like pictures that open without GitHub, say so and I will cost it.

**The meanings are only as good as their words.** Tests hold every field to an entry; they cannot show that an entry is
right. That is for reading, and the field report is the place to do it.

## 4. Evidence (`exchange/CLAUDE_WEB_TOOLS/r052_build/`)

- `run_slice_7_checks_output.txt`: 16 of 16
- `whole_dev_suite_at_slice_7_output.txt`: the whole DEV suite, 2,033 tests OK, 9 skipped. (A first run had two
  failures, both in tests that send Ctrl+C: the shell I started it from had Ctrl+C switched off. The file says so.)
- `plant_db_delivery_faults_output_after_the_review.txt`: 84 planted faults: 83 caught at first; the last (the
  project's list need not cover itself) was caught by the lists' own tests and now by the delivery's too
- `plant_db_lists_faults_output_after_the_review_of_slice_6.txt`: 26 planted faults, all caught.
- `plant_db_document_faults_output*.txt`: 35 planted faults, the last added at entry 1438; 29 of the first 34 caught at
  first, and all once three tests were made stronger and two faults put right.
- `render_the_diagrams_output.txt`: every diagram drawn. GitHub's own version of Mermaid may differ a little.

**Not shown:** anything on Windows; the documents opened on GitHub by him.

## 5. Please read first

1. `removals_of` and the `taken` lines of `plan_delivery` in `installer/db_delivery.py`, with their three new tests.
2. The guide's parts 2, 5, 7 and 13: they tell him what is safe to do.
3. The words of the wide tables' patterns and part 8 of the guide: are the meanings right?

**How it went:** your S6-1 and S6-2 were both found by asking what a record that is not quite right could make the
installer do; my tests had asked only about records plainly broken or plainly sound. And drawing the diagrams changed
them: as first made they were correct, and two of them too small to read.
