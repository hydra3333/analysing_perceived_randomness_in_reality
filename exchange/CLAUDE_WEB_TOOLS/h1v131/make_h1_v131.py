"""Make H-1 v131 and its introductory blurb from v130, by named replacements, each found exactly once. Every check
is made before anything is written. Run from the repository root:  python3 make_h1_v131.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZG. Since H-1 v130: a new Claude chat; slices 2 and 3 built; DB_BUILD makes a database (1417 to 1424)

**Read sections 6ZE and 6ZF first. This section says who is building, under what arrangements, where each slice
stands, and what the next slice needs. The build plan's section 5 table
(`exchange/Claude_R052_Stage_4_Build_Plan_20261224.md`) is kept up to date at every commit and is the place to look;
the decision log's last entry is the authority.**

- **THE TAKEOVER (entry 1417; 24 December, 07:36 to 07:57).** A new Claude web chat took over from H-1 v130. The
  reviewer assessed it and recommended acceptance with adjustments (kept word for word in
  `exchange/Owner_Relayed_ChatGPT_H1_v130_Takeover_Assessment_20261224.md`). **The owner's words:** "i approve
  reviewer's recommendations/adjustments to you particularly the reading instructions, on the basis that doing so
  will lead to a better quality outcome for this project. go to "On your word" steps, noting that I will soon be out
  for several hours." **What that settled, and still holds for whoever builds next:**
  - the whole of stage 4 through slices 2 to 7, with no GO between slices; the GO of entry 1413 is not asked for
    again;
  - the reviewer's reviews (after slices 2, 4, 5 and 6, and of the whole before any trial) are **opportunities, not
    gates:** prepare the material for it and carry on;
  - **the owner is told before slice 6's installer commit: a notification, with no wait for an acknowledgement.**
    Tell him then what it means for him: once the installer's files change on `main` and he pulls,
    `Make_Release.bat` refuses until `Make_Installable.bat INFRA` is run again, and running that approves the
    installer change for release; so the reviewer's reading of slice 6 is best in hand before he flags INFRA;
  - a design question the build raises is recorded, flagged for Fable and for him, and unaffected work goes on;
  - **the reading of section 0 is taken progressively, each part before the slice that rests on it, and reading not
    yet done is carried by name and never shown as done** (the list is below);
  - static reading, cloud tests, native Windows tests and operational evidence are kept apart in every record;
  - nothing narrowed, dropped or reread by accident, and equally no new approvals, registers, restrictions or
    machinery.
- **SLICE 2 IS BUILT (entries 1418 and 1419; commits `31c6b224`, `7994ebd6`).** In `a_p_r_i_r_DEV/DB/system/`:
  `definition_<GAME>.sql`, **definition version 4** (`PRAGMA user_version = 4`; the facility's mark
  `PRAGMA application_id = 1378891058`, the letters R052): 38 STRICT tables and 17 views in each game; Powerball
  1,231 fields, Oz Lotto 990. `check_<GAME>.sql`: 25 check queries, each "Must return no rows."
  `dictionary_<GAME>.txt`: the dictionary's one source. `db_report_fields.py`: the rule that turns a CSV heading
  into a field (the table's three letters first; `.` and `-` become `_`; a sort's rank and tags are
  `<acr>_RANKING_<sort>` and `<acr>_RANKTAGS_<sort>`; five dispositions KEY, ONCE, VALIDATED, NOT IMPORTED, ROW).
  `db_dictionary.py` and `db_checks.py`: the two readers. In `deploy/`: `db_definitions.py CHECK | WRITE`, DEV's
  tool: the two wide tables and four tall views lie between lines "GENERATED: BEGIN" and "GENERATED: END" and are
  made from the reporting part's own columns, never edited by hand; a new report column with no dictionary entry
  is refused. `deploy/file_form.py` gained one line (`.sql` is project text, CRLF). **A note for the reviewer, with
  four questions, none of which holds the build:**
  `exchange/Claude_R052_Stage_4_Slice_2_For_Review_20261224.md`. No review of it had come back when this was
  written.
- **SLICE 3 IS BUILT (entries 1420 to 1423; commits `f0f780f8`, `4a939b91`, `390d68c7`, `c639ca24`): a database of a
  game can be built from a tree's stored science.** In `a_p_r_i_r_DEV/DB/`: `DB_BUILD.bat POWERBALL | OZLOTTO |
  BOTH` and `DB_INSTALL_PROJECT.ini` (the project's list; it names what exists so far and grows with slices 5 and
  7). In `DB/system/`:
  - `db_acceptance.py`: the roster made by the loader itself (included; omitted and why; faults) and the five
    conditions of acceptance, the job log judged at the accepted last draw;
  - `db_rows.py`: every source file read whole into rows, every key placed or refused, handed over a source at a
    time (`science_parts`); each of its 25 refusals says which of the design's five kinds of finding it is;
  - `db_reference.py`: the game's own rows (the game, its barrels, the fair reference, the registry of measures,
    sorts and events), each chance an exact fraction kept twice;
  - `db_software.py`: the project's database software of a tree and its fingerprint (in DEV the files the project's
    list names, as they stand; in a QA or a PROD the set that `records/INSTALLED_DB.json` names, checked whole);
  - `db_fit.py`: the reports' columns against the definition, and the reviewed functions against known answers;
  - `db_writer.py`: the new file (never over another; no journal while loading; double-quoted strings refused),
    the rows, `supplied_object` and the dictionary, the checks, the read-only confirmation, the rename that cannot
    replace a file;
  - `db_build.py`: the command (the start of every command of a tree; each game by itself; the validation report
    beside the database; a failed build leaves no database and `DB_<GAME>_FAILED_<stamp>.build_report.txt`; exit
    codes 0, 2 and 3).
  **Tests** (`a_p_r_i_r_DEV/tests/test_research_db_*.py`): lists 20, definitions 26, checks 12, acceptance 17, rows
  16, reference 6, build 32; all pass in the cloud. **Planted faults, each caught, with their scripts and outputs**
  in `exchange/CLAUDE_WEB_TOOLS/r052_build/`, where `run_slice_3_checks.py` runs every check of the slice
  (`--quick` leaves out the long sets). **Nothing has run on Windows or in a tree of the owner's.**
- **WHAT WAS READ, AND THE READINGS TAKEN, ARE WRITTEN DOWN:** for slice 2 in entries 1418 and 1419 and the review
  note; for slice 3 in `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` (the shapes of every file
  the loader reads; what the writer needed; fifteen readings in its section 8). **Open questions for the reviewer,
  none holding the build:** the four of the slice 2 note; whether the loader should work the main and Powerball
  matches out afresh; whether `counted_from` is always E + 1; a ledger whose earlier lines cannot be stored (the
  loader stops; S2 would let research run).
- **INTERIM STATES, each until its slice.** The report tables are empty and every validation report says so at its
  head (slice 4). `dic_report_words` is empty (slice 4). No QA or PROD has `records/INSTALLED_DB.json` until slice
  6's installer writes it, so a build there refuses. DEV's `.gitignore` has no line for databases yet (slice 7):
  **a database built in DEV before then would show in Git as a new file, and must not be committed.** What the
  start of a build says about how long it takes is provisional until the trial.
- **NEXT: SLICE 4, the loader of the reports** (paper A 7.2A and 7.3; the coverage paper's section on reports).
  Reading owed first: S4 of the integrated design again, beside `reporting/inventory.py`, `report_job.py`
  (`scored_draws`, `make_rankings`, `expected_files`, `RankingPlan`), `ranking_reports.py`, `method_reports.py`,
  `hit_rates.py`, `track_table.py`, `report_settings.py` and `printouts.py`. To build: the inventory and
  `report_endpoint` (every draw of the database, eligible or not); `report_coverage` (one row for every draw and
  kind, with the reason a report is not loaded); each CSV's seven checks on the whole file before a row is
  written; the wide tables through the rule of `db_report_fields`; the owner's rule applied to the rows kept; the
  report checks added to `check_<GAME>.sql` (its header says they are still to come: take that line out);
  `dic_report_words` from the column guides; and the head of the validation report (the "RANKING REPORTS LOADED /
  NOT LOADED" block of 7.3, in place of `db_build.REPORTS_HEAD`). `db_build.inventory_state` is the small start of
  it. Then the material for the reviewer's review after slice 4.
- **THEN** slice 5 (working in it: the status lines, `DB_QUERY.bat`, `DB_SAVE.bat`, `DB_OPEN.bat`,
  `DB_PYTHON.bat` and the helper, the examples), slice 6 (delivery, in one commit, the owner told first) and slice 7
  (the documents). **The whole DEV suite has not been run in this build** (assessed each time: new files in the
  database's own folder and among the tests; one line of `deploy/file_form.py`). **It is due before slice 6's
  commit and at the end.**
- **READING DONE AND READING STILL OWED, by name.** Done in full: both ratified papers with their lists of
  differences, examples and tests; the coverage paper v0.5; the file-form standard with its amendment; the frame
  v0.9 r2; S1, S2, S3, S4, S5 and S6 of the integrated design; DEV's README; the code named in the notes. **Owed:**
  before slice 4, S4 again beside the reporting code; before slice 5, paper B sections 4, 5 and 11 again with the
  settings, command, lock and backup provisions; before slice 6, S7 and S8, the amendments RAT-164 to RAT-171, the
  requirements baseline, the manual's sections 10 and 11, and paper B section 6 and 9 again beside `installer/`
  and `deploy/`; entries 956 to 1114 as their subjects arise (their headings and six entries read so far); the
  research papers of section 0 item 8 when research resumes.
- **KNOWN AND WAITING, none forgotten:** the manual says five helper BATs (there are six) and has three stale lines
  (slice 7); the local runner's rulebook v0.10 places QA on `T:` (its next version, with the four ratified lines,
  comes before the first runner task and needs the owner's ratification); the file-form standard's amendment for
  `.sql` (slice 7, for ratification); DEV's ignore lines (slice 7); the field reports and diagrams made from the
  definitions as built (slice 7); the types of 13 views' fields observed with the loader's tests; the owner's two
  SQLite example files in the repository root left alone, to be checked that they ask for nothing the design
  dropped.
- **How the work is recorded, as the owner asked:** a code commit says "coding practices met" or lists its
  exceptions; a records commit follows it and names its hash; every check called executed has its script and
  printed output in `exchange/`; each record lists the differences from what he decided or was shown. Commits are
  by named paths, after a fetch and a look.
- **The model.** This chat's session reports Fable 5.2. The build is Opus work by his standing instruction; he was
  told so before his word (entry 1417), and Claude cannot see which model he selected. No question has arisen that
  needed Fable.
- **Entry 1424:** this handover.

"""

HEADER = f"""# H-1 v131 - the Claude web chat's handover (H-1 v130 with section 6ZG: R-052 stage 4, slices 2 and 3 built)

Version v131, 24 December 2026, {CLOCK}: H-1 v130 with a new section 6ZG (entries 1417 to 1424) and its stale lines
put right: sections 0 (the manual's count of methods; a line on the build's own reading), 5 (the state of the
results), 6ZF (its "next" is now history), 7, 8 and 9 now give **a new Claude chat since entry 1417, accepted by the
owner with the reviewer's adjustments; R-052 stage 4: slices 1, 2 and 3 of 7 built, so that `DB_BUILD.bat` makes a
database of a game from a tree's stored science (tested in the cloud only); NEXT, slice 4, the loader of the
reports**. Nothing else changed. Read 6A to 6ZG after section 6. **Status: RATIFIED under RAT-153** as committed.
Written by the Claude chat that took over at entry 1417, in a session that reports Fable 5.2.

H-1 v130's header, kept: Version v130, 24 December 2026, 01:00: H-1 v129 with a new section 6ZF (entries 1413 to 1415)
and its stale lines put right: sections 7, 8 and 9 now give **the owner's GO for R-052 stage 4, "large code only"
while he is away; the build plan of seven slices; slice 1, the reader of the two lists, built; NEXT, slice 2, the
definitions**. Nothing else changed. Read 6A to 6ZF after section 6. **Status: RATIFIED under RAT-153** as
committed. Written by the Claude chat that took over at entry 1181, on Opus 5.6.
"""

# (old, new): each old is in v130 exactly once.
REPLACEMENTS = [
    ("""# H-1 v130 - the Claude web chat's handover (H-1 v129 with section 6ZF: R-052 stage 4, the build, under way)

Version v130, 24 December 2026, 01:00: H-1 v129 with a new section 6ZF (entries 1413 to 1415) and its stale lines put
right: sections 7, 8 and 9 now give **the owner's GO for R-052 stage 4, "large code only" while he is away; the build
plan of seven slices; slice 1, the reader of the two lists, built; NEXT, slice 2, the definitions**. Nothing else
changed. Read 6A to 6ZF after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat
that took over at entry 1181, on Opus 5.6.
""", None),
    ("""Appendix A every command; Appendix B the methods (all 104,
   with E_077, item 38), and""", """Appendix A every command; Appendix B the methods (all 106, in
   40 families), and"""),
    ("""10. `a_p_r_i_r_DEV/README.md`, then the code in `a_p_r_i_r_DEV/src/research/`, `installer/` and `deploy/`.
""", """10. `a_p_r_i_r_DEV/README.md`, then the code in `a_p_r_i_r_DEV/src/research/`, `installer/` and `deploy/`.
11. **While R-052 is being built (section 6ZG):** the build plan,
    `exchange/Claude_R052_Stage_4_Build_Plan_20261224.md`, whole; the two ratified papers of section 6ZE; the
    reading notes `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md`; and the code in
    `a_p_r_i_r_DEV/DB/system/`. With the owner's approval (entry 1417) the rest of this list may be read
    progressively, each part before the slice that rests on it; section 6ZG says what is done and what is owed.
"""),
    ("""- **State of the results:** at this writing the owner's ordinary runs have results through **Powerball 1596 and
  Oz Lotto 1713** (the owner's file copies of 18 December); 104 forecasts per game await the next draw. (At 13
""", """- **State of the results:** when last looked at, DEV and the 3900X's PROD had results through **Powerball 1596
  and Oz Lotto 1714** (entries 1377 and 1378), with 106 methods in every tree (entries 1340 and 1343); QA and the
  i5's PROD were not looked at since. (At 18 December: Powerball 1596 and Oz Lotto 1713, 104 methods. At 13
"""),
    ("""- **NEXT: SLICE 2, the definitions.** `DB/system/definition_<GAME>.sql`""",
     """- **(Now history: slices 2 and 3 are built; section 6ZG.) NEXT: SLICE 2, the definitions.**
  `DB/system/definition_<GAME>.sql`"""),
    ("""## 7. Where everything is
""", SECTION + """## 7. Where everything is
"""),
    ("""the sketch and every check under `exchange/CLAUDE_WEB_TOOLS/r052/`; the reviewer's reviews `exchange/ChatGPT_R052_*` |
""", """the sketch and every check under `exchange/CLAUDE_WEB_TOOLS/r052/`; the reviewer's reviews `exchange/ChatGPT_R052_*`; **the build (stage 4):** the plan `exchange/Claude_R052_Stage_4_Build_Plan_20261224.md` (its section 5 says where each slice stands); the code `a_p_r_i_r_DEV/DB/` (`DB_BUILD.bat`, `DB_INSTALL_PROJECT.ini`, `system/`), `a_p_r_i_r_DEV/deploy/db_lists.py` and `db_definitions.py`, the tests `a_p_r_i_r_DEV/tests/test_research_db_*.py`; the evidence `exchange/CLAUDE_WEB_TOOLS/r052_build/`; the notes `exchange/Claude_R052_Stage_4_Slice_2_For_Review_20261224.md` and `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` |
"""),
    ("""**0. Now (entry 1415): R-052 stage 4, the build, is under way on his GO; see 6ZF.** All four trees hold 106 methods
""", """**0. Now (entry 1424): R-052 stage 4, the build, is under way on his GO: slices 1, 2 and 3 of 7 are built
(`DB_BUILD.bat` makes a database of a game from a tree's stored science; tested in the cloud only), and slice 4, the
loader of the reports, is next; see 6ZF and 6ZG.** All four trees hold 106 methods
"""),
    ("""1. **R-052 (sections 6ZA to 6ZF).** Stages 1, 2 and 3 are done:""",
     """1. **R-052 (sections 6ZA to 6ZG).** Stages 1, 2 and 3 are done:"""),
    ("""   decision on the installer change.** **Stage 4, the build, is under way on his GO (section 6ZF);** then
""", """   decision on the installer change.** **Stage 4, the build, is under way on his GO (sections 6ZF and 6ZG);** then
"""),
    ("""   investigations. Sections 6ZE and 6ZF say what to read and where it stands. Only the build is authorised. The
""", """   investigations. Sections 6ZE, 6ZF and 6ZG say what to read and where it stands. Only the build is authorised. The
"""),
    ("""- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1416 (1415 records this handover,
  v130); the next free RAT is RAT-194;
""", """- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1425 (1424 records this handover,
  v131); the next free RAT is RAT-194;
"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v130: for a new Claude chat (paste everything below the line)",
     "# Introductory blurb for H-1 v131: for a new Claude chat (paste everything below the line)"),
    ("""The previous Claude chat left you a handover, H-1 v130: doc/HANDOVER/Claude_Primary_Handover_H1_v130.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6ZF added on 13 to 24 December).
Its sections 0 to 10 and 6A to 6ZF are current; its Appendix H keeps the previous handover's history unchanged.

WHERE THINGS STAND (24 December 2026, 01:00):""",
     f"""The previous Claude chat left you a handover, H-1 v131: doc/HANDOVER/Claude_Primary_Handover_H1_v131.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6ZG added on 13 to 24 December).
Its sections 0 to 10 and 6A to 6ZG are current; its Appendix H keeps the previous handover's history unchanged.

WHERE THINGS STAND (24 December 2026, {CLOCK}):"""),
    ("RESEARCH (H-1 v130 sections 6A to 6ZF):", "RESEARCH (H-1 v131 sections 6A to 6ZG):"),
    ("""approval between slices, commit each slice when its tests pass, and do not ask me for the GO again. The build plan
is exchange/Claude_R052_Stage_4_Build_Plan_20261224.md; H-1 v130 section 6ZF says which slice is next and section
6ZE what must not be lost. Tell me before any installer file changes. No install, release, trial or run in a tree
of mine is authorised.""",
     """approval between slices, commit each slice when its tests pass, and do not ask me for the GO again. The build plan
is exchange/Claude_R052_Stage_4_Build_Plan_20261224.md, whose section 5 says where each slice stands. SLICES 1, 2
AND 3 OF 7 ARE BUILT: DB_BUILD.bat makes a database of a game from a tree's stored science, tested in the cloud
only, never yet on my PCs. SLICE 4, THE LOADER OF THE REPORTS, IS NEXT. H-1 v131 section 6ZG says what is built,
what the next slice needs and what reading is still owed, and section 6ZE what must not be lost. On 24 December I
approved the reviewer's adjustments to the takeover (decision log entry 1417) and they still hold: the reviewer's
reviews are opportunities, not gates; the reading of section 0 may be taken progressively, each part before the
slice that rests on it, and reading not done is never shown as done; a design question the build raises is recorded
and flagged for Fable and for me while unaffected work goes on. Tell me before any installer file changes (tell me;
do not wait for my answer). No install, release, trial or run in a tree
of mine is authorised."""),
    ("""DO THIS FIRST, and nothing else: add the repository (you will need push access), then read H-1 v130 and the documents""",
     """DO THIS FIRST, and nothing else: add the repository (you will need push access), then read H-1 v131 and the documents"""),
    ("HARD RULES, binding now (H-1 v130 section 2 has them in full):",
     "HARD RULES, binding now (H-1 v131 section 2 has them in full):"),
    ("(H-1 v130 section 9). Each code commit says", "(H-1 v131 section 9). Each code commit says"),
]


def crlf(text: str) -> str:
    return text.replace('\n', '\r\n')


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v130.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    text = old
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, HEADER if after is None else after)
    blurb_old = (FOLDER / 'Claude_Primary_Handover_H1_v130_introductory_blurb.md').read_bytes().decode('ascii')
    blurb = blurb_old.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    left = [line for line in blurb.split('\n') if 'v130' in line]
    assert not left, left
    for name, made, was in (('handover', text, old), ('blurb', blurb, blurb_old.replace('\r\n', '\n'))):
        assert made.isascii(), name
        was_lines = set(was.split('\n'))
        long = [line for line in made.split('\n') if len(line) > 120 and not line.startswith('|')
                and line not in was_lines]
        assert not long, (name, long)
    targets = (FOLDER / 'Claude_Primary_Handover_H1_v131.md',
               FOLDER / 'Claude_Primary_Handover_H1_v131_introductory_blurb.md')
    assert not any(path.exists() for path in targets)
    targets[0].write_bytes(crlf(text).encode('ascii'))
    targets[1].write_bytes(crlf(blurb).encode('ascii'))
    print(f'written: {targets[0].name} ({len(text.splitlines())} lines; v130 had {len(old.splitlines())}) and its '
          f'blurb ({len(blurb.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
