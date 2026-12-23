"""R-052 stage 4, slice 2: make the first built definition and dictionary source of each game, once, from the
design's sketch v0.3 and its dictionary seed.

What this file is for
    The ratified design (RAT-193) left a sketch of the data model (model_sketch_v0_3.sql, with one small file a
    game) and a seed of the dictionary (dictionary_seed_v0_3.py). This turns them into the four files the build
    is made from: DB/system/definition_<GAME>.sql and DB/system/dictionary_<GAME>.txt for each game. It carries
    the sketch over as it is, but for: the header (the built file's own); the two wide tables and the four tall
    views, which it leaves as empty made parts for DEV's tool (deploy/db_definitions.py WRITE) to fill from the
    reporting part's own columns; the game's own view v_draw_wide, put in the file; and the version, 4. For the
    dictionary it writes one line for each table and view, the seed's entries (two reworded as the design paper's
    section 5.1 says), the seed's one-measure entries as patterns (a track's with its words for an empty value
    written out from the code, where the seed said "as above"), and entries for the fixed fields the sketch did
    not show. It is run once; from then on the four files are kept by hand and by DEV's tool, and this file is
    the record of how they began. It refuses to write over a file that is there.
Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, sections 4.6, 5.1, 5.3 and 5.4, and
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md, section 10.1 (the header of a .sql file).
Which of the project's own modules it uses
    db_dictionary (a_p_r_i_r_DEV/DB/system)   the form of an entry's lines
    research.windows_text                     text_bytes: project text written CRLF, UTF-8
    dictionary_seed_v0_3 (beside the sketch)  the seed's entries
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B <this file>
    and then:  python -I -B a_p_r_i_r_DEV/deploy/db_definitions.py WRITE
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEV = ROOT / 'a_p_r_i_r_DEV'
SKETCHES = ROOT / 'exchange' / 'CLAUDE_WEB_TOOLS' / 'r052'
for _folder in (DEV / 'src', DEV / 'DB' / 'system', SKETCHES):
    sys.path.insert(0, str(_folder))

import db_dictionary                                                          # noqa: E402  (after the path lines)
import dictionary_seed_v0_3                                                   # noqa: E402
from research import windows_text                                             # noqa: E402

GAMES = ('POWERBALL', 'OZLOTTO')
VERSION = 4
WIDTH = 120
RULE = '-- ' + '=' * 102
# The six parts DEV's tool makes, and the words that say so on the line that begins each.
MADE = ('track_result', 'method_result', 'v_track_measure', 'v_track_rank', 'v_method_measure', 'v_method_rank')
MADE_WORDS = '(made by deploy/db_definitions.py; never edited by hand)'


def header(game: str) -> str:
    """The plain-English header of a game's definition."""
    other = GAMES[1 - GAMES.index(game)]
    return f'''{RULE}
-- WHAT THIS FILE IS FOR
--   The definition of {game}'s results database (R-052): every table, rule and view that a build makes. One
--   database for each game; the owner's own research goes beside the data, in the same file.
-- WHICH GAME, AND WHICH VERSION OF THE DEFINITION
--   {game}. Definition version {VERSION}: PRAGMA user_version, at the end, which every database built from this file
--   carries. Versions 1 to 3 were the design's sketches; no database was built from them. When a newer version
--   replaces this file, it moves to DB\\system\\archive as definition_{game}_v{VERSION:04d}.sql.
-- WHICH PART OF THE DESIGN IT CARRIES OUT
--   doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), sections 3 to 6.
-- WHAT RUNS IT, AND AFTER WHAT
--   The loader of DB_BUILD, on a new and empty database, before anything is loaded. Nothing runs before it.
-- WRITTEN BY HAND, OR MADE BY A TOOL
--   By hand, but for the six parts that lie between a line "GENERATED: BEGIN" and a line "GENERATED: END": the two
--   wide tables (track_result, method_result) and the four tall views over them. DEV's tool
--   deploy/db_definitions.py makes those from the reporting part's own columns; they are never edited by hand.
--   But for those parts, the view v_draw_wide and this header, it is the same file as definition_{other}.sql.
-- HOW TO READ IT
--   STRICT on every table (the owner's setting). A table keyed by one whole number is WITHOUT ROWID, so that
--   SQLite refuses an empty key instead of giving it a number. Each field begins with its table's acronym; a
--   field that refers to another table carries that table's field name after it (fct_drw_number refers to
--   drw_number). An exact fraction is kept twice: an ordinary number, and beside it the same name with _FRACTION,
--   the exact text 'p/q'. The two wide tables of report values (trk, mth) have one field for each column of
--   their CSV, named from the column's heading: '.' and '-' become '_', and a sort's rank and tags are
--   <acronym>_RANKING_<sort> and <acronym>_RANKTAGS_<sort>. Each field's meaning, origin and source is in
--   dictionary_{game}.txt beside this file, and in every built database's own dictionary table.
{RULE}'''


def statement_span(text: str, first_words: str) -> tuple:
    """Where the statement that begins with first_words lies in text: (start, end), the end after the line whose
    SQL (what stands before any comment on it) ends with ';'. Refuses a statement that is not there exactly once.
    A ';' inside a comment ends nothing: the sketch has some."""
    if text.count('\n' + first_words) != 1:
        raise SystemExit(f'STOP: "{first_words}" is in the sketch {text.count(chr(10) + first_words)} times, not '
                         f'once.')
    start = end = text.index('\n' + first_words) + 1
    while True:
        line_end = text.index('\n', end)
        if text[end:line_end].split('--')[0].rstrip().endswith(';'):
            return start, line_end
        end = line_end + 1


def definition(game: str) -> str:
    """The game's definition with its six made parts empty."""
    text = (SKETCHES / 'model_sketch_v0_3.sql').read_bytes().decode('ascii').replace('\r\n', '\n')
    own = (SKETCHES / f'model_sketch_v0_3_{game}.sql').read_bytes().decode('ascii').replace('\r\n', '\n')
    rule = '-- ' + '=' * 102 + '\n'
    assert text.startswith(rule) and text.count(rule) == 2 and own.count(rule) == 2
    text = header(game) + '\n' + text.split(rule)[2]
    for name in MADE:
        first = f'CREATE TABLE {name} (' if not name.startswith('v_') else f'CREATE VIEW {name} AS'
        start, end = statement_span(text, first)
        text = text[:start] + f'-- GENERATED: BEGIN {name} {MADE_WORDS}\n-- GENERATED: END {name}' + text[end:]
    view = own.split(rule)[2].strip('\n')
    assert view.startswith('CREATE VIEW v_draw_wide AS') and view.endswith(';')
    old = ("-- v_draw_wide (vdw: a draw on one row, as drawn) is in each game's own file: its fields differ by "
           'game.\n')
    new = ('-- v_draw_wide is the one supplied view whose fields differ by game; this is ' + game + "'s form. A "
           "number's\n-- place is its drawn order WITHIN ITS KIND (the mains 1 to 7; the supplementaries 1 to 3): no "
           'order across\n-- the kinds is recorded or implied. Every number is NULL at the pending draw.\n\n'
           + view + '\n')
    assert text.count(old) == 1
    text = text.replace(old, new)
    old = 'PRAGMA user_version = 3; '
    assert text.count(old) == 1
    return text.replace(old, f'PRAGMA user_version = {VERSION}; ')


# The seed's entries that show ONE measure or sort as the pattern, and the pattern each becomes.
SEED_PATTERNS = (('trk_MR7_MAIN_', 'trk.'), ('mth_MR10_MAIN_', 'mth.'), ('trk_RANKING_MR7_MAIN_Z', 'trk.rank'),
                 ('trk_RANKTAGS_MR7_MAIN_Z', 'trk.tags'), ('mth_RANKING_MR10_MAIN_Z', 'mth.rank'),
                 ('mth_RANKTAGS_MR10_MAIN_Z', 'mth.tags'))
# The seed's second example of a sort, which says only "likewise": the pattern above serves it.
SEED_DROPPED = ('trk_RANKING_MR7_MAIN_RATE', 'trk_RANKTAGS_MR7_MAIN_RATE')
# The fields of v_draw_wide that only one game's database has.
ONE_GAME_ONLY = {'POWERBALL': ('vdw_powerball_ball',),
                 'OZLOTTO': ('vdw_as_drawn_supp_ball_1', 'vdw_as_drawn_supp_ball_2', 'vdw_as_drawn_supp_ball_3')}
# The two entries the design paper rewords (section 5.1), as (field, meaning, what an empty value means).
REWORDED = (
    ('rcv_is_current',
     '1 current: the draw is held, not pending and not stale by the reviewed rule, and the tables format is '
     'switched on now; 0 stale',
     'the evidence cannot say: no inventory, a draw the inventory does not hold, a pending draw, or the format '
     'switched off'),
    ('bld_database_fingerprint',
     'the fingerprint of the project\'s DB files that ran the build: in a QA or a PROD the installed, approved set; '
     'in DEV the working files as they stood, approved or not, and bld_database_release is then NULL: compared at '
     'opening', ''))
NO_SCORE = 'no scored draw'
# Entries for the fixed fields of the two wide tables that the sketch did not show, as
# field: (source heading, meaning, unit, what an empty value means). Short pointers: the full words are the
# reporting part's own, which the build copies into dic_report_words.
EXTRA_TRACK = {
    'trk_main_a_draw': ('main_a_draw', 'its main hits a scored draw', 'hits a draw', NO_SCORE),
    'trk_main_excess_a_draw': ('main_excess_a_draw', 'its main hits less what luck gives, a scored draw',
                               'hits a draw', NO_SCORE),
    'trk_pb_hits': ('pb_hits', 'how often its ticket\'s Powerball was the one drawn, over its scored draws', 'hits',
                    ''),
    'trk_pb_luck': ('pb_luck', 'what luck gives over the same draws', 'hits', NO_SCORE),
    'trk_pb_a_draw': ('pb_a_draw', 'its Powerball hits a scored draw', 'hits a draw', NO_SCORE),
    'trk_pb_excess_a_draw': ('pb_excess_a_draw', 'its Powerball hits less what luck gives, a scored draw',
                             'hits a draw', NO_SCORE),
    'trk_prizes': ('prizes', 'its scored draws at which the ticket would have won a prize of any division', 'draws',
                   ''),
    'trk_prize_luck': ('prize_luck', 'what luck gives over the same draws', 'draws', NO_SCORE),
    'trk_divisions': ('divisions', 'its wins by division in short, as reported: "7x1 8x4" is one win of Division 7 '
                      'and four of Division 8', '', 'none ("-")'),
    'trk_made_before': ('made_before', 'its scored forecasts that were made before their result was on file',
                        'forecasts', ''),
    'trk_made_after': ('made_after', 'its scored forecasts that were made after it (a look back)', 'forecasts', ''),
    'trk_ov1_from': ('ov1_from', 'the first draw from which the method is counted in the prevailing OV-1 series',
                     'a draw', 'it is counted from none'),
    'trk_MR0_best_division': ('MR0.best_division', 'the best division it has won', 'a division', 'it has won none'),
    'trk_MR0_side_reference_P_up_low': (
        'MR0.side_reference.P_up_low', 'a side reference only: by luck, the chance of at least one win of that '
        'division or better in its scored draws, lower bound. It is not the p-value of MR0\'s order', 'a chance',
        'it has won no division; or the chance is too small to write as a number'),
    'trk_MR0_side_reference_P_up_high': (
        'MR0.side_reference.P_up_high', 'the upper bound of the same chance', 'a chance',
        'it has won no division; or the chance is too small to write as a number'),
    'trk_MR1_bits': ('MR1.bits', 'the total bits of surprise of the prizes it won', 'bits', NO_SCORE),
    'trk_MR1_bits_a_draw': ('MR1.bits_a_draw', 'those bits a scored draw', 'bits a draw', NO_SCORE),
    'trk_MR1_expected_bits_a_draw': ('MR1.expected_bits_a_draw', 'what fair draws give in bits a draw',
                                     'bits a draw', NO_SCORE),
    'trk_MR1_T': ('MR1-T', 'the owner\'s declared preference, a scored draw: 0.90 x Division 1 wins + 0.07 x '
                  'Division 2 wins + 0.03 x Division 3 wins. It has no chance and no Z', '', NO_SCORE),
    'trk_MR8_run_first_draw': ('MR8.run_first_draw', 'the first draw of its first longest run of scored draws with '
                               '3 or more main hits', 'a draw', 'it has no such run'),
    'trk_MR8_run_last_draw': ('MR8.run_last_draw', 'the last draw of that run', 'a draw', 'it has no such run'),
    'trk_MR8_stretches': ('MR8.stretches', 'how many stretches of consecutive draw numbers its scored draws fall '
                          'in: a draw without a score ends a stretch, and a run', 'stretches', NO_SCORE),
    'trk_MR17_EQ_main_part': ('MR17.EQ.main_part', 'the main barrel\'s part of MR17.EQ\'s figure E', 'sigmas',
                              NO_SCORE),
    'trk_MR17_EQ_powerball_part': ('MR17.EQ.powerball_part', 'the Powerball barrel\'s part of E', 'sigmas', NO_SCORE)}
EXTRA_METHOD = {
    'mth_first_scored': ('first_scored', 'its first scored draw', 'a draw', NO_SCORE),
    'mth_last_scored': ('last_scored', 'its last scored draw through that draw', 'a draw', NO_SCORE),
    'mth_expected_targets': ('expected_targets', 'targets expected of it from its first due draw', 'draws', ''),
    'mth_missing': ('missing', 'expected targets with no score', 'draws', ''),
    'mth_missing_reasons': ('missing_reasons', 'why, with counts, as reported', '', 'none ("-")'),
    'mth_grid_tag': ('grid_tag', '"grid as declared" or "selection unverified"', '', ''),
    'mth_low_n': ('low_n', '1 if it has fewer than 30 scored draws', '', ''),
    'mth_top_main_hits': ('top_main_hits', 'its TOP ticket\'s main hits over its scored draws: context', 'hits',
                          NO_SCORE),
    'mth_worst_main_hits': ('worst_main_hits', 'its WORST ticket\'s main hits over its scored draws: context', 'hits',
                            NO_SCORE),
    'mth_tags': ('tags', 'its tags, as its tracks have them, joined as reported', '', 'none ("-")')}
# The three parts only MR11 has, as patterns: part: (meaning, unit, what an empty value means).
NO_METHOD_FIGURE = 'the measure has no figure for the method at that draw'
MR11_PATTERNS = {
    'top_wins': ('the scored draws at which TOP\'s ticket had more hits than WORST\'s (MR11 only)', 'draws',
                 NO_METHOD_FIGURE),
    'worst_wins': ('the scored draws at which WORST\'s ticket had more hits than TOP\'s (MR11 only)', 'draws',
                   NO_METHOD_FIGURE),
    'ties': ('the scored draws at which both had as many hits; left out of the sign test (MR11 only)', 'draws',
             NO_METHOD_FIGURE)}
# What an empty value means for each part of a track's tested measure. The seed said "as above" for most, which
# says nothing in a row of the dictionary table; these words are read from the code that writes the cells
# (ranking_reports.tail_cells and chance_and_log; fair_laws.Tails): a track has no approximate measure, and its
# sigmas and Z are numbers wherever the measure has a figure.
NO_FIGURE = 'the measure has no figure for the track at that draw'
UNKNOWN_END = '; or the unknown lower end of a bound'
TOO_SMALL = '; or a chance too small to write as a number (its logarithm holds it)'
TRACK_PATTERN_EMPTY = {
    'P_up_low': NO_FIGURE + UNKNOWN_END + TOO_SMALL, 'P_lo_low': NO_FIGURE + UNKNOWN_END + TOO_SMALL,
    'P_up_high': NO_FIGURE + TOO_SMALL, 'P_lo_high': NO_FIGURE + TOO_SMALL,
    'log_P_up_low': NO_FIGURE + UNKNOWN_END, 'log_P_lo_low': NO_FIGURE + UNKNOWN_END}
# The two parts whose meaning takes the seed's "can be infinite", which stood among its words for an empty value.
CAN_BE_INFINITE = ('excess_sigma_low', 'deficit_sigma_low')
# How many divisions each game has: the track CSV has a column of wins for each.
DIVISIONS = {'POWERBALL': 9, 'OZLOTTO': 7}
POWERBALL_ONLY = ('trk_pb_hits', 'trk_pb_luck', 'trk_pb_a_draw', 'trk_pb_excess_a_draw', 'trk_MR17_EQ_main_part',
                  'trk_MR17_EQ_powerball_part')

DICTIONARY_HEADER = '''# WHAT THIS FILE IS FOR
#   The dictionary's one source for {game}'s results database (R-052): what one row of every supplied table and
#   view is, and for every field its origin, its source and its meaning. The build loads it into the database's
#   own dictionary table and into the descriptions of supplied_object; the readable field report is made from it.
# WHICH GAME, AND WHICH VERSION OF THE DEFINITION
#   {game}; definition version {version}, the version of definition_{game}.sql beside it. When a newer version
#   replaces it, it moves to DB\\system\\archive as dictionary_{game}_v{version:04d}.txt.
# WHICH PART OF THE DESIGN IT CARRIES OUT
#   doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), sections 5.1, 5.3 and 5.4.
# WHAT READS IT
#   DB\\system\\db_dictionary.py, for the loader and for DEV's tools.
# WRITTEN BY HAND, OR MADE BY A TOOL
#   By hand, but for the two parts that lie between a line "GENERATED: BEGIN" and a line "GENERATED: END": the
#   entries of the many like fields of the two wide tables. DEV's tool deploy/db_definitions.py makes those from
#   the patterns below (the lines that begin '%') and the reporting part's own columns; they are never edited by
#   hand. To change their words, change the pattern and run the tool.
# HOW IT IS WRITTEN
#   @ <table or view> | <its three letters> | <what one row is>
#   <field> | <origin> | <source> | <meaning> [| <unit> [| <what an empty value means>]]
#   % <three letters>.<part> | the same parts: a pattern; <measure> or <sort> in it stands for the name
#   origin: IN (copied), CALC (worked out at the build by reviewed code), LOADER (set by the loader), or VIEW
#   with the field's type (VIEW INTEGER, VIEW REAL, VIEW TEXT), which SQLite cannot report for a view's field.
#   A line that begins with four spaces continues the line above it. A line that begins '#' is a comment.
# THE SHORT NAMES USED FOR SOURCES
#   GD        src/methods/_common/GAME_DEFINITIONS.json
#   laws      reporting/fair_laws.py, laws_of_game, and the reviewed code it calls
#   ledger    the game's results ledger beside the results file: one line a results version (research/reader.py)
#   results   source_data/<GAME>_results_master.csv
#   DECL      a variant's VARIANT.json
#   FH, SH    the forecast list's header, the score list's header
#   T, TE     a TARGET line's content, and its envelope;   S, SE  a SCORE line's content, and its envelope
#   SI        results/research/<GAME>/SCIENCE_IDENTITY.json
#   INV       results/research/<GAME>/reports/REPORT_INVENTORY.json
#   TRK, MTH, HIT   the three ranking CSVs of a draw; what follows the colon is the CSV's own column heading
#   OVH, OVL  an OV-1 series file's header, and one of its lines
#   registry  reporting/measures.py (measures_of, sorts_of) and reporting/hit_rates.py (events_of)
# For a report's column (TRK, MTH, HIT) the meaning here is a short pointer. The full words are the reporting
# part's own, from its reviewed functions ranking_reports.csv_columns_text, method_reports.columns_text and
# hit_rates.columns_text; the build copies them into dic_report_words, heading by heading, as they are.
'''


def entry(origin, source, meaning, unit='', null_means='', view_type=''):
    """A db_dictionary.Entry from its parts."""
    return db_dictionary.Entry(origin, source, meaning, unit, null_means, view_type)


def dictionary(game: str, definition_text: str) -> str:
    """The game's dictionary source with its two made parts empty."""
    seed = {field: entry(*parts[:5], parts[5]) for field, parts in dictionary_seed_v0_3.seed().items()}
    for field, meaning, null_means in REWORDED:
        old = seed[field]
        seed[field] = entry(old.origin, old.source, meaning, old.unit, null_means, old.view_type)
    for field in SEED_DROPPED + ONE_GAME_ONLY[GAMES[1 - GAMES.index(game)]]:
        del seed[field]
    for field in ONE_GAME_ONLY[game]:
        old = seed[field]
        meaning = re.sub(r' \((in [A-Za-z ]+\'s database only|Oz Lotto only)\)', '', old.meaning)
        assert meaning != old.meaning or 'only' not in old.meaning, field
        seed[field] = entry(old.origin, old.source, meaning, old.unit, old.null_means, old.view_type)
    patterns = {}
    for beginning, pattern in SEED_PATTERNS:
        for field in [name for name in seed if name.startswith(beginning)]:
            patterns[pattern + (field[len(beginning):] if pattern.endswith('.') else '')] = seed.pop(field)
    for key in [key for key in patterns if key.startswith('trk.') and key not in ('trk.rank', 'trk.tags')]:
        old, part = patterns[key], key[len('trk.'):]
        meaning = old.meaning + ('; an end can be infinite' if part in CAN_BE_INFINITE else '')
        patterns[key] = entry(old.origin, old.source, meaning, old.unit, TRACK_PATTERN_EMPTY.get(part, NO_FIGURE))
    for part, (meaning, unit, null_means) in MR11_PATTERNS.items():
        patterns['mth.' + part] = entry('IN', f'MTH: <measure>.{part}', meaning, unit, null_means)
    extra = dict(EXTRA_TRACK)
    for number in range(1, DIVISIONS[game] + 1):
        extra[f'trk_MR0_W{number}'] = (f'MR0.W{number}', f'its wins of exactly Division {number}, over its scored '
                                       f'draws', 'wins', '')
    for field, (heading, meaning, unit, null_means) in {**extra, **EXTRA_METHOD}.items():
        if game == 'POWERBALL' or field not in POWERBALL_ONLY:
            assert field not in seed, field
            seed[field] = entry('IN', ('TRK: ' if field.startswith('trk_') else 'MTH: ') + heading, meaning, unit,
                                null_means)
    lines = DICTIONARY_HEADER.format(game=game, version=VERSION).split('\n')
    objects = re.findall(r'^(?:CREATE (?:TABLE|VIEW) (\w+) (?:\(|AS)\s+-- (\w+): (.*)|-- GENERATED: BEGIN (\w+) .*)$',
                         definition_text, re.MULTILINE)
    made_words = {'track_result': ('trk', 'a track as reported through a draw: draw, method and type; WIDE'),
                  'method_result': ('mth', 'a whole method as reported through a draw; WIDE'),
                  'v_track_measure': ('vtm', 'a track, a draw and a measure: the tall form of the values'),
                  'v_track_rank': ('vtk', 'a track, a draw and a SORT: its reported rank and tags'),
                  'v_method_measure': ('vmm', 'a whole method, a draw and a measure: the tall form of the values'),
                  'v_method_rank': ('vmk', 'a whole method, a draw and a SORT: its reported rank and tags')}
    for name, acronym, words, made in objects:
        if made:
            name, (acronym, words) = made, made_words[made]
        lines += ['', f'@ {name} | {acronym} | {words}']
        for field in [field for field in seed if field.startswith(acronym + '_')]:
            lines += db_dictionary.entry_lines(field, seed.pop(field), WIDTH)
        own = {key: value for key, value in patterns.items() if key.startswith(acronym + '.')}
        if own:
            lines += [f'# The patterns of {name}\'s like fields: one entry is made from each for every measure, or',
                      '# for every sort, that the reporting part gives the game.']
            for key, value in own.items():
                lines += db_dictionary.entry_lines('% ' + key, value, WIDTH)
            lines += [f'# GENERATED: BEGIN {name} {MADE_WORDS}', f'# GENERATED: END {name}']
    if seed:
        raise SystemExit(f'STOP: {len(seed)} entries of the seed belong to no table or view: {sorted(seed)[:5]}')
    return '\n'.join(lines) + '\n'


def main() -> int:
    """Write the four files, each once. Returns 0, or stops if one of them is already there."""
    folder = DEV / 'DB' / 'system'
    for game in GAMES:
        made = definition(game)
        for name, text in ((f'definition_{game}.sql', made), (f'dictionary_{game}.txt', dictionary(game, made))):
            if (folder / name).exists():
                raise SystemExit(f'STOP: {folder / name} is already there. This file is run once; nothing was '
                                 f'written over.')
            (folder / name).write_bytes(windows_text.text_bytes(text))
            print(f'written: a_p_r_i_r_DEV/DB/system/{name}: {text.count(chr(10))} lines')
    print('MAKE DEFINITION v0004 - END - four files written; now run deploy/db_definitions.py WRITE')
    return 0


if __name__ == '__main__':
    sys.exit(main())
