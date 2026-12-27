"""Make H-1 v144 and its introductory blurb from v143: a new section 6ZR (the study AV), the rest by named replacements,
each found exactly once. Every check is made before anything is written. Run:  python3 make_h1_v144.py <HH:MM>"""
import sys
from pathlib import Path

ROOT = Path('/home/claude/analysing_perceived_randomness_in_reality')
FOLDER = ROOT / 'doc/HANDOVER'
CLOCK = sys.argv[1]

SECTION = """## 6ZR. Since H-1 v143: THE STUDY AV, AVERAGE VECTORS IN THE MOVIES (1511 to 1521; new in H-1 v144)

**This is the latest. Read it first, then 6ZQ and 6ZP.**

- **HIS QUESTION:** do the positions and movements in the movie say anything about the next draw? Each number's last 1
  to 5 arrows are averaged and carried one draw on; 500 combinations for Powerball, 600 for Oz Lotto; two make-believe
  followers; a database of every step. The paper, his words and every decision:
  `exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md` (v0.1 to v0.4 are history).
- **HE APPROVED IT (27 December, 21:06; entry 1519): A, B, E, F, G, H, J and K, with GO FOR STEP 1: build and test on
  INVENTED DRAWS ONLY.** C and D he settled at 19:16: no invented history kept beyond the preview; everything inside
  DEV's `DB`, in Git, installed like the rest, the chance files with it.
- **STEP 1 IS BUILT (entries 1520 and 1521).** `a_p_r_i_r_DEV/DB/AV/`: `AV_RUN.bat INVENTED` or `REAL`; its guide is
  `AV_README.md`. The commits: `50e71f89`, `60b919e2`, `7c0cc812`. The evidence:
  `exchange/CLAUDE_WEB_TOOLS/av_step_1/`: a second program (`av_fair.c`) and the Python agree on 40 whole invented
  histories, 7.3 million forecasts, position by position, and the comparison was shown able to fail.
- **NOT AUTHORISED: `AV_RUN.bat REAL`, the run on real draws.** It is step 2, with a GO of its own. Neither AI nor the
  runner runs it. No install, approval, release or method family is authorised either.
- **THE ORDER FROM HERE:** the reviewer reads the whole build; its findings are met; the owner runs
  `AV_RUN.bat INVENTED` in DEV and reads the report (the preview: "If he cannot tell what was known, what was chosen and
  what was earned, the page is put right first"); then his GO, or not, for step 2; then the findings are discussed; then
  AV-EDGE.
- **THE ONE MAIN QUESTION** is fixed beforehand: the most hits of any combination, one test a game, 9,999 fair
  histories, Holm. Everything else is second and raises no claim. WORST has the first 999 histories only.
- **AV-EDGE, "Spatial and boundary bias in vector forecasting",** is on the lists after AV. His question whether
  averaged arrows steer away from the edges is OPEN: it depends on the combination. Claude had wrongly said they always
  steer towards them (entry 1518).
- **THE LISTS** are now v0.7 (`exchange/Future_Methods_Plan_And_Lists_v0_7_20261227.md`): twelve studies.
- **THE DB COMMANDS** open an AV database by its file's name and refuse to copy or save it. `DB_MOVIE.bat` has the
  reviewer's corrections MV-4 to MV-6 and pairs exactly as the study does. `DB_BUILD.bat` says at its end if the page
  failed. The database software's part has changed, so it needs his approval (`Make_Installable.bat DB`) before a
  release carries it; so does INFRA, for the operations manual.
- **HIS WISHES ON HOW TO WORK (27 December):** larger steps rather than smaller ones; question his decisions where it
  helps; comparisons with chance are worth something but "not that expensively"; he is on a Pro plan and watches his
  weekly allowance; long cloud runs must be saved as they go.
- **Fable:** still out when last asked. On a Pro plan it may run on usage credits only, so a weekly reset may not bring
  it back. AV's statistics were designed under Opus and the reviewer was asked to be extra vigilant.
- **Claude's slips, so that they are not repeated:** it estimated the Python at two days where it needs hours, and the
  preview at minutes where it needs one: measure before estimating. It said "box by box" where only finished sevens were
  compared. It gave a mark for a low total that luck nearly always reaches (the reviewer found it): a value is a mark
  only if luck reaches it 1 time in 20 or less, equals counted.

"""

HEADER = f"""# H-1 v144 - the Claude web chat's handover (H-1 v143 with a new section 6ZR: the study AV, step 1 built)

Version v144, 27 December 2026, {CLOCK}: H-1 v143 with a new section 6ZR (entries 1511 to 1521) and the lines of
sections 1, 7, 8 and 9 that it touches put right: **the owner approved the study AV, average vectors, and its first
step, on invented draws only, is built; the reviewer's reading of it, his preview and his GO for the real run are
still to come**. Nothing else changed. Read 6A to 6ZR after section 6. **Status: RATIFIED under RAT-153** as committed.
Written by the Claude chat that took over at entry 1417, in a session that reported Opus 5.6.

H-1 v143's header, kept:
"""

MARK = 'Version v143, 27 December 2026, '
REPLACEMENTS = [
    ('**For where the project stands now, section 6ZQ first, then 6ZP, and the lists paper it names**',
     '**For where the project stands now, section 6ZR first, then 6ZQ and 6ZP, and the lists paper it names**'),
    ('**Its handover in force: H-2 v150, or a later one**', '**Its handover in force: H-2 v152, or a later one**'),
    ('  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v150_20261227.md`, `4cd80d86`,\n  SHA-256 '
     '`9b29e63eaa2c22301b1b866c67f0930bce4a8de2a346453da1cd666b8b55ddfa`;',
     '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v152_20261227.md`, `615a07a8`,\n  SHA-256 '
     '`9ea3fae496a0d6222d39d095f45b23f8a0c8c05f199b5500264ff3dd9cb85f86`;'),
    ('    (`exchange/Future_Methods_Plan_And_Lists_v0_5_20261226.md`). **For R-052,',
     '    (`exchange/Future_Methods_Plan_And_Lists_v0_7_20261227.md`). **For R-052,'),
    ("""database software `d4062bb29f7c` (55 files); the others the same.**
""", """database software `d4062bb29f7c` (55 files); the others the same.**
  **Since entry 1521: root files `@@ROOT@@`, database software `@@DB@@` (@@FILES@@ files); the others the same.**
"""),
    ('  `exchange/Future_Methods_Plan_And_Lists_v0_6_20261227.md` (v0.1 to v0.5 beside it show how it got there). Read its',
     '  `exchange/Future_Methods_Plan_And_Lists_v0_7_20261227.md` (v0.1 to v0.6 beside it show how it got there). Read its'),
    ('(H-1 v143; H-2 v150 or later)', '(H-1 v144; H-2 v152 or later)'),
    ('**0. NEWEST (entry 1510): his draws-as-movies study MV has been played:',
     """**0. NEWEST (entry 1521): his study AV, average vectors, is approved and its first step is built, on invented draws
only; NEXT the reviewer's reading, then his preview, then his GO or not for the real run; section 6ZR. Before
(entry 1510): his draws-as-movies study MV has been played:"""),
    ('next decision log entry 1511 (1510 records this handover,\n  v143);', 'next decision log entry 1522 (1521 records this handover,\n  v144);'),
]

BLURB = [
    ('# Introductory blurb for H-1 v143:', '# Introductory blurb for H-1 v144:'),
    ('H-2 v150 or later', 'H-2 v152 or later'),
    ('a handover, H-1 v143: doc/HANDOVER/Claude_Primary_Handover_H1_v143.md (H-1 v98,',
     'a handover, H-1 v144: doc/HANDOVER/Claude_Primary_Handover_H1_v144.md (H-1 v98,'),
    ('with sections 6A to 6ZQ added on 13 to 27 December).\nIts sections 0 to 10 and 6A to 6ZQ are current;',
     'with sections 6A to 6ZR added on 13 to 27 December).\nIts sections 0 to 10 and 6A to 6ZR are current;'),
    ('RESEARCH (H-1 v143 sections 6A to 6ZQ):', 'RESEARCH (H-1 v144 sections 6A to 6ZR):'),
    ("""exchange/Future_Methods_Plan_And_Lists_v0_6_20261227.md: ten STUDIES TO PERFORM (a look that is not a ranking method),""",
     """exchange/Future_Methods_Plan_And_Lists_v0_7_20261227.md: twelve STUDIES TO PERFORM (a look that is not a ranking
method),"""),
    ("""for my word. Read it and H-1 v143 section 6ZP before telling me what is on a list. ONLY THE STUDY MV HAS BEEN DONE:
the next step is my GO for the first study's short design note, and a study's statistical design is Fable's.
NEWEST: MY OWN IDEA, DRAWS AS MOVIES OF BLOBS (it began from image diffusion).""",
     """for my word. Read it and H-1 v144 section 6ZP before telling me what is on a list. THE STUDY MV HAS BEEN DONE.
NEWEST, AND IN HAND: THE STUDY AV, AVERAGE VECTORS IN THE MOVIES: does the average of a number's last movements, carried
one draw on, say anything about the next draw? I approved it on 27 December and gave GO for step 1, on INVENTED DRAWS
ONLY; step 1 is built (a_p_r_i_r_DEV/DB/AV). READ H-1 v144 SECTION 6ZR FIRST. Then ask me: has the reviewer read the
build, have I run the preview (AV_RUN.bat INVENTED), and have I given a GO for the run on real draws? You never run it.
BEFORE IT: MY OWN IDEA, DRAWS AS MOVIES OF BLOBS (it began from image diffusion)."""),
    ('H-1 v143 section 6ZQ. My', 'H-1 v144 section 6ZQ. My'),
    ('H-1 v143 sections 6ZQ, 6ZP and 6ZO say where it all stands,', 'H-1 v144 sections 6ZR, 6ZQ, 6ZP and 6ZO say where it all stands,'),
    ('then read H-1 v143 and the documents', 'then read H-1 v144 and the documents'),
    ('HARD RULES, binding now (H-1 v143 section 2', 'HARD RULES, binding now (H-1 v144 section 2'),
    ('(H-1 v143 section 9). Each code commit says', '(H-1 v144 section 9). Each code commit says'),
]


def fingerprints() -> dict:
    """The fingerprints that have moved, worked out from DEV as it is."""
    tree = ROOT / 'a_p_r_i_r_DEV'
    sys.path[:0] = [str(tree / part) for part in ('src', 'src/methods', 'DB/system', 'deploy', 'installer')]
    import db_software
    import layout
    software = db_software.in_dev(tree, tree)
    return {'@@ROOT@@': layout.root_fingerprint(tree)[:12],
            '@@DB@@': software.fingerprint[:12], '@@FILES@@': str(len(software.files))}


def main() -> int:
    old = (FOLDER / 'Claude_Primary_Handover_H1_v143.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    assert old.count(MARK) == 1
    text = HEADER + old[old.index(MARK):]
    place = text.index('## 7. Where everything is\n')
    text = text[:place] + SECTION + text[place:]
    for before, after in REPLACEMENTS:
        assert text.count(before) == 1, (text.count(before), before[:80])
        text = text.replace(before, after)
    for mark, value in fingerprints().items():
        text = text.replace(mark, value)
    was = (FOLDER / 'Claude_Primary_Handover_H1_v143_introductory_blurb.md').read_bytes().decode('ascii')
    was = blurb = was.replace('\r\n', '\n')
    for before, after in BLURB:
        assert blurb.count(before) == 1, (blurb.count(before), before[:80])
        blurb = blurb.replace(before, after)
    stand = [line for line in blurb.split('\n') if line.startswith('WHERE THINGS STAND (')]
    assert len(stand) == 1
    blurb = blurb.replace(stand[0][:stand[0].index(')')], f'WHERE THINGS STAND (27 December 2026, {CLOCK}')
    assert 'v143' not in blurb and '@@' not in text
    for made, before in ((text, old), (blurb, was)):
        assert made.isascii()
        known = set(before.split('\n'))
        wide = [line for line in made.split('\n') if len(line) > 120 and line[:1] != '|' and line not in known]
        assert not wide, wide
    for name, made in (('.md', text), ('_introductory_blurb.md', blurb)):
        path = FOLDER / f'Claude_Primary_Handover_H1_v144{name}'
        with open(path, 'xb') as file:
            file.write(made.replace('\n', '\r\n').encode('ascii'))
        print(f'written: {path.name} ({len(made.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
