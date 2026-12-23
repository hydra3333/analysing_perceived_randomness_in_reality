"""R-052 stage 3: the design-time dictionary of the model sketch v0.3: every field's origin, source and meaning.

What this file is for
    One entry for every field of every table and view of model_sketch_v0_3.sql and of the two games' own files
    (the one view whose fields differ by game). At stage 4 it becomes the dictionary's source text, from which the
    database's own `dictionary` table is loaded and the readable field report is made (the owner's lean, D9: both
    forms from one source). check_model_sketch_v0_3.py fails if a field has no entry or an entry has no field;
    make_field_report_v0_3.py prints it beside the structure SQLite reports. That proves an entry is there, not
    that its meaning is right: review does that.
How an entry is written
    field | origin | source | meaning [| unit [| what NULL means]]
    origin: IN (copied), CALC (worked out at the build by reviewed code), LOADER (set by the loader), or VIEW
    followed by the field's logical type (VIEW INTEGER, VIEW REAL, VIEW TEXT): SQLite cannot report the type of a
    view's computed field, so the contract is stated here. A table's field takes its type from the definition.
    A line that begins with spaces continues the entry above it. Entries stand in the sketch's own field order.
The short names used for sources
    GD        src/methods/_common/GAME_DEFINITIONS.json
    laws      reporting/fair_laws.py, laws_of_game, and the reviewed code it calls (coverage 2.1)
    ledger    the game's results ledger beside the results file: one line a results version (research/reader.py)
    results   source_data/<GAME>_results_master.csv
    DECL      a variant's VARIANT.json
    FH, SH    the forecast list's header, the score list's header
    T, TE     a TARGET line's content, and its envelope;   S, SE  a SCORE line's content, and its envelope
    SI        results/research/<GAME>/SCIENCE_IDENTITY.json
    INV       results/research/<GAME>/reports/REPORT_INVENTORY.json
    TRK, MTH, HIT   the three ranking CSVs of a draw; "heading" names the CSV's own column heading
    OVH, OVL  an OV-1 series file's header, and one of its lines
    registry  reporting/measures.py (measures_of, sorts_of) and reporting/hit_rates.py (events_of)
For a report's column (TRK, MTH, HIT) the meaning here is a short pointer. The full words are the reporting part's
own, from its reviewed functions ranking_reports.csv_columns_text, method_reports.columns_text and
hit_rates.columns_text; the build copies them into dic_report_words, heading by heading, as they are.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, section 5.
"""

SEED_TEXT = """
bld_id | LOADER | - | always 1: the table has one row
bld_gam_id | LOADER | the command | the game this database is of
bld_tree_role | LOADER | ENVIRONMENT.ini | the role of the tree the build ran in
bld_tree_root | LOADER | ENVIRONMENT.ini | that tree's folder
bld_pc | LOADER | the PC's name | the PC the build ran on
bld_last_drw_number | LOADER | ledger, last line | N: the last accepted draw this database holds
bld_rsv_version | LOADER | ledger, last line | the accepted results' version at the build: compared at opening
bld_results_sha256 | LOADER | results | SHA-256 of the results file as read: compared at opening
bld_science_identity_sha256 | LOADER | SI | SHA-256 of the science identity as read: compared at opening
bld_report_inventory_state | LOADER | INV | READ, ABSENT or UNREADABLE: whether the tree's report inventory could be
    read at the build. Without one, what is held, pending or asked is not known (the rep_ fields are NULL)
bld_report_inventory_sha256 | LOADER | INV | SHA-256 of the inventory as read: compared at opening |  | no
    inventory could be read (it is absent, or unreadable)
bld_engine_fingerprint | LOADER | research/code_identity | the engine's fingerprint at the build
bld_reporting_fingerprint | LOADER | research/code_identity | the reporting part's fingerprint, whose code made the
    CALC values: compared at opening even when no CSV is loaded
bld_definition_version | LOADER | the SQL definition | the version of the definition this database was made from
bld_loader_version | LOADER | the loader | the loader's own version
bld_stamp | LOADER | the PC's clock | the stamp of the BUILD that made the data, yyyymmdd_hhmmssmmm, as in the built
    file's name: an identifier only; nothing is ordered by it. A copy saved later under a new name keeps this stamp
bld_sqlite_version | LOADER | SQLite | the version of SQLite that built the file
bld_database_fingerprint | LOADER | DB's supplied files | the fingerprint of the database software that ran:
    compared at opening
bld_database_release | LOADER | records/INSTALLED_DB.json | the release the database software came from |  | DEV
bld_tree_release | LOADER | records/INSTALLED.json | the release last applied to the tree: context |  | DEV
bld_job_ending | IN | records/JOB_LOG.jsonl, latest entry | how the latest job that covered this game ended
bld_report_only_failure | LOADER | that entry | the loader's own note of a report-only failure set aside (choice 7)
    |  | there was none
gam_id | IN | GD | the game
gam_profile_version | IN | GD | the profile's version: an identifier only
gam_era_id | IN | GD | the era
gam_first_drw_number | IN | GD | the game's first draw of the era
gam_supplementary_count | IN | GD | how many supplementary numbers a draw has (0 or 3)
gam_fair_any_prize | CALC | laws | the fair chance of any prize for one ticket at one draw | a chance
gam_fair_any_prize_FRACTION | CALC | laws | the same, exactly, as text p/q
gam_fair_bits_a_draw | CALC | laws | the bits of surprise fair draws give a draw (MR1's expectation) | bits
bar_id | IN | GD | the barrel
bar_low | IN | GD | its lowest number
bar_high | IN | GD | its highest number
bar_drawn_count | IN | GD | how many numbers are drawn from it
bar_fair_hits_a_draw | CALC | laws | luck's hits a draw for one ticket in this barrel | hits a draw
bar_fair_hits_a_draw_FRACTION | CALC | laws | the same, exactly, as text p/q
bar_fair_mean_rank | CALC | laws | luck's mean rank of a drawn number, (S + 1) / 2 (MR5, MR5.FROZEN) | a rank
bar_fair_top_wins | CALC | method_reports.pair_chances_of | MR11: the fair chance a draw that TOP has more hits than
    WORST | a chance
bar_fair_top_wins_FRACTION | CALC | method_reports.pair_chances_of | the same, exactly, as text p/q
bar_fair_worst_wins | CALC | method_reports.pair_chances_of | MR11: the fair chance a draw that WORST has more hits
    | a chance
bar_fair_worst_wins_FRACTION | CALC | method_reports.pair_chances_of | the same, exactly, as text p/q
bar_fair_tie | CALC | method_reports.pair_chances_of | MR11: the fair chance a draw of a tie | a chance
bar_fair_tie_FRACTION | CALC | method_reports.pair_chances_of | the same, exactly, as text p/q
mhc_hits | CALC | laws | a count of main hits by one ticket at one draw
mhc_fair_chance | CALC | laws | its fair chance | a chance
mhc_fair_chance_FRACTION | CALC | laws | the same, exactly, as text p/q
dvn_number | CALC | evaluation/divisions | a prize division of this game
dvn_fair_chance | CALC | laws | its fair chance for one ticket at one draw | a chance
dvn_fair_chance_FRACTION | CALC | laws | the same, exactly, as text p/q
dvn_fair_bits | CALC | laws | its bits of surprise | bits
mea_id | CALC | registry | a measure, as the reports name it
mea_level | CALC | registry | whether it is of a track or of a whole method
mea_title | CALC | registry | its title in the reports
mea_is_tested | CALC | registry | 1 if it has a test against luck (tails and Z); 0 if it is descriptive
mea_is_approximate | CALC | registry | 1 if its test is approximate: its eight tail fields are then empty by design
mea_field_stem | LOADER | the naming rule | its part of a field's name
srt_id | CALC | registry | a ranking (sort) of a measure, as the reports name it
srt_mea_id | CALC | registry | the measure it ranks
srt_title | CALC | registry | its title
srt_field_stem | LOADER | the naming rule | its part of a field's name
evt_id | CALC | registry | a kind of success of the hit rates (MR16)
evt_title | CALC | registry; HIT heading event_title, checked the same | its title
evt_same_test_as_mea_id | CALC | registry; HIT heading same_test_as, checked the same | the measure whose test this
    event's is
evt_fair_rate | CALC | laws | its fair chance a draw | a chance
evt_fair_rate_FRACTION | CALC | laws | the same, exactly, as text p/q
rsv_version | IN | ledger: version | a version of the accepted results
rsv_action | IN | ledger: action | what made it
rsv_master_sha256 | IN | ledger: master_sha256 | SHA-256 of the results file at that version
rsv_first_drw_number | IN | ledger: first_draw | the first draw it held
rsv_last_drw_number | IN | ledger: last_draw | the last draw it held
rsv_draw_count | IN | ledger: draw_count | how many draws it held
rsv_added_count | IN | ledger: added_count | how many draws that version added | draws | not recorded
rsv_added_first_drw_number | IN | ledger: added_first | the first draw it added |  | none, or not recorded
rsv_added_last_drw_number | IN | ledger: added_last | the last draw it added |  | none, or not recorded
rsv_is_latest | LOADER | ledger | 1 for the last line, the only one checked against the results file; earlier lines
    are evidence as found
drw_number | IN | results; N + 1 by the loader | a draw: the only scientific time axis
drw_has_drawn_results | LOADER | results against N | 1 through N; 0 for N + 1, which is pending (the owner's field)
dnm_drw_number | IN | results | the draw
dnm_role | IN | results | MAIN, POWERBALL or SUPPLEMENTARY
dnm_drawn_order | IN | results | its place in the published order of its own kind (the mains 1 to 7; Oz Lotto's
    supplementaries 1 to 3; the Powerball 1), taken as the operator's drawn order by the owner's decision; not
    verified as physical order, and no order ACROSS the kinds is recorded
dnm_is_supplementary | LOADER | the role | 1 for a supplementary number, else 0: the owner's flag; a CHECK ties
    it to the role
dnm_is_powerball | LOADER | the role | 1 for the Powerball, else 0: the owner's flag; a CHECK ties it to the
    role
dnm_bar_id | LOADER | the role | the barrel it came from: a supplementary comes from MAIN and is not a main hit
dnm_number | IN | results | the number drawn
var_identity | IN | DECL | family/variant: the same in every build and tree
var_family | IN | DECL: family | the family
var_name | IN | DECL: variant | the variant's name within its family
var_title | IN | DECL: title | the one-line description
var_description | IN | DECL: description | the longer description
var_observation_view | IN | DECL: observation_view | which view of earlier draws it is permitted
var_fingerprint | IN | the software; FH, SH and SI checked the same | the fingerprint of this version's software
var_list_format | IN | FH: format; SH checked the same | the format of its two lists
var_first_target_drw_number | IN | FH: first_target; checked against SI and the declaration | F: the first draw it
    is due a forecast for
var_established_drw_number | IN | IN_PLACE_SINCE: in_place_since_<this game> | E: the last draw the tree held for
    THIS game when this version was first used there; it differs between trees. The other game's E is in that game's
    database |  | not known: the file is absent, cannot be read, or names no draw for this game
var_in_place_fingerprint | IN | IN_PLACE_SINCE: fingerprint | the fingerprint that file was written for; checked
    equal to var_fingerprint |  | not known, as for E
var_counted_from_drw_number | IN | SI: counted_from | the draw it counts from in the prevailing OV-1 series, as the
    science identity records it; checked equal to E + 1 where E is known; a different draw from F |  | the identity
    records none
var_last_target_drw_number | IN | SI: last_target; checked against the list | its last TARGET line's draw |  | none
var_last_scored_drw_number | IN | SI: last_scored; checked against the list | its last scored draw |  | none
vgm_var_identity | IN | DECL | the variant
vgm_game | IN | DECL: games | a game its declaration supports (either game, whichever database this is)
vgm_minimum_earlier_draws | IN | DECL: minimum_earlier_draws | the earlier draws it needs in that game | draws
fct_drw_number | IN | T: target | the draw the forecast is for
fct_var_identity | IN | T: family, variant | the variant
fct_status | IN | T: status | FORECAST or NO_FORECAST
fct_reason | IN | T: reason | why there is no forecast |  | it is a FORECAST
fct_failure_detail | IN | TE: detail | the failure's own words, for METHOD_FAILED |  | no failure
fct_view_digest | IN | T: permitted_view_digest | the digest of the earlier draws the method was shown
fct_content_digest | IN | the line: content_digest | the digest of the line's content; a score names it
fct_var_fingerprint | IN | T: configuration.variant_fingerprint | the software version that made it
fct_seed | IN | T: seed | the seed |  | none: no method uses one today
fct_rsv_version | IN | TE: results_version | the results version it was made from (a logical link to the ledger)
fct_results_sha256 | IN | TE: results_sha256 | that version's digest; version and digest link together
fct_computed_role | IN | TE: computed_in.role | the role of the tree that computed it
fct_computed_tree_root | IN | TE: computed_in.tree_root | that tree's folder
fct_computed_pc | IN | TE: computed_in.pc | the PC |  | an older line that recorded none
fct_result_was_on_file | IN | TE: target_result_on_file | the tree's bookkeeping when the line was written; it
    proves neither foreknowledge nor ignorance
fct_rerun_name | IN | TE: rerun | the name of a historical walk-forward rerun that wrote the line. The key is read
    by research/game_state.py; no program in the tree writes it today |  | not written by a rerun: every line of
    today's job
fnm_drw_number | IN | T | the draw
fnm_var_identity | IN | T | the variant
fnm_bar_id | IN | T: barrels | the barrel
fnm_number | IN | T: barrels.<barrel>.ranking | a number of that barrel
fnm_forecast_score | IN | T: barrels.<barrel>.scores | the method's own score of the number before the draw, in the
    method's own units: not comparable between variants
fnm_frozen_place | IN | T: barrels.<barrel>.ranking, its order | the number's place in the stored ranking, 1 the
    best; ties were broken once and are frozen | a place
tkn_drw_number | IN | T | the draw
tkn_var_identity | IN | T | the variant
tkn_bar_id | IN | T | the barrel
tkn_type | IN | T: top or worst | TOP or WORST
tkn_position | IN | T: its order in top or worst | the number's place in the ticket as recorded; WORST runs from the
    last place backwards
tkn_number | IN | T: top, worst | the number
scg_drw_number | IN | S: target | the draw
scg_var_identity | IN | S | the variant
scg_fct_content_digest | IN | S: forecast_content_digest | the digest of the forecast it scored: checked equal to
    the forecast's own, which is checked against a digest worked out afresh from the line's content
scg_rsv_version | IN | SE: results_version | the results version it was scored against
scg_results_sha256 | IN | SE: results_sha256 | that version's digest
scg_computed_role | IN | SE: computed_in.role | the role of the tree that scored it
scg_computed_tree_root | IN | SE: computed_in.tree_root | that tree's folder
scg_computed_pc | IN | SE: computed_in.pc | the PC |  | an older line that recorded none
tkr_drw_number | IN | S | the draw
tkr_var_identity | IN | S | the variant
tkr_type | IN | S: top or worst | TOP or WORST
tkr_main_matches | IN | S: matches.MAIN | the ticket's main numbers that were drawn | hits
tkr_powerball_matches | IN | S: matches.POWERBALL | 1 if its Powerball was drawn | hits | the game is Oz Lotto
tkr_supplementary_matches | IN | S: supplementary_matches | how many of its numbers were supplementaries | matches |
    the game is Powerball
tkr_division | IN | S: divisions | the prize division; 0 means scored, and no prize
mdf_drw_number | CALC | method_table.MethodHistory | the scored draw
mdf_var_identity | CALC | method_table.MethodHistory | the variant
mdf_bar_id | CALC | method_table.MethodHistory | the barrel
mdf_mid_rank_total | CALC | method_table.MethodHistory | the total of the drawn numbers' mid-ranks in the method's
    ranking | ranks
mdf_mid_rank_fair_variance | CALC | method_table.MethodHistory | luck's variance of that TOTAL, given the ranking's
    ties
mdf_mid_rank_fair_variance_FRACTION | CALC | method_table.MethodHistory | the same, exactly, as text p/q
mdf_mean_mid_rank | CALC | method_table.MethodHistory | that total over the numbers drawn, as the workbook shows it
    | a rank
mdf_frozen_place_total | CALC | method_table.MethodHistory | the total of the drawn numbers' frozen places | places
mdf_mean_frozen_place | CALC | method_table.MethodHistory | that total over the numbers drawn | a place
mdf_mr10_gain | CALC | method_table.MethodHistory | MR10's gain at the draw
mdf_mr10_fair_gain | CALC | method_table.MethodHistory | luck's expected gain, from the method's own ties
mdf_mr10_fair_variance | CALC | method_table.MethodHistory | luck's variance of the gain
mdf_mr10_bottom_gain | CALC | method_table.MethodHistory | MR10.BOTTOM's gain at the draw
mdf_mr10_bottom_fair_gain | CALC | method_table.MethodHistory | luck's expected gain for it
mdf_mr10_bottom_fair_variance | CALC | method_table.MethodHistory | luck's variance of it
mdf_top_less_worst_hits | CALC | method_table.MethodHistory | D: the TOP ticket's hits less the WORST ticket's, in
    this barrel | hits
rin_id | LOADER | - | always 1
rin_format | IN | INV: format | the inventory's format
rin_made_in_role | IN | INV: made_from.tree | the role of the tree the reports were made in |  | not noted
rin_made_in_tree_root | IN | INV: made_from.tree | that tree's folder: where, not a reason to remake |  | not noted
rin_reporting_fingerprint | IN | INV: made_from.reporting | the reporting part that made them |  | not noted
rin_engine_fingerprint | IN | INV: made_from.engine | the engine they were made from |  | not noted
rin_reported_to_drw_number | IN | INV: reported_to | the draw the reports were last brought to, as found: it need
    not be a draw of this database, so it is no foreign key |  | none yet
rin_is_complete | IN | INV: complete | 1 once ALL has established complete coverage
rst_name | IN | the effective report settings | a report setting in force NOW: context, never evidence of the past
rst_value | IN | the effective report settings | its value now
rep_drw_number | LOADER | draw | a draw of this database, as an endpoint a ranking report could run to
rep_is_eligible | LOADER | reporting/report_job.scored_draws | 1 if a ranking report can run to this draw: some
    track of the report's population has a score for it and it lies below any results-not-current marker; else 0
rep_is_held | IN | INV: held | 1 if the inventory holds reports for it, 0 if not |  | no inventory could be read:
    not known
rep_is_pending | IN | INV: pending | 1 if its reports must still be made, 0 if not |  | no inventory could be read:
    not known
rep_workbook_was_asked | IN | INV: workbooks_asked | 1 if its workbook was asked for; it says nothing about a CSV |
    | no inventory could be read: not known
rcv_drw_number | LOADER | - | the draw
rcv_kind | LOADER | - | TRACKS, METHODS or HIT_RATES
rcv_file_is_present | LOADER | the reports folder | 1 if the CSV file is there
rcv_is_current | LOADER | the inventory, reporting/inventory.staleness | 1 current: the draw is held, not pending
    and not stale by the reviewed rule; 0 stale |  | the evidence cannot say: no inventory, a draw the inventory
    does not hold, or a pending draw
rcv_is_valid | LOADER | the loader's checks | 1 passed its checks, 0 failed |  | not examined
rcv_is_loaded | LOADER | - | 1 if its rows are in this database
rcv_made_times_status | IN | made_times.csv: status | the status that file gives it: it corroborates only |  | none
rcv_file_tree_role | IN | the CSV: tree_role | the role the loaded file says it was made in |  | not loaded
rcv_reason | LOADER | - | why it is not loaded, in plain words |  | it is loaded
trr_drw_number | IN | TRK: draw | the draw the report runs through
trr_tree_root | IN | TRK: tree_root | the tree folder the file says it was made in
trr_results_not_current_from | IN | TRK: results_not_current_from | the report's results-not-current marker |  |
    none
trr_tracks | IN | TRK: tracks | the report's own population of tracks, variants since retired included
trr_tracks_with_scores | IN | TRK: tracks_with_scores | those with a score
trr_tests_a_track | IN | TRK: tests_a_track | how many distinct tests against luck one track has in this game
trr_tests_in_scope | IN | TRK: tests_in_scope | every distinct test of the GAME in scope: the tracks' tests for each
    track with a score AND the methods' tests for each method with one (reporting/measures.tests_in_scope). The
    track CSV's own guide words say less; they are kept as they are in dic_report_words | tests
trr_yardstick_illustrative | IN | TRK: yardstick_illustrative | a reference line for Z (the report's guide has its
    definition) | sigmas | not defined at that draw
trr_yardstick_list_one_end | IN | TRK: yardstick_list_one_end | the yardstick for one end of this list | sigmas |
    not defined at that draw
trr_yardstick_list_both_ends | IN | TRK: yardstick_list_both_ends | for both ends of this list | sigmas | not
    defined at that draw
trr_yardstick_game_both_ends | IN | TRK: yardstick_game_both_ends | for both ends across the game's tests | sigmas |
    not defined at that draw
trk_drw_number | IN | TRK: draw | the draw the report runs through (not a draw the track forecast)
trk_var_identity | IN | TRK: line | the variant
trk_type | IN | TRK: readout | TOP or WORST
trk_scored | IN | TRK: scored | its scored draws through that draw: the denominator of its rates | draws
trk_first_scored | IN | TRK: first_scored | its first scored draw | a draw | no scored draw
trk_last_scored | IN | TRK: last_scored | its last scored draw through that draw | a draw | no scored draw
trk_expected_targets | IN | TRK: expected_targets | targets expected of it from its first due draw | draws
trk_missing | IN | TRK: missing | expected targets with no score | draws
trk_missing_reasons | IN | TRK: missing_reasons | why, with counts, as reported |  | none ("-")
trk_grid_tag | IN | TRK: grid_tag | "grid as declared" or "selection unverified"
trk_low_n | IN | TRK: low_n | 1 if it has fewer than 30 scored draws
trk_main_hits | IN | TRK: main_hits | its main hits over its scored draws | hits
trk_main_luck | IN | TRK: main_luck | what luck gives over the same draws | hits | no scored draw
trk_last_ten | IN | TRK: last_ten | main hits at each of its latest ten scored draws, oldest first, one digit each:
    text, leading noughts kept |  | none ("-")
trk_tags | IN | TRK: tags | its tags, joined as reported |  | none ("-")
trk_MR7_MAIN_observed | IN | TRK: <measure>.observed | what the track did, in the measure's own unit |  | undefined
trk_MR7_MAIN_expected | IN | TRK: <measure>.expected | what luck gives over the same draws |  | undefined
trk_MR7_MAIN_kind | IN | TRK: <measure>.kind | how the two tails are known, in the report's own words (for example
    "exact" or "bracket") |  | no test
trk_MR7_MAIN_P_up_low | IN | TRK: <measure>.P_up_low | P_up is the chance under fair draws of at least the observed
    total; this is its lower end | a chance | approximate measure, or unknown end
trk_MR7_MAIN_P_up_high | IN | TRK: <measure>.P_up_high | the upper end of that chance | a chance | as above
trk_MR7_MAIN_log_P_up_low | IN | TRK: <measure>.log_P_up_low | its natural logarithm, the value held |  | as above
trk_MR7_MAIN_log_P_up_high | IN | TRK: <measure>.log_P_up_high | likewise |  | as above
trk_MR7_MAIN_P_lo_low | IN | TRK: <measure>.P_lo_low | P_lo is the chance under fair draws of at most the observed
    total; this is its lower end | a chance | as above
trk_MR7_MAIN_P_lo_high | IN | TRK: <measure>.P_lo_high | the upper end of that chance | a chance | as above
trk_MR7_MAIN_log_P_lo_low | IN | TRK: <measure>.log_P_lo_low | its natural logarithm |  | as above
trk_MR7_MAIN_log_P_lo_high | IN | TRK: <measure>.log_P_lo_high | likewise |  | as above
trk_MR7_MAIN_excess_sigma_low | IN | TRK: <measure>.excess_sigma_low | P_up as a one-sided normal sigma, lower end |
    sigmas | as above; can be infinite
trk_MR7_MAIN_excess_sigma_high | IN | TRK: <measure>.excess_sigma_high | its upper end | sigmas | as above
trk_MR7_MAIN_deficit_sigma_low | IN | TRK: <measure>.deficit_sigma_low | P_lo as a one-sided normal sigma, lower end
    | sigmas | as above
trk_MR7_MAIN_deficit_sigma_high | IN | TRK: <measure>.deficit_sigma_high | its upper end | sigmas | as above
trk_MR7_MAIN_Z_low | IN | TRK: <measure>.Z_low | the signed Z, the excess sigma less the deficit sigma, lower end:
    positive is more than luck gives | sigmas | undefined
trk_MR7_MAIN_Z_high | IN | TRK: <measure>.Z_high | Z, upper end | sigmas | undefined
trk_RANKING_MR7_MAIN_Z | IN | TRK: <sort>.rank | its competition rank (1, 1, 3) in that sort AS REPORTED, among the
    report's own population at that draw; gaps and ties are kept; never renumbered | a rank | unranked in that sort
trk_RANKTAGS_MR7_MAIN_Z | IN | TRK: <sort>.tags | that sort's tags for it (for example "order not resolved"), joined
    as reported |  | none ("-")
trk_RANKING_MR7_MAIN_RATE | IN | TRK: <sort>.rank | likewise for another sort of the same measure | a rank |
    unranked in that sort
trk_RANKTAGS_MR7_MAIN_RATE | IN | TRK: <sort>.tags | likewise |  | none ("-")
mtr_drw_number | IN | MTH: draw | the draw the report runs through
mtr_methods | IN | MTH: methods | the report's own population of methods
mtr_methods_with_scores | IN | MTH: methods_with_scores | those with a score
mtr_tests_a_method | IN | MTH: tests_a_method | distinct tests a method
mtr_tests_in_scope | IN | MTH: tests_in_scope | the same count as trr_tests_in_scope: every distinct test of the
    game in scope, which the game's yardstick is shared over | tests
mtr_approximate_tests | IN | MTH: approximate_tests | how many of them are approximate
mtr_yardstick_illustrative | IN | MTH: yardstick_illustrative | the illustrative yardstick, in sigmas | sigmas | not
    defined at that draw
mtr_yardstick_list_one_end | IN | MTH: yardstick_list_one_end | for one end of this list | sigmas | not defined at
    that draw
mtr_yardstick_list_both_ends | IN | MTH: yardstick_list_both_ends | for both ends of this list | sigmas | not
    defined at that draw
mtr_yardstick_game_both_ends | IN | MTH: yardstick_game_both_ends | for both ends across the game's tests | sigmas |
    not defined at that draw
mth_drw_number | IN | MTH: draw | the draw the report runs through
mth_var_identity | IN | MTH: line | the variant (the whole method: its ranking, not one ticket)
mth_scored | IN | MTH: scored | its scored draws through that draw | draws
mth_MR10_MAIN_observed_a_draw | IN | MTH: <measure>.observed_a_draw | the method's figure a draw: for MR10 the mean
    gain (for MR5 the mean rank of the numbers drawn; for MR11 the mean of TOP's hits less WORST's) |  | no scored
    draw
mth_MR10_MAIN_expected_a_draw | IN | MTH: <measure>.expected_a_draw | luck's figure a draw beside it (for MR10
    worked from the method's own ties) |  | no scored draw
mth_MR10_MAIN_excess | IN | MTH: <measure>.excess | the TOTAL above luck in the favourable direction (a greater
    gain; for MR5 a LOWER rank or place; for MR11 more TOP wins): the second key of its Z sort. It is not the
    difference of the two per-draw figures |  | no scored draw
mth_MR10_MAIN_kind | IN | MTH: <measure>.kind | "exact", "bound" (only bounds of an exact tail are known) or
    "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not calibrated) |  | no figure
mth_MR10_MAIN_P_up_low | IN | MTH: <measure>.P_up_low | P_up is the chance under fair draws of a result at least as
    FAVOURABLE as the observed; this is its lower bound | a chance | an approximate measure (empty by design), or
    only an upper bound is known
mth_MR10_MAIN_P_up_high | IN | MTH: <measure>.P_up_high | the upper bound of P_up | a chance | an approximate
    measure (empty by design), or only an upper bound is known
mth_MR10_MAIN_log_P_up_low | IN | MTH: <measure>.log_P_up_low | the natural logarithm of P_up_low: the value the
    reports hold |  | an approximate measure (empty by design), or only an upper bound is known
mth_MR10_MAIN_log_P_up_high | IN | MTH: <measure>.log_P_up_high | the natural logarithm of P_up_high |  | an
    approximate measure (empty by design), or only an upper bound is known
mth_MR10_MAIN_P_lo_low | IN | MTH: <measure>.P_lo_low | P_lo is the chance under fair draws of a result at least as
    UNFAVOURABLE as the observed; this is its lower bound | a chance | an approximate measure (empty by design), or
    only an upper bound is known
mth_MR10_MAIN_P_lo_high | IN | MTH: <measure>.P_lo_high | the upper bound of P_lo | a chance | an approximate
    measure (empty by design), or only an upper bound is known
mth_MR10_MAIN_log_P_lo_low | IN | MTH: <measure>.log_P_lo_low | the natural logarithm of P_lo_low |  | an
    approximate measure (empty by design), or only an upper bound is known
mth_MR10_MAIN_log_P_lo_high | IN | MTH: <measure>.log_P_lo_high | the natural logarithm of P_lo_high |  | an
    approximate measure (empty by design), or only an upper bound is known
mth_MR10_MAIN_Z_low | IN | MTH: <measure>.Z_low | the signed Z, positive in the FAVOURABLE direction, or its lower
    bound (it can be -inf). For an approximate measure it is the normal figure, the total above luck over its fair
    spread, the same in both Z fields, and does not follow from the tail fields | sigmas | undefined: Z_note says
    why
mth_MR10_MAIN_Z_high | IN | MTH: <measure>.Z_high | the upper bound of the signed Z (it can be inf); equal to Z_low
    for an exact or an approximate figure | sigmas | undefined: Z_note says why
mth_MR10_MAIN_Z_note | IN | MTH: <measure>.Z_note | why Z is undefined, where it is, in the report's own words (for
    example "no variance: every number was scored equally") |  | Z is defined
mth_RANKING_MR10_MAIN_Z | IN | MTH: <sort>.rank | its rank in that sort as reported; never renumbered | a rank |
    unranked in that sort
mth_RANKTAGS_MR10_MAIN_Z | IN | MTH: <sort>.tags | that sort's tags for it |  | none ("-")
hit_drw_number | IN | HIT: draw | the draw the report runs through
hit_var_identity | IN | HIT: line | the variant
hit_type | IN | HIT: readout | TOP or WORST
hit_evt_id | IN | HIT: event | the kind of success
hit_scored | IN | HIT: scored | the track's scored draws: the denominator; a track with none still has rows | draws
hit_grid_tag | IN | HIT: grid_tag | the track's grid tag
hit_low_n | IN | HIT: low_n | 1 if the track has fewer than 30 scored draws
hit_successes | IN | HIT: successes | scored draws at which the event happened | draws | no scored draw
hit_rate | IN | HIT: rate | successes over scored draws | a rate | no scored draw
hit_fair_rate | IN | HIT: fair_rate | luck's chance a draw AS THE FILE HAS IT; where present it is checked against
    evt_fair_rate, which holds the chance for every event whether or not a track is scored | a chance | the track
    has no scored draw: the file writes "-"
hit_expected | IN | HIT: expected | what luck gives over the same draws | draws | no scored draw
hit_interval_low | IN | HIT: interval_low | the lower end of the interval for the true rate | a rate | undefined
hit_interval_high | IN | HIT: interval_high | its upper end | a rate | undefined
hit_P_up | IN | HIT: P_up | the chance under fair draws of at least that many successes | a chance | too small to
    write, or undefined
hit_log_P_up | IN | HIT: log_P_up | its natural logarithm |  | undefined
hit_P_lo | IN | HIT: P_lo | the chance under fair draws of at most that many successes | a chance | too small to
    write, or undefined
hit_log_P_lo | IN | HIT: log_P_lo | its natural logarithm |  | undefined
hit_excess_sigma | IN | HIT: excess_sigma | the upper tail as sigmas | sigmas | undefined
hit_deficit_sigma | IN | HIT: deficit_sigma | the lower tail as sigmas | sigmas | undefined
hit_Z | IN | HIT: Z | Z: positive is better than luck | sigmas | undefined
hit_RANKING_Z | IN | HIT: Z.rank | its rank by Z as reported; never renumbered | a rank | unranked
hit_RANKTAGS_Z | IN | HIT: Z.tags | that sort's tags |  | none ("-")
hit_k_3_is_attainable | LOADER | HIT: k_3 and the four cells after it | 1 if those five cells are numbers; 0 if all
    five say "not attainable at this n" (even k = n does not reach 3 sigma) |  | the track has no scored draw: all
    five are "-"
hit_k_3 | IN | HIT: k_3 | the least number of successes that reaches 3 sigma over the track's scored draws |
    successes | not attainable (hit_k_3_is_attainable is 0), or no scored draw (that field is NULL too)
hit_needed_rate | IN | HIT: needed_rate | k_3 over the scored draws: the rate a result must reach | a rate | as for
    hit_k_3
hit_needed_ratio | IN | HIT: needed_ratio | how many times luck's rate that is | a ratio | as for hit_k_3
hit_power_1_5x | IN | HIT: power_1.5x | the chance of reaching k_3 if the true rate were constantly 1.5 times the
    fair rate | a chance | as for hit_k_3
hit_power_2x | IN | HIT: power_2x | the same if the true rate were constantly twice the fair rate | a chance | as
    for hit_k_3
hit_RANKING_interval_low | IN | HIT: interval_low.rank | its rank by the interval's lower end as reported | a rank |
    unranked
ovs_id | IN | the file | EXPLORATORY or PREVAILING
ovs_kernel_version | IN | OVH: kernel_version | the kernel's version
ovs_bar | IN | OVH: bar | the bar, as text exactly as supplied
ovd_ovs_id | IN | OVH | the series
ovd_index | IN | OVH: lambdas, its place | which of the six lambdas
ovd_lambda | LOADER | ovd_lambda_FRACTION | the lambda as a number
ovd_lambda_FRACTION | IN | OVH: lambdas | the lambda exactly as the header has it, as text p/q
ovl_ovs_id | IN | the file | the series
ovl_drw_number | IN | OVL: content.draw | the draw
ovl_x | IN | OVL: content.x | X for the draw in that series
ovl_variance | LOADER | ovl_variance_FRACTION | the variance as a number
ovl_variance_FRACTION | IN | OVL: content.variance | the exact variance pair as stored, written p/q (0/1 when it is
    nought)
ovl_factor_is_one | IN | OVL: content.factor_is_one | 1 if the factor is exactly one
ovl_z_text | IN | OVL: content.z | Z exactly as supplied, as text |  | undefined, as supplied
ovl_score_lower_bound_text | IN | OVL: content.score_lower_bound | the lower bound, as text exactly as supplied
ovl_crossed | IN | OVL: content.crossed | 1 if the bar was crossed
ovl_counted_before_result | IN | OVL: audit.counted_before_result | counted forecasts made before their result
ovl_counted_after_result | IN | OVL: audit.counted_after_result | counted forecasts made after it
ovg_ovs_id | IN | OVL | the series
ovg_drw_number | IN | OVL | the draw
ovg_ovd_index | IN | OVL: its place in the six | which lambda
ovg_log_factor_text | IN | OVL: content.log_factors | that lambda's log-factor, a large whole number as text
ovg_running_log_text | IN | OVL: content.running_logs | its running sum, likewise as text
ovw_ovs_id | IN | OVL | the series
ovw_drw_number | IN | OVL | the draw
ovw_number | IN | OVL: content.weights, its place | a number of the main barrel
ovw_weight | IN | OVL: content.weights | its weight
ovm_ovs_id | IN | OVL | the series
ovm_drw_number | IN | OVL | the draw
ovm_variant_identity | IN | OVL: content.cohort.variant | a member of the cohort AS STORED: it can name a variant
    since retired, which has no other row here (the owner's express exception)
ovm_state | IN | OVL: content.cohort.state | its state in the cohort
ovm_reason | IN | OVL: content.cohort.reason | the reason for that state |  | it has none
ovc_ovs_id | IN | OVL | the series
ovc_drw_number | IN | OVL | the draw
ovc_role | IN | OVL: audit.computed_in | a tree role
ovc_count | IN | OVL: audit.computed_in | counted forecasts computed in that role
sfl_path | LOADER | the tree | a file the build read, from the tree's folder; never a file of an omitted variant
sfl_kind | LOADER | - | what kind of file it is
sfl_size | LOADER | the file | its size in bytes as read | bytes
sfl_sha256 | LOADER | the file | its SHA-256 as read; checked against SI where SI records one |  | not hashed
sfl_var_identity | LOADER | - | the variant it belongs to |  | it belongs to no one variant
sfl_drw_number | LOADER | - | the draw it is of |  | it is of no one draw
sob_name | LOADER | sqlite_master, before the build's final checks | an object the build made
sob_type | LOADER | the same | table, index, view or trigger
sob_acronym | LOADER | the dictionary's source | the three letters every field of that table or view begins with |
    | an index or a trigger
sob_description | LOADER | the dictionary's source | what one row of that table or view is |  | an index or a
    trigger
dic_table | LOADER | the definition | a supplied table or view
dic_field | LOADER | the definition | one of its fields
dic_position | LOADER | the definition | the field's place among its table's fields
dic_type | LOADER | the definition; for a view's field the dictionary's source | INTEGER, REAL or TEXT
dic_meaning | LOADER | the dictionary's source | what the field means
dic_unit | LOADER | the dictionary's source | its unit |  | plain from the meaning
dic_null_means | LOADER | the dictionary's source | what NULL means in it |  | it is never NULL, or plain from the
    meaning
dic_origin | LOADER | the dictionary's source | IN, CALC, VIEW or LOADER
dic_source | LOADER | the dictionary's source | the file and its exact heading or key
dic_report_words | IN | the reports' column guide | the guide's own words for a report column, as they are |  | the
    tree has no guide, or the field is not a report column
vds_drw_number | VIEW INTEGER | drawn_number | the draw
vds_sorted_place | VIEW INTEGER | drawn_number | the number's place among the mains in rising order, as a score line
    has them
vds_number | VIEW INTEGER | drawn_number | the number
vtc_drw_number | VIEW INTEGER | draw | the draw
vtc_var_identity | VIEW TEXT | variant | the variant
vtc_state | VIEW TEXT | forecast, scoring | what there is for it: not yet due; scored; NO_FORECAST and its reason;
    pending; a hole; a contradiction. Never NULL.
vfh_drw_number | VIEW INTEGER | forecast_number | the draw the forecast is for
vfh_var_identity | VIEW TEXT | forecast_number | the variant
vfh_bar_id | VIEW TEXT | forecast_number | the barrel
vfh_number | VIEW INTEGER | forecast_number | a number of the forecast: every label, picked for a ticket or not
vfh_frozen_place | VIEW INTEGER | forecast_number | its frozen place
vfh_was_drawn | VIEW INTEGER | drawn_number | 1 if it was drawn in its own barrel, 0 if not; a supplementary is not
    a main hit |  | the draw is pending: not known
vfh_supplementary_drawn_order | VIEW INTEGER | drawn_number | which supplementary it was, by its drawn order (1 to
    3); 0 if none |  | the draw is pending: not known
vth_drw_number | VIEW INTEGER | ticket_number | the draw
vth_var_identity | VIEW TEXT | ticket_number | the variant
vth_bar_id | VIEW TEXT | ticket_number | the barrel
vth_type | VIEW TEXT | ticket_number | TOP or WORST
vth_position | VIEW INTEGER | ticket_number | the number's place in the ticket
vth_number | VIEW INTEGER | ticket_number | the number
vth_was_drawn | VIEW INTEGER | v_forecast_number_hit | 1 if drawn in its own barrel, 0 if not |  | pending: not
    known
vth_supplementary_drawn_order | VIEW INTEGER | v_forecast_number_hit | which supplementary it was; 0 if none |  |
    pending: not known
vfr_drw_number | VIEW INTEGER | forecast_number | the draw the forecast is for
vfr_var_identity | VIEW TEXT | forecast_number | the variant
vfr_bar_id | VIEW TEXT | forecast_number | the barrel
vfr_number | VIEW INTEGER | forecast_number | a number of the forecast
vfr_forecast_score | VIEW REAL | forecast_number | the method's own score of it
vfr_frozen_place | VIEW INTEGER | forecast_number | its frozen place: ties broken once and kept | a place
vfr_mid_rank | VIEW REAL | forecast_number | its mid-rank: numbers scored exactly equally share the middle of the
    places they occupy, best (highest score) first; exact halves. A different quantity from the frozen place: MR5
    uses this one, MR5.FROZEN the other | a rank
vdr_var_identity | VIEW TEXT | ticket_result | the variant
vdr_type | VIEW TEXT | ticket_result | TOP or WORST
vdr_drw_number | VIEW INTEGER | ticket_result | one of the track's own scored draws: the two counts run through it
    and no later draw
vdr_dvn_number | VIEW INTEGER | division | a prize division of this game (1 to 9 in Powerball, 1 to 7 in Oz Lotto)
vdr_scored_so_far | VIEW INTEGER | ticket_result | the track's scored draws up to and including this one: its
    chances to win | draws
vdr_wins_so_far | VIEW INTEGER | ticket_result | how often it won that division at those draws. 0 is a real nought;
    a track with no scored draw has no row at all | draws
vtr_var_identity | VIEW TEXT | ticket_result | the variant
vtr_type | VIEW TEXT | ticket_result | TOP or WORST
vtr_drw_number | VIEW INTEGER | ticket_result | one of the track's own scored draws
vtr_main_matches | VIEW INTEGER | ticket_result | the ticket's main hits at this draw | hits
vtr_scored_so_far | VIEW INTEGER | ticket_result | its scored draws up to and including this one | draws
vtr_main_hits_so_far | VIEW INTEGER | ticket_result | its main hits over those draws | hits
vtr_main_above_luck_so_far | VIEW REAL | ticket_result, barrel | its main hits so far less luck's expectation of
    them: the quantity the Draw detail sheet charts, here added up in floating point | hits
vtr_powerball_above_luck_so_far | VIEW REAL | ticket_result, barrel | the same for the Powerball barrel | hits | the
    game is Oz Lotto
vtm_drw_number | VIEW INTEGER | track_result | the draw the report runs through
vtm_var_identity | VIEW TEXT | track_result | the variant
vtm_type | VIEW TEXT | track_result | TOP or WORST
vtm_mea_id | VIEW TEXT | track_result, by field name | the measure, as a value: joins to measure
vtm_observed | VIEW REAL | track_result | that measure's observed total over the track's scored draws |  | no scored
    draw
vtm_expected | VIEW REAL | track_result | fair draws' expectation of that total |  | no scored draw
vtm_kind | VIEW TEXT | track_result | how the two tails are known: "exact", "bracket" or "bound" |  | no scored draw
vtm_P_up_low | VIEW REAL | track_result | P_up is the chance under fair draws of at least the observed total; this
    is its lower bound | a chance | only an upper bound is known, or the chance is too small for a number (its
    logarithm holds it)
vtm_P_up_high | VIEW REAL | track_result | the upper bound of P_up | a chance | only an upper bound is known, or the
    chance is too small for a number (its logarithm holds it)
vtm_log_P_up_low | VIEW REAL | track_result | the natural logarithm of P_up_low: the value the reports hold |  |
    only an upper bound is known, or the chance is too small for a number (its logarithm holds it)
vtm_log_P_up_high | VIEW REAL | track_result | the natural logarithm of P_up_high |  | only an upper bound is known,
    or the chance is too small for a number (its logarithm holds it)
vtm_P_lo_low | VIEW REAL | track_result | P_lo is the chance under fair draws of at most the observed total; this is
    its lower bound | a chance | only an upper bound is known, or the chance is too small for a number (its
    logarithm holds it)
vtm_P_lo_high | VIEW REAL | track_result | the upper bound of P_lo | a chance | only an upper bound is known, or the
    chance is too small for a number (its logarithm holds it)
vtm_log_P_lo_low | VIEW REAL | track_result | the natural logarithm of P_lo_low |  | only an upper bound is known,
    or the chance is too small for a number (its logarithm holds it)
vtm_log_P_lo_high | VIEW REAL | track_result | the natural logarithm of P_lo_high |  | only an upper bound is known,
    or the chance is too small for a number (its logarithm holds it)
vtm_excess_sigma_low | VIEW REAL | track_result | the excess sigma, P_up as a one-sided normal sigma: its lower
    bound | sigmas | no scored draw
vtm_excess_sigma_high | VIEW REAL | track_result | the upper bound of the excess sigma; it can be inf | sigmas | no
    scored draw
vtm_deficit_sigma_low | VIEW REAL | track_result | the deficit sigma, P_lo as a one-sided normal sigma: its lower
    bound | sigmas | no scored draw
vtm_deficit_sigma_high | VIEW REAL | track_result | the upper bound of the deficit sigma; it can be inf | sigmas |
    no scored draw
vtm_Z_low | VIEW REAL | track_result | the signed Z, lower bound: positive is better than luck usually allows; it
    can be -inf | sigmas | undefined
vtm_Z_high | VIEW REAL | track_result | the signed Z, upper bound; it can be inf | sigmas | undefined
vtk_drw_number | VIEW INTEGER | track_result | the draw the report runs through
vtk_var_identity | VIEW TEXT | track_result | the variant
vtk_type | VIEW TEXT | track_result | TOP or WORST
vtk_srt_id | VIEW TEXT | track_result, by field name | the SORT, as a value: joins to sort. A measure can have
    several (MR7.MAIN has three), which is why ranks are apart from the views of values
vtk_rank | VIEW INTEGER | track_result | the competition rank (1, 1, 3) in that sort AS REPORTED, among the report's
    own population at that draw; gaps and ties kept; never renumbered | a rank | unranked in that sort
vtk_tags | VIEW TEXT | track_result | that sort's tags for it, as reported |  | none ("-")
vmm_drw_number | VIEW INTEGER | method_result | the draw the report runs through
vmm_var_identity | VIEW TEXT | method_result | the variant
vmm_mea_id | VIEW TEXT | method_result, by field name | the measure, as a value: joins to measure
vmm_observed_a_draw | VIEW REAL | method_result | as the wide field: the method's figure a draw: for MR10 the mean
    gain (for MR5 the mean rank of the numbers drawn; for MR11 the mean of TOP's hits less WORST's) |  | no scored
    draw
vmm_expected_a_draw | VIEW REAL | method_result | as the wide field: luck's figure a draw beside it (for MR10 worked
    from the method's own ties) |  | no scored draw
vmm_excess | VIEW REAL | method_result | as the wide field: the TOTAL above luck in the favourable direction (a
    greater gain; for MR5 a LOWER rank or place; for MR11 more TOP wins): the second key of its Z sort. It is not
    the difference of the two per-draw figures |  | no scored draw
vmm_kind | VIEW TEXT | method_result | as the wide field: "exact", "bound" (only bounds of an exact tail are known)
    or "approximate" (MR5, MR10, MR10.BOTTOM: a normal figure, not calibrated) |  | no figure
vmm_P_up_low | VIEW REAL | method_result | P_up is the chance under fair draws of a result at least as FAVOURABLE as
    the observed; this is its lower bound | a chance | an approximate measure (empty by design), or only an upper
    bound is known
vmm_P_up_high | VIEW REAL | method_result | the upper bound of P_up | a chance | an approximate measure (empty by
    design), or only an upper bound is known
vmm_log_P_up_low | VIEW REAL | method_result | the natural logarithm of P_up_low: the value the reports hold |  | an
    approximate measure (empty by design), or only an upper bound is known
vmm_log_P_up_high | VIEW REAL | method_result | the natural logarithm of P_up_high |  | an approximate measure
    (empty by design), or only an upper bound is known
vmm_P_lo_low | VIEW REAL | method_result | P_lo is the chance under fair draws of a result at least as UNFAVOURABLE
    as the observed; this is its lower bound | a chance | an approximate measure (empty by design), or only an upper
    bound is known
vmm_P_lo_high | VIEW REAL | method_result | the upper bound of P_lo | a chance | an approximate measure (empty by
    design), or only an upper bound is known
vmm_log_P_lo_low | VIEW REAL | method_result | the natural logarithm of P_lo_low |  | an approximate measure (empty
    by design), or only an upper bound is known
vmm_log_P_lo_high | VIEW REAL | method_result | the natural logarithm of P_lo_high |  | an approximate measure
    (empty by design), or only an upper bound is known
vmm_Z_low | VIEW REAL | method_result | the signed Z, lower bound: positive is in the favourable direction; it can
    be -inf | sigmas | undefined
vmm_Z_high | VIEW REAL | method_result | the signed Z, upper bound; it can be inf | sigmas | undefined
vmm_Z_note | VIEW TEXT | method_result | why Z is undefined, where it is |  | Z is defined
vmk_drw_number | VIEW INTEGER | method_result | the draw the report runs through
vmk_var_identity | VIEW TEXT | method_result | the variant
vmk_srt_id | VIEW TEXT | method_result, by field name | the SORT, as a value: joins to sort. A measure can have
    several (MR7.MAIN has three), which is why ranks are apart from the views of values
vmk_rank | VIEW INTEGER | method_result | the competition rank (1, 1, 3) in that sort AS REPORTED, among the
    report's own population at that draw; gaps and ties kept; never renumbered | a rank | unranked in that sort
vmk_tags | VIEW TEXT | method_result | that sort's tags for it, as reported |  | none ("-")
vag_drw_number | VIEW INTEGER | v_track_measure | the draw the report runs through
vag_var_identity | VIEW TEXT | v_track_measure | the variant
vag_type | VIEW TEXT | v_track_measure | TOP or WORST
vag_tests_with_z | VIEW INTEGER | v_track_measure, measure | how many of the track's TESTED measures have a Z at
    that draw, each measure once | tests
vag_tests_at_plus_2 | VIEW INTEGER | v_track_measure, measure | those at +2 or beyond by the conservative end (Z_low
    at least 2), as the workbook's At a glance sheet counts them; an interval straddling nought counts in neither |
    tests
vag_tests_at_minus_2 | VIEW INTEGER | v_track_measure, measure | those at -2 or beyond by the conservative end
    (Z_high at most -2) | tests
von_ovs_id | VIEW TEXT | ov1_line | the series
von_drw_number | VIEW INTEGER | ov1_line | the draw
von_x | VIEW INTEGER | ov1_line | X for the draw in that series
von_variance | VIEW REAL | ov1_line | the variance as a number
von_z | VIEW REAL | ov1_line: ovl_z_text | Z read as a number: a reading; the text is the authority |  | undefined,
    as supplied
von_score_lower_bound | VIEW REAL | ov1_line: ovl_score_lower_bound_text | the lower bound read as a number: a
    reading; the text is the authority
von_crossed | VIEW INTEGER | ov1_line | 1 if the bar was crossed
vfo_what | VIEW TEXT | game, division, main_hit_chance, event | which kind of chance: any prize, division, main hits
    or event
vfo_key | VIEW TEXT | the same four tables | which one of that kind: ANY, a division's number, a count of main hits,
    or an event's identity
vfo_fair_chance | VIEW REAL | the same four tables | the fair chance for one ticket at one draw | a chance
vfo_fair_chance_FRACTION | VIEW TEXT | the same four tables | the same, exactly, as text p/q
vfo_one_in | VIEW REAL | the same four tables | one over the chance: "one in" this many | draws
vru_record | VIEW TEXT | forecast, scoring | "forecast" or "score"
vru_drw_number | VIEW INTEGER | forecast, scoring | the draw
vru_var_identity | VIEW TEXT | forecast, scoring | the variant
vru_rsv_version | VIEW INTEGER | forecast, scoring | the results version the record names
vru_results_sha256 | VIEW TEXT | forecast, scoring | the digest it names; no ledger line has that pair
vdc_table | VIEW TEXT | supplied_object | a supplied table or view
vdc_table_type | VIEW TEXT | supplied_object | table or view
vdc_acronym | VIEW TEXT | supplied_object | the three letters its fields begin with
vdc_one_row_is | VIEW TEXT | supplied_object | what one of its rows is
vdc_position | VIEW INTEGER | dictionary | the field's place among its table's fields
vdc_field | VIEW TEXT | dictionary | the field
vdc_type | VIEW TEXT | dictionary | INTEGER, REAL or TEXT
vdc_origin | VIEW TEXT | dictionary | IN, CALC, VIEW or LOADER
vdc_source | VIEW TEXT | dictionary | the file and its exact heading or key
vdc_meaning | VIEW TEXT | dictionary | what the field means
vdc_unit | VIEW TEXT | dictionary | its unit |  | plain from the meaning
vdc_null_means | VIEW TEXT | dictionary | what NULL means in it |  | it is never NULL, or plain from the meaning
vdc_report_words | VIEW TEXT | dictionary | the reports' own guide words for a report column |  | not a report
    column, or no guide
vdw_drw_number | VIEW INTEGER | draw | the draw
vdw_has_drawn_results | VIEW INTEGER | draw | the owner's stored field: 1 if the draw has results, 0 if it is
    pending
vdw_as_drawn_ball_1 | VIEW INTEGER | drawn_number | the main number drawn first |  | the draw is pending
vdw_as_drawn_ball_2 | VIEW INTEGER | drawn_number | the main number drawn second |  | the draw is pending
vdw_as_drawn_ball_3 | VIEW INTEGER | drawn_number | the third |  | the draw is pending
vdw_as_drawn_ball_4 | VIEW INTEGER | drawn_number | the fourth |  | the draw is pending
vdw_as_drawn_ball_5 | VIEW INTEGER | drawn_number | the fifth |  | the draw is pending
vdw_as_drawn_ball_6 | VIEW INTEGER | drawn_number | the sixth |  | the draw is pending
vdw_as_drawn_ball_7 | VIEW INTEGER | drawn_number | the seventh |  | the draw is pending
vdw_powerball_ball | VIEW INTEGER | drawn_number | the Powerball (in Powerball's database only) |  | the draw is
    pending
vdw_as_drawn_supp_ball_1 | VIEW INTEGER | drawn_number | the supplementary number drawn first (in Oz Lotto's
    database only) |  | the draw is pending
vdw_as_drawn_supp_ball_2 | VIEW INTEGER | drawn_number | the second supplementary (Oz Lotto only) |  | the draw is
    pending
vdw_as_drawn_supp_ball_3 | VIEW INTEGER | drawn_number | the third supplementary (Oz Lotto only) |  | the draw is
    pending
"""

# The logical types a view's field may be given.
VIEW_TYPES = ('INTEGER', 'REAL', 'TEXT')


def seed() -> dict:
    """The entries as {field: (origin, source, meaning, unit, null_means, view_type)}. unit and null_means may be
    ''; view_type is '' for a table's field and INTEGER, REAL or TEXT for a view's. For example
    {'vfr_mid_rank': ('VIEW', 'forecast_number', 'its mid-rank: ...', 'a rank', '', 'REAL')}."""
    whole = []
    for line in SEED_TEXT.strip('\n').split('\n'):
        if line.startswith('    '):
            whole[-1] += ' ' + line.strip()
        else:
            whole.append(line)
    entries = {}
    for line in whole:
        parts = [part.strip() for part in line.split('|')] + ['', '']
        if parts[0] in entries or len(parts) > 8:
            raise ValueError(f'{parts[0]}: two entries, or too many parts')
        origin, _, view_type = parts[1].partition(' ')
        if (origin == 'VIEW') != (view_type in VIEW_TYPES):
            raise ValueError(f'{parts[0]}: a view\'s field states its type, and only a view\'s field does')
        entries[parts[0]] = (origin, *parts[2:6], view_type)
    return entries
