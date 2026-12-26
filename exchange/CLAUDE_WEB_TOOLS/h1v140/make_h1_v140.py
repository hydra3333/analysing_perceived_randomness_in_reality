"""Make H-1 v140 and its introductory blurb from v139, by named replacements, each found exactly once. Every check
is made before anything is written. Run from anywhere:  python3 make_h1_v140.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZP. Since H-1 v139: STAGE 7's FIRST LOOK; EVERY COMMAND SHOWS ITS TIMES; FUTURE METHODS, THE LISTS (1473 to 1487)

**This is where the project stands. Read it first, then the lists paper it names.**

- **STAGE 7 BEGAN; ITS FIRST LOOK IS A NULL AND HE CLOSED IT.** "Rank the rankings": do the leaders of any ranking
  measure do better at the NEXT draw than the luckiest of so many would by luck? No, in either game (entry 1474;
  `exchange/CLAUDE_WEB_TOOLS/r052_stage7_rank_the_rankings/`; his outputs
  `exchange/Owner_R052_Stage_7_Rank_The_Rankings_*`).
  His words: "no that line of enquiry is completed unless something else arises." On disk against in memory: memory
  reads about twice as fast and costs a load; his slow first run was a cold disk (entry 1476).
- **R-056 AND R-055 ARE DONE IN DEV** (`260b5c58`, `bf7d52d3`; entries 1475, 1477): every command shows when it
  started, when it ended and how long it took (`DB/system/db_times.py`; the ten launchers; the installer by
  `installer/start_programs.py`); the installer's backup thread is put right. No engine file changed: nothing is
  recalculated. Fingerprints in DEV: engine `821891e4459b`, updater `643fb965d5b3`, reporting `570792214c17`, root
  files `6041faacccd5`, installer `f091bc185ed6`, database software `c887424d3181` (52 files; 53 with its flag).
  **HE BEGAN A RELEASE ("i'll release now", flags `7ca343ab`): its name and QA's install screen have NOT been seen.**
  Ask him. Expected at install: infrastructure 8 files, DB 5 replaced, nothing calculated again. The reviewer has
  not read `260b5c58` or `bf7d52d3` (an installer change among them): Claude recommended its reading before the
  PRODs; his call. Seen on native Windows so far: `DB_PYTHON.bat`'s times only.
- **FUTURE METHODS (the roadmap's stage 6): THE LISTS ARE DECIDED. THE ONE PAPER:**
  `exchange/Future_Methods_Plan_And_Lists_v0_5_20261226.md` (v0.1 to v0.4 beside it show how it got there). Read its
  sections 0, 1, 4, 8 and 9 before saying anything about what is on a list.
  - **His rule (18:33, 26 December):** what is installed stays "as "sunk cost"" and keeps running; a new or parked
    idea is weighed by how like it is to something installed and goes "to be developed" or "considered but
    discarded". At 18:58 he added a third list, "Studies to perform" (a look that is not a ranking method).
  - **The map of the methods** (he ran it; `exchange/Owner_R052_Stage_7_Map_Of_The_Methods_*`): about 17.6 voices
    among the 106 methods in Powerball and 15.5 in Oz Lotto; plain counting gives more than half the order of 32
    methods. It informs novelty; it decides nothing (the reviewer; agreed).
  - **Studies to perform, nine, in order of work, none waiting on another:** S1 the numbers' co-movement
    (random-matrix; with an explicit test of the frequencies, and ink and mass); B3 rack neighbours (with E_32's
    within-draw question); B1 all the methods as one bet; BE the barrel echo (Powerball only); B2 the hot patch
    with CG1 (the gauge); FP orders of values that never occur (his Method B's unbuilt part, on its own series
    only); S2 linear rules in four named parts; S4 harmonic analysis on the slice with CG3; S3 shape, last.
  - **To be developed, six:** the Baum-Welch hidden-state model (his "a named later step"); a model that subtracts
    (a Born machine); R-042; R-047; R-050 (his favoured lead); CG2 (placed by him: "we err on the side of unknowing
    OK-ness in this instance and include it"). No study's result is a condition for any of them.
  - **Considered but discarded, twenty-two,** each kept with its reason and what is forgone, reopened on his word.
    At 21:38 he sent the incoming leads that were not moved there "if you concur"; Claude concurred for all but two.
  - **HELD FOR HIS WORD, two (the paper's decision E, NOT YET ANSWERED):** priorities C (the space-time block by
    non-local means), to be weighed with his image-diffusion idea; and E_54's wider question (an outside
    observable assigned to a draw number), which he chose at 21:03 to keep.
  - **The reviewer has not read v0.5.** It had recommended leaving the unmoved leads incoming; the discards are the
    owner's decision. Its papers: `exchange/ChatGPT_Future_Methods_Brainstorm_Turn_1_20261226.md`, `..._Turn_2_...`,
    `exchange/ChatGPT_Incoming_Leads_Placement_Turn_2_20261226.md`.
- **NOTHING OF IT IS DESIGNED, SPECIFIED, BUILT OR RUN.** The first step that starts any work is his GO for S1's
  short design note. **Every study's statistical design is Fable's: pause and tell him.** Sizes so far are on
  invented draws only (`exchange/CLAUDE_WEB_TOOLS/four_areas/`): S1 sees only gross, steady, linear structure (a
  favoured half about 1.9 times as likely, at Powerball's length).
- **THE HISTORY'S LENGTH: about 450 Powerball and 240 Oz Lotto draws under the present rules.** 1597 and 1714 are
  draw NUMBERS. Claude wrote "1,600 draws" on 26 December and the reviewer caught it. Do not repeat it.
- **NEXT, HIS OWN IDEA, TABLED AND NOT YET ASSESSED:** an adaptation of the image-diffusion technique, borrowing
  "only the formable set of matrices possible in a draw" (MATRIX_A's layouts; nothing halted is reopened). The
  layouts by its definition: Powerball's main barrel (35) 11 shapes, 1x35 to 35x1; its Powerball barrel (20) 8;
  Oz Lotto (47) 13, 1x47 to 47x1 (`exchange/CLAUDE_WEB_TOOLS/matrix_layouts/`). Weigh priorities C with it. Fable's.
- **THE LOCAL RUNNER'S RULEBOOK IS v0.13** (RAT-198 and RAT-199, entries 1485 and 1487): a task may copy, by
  reading, DEV's results databases into the scratch folder and work on them there with named scripts; a companion
  file of SQLite beside a database is always a STOP. No free session; the real trees' databases are never opened
  where they lie. The first task that copies one says that the database is closed and left alone during the copy.
  The web chat cannot reach his databases, and DEV's results are not in Git: a look at real draws needs his PC.
- **Claude's own slips of 26 December, so that they are not repeated:** four times a commit went out before its log
  entry because the record refused an over-long line (each put right by a follow-up): run the record FIRST, and
  commit only if it succeeded. And three statements to him were too strong and were withdrawn in the record
  ("nothing in the catalogue asks it"; a null S1 "would settle" learned geometry; a study of the barrel echo is
  "far more sensitive"): say what was measured, and no more.
- **Open with him:** decision E above; the release's name and QA's screen; his answer on plainer one-line
  descriptions of the tables and views (asked once, unanswered); "blurb now" for the reviewer's reading of
  `260b5c58`, `bf7d52d3`, stage 6's parts B and C, and the lists v0.5. R-054 stays due before the next engine change.

"""

HEADER = f"""# H-1 v140 - the Claude web chat's handover (H-1 v139 with section 6ZP: stage 7's first look; future methods, the lists)

Version v140, 26 December 2026, {CLOCK}: H-1 v139 with a new section 6ZP (entries 1473 to 1487) and its stale lines
put right: sections 0 (item 11), 1 (the reviewer's handover; the runner's rulebook), 6ZO (its "next" is now history),
7, 8 and 9 now give **stage 7 begun and its first look closed as a null; every command shows its times; the future
methods lists decided by the owner (nine studies, six to be developed, twenty-two discarded, two held); NEXT, his
image-diffusion idea, and his GO for the first study's design note**. Nothing else changed. Read 6A to 6ZP after
section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417,
in a session that reported Fable 5.2.

H-1 v139's header, kept:
"""

MARK = 'Version v139, 26 December 2026, '
REPLACEMENTS = [
    ("11. **For R-052, now built and released (section 6ZO first, then 6ZG to 6ZN):** its guide",
     "11. **For where the project stands now, section 6ZP first, and the lists paper it names**\n"
     "    (`exchange/Future_Methods_Plan_And_Lists_v0_5_20261226.md`). **For R-052, built and released (section 6ZO,\n"
     "    then 6ZG to 6ZN):** its guide"),
    ("""**Its handover in force: H-2 v148, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v148_20261226.md`, `2587730c`,
  SHA-256 `7ef6815f236c64a497f2b8cc462a2300bc9ea7db2aa45645b123d9414c2008bf`;
  its blurb SHA-256 `c39f3e1ea0e971063e13915a39c420f0155d16fba880e1dea05a4a4f7a78f435`;
  recorded at entry 1468).""", """**Its handover in force: H-2 v149, or a later one**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v149_20261226.md`, `86018e42`,
  SHA-256 `8031b99d0866c8e01de46680856c5c8e6fcca957ece8c3bfc9819e7fcafa20ec`;
  its blurb SHA-256 `2b39d40f1a9710d8caa47d132a5c3f554fe13d0c85a081e4c794ca0ea09e1cb0`;
  recorded at entry 1488)."""),
    ("a local runner only, under its rulebook **v0.11** (RAT-195,",
     "a local runner only, under its rulebook **v0.13** (RAT-199; section 6ZP;"),
    ("- **NEXT: STAGE 7, THE FIRST INVESTIGATIONS, ON HIS WORD.** Section 0.9",
     "- **(Now history: begun; section 6ZP.) NEXT: STAGE 7, THE FIRST INVESTIGATIONS, ON HIS WORD.**\n  Section 0.9"),
    ("## 7. Where everything is\n", SECTION + "## 7. Where everything is\n"),
    ("(rulebook v0.11, RAT-195), `.claude/settings.json`", "(rulebook v0.13, RAT-199), `.claude/settings.json`"),
    ("(H-1 v139; H-2 v148 or later)", "(H-1 v140; H-2 v149 or later)"),
    ("""**0. Now (entry 1472): R-052 STAGE 6 IS CLOSED: the results database is built, whole and checked in all four trees.
NEXT: STAGE 7, THE FIRST INVESTIGATIONS WITH IT, ON THE OWNER'S WORD; see section 6ZO.** All four trees hold 106 methods
in 40 families; results through Powerball 1597 and Oz Lotto 1714 in each. The""",
     """**0. Now (entry 1487): THE FUTURE METHODS LISTS ARE DECIDED BY THE OWNER (nine studies to perform, six methods to be
developed, twenty-two leads discarded with their reasons, two held for his word); nothing of them is designed or run.
NEXT: his answer on the two held lines; his image-diffusion idea; then his GO for the first study's design note. The
release he began on 26 December (R-056, R-055) has not been seen installed. See section 6ZP.** All four trees hold 106
methods in 40 families; results through Powerball 1597 and Oz Lotto 1714 in each. The"""),
    ("""   **Left: stage 7, the first investigations, not begun, on his word** (the notes, section 0.9). The
""", """   **Stage 7, the first investigations, is begun:** its first look (rank the rankings) is a null and he closed it;
   what comes next is the studies of the lists (section 6ZP). The
"""),
    ("""3. **The leads list, for the owner's later review:** R-042 (repulsive clocks), R-047 (Orthogonal Pair Memory),
   R-048 (record envelope; the owner kept it parked on 18 December), R-050 (learned relational geometry), ideas
   7 to 10 of R-040, the unbuilt catalogue families.
""", """3. **The leads list: REVIEWED AND DECIDED on 26 December** (section 6ZP; the lists paper v0.5). R-042, R-047 and
   R-050 are "to be developed"; ideas 8, 9 and 10 of R-040 are in studies; R-048, idea 7 and the unbuilt catalogue
   families are "considered but discarded", each with its reason; two lines are held for his word.
"""),
    ("""next decision log entry 1473 (1472 records this handover,
  v139); the next free RAT is RAT-198;""", """next decision log entry 1489 (1488 records this handover,
  v140); the next free RAT is RAT-200;"""),
    ("""(postponed by the owner), R-037, R-042, R-047, R-048 and R-050 (the leads), R-052 (a results
  database; stages 1 to 6 done, stage 7 on his word; R-051 is closed), R-053 (the reports' left-behind file; for
  the next reporting change), R-054 (before the next engine change is approved), R-055 (before the next installer or
  copy change is approved), with""", """(postponed by the owner), R-037, R-042, R-047, R-048 and R-050 (the leads; placed on 26 December, section 6ZP),
  R-052 (a results database; stages 1 to 6 done, stage 7 begun; R-051 is closed), R-053 (the reports' left-behind
  file; for the next reporting change), R-054 (before the next engine change is approved); R-055 and R-056 are
  closed; with"""),
]

BLURB = [
    ("# Introductory blurb for H-1 v139:", "# Introductory blurb for H-1 v140:"),
    ("H-2 v148 or later)", "H-2 v149 or later)"),
    ("a handover, H-1 v139: doc/HANDOVER/Claude_Primary_Handover_H1_v139.md (H-1 v98,",
     "a handover, H-1 v140: doc/HANDOVER/Claude_Primary_Handover_H1_v140.md (H-1 v98,"),
    ("with sections 6A to 6ZO added on 13 to 26 December)", "with sections 6A to 6ZP added on 13 to 26 December)"),
    ("Its sections 0 to 10 and 6A to 6ZO are current;", "Its sections 0 to 10 and 6A to 6ZP are current;"),
    ("RESEARCH (H-1 v139 sections 6A to 6ZO):", "RESEARCH (H-1 v140 sections 6A to 6ZP):"),
    ("""NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Of its seven stages
SIX ARE DONE.""", """NOW, FIRST: FUTURE METHODS. On 26 December I set a rule and decided the lists: what is installed stays and keeps
running; a new or parked idea is weighed by how like it is to something installed. THE ONE PAPER IS
exchange/Future_Methods_Plan_And_Lists_v0_5_20261226.md: nine STUDIES TO PERFORM (a look that is not a ranking method),
six methods TO BE DEVELOPED, twenty-two leads CONSIDERED BUT DISCARDED (each kept with its reason), and two lines HELD
for my word. Read it and H-1 v140 section 6ZP before telling me what is on a list. NOTHING OF IT IS DESIGNED OR RUN:
the first step is my GO for the first study's short design note, and a study's statistical design is Fable's. NEXT I
WANT TO TABLE MY OWN IDEA: an adaptation of the image-diffusion technique that borrows only the set of matrix layouts
of a draw (1x47 to 47x1 for Oz Lotto, 1x35 to 35x1 for Powerball); ask me for it. The history is about 450 Powerball
and 240 Oz Lotto draws under the present rules: 1597 and 1714 are draw numbers, not counts. I began a release on 26
December (every command now shows when it started and ended, and how long it took): ask me whether it is installed.

ALSO NOW: R-052, a relational database of the results for data mining, in a DB folder of each tree. Of its seven stages
SIX ARE DONE AND THE SEVENTH IS BEGUN."""),
    ("""NEXT: STAGE
7, THE FIRST INVESTIGATIONS WITH IT, ON MY WORD (exchange/R052_Results_Database_Notes.md, section 0.9). Ask me whether
I have given it and what I want to look at first. Choosing three methods is the first use, not a limit; its yardstick is
set before later outcomes are looked at. At its start ask me once whether any table's or view's one-line description
should be in plainer words. """, """STAGE
7, THE FIRST INVESTIGATIONS WITH IT, IS BEGUN (exchange/R052_Results_Database_Notes.md, section 0.9): its first look,
whether any ranking's leaders do better at the next draw than luck's best, was a null in both games and I closed it.
Choosing three methods is the first use, not a limit; a yardstick is set before later outcomes are looked at. I have
not yet answered whether any table's or view's one-line description should be in plainer words. The local runner
(Claude Code) may copy DEV's databases into the scratch folder and work on them there by task file (its rulebook
v0.13); it has no free session, and you cannot reach my databases yourself.
"""),
    ("H-1 v139 section 6ZO says where it all stands,", "H-1 v140 sections 6ZP and 6ZO say where it all stands,"),
    ("then read H-1 v139 and the documents", "then read H-1 v140 and the documents"),
    ("HARD RULES, binding now (H-1 v139 section 2", "HARD RULES, binding now (H-1 v140 section 2"),
    ("(H-1 v139 section 9). Each code commit says", "(H-1 v140 section 9). Each code commit says"),
]


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v139.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v139_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (26 December 2026, {CLOCK}')
    assert 'v139' not in blurb
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v140{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
