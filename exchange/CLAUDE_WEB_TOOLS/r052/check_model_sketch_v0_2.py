"""R-052 stage 3: the model sketch v0.2 run in SQLite, in memory, on invented rows only.

What this file is for
    It shows that model_sketch_v0_2.sql is valid STRICT SQL, that its names follow the proposed rule, that its
    keys and CHECKs refuse what they should (each for the cause expected, not for any error), that the supplied
    views say what the design paper says on rows planted for the purpose, that the owner's own objects are told
    from the supplied ones by the supplied_object table, and that the dictionary seed has an entry for every
    field and no entry without a field. It reads no tree and no result.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_3_20261223.md, sections 3 to 8 and 11.
Which of the project's own modules it uses
    sketch_reader_v0_2 (beside this file): the sketch as SQLite reports it, and the dictionary seed.
What uses it
    Nothing: it is evidence for the design paper.   Run:  python -I -B <this file>
"""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sketch_reader_v0_2 as reader      # noqa: E402

# A digest-shaped text for the invented rows, and the facility's mark (the letters R052 as a whole number).
DIGEST = 'a' * 64
MARK = int.from_bytes(b'R052', 'big')
# Invented rows. Draws 1144 to 1146 have results and 1147 is pending. Variants A and B are due from 1145, C from
# 1146. Supplementary numbers are planted in the same invented game, so that both games' views are exercised.
INVENTED = f"""
INSERT INTO game (gam_id, gam_profile_version, gam_era_id, gam_first_drw_number, gam_supplementary_count,
                  gam_fair_any_prize_exact, gam_fair_any_prize, gam_fair_bits_a_draw)
VALUES ('POWERBALL', 'P1', 'ERA', 1144, 0, '1/44', 0.0227, 0.15);
INSERT INTO barrel (bar_id, bar_low, bar_high, bar_drawn_count, bar_fair_hits_a_draw_exact, bar_fair_hits_a_draw,
                    bar_fair_mean_rank, bar_fair_top_wins_exact, bar_fair_top_wins, bar_fair_worst_wins_exact,
                    bar_fair_worst_wins, bar_fair_tie_exact, bar_fair_tie)
VALUES ('MAIN', 1, 35, 7, '7/5', 1.4, 18.0, '1/3', 0.33, '1/3', 0.33, '1/3', 0.34),
       ('POWERBALL', 1, 20, 1, '1/20', 0.05, 10.5, '1/20', 0.05, '1/20', 0.05, '9/10', 0.9);
INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (1144, 1), (1145, 1), (1146, 1), (1147, 0);
INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_position, dnm_bar_id, dnm_number)
VALUES (1145, 'MAIN', 1, 'MAIN', 21), (1145, 'MAIN', 2, 'MAIN', 9), (1145, 'MAIN', 3, 'MAIN', 4),
       (1145, 'MAIN', 4, 'MAIN', 30), (1145, 'MAIN', 5, 'MAIN', 2), (1145, 'MAIN', 6, 'MAIN', 17),
       (1145, 'MAIN', 7, 'MAIN', 35), (1145, 'POWERBALL', 1, 'POWERBALL', 11),
       (1145, 'SUPPLEMENTARY', 1, 'MAIN', 5), (1145, 'SUPPLEMENTARY', 2, 'MAIN', 12),
       (1145, 'SUPPLEMENTARY', 3, 'MAIN', 33);
INSERT INTO variant (var_identity, var_family, var_name, var_title, var_description, var_observation_view,
                     var_fingerprint, var_list_format, var_first_target_drw_number)
VALUES ('E_901/A_V1', 'E_901', 'A_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1145),
       ('E_901/B_V1', 'E_901', 'B_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1145),
       ('E_902/C_V1', 'E_902', 'C_V1', 'short', 'longer', 'UNORDERED_SET', '{DIGEST}', 'RESEARCH_LIST_V2', 1146);
INSERT INTO variant_game (vgm_var_identity, vgm_game, vgm_minimum_earlier_draws)
VALUES ('E_901/A_V1', 'POWERBALL', 1), ('E_901/A_V1', 'OZLOTTO', 1);
INSERT INTO forecast (fct_drw_number, fct_var_identity, fct_status, fct_reason, fct_view_digest, fct_content_digest,
                      fct_var_fingerprint, fct_rsv_version, fct_results_sha256, fct_computed_role,
                      fct_computed_tree_root, fct_result_was_on_file)
VALUES (1145, 'E_901/A_V1', 'FORECAST', NULL, '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0),
       (1146, 'E_901/A_V1', 'FORECAST', NULL, '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0),
       (1147, 'E_901/A_V1', 'FORECAST', NULL, '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0),
       (1145, 'E_901/B_V1', 'NO_FORECAST', 'METHOD_FAILED', '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0),
       (1147, 'E_901/B_V1', 'FORECAST', NULL, '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0),
       (1145, 'E_902/C_V1', 'FORECAST', NULL, '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0),
       (1146, 'E_902/C_V1', 'NO_FORECAST', 'INSUFFICIENT_HISTORY', '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV',
        't', 0),
       (1147, 'E_902/C_V1', 'FORECAST', NULL, '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', 'DEV', 't', 0);
INSERT INTO forecast_number (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number, fnm_forecast_score,
                             fnm_frozen_place)
VALUES (1145, 'E_901/A_V1', 'MAIN', 9, 2.5, 1), (1145, 'E_901/A_V1', 'MAIN', 3, 2.5, 2),
       (1145, 'E_901/A_V1', 'MAIN', 5, 1.0, 3), (1145, 'E_901/A_V1', 'MAIN', 35, 0.5, 4),
       (1147, 'E_901/A_V1', 'MAIN', 9, 2.5, 1);
INSERT INTO ticket_number (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position, tkn_number)
VALUES (1145, 'E_901/A_V1', 'MAIN', 'TOP', 1, 9), (1145, 'E_901/A_V1', 'MAIN', 'TOP', 2, 3),
       (1145, 'E_901/A_V1', 'MAIN', 'WORST', 1, 35), (1145, 'E_901/A_V1', 'MAIN', 'WORST', 2, 5);
INSERT INTO scoring (scg_drw_number, scg_var_identity, scg_fct_content_digest, scg_rsv_version, scg_results_sha256,
                     scg_computed_role, scg_computed_tree_root)
VALUES (1145, 'E_901/A_V1', '{DIGEST}', 1, '{DIGEST}', 'DEV', 't'),
       (1147, 'E_901/B_V1', '{DIGEST}', 1, '{DIGEST}', 'DEV', 't'),
       (1146, 'E_902/C_V1', '{DIGEST}', 1, '{DIGEST}', 'DEV', 't');
INSERT INTO ticket_result (tkr_drw_number, tkr_var_identity, tkr_type, tkr_main_matches, tkr_powerball_matches,
                           tkr_division)
VALUES (1145, 'E_901/A_V1', 'TOP', 1, 0, 9), (1145, 'E_901/A_V1', 'WORST', 1, 0, 0);
INSERT INTO report_endpoint (rep_drw_number, rep_is_held, rep_is_pending, rep_workbook_was_asked)
VALUES (1145, 1, 0, 0), (1146, 0, 0, 0);
INSERT INTO report_coverage (rcv_drw_number, rcv_kind, rcv_file_is_present, rcv_is_current, rcv_is_valid,
                             rcv_is_loaded, rcv_reason)
VALUES (1145, 'TRACKS', 1, 1, 1, 1, NULL), (1146, 'TRACKS', 0, NULL, NULL, 0, 'no report was kept for this draw');
"""
# What the coverage view must say of the planted rows, variant by variant, for draws 1144 to 1147.
EXPECTED_STATES = {
    'E_901/A_V1': ['not yet due', 'FORECAST, scored', 'HOLE: a FORECAST with no score',
                   'FORECAST, pending: the draw has no result yet'],
    'E_901/B_V1': ['not yet due', 'NO_FORECAST: METHOD_FAILED', 'HOLE: no line',
                   'CONTRADICTION: a score for a draw with no result'],
    'E_902/C_V1': ['not yet due', 'CONTRADICTION: a line before the first target',
                   'CONTRADICTION: a NO_FORECAST with a score', 'FORECAST, pending: the draw has no result yet']}
# Statements that must be refused, each with the words SQLite must give as the cause.
REFUSED = [
    ('the stored Boolean takes 0 or 1 only', 'CHECK constraint failed',
     'INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (1150, 2)'),
    ('a forecast needs its draw', 'FOREIGN KEY constraint failed',
     f"INSERT INTO forecast (fct_drw_number, fct_var_identity, fct_status, fct_view_digest, fct_content_digest, "
     f"fct_var_fingerprint, fct_rsv_version, fct_results_sha256, fct_computed_role, fct_computed_tree_root, "
     f"fct_result_was_on_file) VALUES (9999, 'E_901/A_V1', 'FORECAST', '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', "
     f"'DEV', 't', 0)"),
    ('one answer only for a draw and variant', 'UNIQUE constraint failed',
     f"INSERT INTO forecast (fct_drw_number, fct_var_identity, fct_status, fct_view_digest, fct_content_digest, "
     f"fct_var_fingerprint, fct_rsv_version, fct_results_sha256, fct_computed_role, fct_computed_tree_root, "
     f"fct_result_was_on_file) VALUES (1145, 'E_901/A_V1', 'FORECAST', '{DIGEST}', '{DIGEST}', 'f', 1, '{DIGEST}', "
     f"'DEV', 't', 0)"),
    ('a FORECAST has no reason', 'CHECK constraint failed',
     "UPDATE forecast SET fct_reason = 'METHOD_FAILED' WHERE fct_drw_number = 1146 AND fct_status = 'FORECAST'"),
    ('a ticket number is one of its forecast\'s numbers', 'FOREIGN KEY constraint failed',
     "INSERT INTO ticket_number (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position, tkn_number) "
     "VALUES (1145, 'E_901/A_V1', 'MAIN', 'TOP', 3, 20)"),
    ('two numbers cannot share a frozen place', 'UNIQUE constraint failed',
     "INSERT INTO forecast_number (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number, fnm_forecast_score, "
     "fnm_frozen_place) VALUES (1145, 'E_901/A_V1', 'MAIN', 6, 1.0, 2)"),
    ('a ticket result needs its scoring', 'FOREIGN KEY constraint failed',
     "INSERT INTO ticket_result (tkr_drw_number, tkr_var_identity, tkr_type, tkr_main_matches, tkr_division) "
     "VALUES (1146, 'E_901/A_V1', 'TOP', 0, 0)"),
    ('a report that is loaded has no reason for not being loaded', 'CHECK constraint failed',
     "UPDATE report_coverage SET rcv_reason = 'x' WHERE rcv_drw_number = 1145"),
    ('a report that is loaded is present, current and valid', 'CHECK constraint failed',
     "UPDATE report_coverage SET rcv_is_current = NULL WHERE rcv_drw_number = 1145"),
    ('STRICT: text is not taken for a whole number', 'cannot store TEXT value in INTEGER column',
     "INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES ('soon', 0)"),
    ('a draw number is never empty', 'NOT NULL constraint failed',
     'INSERT INTO draw (drw_number, drw_has_drawn_results) VALUES (NULL, 0)'),
    ('a Powerball comes from the Powerball barrel', 'CHECK constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_position, dnm_bar_id, dnm_number) "
     "VALUES (1146, 'POWERBALL', 1, 'MAIN', 7)"),
    ('a number is drawn once in a barrel at a draw: a supplementary is not also a main', 'UNIQUE constraint failed',
     "INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_position, dnm_bar_id, dnm_number) "
     "VALUES (1145, 'SUPPLEMENTARY', 3, 'MAIN', 9)"),
    ('a variant\'s identity is its family and name', 'CHECK constraint failed',
     "UPDATE variant SET var_name = 'OTHER' WHERE var_identity = 'E_901/A_V1'"),
    ('family and name are a key of their own', 'UNIQUE constraint failed',
     "UPDATE variant SET var_family = 'E_901', var_name = 'A_V1', var_identity = 'E_901/A_V1' "
     "WHERE var_identity = 'E_901/B_V1'")]
# The owner's own objects, made after the build, to show how they are told from the supplied ones.
HIS_WORK = """
CREATE TABLE my_table (drw_number INTEGER PRIMARY KEY REFERENCES draw (drw_number), note TEXT) STRICT;
CREATE INDEX my_index ON my_table (note);
CREATE VIEW my_view AS SELECT drw_number, note FROM my_table;
CREATE TRIGGER my_trigger AFTER INSERT ON my_table BEGIN SELECT 1; END;
INSERT INTO my_table (drw_number, note) VALUES (1145, 'look again');
ANALYZE;
"""


def main() -> int:
    """Run every check and print each as yes or NO. Returns 0 if all are yes, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        print(f'  {"yes" if right else "NO "}  {words}')

    database = reader.open_sketch()
    things, references = reader.read_sketch(database)
    tables = [thing for thing in things if thing.kind == 'table']
    views = [thing for thing in things if thing.kind == 'view']
    names = [f[0] for thing in things for f in thing.fields]
    print(f'SQLite {sqlite3.sqlite_version}; the sketch v0.2: {len(tables)} tables, {len(views)} views, '
          f'{len(names)} fields, {len(references)} enforced references')

    print('\n1. Structure and names')
    show('every table is STRICT', all(thing.sql.rstrip().endswith(('STRICT', 'WITHOUT ROWID')) and 'STRICT' in
                                      thing.sql.rsplit(')', 1)[1] for thing in tables))
    acronyms = [thing.acronym for thing in things]
    show(f'every table and view has its own acronym ({len(set(acronyms))} of {len(things)})',
         len(set(acronyms)) == len(things) and all(len(acronym) == 3 for acronym in acronyms))
    stray = [f[0] for thing in things for f in thing.fields if not f[0].startswith(thing.acronym + '_')]
    show(f'every field of every table AND view begins with its acronym{": " + ", ".join(stray) if stray else ""}',
         not stray)
    show('the definition carries its version (2) and the facility\'s mark',
         database.execute('PRAGMA user_version').fetchone()[0] == 2
         and database.execute('PRAGMA application_id').fetchone()[0] == MARK)

    print('\n2. The dictionary seed against the sketch, both ways')
    seed = reader.seed()
    missing, extra = [name for name in names if name not in seed], [name for name in seed if name not in names]
    show(f'every field has an entry ({len(names)} fields){": " + ", ".join(missing) if missing else ""}', not missing)
    show(f'every entry has a field ({len(seed)} entries){": " + ", ".join(extra) if extra else ""}', not extra)
    poor = [name for name, entry in seed.items() if entry[0] not in ('IN', 'CALC', 'LOADER', 'VIEW')
            or not entry[1] or not entry[2]]
    show('every entry has an origin, a source and a meaning', not poor)
    silent = [f[0] for thing in tables for f in thing.fields if not f[2] and not seed[f[0]][4]]
    show(f'every field that may be empty says what empty means{": " + ", ".join(silent) if silent else ""}',
         not silent)

    print('\n3. Invented rows, and the supplied views on them')
    database.executescript(INVENTED)
    show('no foreign key is broken, and SQLite finds the database sound',
         not database.execute('PRAGMA foreign_key_check').fetchall()
         and database.execute('PRAGMA integrity_check').fetchone()[0] == 'ok')
    found = {}
    for draw, identity, state in database.execute('SELECT vtc_drw_number, vtc_var_identity, vtc_state FROM '
                                                  'v_target_coverage ORDER BY vtc_var_identity, vtc_drw_number'):
        found.setdefault(identity, []).append(state)
    show('v_target_coverage gives every variant a row at every draw, in the seven states planted',
         found == EXPECTED_STATES)
    for identity, states in found.items():
        print(f'         {identity}, draws 1144 to 1147:')
        for state in states:
            print(f'             {state}')
    wide = dict((row[0], row[2:]) for row in database.execute('SELECT * FROM v_draw_wide'))
    show('v_draw_wide: a drawn draw on one row in recorded order, supplementaries apart; a pending draw all empty',
         wide[1145] == (21, 9, 4, 30, 2, 17, 35, 11, 5, 12, 33) and wide[1147] == (None,) * 11)
    show('v_draw_sorted: the mains in rising order, as a score line holds them',
         [row[0] for row in database.execute('SELECT vds_number FROM v_draw_sorted WHERE vds_drw_number = 1145 '
                                             'ORDER BY vds_sorted_place')] == [2, 4, 9, 17, 21, 30, 35])
    hits = {(row[0], row[1]): row[2:] for row in database.execute(
        'SELECT vfh_drw_number, vfh_number, vfh_was_drawn, vfh_supplementary_position FROM v_forecast_number_hit')}
    show('v_forecast_number_hit: a main hit; a miss; a supplementary (which one, and not a main hit); pending unknown',
         hits == {(1145, 9): (1, 0), (1145, 3): (0, 0), (1145, 5): (0, 1), (1145, 35): (1, 0), (1147, 9): (None, None)})
    ticket = database.execute("SELECT vth_type, vth_position, vth_number, vth_was_drawn, vth_supplementary_position "
                              "FROM v_ticket_number_hit ORDER BY 1, 2").fetchall()
    show('v_ticket_number_hit: the tickets in their recorded order, WORST from the last place backwards',
         ticket == [('TOP', 1, 9, 1, 0), ('TOP', 2, 3, 0, 0), ('WORST', 1, 35, 1, 0), ('WORST', 2, 5, 0, 1)])
    show('v_track_division_wins: one win in division 9 for the TOP track, none shown for no prize',
         database.execute('SELECT * FROM v_track_division_wins').fetchall() == [('E_901/A_V1', 'TOP', 9, 1)])
    show('v_results_version_unmatched: every record whose version has no ledger line is listed (8 and 3)',
         database.execute('SELECT vru_record, count(*) FROM v_results_version_unmatched GROUP BY 1 ORDER BY 1'
                          ).fetchall() == [('forecast', 8), ('score', 3)])
    database.commit()

    print('\n4. What must be refused, each for its own cause')
    for words, cause, statement in REFUSED:
        try:
            database.execute(statement)
            database.rollback()
            show(f'{words}: NOT REFUSED', False)
        except sqlite3.Error as fault:
            database.rollback()
            show(f'{words}\n         {str(fault)[:90]}', cause in str(fault))

    print('\n5. His own objects, told from the supplied ones')
    database.execute("INSERT INTO supplied_object (sob_name, sob_type) SELECT name, type FROM sqlite_master "
                     "WHERE name NOT LIKE 'sqlite\\_%' ESCAPE '\\'")
    database.executescript(HIS_WORK)
    his = database.execute("SELECT type, name FROM sqlite_master WHERE name NOT LIKE 'sqlite\\_%' ESCAPE '\\' "
                           "AND name NOT IN (SELECT sob_name FROM supplied_object) ORDER BY name").fetchall()
    show('exactly his four objects are found (a table, an index, a view, a trigger), and none of SQLite\'s own',
         his == [('index', 'my_index'), ('table', 'my_table'), ('trigger', 'my_trigger'), ('view', 'my_view')])
    own = [row[0] for row in database.execute("SELECT name FROM sqlite_master WHERE name LIKE 'sqlite\\_%' "
                                              "ESCAPE '\\'")]
    show(f'SQLite\'s own objects are there ({len(own)}, sqlite_stat1 among them) and are never taken for his',
         'sqlite_stat1' in own)

    print('\nMODEL SKETCH v0.2 - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
