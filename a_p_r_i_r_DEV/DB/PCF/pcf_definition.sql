-- pcf_definition.sql: the tables and views of PCF (R-062). The same for A (R-062A, single prediction) and B (R-062B,
-- aggregated prediction): one file for each game and experiment. The words before each table and view are the
-- dictionary: first "-- name: what ONE ROW is", then "--   column: what it means". pcf_documents.py reads them from
-- here into the table dictionary, the diagram and the field report. Boxes, numbers, particles and launches are counted
-- from 1; rows and columns of the board from 0. A KEY SAYS WHAT IT IS OF. A recipe's ID is eight figures that say its
-- settings, the same in every database, and it never changes: v_recipe tells them. A prediction's number is its
-- draw and then its recipe's ID: 159711140601 is recipe 11140601 at draw 1597, whoever worked it out and when. What
-- else belongs to a draw has the draw times 100,000 and a number within the draw.
PRAGMA application_id = 0x50434631;
PRAGMA user_version = 3;

-- experiment: the one row: what this database is. A command that is given the other experiment's file refuses
--   exp_only: always 1: there is one row
--   exp_id: R062A, one prediction for each recipe and draw; or R062B, a forecast added up from many repeats
--   exp_game: POWERBALL or OZLOTTO
--   exp_kind: REAL, the drawn history; or INVENTED, a fair history made up, which is pure chance
--   exp_seeds: FIVE, the five agreed seeds; or FRESH, one that nobody could know beforehand, kept in files of its own.
--     The IDs of its recipes end in 9, and are those of this file alone: another FRESH file has another seed
--   exp_repeats: how many simulated predicted draws lie behind one prediction: 1 in A, 10,000 in B
--   exp_keeps_flights: 1 if every flight is kept (A); 0 if none is (B), and then the tables of flights are empty on
--     purpose
--   exp_first_marked: the first of the marked 200 draws, the test draws
--   exp_last_marked: the last of them
--   exp_rules: the version of everything that can change a forecast or a flight. Another version begins another
--     database
--   exp_random: how a run of random numbers is named and made, to the letter
--   exp_begun: when this database was begun, by this PC's clock
CREATE TABLE experiment (
    exp_only INTEGER NOT NULL PRIMARY KEY CHECK (exp_only = 1),
    exp_id TEXT NOT NULL CHECK (exp_id IN ('R062A', 'R062B')),
    exp_game TEXT NOT NULL CHECK (exp_game IN ('POWERBALL', 'OZLOTTO')),
    exp_kind TEXT NOT NULL CHECK (exp_kind IN ('REAL', 'INVENTED')),
    exp_seeds TEXT NOT NULL CHECK (exp_seeds IN ('FIVE', 'FRESH')),
    exp_repeats INTEGER NOT NULL CHECK (exp_repeats >= 1 AND (exp_id = 'R062B' OR exp_repeats = 1)),
    exp_keeps_flights INTEGER NOT NULL CHECK (exp_keeps_flights = (exp_id = 'R062A')),
    exp_first_marked INTEGER NOT NULL,
    exp_last_marked INTEGER NOT NULL CHECK (exp_last_marked > exp_first_marked),
    exp_rules TEXT NOT NULL,
    exp_random TEXT NOT NULL,
    exp_begun TEXT NOT NULL
) STRICT;

-- run: one start of the command: it makes what is missing of what the lists ask for, and scores what has been drawn
-- since
--   run_id: its number
--   run_source: the results database that the draws were read from
--   run_last_draw: the last draw that it held
--   run_draws_sha256: the fingerprint of the draws used, in the order drawn
--   run_program: the fingerprint of the program's own files
--   run_scoring: the version of the scoring rule
--   run_versions: the versions of Python, NumPy and SQLite, and the kind of computer
--   run_workers: how many worker processes. It changes the time it takes and nothing else
--   run_started: when it began
--   run_ended: when all its work was done: draws made, tickets scored, checks sound, report written. A run that was
--     stopped is closed by the next one, also where its own lists asked for more. Empty: it is not
--     finished, and the next start finishes it first
CREATE TABLE run (
    run_id INTEGER NOT NULL PRIMARY KEY,
    run_source TEXT NOT NULL,
    run_last_draw INTEGER NOT NULL,
    run_draws_sha256 TEXT NOT NULL,
    run_program TEXT NOT NULL,
    run_scoring TEXT NOT NULL,
    run_versions TEXT NOT NULL,
    run_workers INTEGER NOT NULL,
    run_started TEXT NOT NULL,
    run_ended TEXT
) STRICT;

-- asked: one value of one loop that a run's lists asked for. The lists are the request: what is not on them is no gap
--   ask_run_id: the run
--   ask_loop: the loop, by its name in the lists
--   ask_value: the value
CREATE TABLE asked (
    ask_run_id INTEGER NOT NULL REFERENCES run,
    ask_loop TEXT NOT NULL,
    ask_value TEXT NOT NULL,
    PRIMARY KEY (ask_run_id, ask_loop, ask_value)
) STRICT, WITHOUT ROWID;

-- barrel: a barrel with its board: the main numbers, and for Powerball the Powerball's own
--   brl_id: 1 the main numbers, 2 the Powerball
--   brl_name: MAIN or POWERBALL
--   brl_numbers: how many numbers are in it
--   brl_rows: the rows of its board
--   brl_cols: the columns of its board
--   brl_particles: how many particles fly on it: 7, or 1
CREATE TABLE barrel (
    brl_id INTEGER NOT NULL PRIMARY KEY,
    brl_name TEXT NOT NULL UNIQUE,
    brl_numbers INTEGER NOT NULL,
    brl_rows INTEGER NOT NULL,
    brl_cols INTEGER NOT NULL,
    brl_particles INTEGER NOT NULL
) STRICT;

-- draw: a draw that was used, to forecast from or to score against
--   drw_number: its number
--   drw_powerball: its Powerball; empty for Oz Lotto
CREATE TABLE draw (
    drw_number INTEGER NOT NULL PRIMARY KEY,
    drw_powerball INTEGER
) STRICT;

-- drawn: a main number of a draw
--   dwn_drw_number: the draw
--   dwn_place: its exit place, 1 to 7: first to seventh out of the barrel
--   dwn_number: the number
CREATE TABLE drawn (
    dwn_drw_number INTEGER NOT NULL REFERENCES draw,
    dwn_place INTEGER NOT NULL,
    dwn_number INTEGER NOT NULL,
    PRIMARY KEY (dwn_drw_number, dwn_place)
) STRICT, WITHOUT ROWID;

-- scoring_only: a supplementary number of a draw (Oz Lotto). It scores and NEVER forecasts, so it is kept apart
--   sco_drw_number: the draw
--   sco_number: the number
CREATE TABLE scoring_only (
    sco_drw_number INTEGER NOT NULL REFERENCES draw,
    sco_number INTEGER NOT NULL,
    PRIMARY KEY (sco_drw_number, sco_number)
) STRICT, WITHOUT ROWID;

-- prize: what a ticket reaches with so many right: the scoring rule, written once
--   prz_hits: main numbers right, 0 to 7
--   prz_extra: in Powerball 1 if the Powerball is right; in Oz Lotto the supplementaries among the rest of the ticket
--   prz_division: the highest division reached; 0 for none
--   prz_points: the owner's points for it; not money
CREATE TABLE prize (
    prz_hits INTEGER NOT NULL,
    prz_extra INTEGER NOT NULL,
    prz_division INTEGER NOT NULL,
    prz_points INTEGER NOT NULL,
    PRIMARY KEY (prz_hits, prz_extra)
) STRICT, WITHOUT ROWID;

-- seed: one seed: one of the five agreed pulses of the NIST Randomness Beacon; in a FRESH file, the one made for it
--   sed_id: 1 to 5, each pulse's own agreed number; 9 for a fresh one
--   sed_pulse_time: when the pulse was given out, or the fresh seed made
--   sed_pulse: its value, 512 bits
CREATE TABLE seed (
    sed_id INTEGER NOT NULL PRIMARY KEY CHECK (sed_id BETWEEN 1 AND 9),
    sed_pulse_time TEXT NOT NULL,
    sed_pulse TEXT NOT NULL UNIQUE
) STRICT;

-- way: a way of launching: start, history and vector; 23 of them with the lists as delivered
--   way_id: its number, the first three figures of its recipes' IDs: the start (1 LAST_DRAW, 2 MOST_DRAWN, 3
--     LEAST_DRAWN), the history (0 NOT_USED, 1 RECENT, 2 ALL) and the vector (1 EXIT_PLACE_AVERAGE, 2
--     EXIT_PLACE_AVERAGE_REVERSED, 3 SAME_NUMBER_AVERAGE, 4 ANY)
--   way_starting_numbers_type: LAST_DRAW, MOST_DRAWN or LEAST_DRAWN
--   way_prior_history_length_considered: RECENT or ALL; NOT_USED for ANY from LAST_DRAW, which looks at no history
--   way_initial_vector_type: EXIT_PLACE_AVERAGE, EXIT_PLACE_AVERAGE_REVERSED, SAME_NUMBER_AVERAGE or ANY
CREATE TABLE way (
    way_id INTEGER NOT NULL PRIMARY KEY CHECK (way_id BETWEEN 100 AND 899),
    way_starting_numbers_type TEXT NOT NULL,
    way_prior_history_length_considered TEXT NOT NULL,
    way_initial_vector_type TEXT NOT NULL,
    UNIQUE (way_starting_numbers_type, way_prior_history_length_considered, way_initial_vector_type)
) STRICT;

-- field: a kind of circle: CIRCLE and RADIUS_SHARE; 12 of them with the lists as delivered
--   fld_id: its number, the next four figures: the circle (1 small_radius_unweighted, 2 small_radius_weighted, 3
--     large_radius_unweighted, 4 large_radius_weighted) and the share in %, 001 to 100
--   fld_circle: small_radius_unweighted, small_radius_weighted, large_radius_unweighted or large_radius_weighted
--   fld_size: the whole circle's radius in boxes: 0.5 small, half the square root of 2 large
--   fld_weighted: 1 if each number's radius is multiplied by its weight
--   fld_share: the share of the circle used, any whole percentage: as delivered 0.2, 0.6 and 1
CREATE TABLE field (
    fld_id INTEGER NOT NULL PRIMARY KEY CHECK (fld_id BETWEEN 1001 AND 9100),
    fld_circle TEXT NOT NULL,
    fld_size REAL NOT NULL,
    fld_weighted INTEGER NOT NULL CHECK (fld_weighted IN (0, 1)),
    fld_share REAL NOT NULL,
    UNIQUE (fld_circle, fld_share)
) STRICT;

-- recipe: who makes a prediction: one combination of the loops, or something beside them
--   rcp_id: its ID, eight figures that never change: the way's three, the circle's four and the seed's. 11140601 is
--     LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, seed 1. The last figure is 0 for FIVE_SEEDS.
--     90000001 is LAST and 90000002 FREQUENCY
--   rcp_kind: COMBINATION, one of each loop; FIVE_SEEDS, B's five seeds added up; LAST, the control that plays the last
--     draw again; FREQUENCY, the control that plays the most drawn so far (TOP) and the least drawn (WORST)
--   rcp_way_id: the way of launching; empty for a control
--   rcp_fld_id: the kind of circle; empty for a control
--   rcp_sed_id: the seed, for a COMBINATION alone
--   rcp_words: what it is in plain English, a sentence for each setting
CREATE TABLE recipe (
    rcp_id INTEGER NOT NULL PRIMARY KEY CHECK (rcp_id = CASE rcp_kind WHEN 'LAST' THEN 90000001 WHEN 'FREQUENCY'
        THEN 90000002 ELSE rcp_way_id * 100000 + rcp_fld_id * 10 + COALESCE(rcp_sed_id, 0) END),
    rcp_kind TEXT NOT NULL CHECK (rcp_kind IN ('COMBINATION', 'FIVE_SEEDS', 'LAST', 'FREQUENCY')),
    rcp_way_id INTEGER REFERENCES way,
    rcp_fld_id INTEGER REFERENCES field,
    rcp_sed_id INTEGER REFERENCES seed,
    rcp_words TEXT NOT NULL,
    CHECK ((rcp_way_id IS NOT NULL) = (rcp_kind IN ('COMBINATION', 'FIVE_SEEDS'))),
    CHECK ((rcp_fld_id IS NOT NULL) = (rcp_kind IN ('COMBINATION', 'FIVE_SEEDS'))),
    CHECK ((rcp_sed_id IS NOT NULL) = (rcp_kind = 'COMBINATION'))
) STRICT;
CREATE UNIQUE INDEX one_combination ON recipe (rcp_way_id, rcp_fld_id, rcp_sed_id) WHERE rcp_kind = 'COMBINATION';
CREATE UNIQUE INDEX one_five_seeds ON recipe (rcp_way_id, rcp_fld_id) WHERE rcp_kind = 'FIVE_SEEDS';
CREATE UNIQUE INDEX one_control ON recipe (rcp_kind) WHERE rcp_kind IN ('LAST', 'FREQUENCY');

-- target: a draw that is forecast
--   tgt_number: the draw. It may not be drawn yet
--   tgt_draws_before: how many earlier draws there are to go by
CREATE TABLE target (
    tgt_number INTEGER NOT NULL PRIMARY KEY CHECK (tgt_number BETWEEN 1 AND 20000),
    tgt_draws_before INTEGER NOT NULL
) STRICT;

-- made: one run's work on one draw: written whole, or not there at all. A recipe added later to an old draw has a row
-- of its own here, so that it can never pass for a forecast made in time
--   mad_id: the draw x 100,000 + the run
--   mad_tgt_number: the draw that was forecast
--   mad_run_id: the run
--   mad_at: when it was done, by this PC's clock
CREATE TABLE made (
    mad_id INTEGER NOT NULL PRIMARY KEY CHECK (mad_id = mad_tgt_number * 100000 + mad_run_id),
    mad_tgt_number INTEGER NOT NULL REFERENCES target,
    mad_run_id INTEGER NOT NULL REFERENCES run,
    mad_at TEXT NOT NULL
) STRICT;

-- number_before: a number as it stood before a target: all that is known of it from the earlier draws
--   nbf_tgt_number: the target
--   nbf_brl_id: the barrel
--   nbf_number: the number
--   nbf_times: times drawn in all earlier draws: the true count, 0 if it never came
--   nbf_times_recent: times drawn in the last 25
--   nbf_last_draw: the draw in which it last came; empty if never
--   nbf_last_place: its exit place then; empty if never
--   nbf_tie_rank: its place in the one shuffled order that settles every tie of this target and barrel
CREATE TABLE number_before (
    nbf_tgt_number INTEGER NOT NULL REFERENCES target,
    nbf_brl_id INTEGER NOT NULL REFERENCES barrel,
    nbf_number INTEGER NOT NULL,
    nbf_times INTEGER NOT NULL,
    nbf_times_recent INTEGER NOT NULL,
    nbf_last_draw INTEGER REFERENCES draw,
    nbf_last_place INTEGER,
    nbf_tie_rank INTEGER NOT NULL,
    PRIMARY KEY (nbf_tgt_number, nbf_brl_id, nbf_number)
) STRICT, WITHOUT ROWID;

-- launch_set: the launches of one way at one target; under ANY, of one seed too. Under ANY, B has one for every repeat
-- and keeps none
--   lcs_id: the draw x 100,000 + the way x 10 + the seed under ANY, or 0
--   lcs_tgt_number: the target
--   lcs_way_id: the way of launching
--   lcs_sed_id: the seed that gave the directions, under ANY; else empty, as they come from earlier draws
CREATE TABLE launch_set (
    lcs_id INTEGER NOT NULL PRIMARY KEY CHECK (lcs_id = lcs_tgt_number * 100000 + lcs_way_id * 10 +
        COALESCE(lcs_sed_id, 0)),
    lcs_tgt_number INTEGER NOT NULL REFERENCES target,
    lcs_way_id INTEGER NOT NULL REFERENCES way,
    lcs_sed_id INTEGER REFERENCES seed
) STRICT;

-- path: a straight path round the board from one number in one direction, with its turns. Many flights share it
--   pth_id: the draw x 100,000 + its number within the draw
--   pth_tgt_number: the target it was made for
--   pth_brl_id: the board
--   pth_number: the number whose box it starts from
--   pth_down: its first direction, down: the two together are 1 box long
--   pth_across: its first direction, across to the right
CREATE TABLE path (
    pth_id INTEGER NOT NULL PRIMARY KEY CHECK (pth_id / 100000 = pth_tgt_number),
    pth_tgt_number INTEGER NOT NULL REFERENCES target,
    pth_brl_id INTEGER NOT NULL REFERENCES barrel,
    pth_number INTEGER NOT NULL,
    pth_down REAL NOT NULL,
    pth_across REAL NOT NULL
) STRICT;

-- start: how one particle sets out, and why. Whether its number had never been drawn stands in number_before
--   stt_lcs_id: the set of launches
--   stt_brl_id: the board
--   stt_particle: its place in the launch order
--   stt_place: the exit place whose moves were averaged; empty under ANY, and where the number's own moves were used
--   stt_down: the average move, down, in boxes; under ANY the direction given by chance
--   stt_across: the average move, across
--   stt_borrowed: 1 if SAME_NUMBER_AVERAGE had no move of the number's own, so that its exit place's average was used
--   stt_no_direction: 1 if the average came to nought, so that it flies one radian clockwise from straight right
--   stt_pth_id: the path it follows, which says from which number
CREATE TABLE start (
    stt_lcs_id INTEGER NOT NULL REFERENCES launch_set,
    stt_brl_id INTEGER NOT NULL REFERENCES barrel,
    stt_particle INTEGER NOT NULL,
    stt_place INTEGER,
    stt_down REAL NOT NULL,
    stt_across REAL NOT NULL,
    stt_borrowed INTEGER NOT NULL CHECK (stt_borrowed IN (0, 1)),
    stt_no_direction INTEGER NOT NULL CHECK (stt_no_direction IN (0, 1)),
    stt_pth_id INTEGER NOT NULL REFERENCES path CHECK (stt_pth_id / 100000 = stt_lcs_id / 100000),
    PRIMARY KEY (stt_lcs_id, stt_brl_id, stt_particle)
) STRICT, WITHOUT ROWID;

-- path_box: a number's box near a path, where some flight met its circle. Kept in the order they are asked
--   pbx_pth_id: the path
--   pbx_launch: 1 the first launch; each later one is turned one radian clockwise, after 1,000 boxes with no catch
--   pbx_millionths: how far along it lies nearest to the box's centre, in whole millionths of a box: the order
--   pbx_tie_rank: then the number's place in the tie order
--   pbx_row: then the box's row on the unrolled board, counted from the start, down; it can be less than nought
--   pbx_col: then its column, counted from the start, to the right
--   pbx_number: the number in it
--   pbx_near: how near the path comes to its centre, in boxes
CREATE TABLE path_box (
    pbx_pth_id INTEGER NOT NULL REFERENCES path,
    pbx_launch INTEGER NOT NULL,
    pbx_millionths INTEGER NOT NULL CHECK (pbx_millionths BETWEEN 1 AND 1000000000),
    pbx_tie_rank INTEGER NOT NULL,
    pbx_row INTEGER NOT NULL,
    pbx_col INTEGER NOT NULL,
    pbx_number INTEGER NOT NULL,
    pbx_near REAL NOT NULL CHECK (pbx_near >= 0),
    PRIMARY KEY (pbx_pth_id, pbx_launch, pbx_millionths, pbx_tie_rank, pbx_row, pbx_col)
) STRICT, WITHOUT ROWID;

-- prediction: one recipe's prediction of one target
--   prd_id: the draw, and then the recipe's ID: 159711140601
--   prd_tgt_number: the target
--   prd_rcp_id: the recipe's ID
--   prd_mad_id: when and by which run it was made
--   prd_lcs_id: the set of launches; empty for a control, and for B's five seeds added up
CREATE TABLE prediction (
    prd_id INTEGER NOT NULL PRIMARY KEY CHECK (prd_id = prd_tgt_number * 100000000 + prd_rcp_id),
    prd_tgt_number INTEGER NOT NULL REFERENCES target,
    prd_rcp_id INTEGER NOT NULL REFERENCES recipe,
    prd_mad_id INTEGER NOT NULL REFERENCES made CHECK (prd_mad_id / 100000 = prd_tgt_number),
    prd_lcs_id INTEGER REFERENCES launch_set CHECK (prd_lcs_id / 100000 = prd_tgt_number)
) STRICT;
CREATE INDEX prediction_by_recipe ON prediction (prd_rcp_id);

-- flight: one particle's flight to its catch (A alone; empty on purpose in B). All it met on the way follows from here
--   flt_prd_id: the prediction
--   flt_brl_id: the board
--   flt_order: its place in the order of capture: 1 to 7 (1 on the Powerball's board) are TOP, later ones went on for
--     WORST. The particles take turns in their launch order, round after round
--   flt_launch: the launch that ended it
--   flt_millionths: how far it had flown in that launch, in millionths of a box
--   flt_row: the box it ended at, on the unrolled board: its row
--   flt_col: and its column
--   flt_number: the number that caught it
CREATE TABLE flight (
    flt_prd_id INTEGER NOT NULL REFERENCES prediction,
    flt_brl_id INTEGER NOT NULL REFERENCES barrel,
    flt_order INTEGER NOT NULL,
    flt_launch INTEGER NOT NULL,
    flt_millionths INTEGER NOT NULL CHECK (flt_millionths BETWEEN 1 AND 1000000000),
    flt_row INTEGER NOT NULL,
    flt_col INTEGER NOT NULL,
    flt_number INTEGER NOT NULL,
    PRIMARY KEY (flt_prd_id, flt_brl_id, flt_order)
) STRICT, WITHOUT ROWID;

-- capture_count: how often a number was caught in all the repeats of one seed (B alone; empty on purpose in A). For the
-- five seeds added up see v_count
--   cnt_prd_id: the prediction
--   cnt_brl_id: the board
--   cnt_number: the number, those never caught too
--   cnt_times: in how many repeats it was caught
--   cnt_times_first_half: in how many of the first half of the repeats; of an odd number, the smaller half
CREATE TABLE capture_count (
    cnt_prd_id INTEGER NOT NULL REFERENCES prediction,
    cnt_brl_id INTEGER NOT NULL REFERENCES barrel,
    cnt_number INTEGER NOT NULL,
    cnt_times INTEGER NOT NULL,
    cnt_times_first_half INTEGER NOT NULL CHECK (cnt_times_first_half BETWEEN 0 AND cnt_times),
    PRIMARY KEY (cnt_prd_id, cnt_brl_id, cnt_number)
) STRICT, WITHOUT ROWID;

-- flight_tally: what B still knows of its flights, which it does not keep (B alone; empty on purpose in A)
--   tly_prd_id: the prediction
--   tly_brl_id: the board
--   tly_flights: how many flights there were: the repeats x the particles
--   tly_launched_again: how many of them needed more than one launch
--   tly_most_launches: the most launches of one flight
--   tly_passed_taken: how many flights passed through a circle whose number was taken already
CREATE TABLE flight_tally (
    tly_prd_id INTEGER NOT NULL REFERENCES prediction,
    tly_brl_id INTEGER NOT NULL REFERENCES barrel,
    tly_flights INTEGER NOT NULL,
    tly_launched_again INTEGER NOT NULL CHECK (tly_launched_again BETWEEN 0 AND tly_flights),
    tly_most_launches INTEGER NOT NULL CHECK (tly_most_launches BETWEEN 1 AND 1000),
    tly_passed_taken INTEGER NOT NULL CHECK (tly_passed_taken BETWEEN 0 AND tly_flights),
    PRIMARY KEY (tly_prd_id, tly_brl_id)
) STRICT, WITHOUT ROWID;

-- example_ticket: the first or the last simulated predicted ticket of a seed (B alone). Not scored
--   ext_prd_id: the prediction
--   ext_which: FIRST or LAST
--   ext_numbers: its seven, packed as in ticket
--   ext_powerball: its Powerball; empty for Oz Lotto
CREATE TABLE example_ticket (
    ext_prd_id INTEGER NOT NULL REFERENCES prediction,
    ext_which TEXT NOT NULL CHECK (ext_which IN ('FIRST', 'LAST')),
    ext_numbers TEXT NOT NULL,
    ext_powerball INTEGER,
    PRIMARY KEY (ext_prd_id, ext_which)
) STRICT, WITHOUT ROWID;

-- ticket: one end of a prediction, as it would be played. It never changes once it is made
--   tkt_prd_id: the prediction
--   tkt_end: TOP or WORST
--   tkt_numbers: its seven numbers, lowest first, packed into one text, for example '3 8 11 13 27 28 32'. Packed so
--     that a list of thousands answers at once; v_ticket_number gives them one to a row
--   tkt_powerball: its Powerball; empty for Oz Lotto
CREATE TABLE ticket (
    tkt_prd_id INTEGER NOT NULL REFERENCES prediction,
    tkt_end TEXT NOT NULL CHECK (tkt_end IN ('TOP', 'WORST')),
    tkt_numbers TEXT NOT NULL,
    tkt_powerball INTEGER,
    PRIMARY KEY (tkt_prd_id, tkt_end)
) STRICT, WITHOUT ROWID;

-- score: what a ticket got right, once its draw is known. No row, though the draw is known: a score is missing
--   scr_prd_id: the prediction
--   scr_end: TOP or WORST
--   scr_run_id: the run that scored it; not always the one that made the ticket
--   scr_hits: main numbers right
--   scr_extra: in Powerball 1 if the Powerball is right; in Oz Lotto the supplementaries among the ticket's other
--     numbers
--   scr_from_last: how many of its seven were in the draw before the target
--   scr_hits_from_last: how many of those came again
CREATE TABLE score (
    scr_prd_id INTEGER NOT NULL,
    scr_end TEXT NOT NULL,
    scr_run_id INTEGER NOT NULL REFERENCES run,
    scr_hits INTEGER NOT NULL,
    scr_extra INTEGER NOT NULL,
    scr_from_last INTEGER NOT NULL,
    scr_hits_from_last INTEGER NOT NULL CHECK (scr_hits_from_last BETWEEN 0 AND MIN(scr_hits, scr_from_last)),
    PRIMARY KEY (scr_prd_id, scr_end),
    FOREIGN KEY (scr_prd_id, scr_end) REFERENCES ticket,
    FOREIGN KEY (scr_hits, scr_extra) REFERENCES prize
) STRICT, WITHOUT ROWID;

-- chance_bin: the circles met by one setting at one target, sorted by their chance
--   bin_tgt_number: the target
--   bin_way_id: the way of launching
--   bin_fld_id: the kind of circle
--   bin_seed: in B the seed, 1 to 5; in A 0, the seeds together, since A's own flights tell each apart
--   bin_brl_id: the board
--   bin_end: TOP, the flights that made TOP; or WORST, those that went on after it (in B all are TOP)
--   bin_tenth: 0 for a chance under 10%, up to 9 for 90% and more; 10 for exactly 100%, the dead centre
--   bin_asked: free circles met, where chance was asked
--   bin_caught: how many of them caught
--   bin_expected: how many their chances add up to. The two should be near each other
--   bin_taken: circles met whose number was taken already, where nothing was asked
CREATE TABLE chance_bin (
    bin_tgt_number INTEGER NOT NULL REFERENCES target,
    bin_way_id INTEGER NOT NULL REFERENCES way,
    bin_fld_id INTEGER NOT NULL REFERENCES field,
    bin_seed INTEGER NOT NULL,
    bin_brl_id INTEGER NOT NULL REFERENCES barrel,
    bin_end TEXT NOT NULL CHECK (bin_end IN ('TOP', 'WORST')),
    bin_tenth INTEGER NOT NULL CHECK (bin_tenth BETWEEN 0 AND 10),
    bin_asked INTEGER NOT NULL,
    bin_caught INTEGER NOT NULL CHECK (bin_caught BETWEEN 0 AND bin_asked),
    bin_expected REAL NOT NULL CHECK (bin_expected BETWEEN 0 AND bin_asked),
    bin_taken INTEGER NOT NULL CHECK (bin_taken >= 0),
    PRIMARY KEY (bin_tgt_number, bin_way_id, bin_fld_id, bin_seed, bin_brl_id, bin_end, bin_tenth)
) STRICT, WITHOUT ROWID;

-- dictionary: what a table, a view or a column means
--   dic_object: the table or view
--   dic_column: the column; empty for the table or view itself
--   dic_meaning: what it means
CREATE TABLE dictionary (
    dic_object TEXT NOT NULL,
    dic_column TEXT NOT NULL,
    dic_meaning TEXT NOT NULL,
    PRIMARY KEY (dic_object, dic_column)
) STRICT, WITHOUT ROWID;

-- v_recipe: a recipe by its names, as he put the loops
--   recipe: its ID, which never changes: see the table recipe
--   kind: COMBINATION, FIVE_SEEDS (B), or the control's name
--   starting_numbers: STARTING_NUMBERS_TYPE
--   history: PRIOR_HISTORY_LENGTH_CONSIDERED
--   vector: INITIAL_VECTOR_TYPE
--   circle: CIRCLE
--   share: RADIUS_SHARE, in %
--   seed: the seed; empty for a control, and for B's five added up
--   words: the same in plain English, a sentence for each setting
CREATE VIEW v_recipe AS
SELECT rcp_id AS recipe, rcp_kind AS kind, way_starting_numbers_type AS starting_numbers,
       way_prior_history_length_considered AS history, way_initial_vector_type AS vector, fld_circle AS circle,
       CAST(ROUND(100 * fld_share) AS INTEGER) AS share, rcp_sed_id AS seed, rcp_words AS words
FROM recipe LEFT JOIN way ON way_id = rcp_way_id LEFT JOIN field ON fld_id = rcp_fld_id;

-- v_ticket: a ticket with its recipe's names, when it was made, and its score
--   target: the draw forecast
--   part: TEST for the marked 200 test draws, LATER for draws after them, NEXT for one not drawn yet; MISSING if the
--     draw is known and the score is not there
--   prediction: the prediction's number: give it to v_start, v_flight and v_met
--   result_then: NOT THERE YET if the results database that it was made from ended before this draw; else ALREADY
--     THERE. It says what that database held, not whether the draw had been drawn
--   made_at: when it was made, by this PC's clock
--   recipe: the recipe's ID
--   kind: as in v_recipe
--   starting_numbers: as in v_recipe
--   history: as in v_recipe
--   vector: as in v_recipe
--   circle: as in v_recipe
--   share: as in v_recipe
--   seed: as in v_recipe
--   end: TOP or WORST
--   numbers: the seven, lowest first
--   powerball: the Powerball forecast
--   hits: main numbers right; empty if not drawn yet
--   extra: in Powerball 1 if the Powerball is right, else 0; in Oz Lotto the supplementaries right
--   division: the highest division reached, 0 for none
--   points: the owner's points, by the real divisions
--   points_as_if: Powerball: the points as if the Powerball had been right; Oz Lotto: the same as points
CREATE VIEW v_ticket AS
SELECT prd_tgt_number AS target,
       CASE WHEN drw_number IS NULL THEN 'NEXT' WHEN scr_hits IS NULL THEN 'MISSING'
            WHEN prd_tgt_number > exp_last_marked THEN 'LATER' ELSE 'TEST' END AS part,
       prd_id AS prediction, CASE WHEN run_last_draw < prd_tgt_number THEN 'NOT THERE YET' ELSE 'ALREADY THERE' END AS
           result_then,
       mad_at AS made_at,
       recipe, kind, starting_numbers, history, vector, circle, share, seed, tkt_end AS "end",
       tkt_numbers AS numbers, tkt_powerball AS powerball, scr_hits AS hits, scr_extra AS extra,
       won.prz_division AS division, won.prz_points AS points,
       CASE exp_game WHEN 'POWERBALL' THEN matched.prz_points ELSE won.prz_points END AS points_as_if
FROM prediction JOIN v_recipe ON recipe = prd_rcp_id JOIN ticket ON tkt_prd_id = prd_id JOIN made ON mad_id = prd_mad_id
     JOIN run ON run_id = mad_run_id JOIN experiment LEFT JOIN draw ON drw_number = prd_tgt_number
     LEFT JOIN score ON scr_prd_id = prd_id AND scr_end = tkt_end
     LEFT JOIN prize AS won ON won.prz_hits = scr_hits AND won.prz_extra = scr_extra
     LEFT JOIN prize AS matched ON matched.prz_hits = scr_hits AND matched.prz_extra = 1;

-- v_ticket_number: one number of a ticket
--   prediction: the prediction
--   end: TOP or WORST
--   number: the number
CREATE VIEW v_ticket_number AS
SELECT tkt_prd_id AS prediction, tkt_end AS "end", value AS number
FROM ticket JOIN json_each('[' || REPLACE(tkt_numbers, ' ', ',') || ']');

-- v_total: a recipe's TOP or WORST over the 200 test draws, an entry: what the rankings are made of
--   recipe: the recipe's ID
--   kind: as in v_recipe
--   starting_numbers: as in v_recipe
--   history: as in v_recipe
--   vector: as in v_recipe
--   circle: as in v_recipe
--   share: as in v_recipe
--   seed: as in v_recipe
--   end: TOP or WORST
--   draws: how many draws are behind it. Only entries with the same number of draws may be ranked together
--   hits: main numbers right
--   points: the owner's points, by the real divisions
--   points_as_if: the points as if the Powerball had been right
--   extra: Powerballs right; in Oz Lotto supplementaries right
--   draws_won: draws that reached any division
CREATE VIEW v_total AS
SELECT recipe, kind, starting_numbers, history, vector, circle, share, seed, "end", COUNT(*) AS draws,
    SUM(hits) AS hits,
       SUM(points) AS points, SUM(points_as_if) AS points_as_if, SUM(extra) AS extra, SUM(division > 0) AS draws_won
FROM v_ticket WHERE part = 'TEST'
GROUP BY recipe, "end";

-- v_number: a number before a target, with its weight: what makes its circle larger or smaller
--   target: the draw forecast
--   barrel: MAIN or POWERBALL
--   number: the number
--   times: times drawn before it, the true count
--   expected: times expected by then
--   weight: max(times, 1) / expected: a number never drawn counts as drawn once, here alone
--   weight_rank: 1 for the largest weight; equal ones share a rank, and so do never drawn and drawn once
CREATE VIEW v_number AS
SELECT nbf_tgt_number AS target, brl_name AS barrel, nbf_number AS number, nbf_times AS times,
       1.0 * brl_particles * tgt_draws_before / brl_numbers AS expected,
       MAX(nbf_times, 1) / (1.0 * brl_particles * tgt_draws_before / brl_numbers) AS weight,
       RANK() OVER (PARTITION BY nbf_tgt_number, nbf_brl_id ORDER BY MAX(nbf_times, 1) DESC) AS weight_rank
FROM number_before JOIN barrel ON brl_id = nbf_brl_id JOIN target ON tgt_number = nbf_tgt_number;

-- v_circle: a number's circle at a target, for one kind of circle
--   target: the draw forecast
--   barrel_id: the barrel's number
--   field: the kind of circle
--   number: the number
--   times: times drawn before the target, the true count
--   weight: its weight as in v_number where the circles are weighted; else 1
--   radius: circle x share x weight, in boxes
--   tie_rank: its place in the tie order
CREATE VIEW v_circle AS
SELECT nbf_tgt_number AS target, nbf_brl_id AS barrel_id, fld_id AS field, nbf_number AS number, nbf_times AS times,
       CASE fld_weighted WHEN 1 THEN MAX(nbf_times, 1) / (1.0 * brl_particles * tgt_draws_before / brl_numbers)
           ELSE 1.0 END AS weight,
       fld_size * fld_share * CASE fld_weighted WHEN 1 THEN MAX(nbf_times, 1) / (1.0 * brl_particles * tgt_draws_before
           / brl_numbers)
                              ELSE 1.0 END AS radius,
       nbf_tie_rank AS tie_rank
FROM number_before JOIN barrel ON brl_id = nbf_brl_id JOIN target ON tgt_number = nbf_tgt_number JOIN field;

-- v_start: how each particle of a prediction sets out, and from what
--   prediction: the prediction
--   target: its draw
--   recipe: its recipe's ID
--   barrel: MAIN or POWERBALL
--   particle: its place in the launch order
--   start_number: the number whose box it starts from
--   times: how often that number had come; 0: never drawn, and its place in the launch order stands for an exit place
--   last_draw: the draw in which it last came
--   last_place: its exit place then
--   place_used: the exit place whose moves were averaged; empty under ANY, and where the number's own moves were used
--   borrowed: as in start
--   no_direction: as in start
--   down: the average move, down, in boxes; v_source_move has the moves behind it
--   across: the average move, across
--   heading_down: the direction it flies, exactly: down; the two together are 1 box long
--   heading_across: and across
--   clockwise: the same in degrees, clockwise from straight right, rounded
CREATE VIEW v_start AS
SELECT prd_id AS prediction, prd_tgt_number AS target, prd_rcp_id AS recipe, brl_name AS barrel,
       stt_particle AS particle, pth_number AS start_number, nbf_times AS times,
       nbf_last_draw AS last_draw, nbf_last_place AS last_place, stt_place AS place_used, stt_borrowed AS borrowed,
       stt_no_direction AS no_direction, stt_down AS down, stt_across AS across, pth_down AS heading_down,
       pth_across AS heading_across,
       ROUND(DEGREES(ATAN2(pth_down, pth_across)) + CASE WHEN pth_down < 0 THEN 360 ELSE 0 END, 2) AS clockwise
FROM prediction JOIN start ON stt_lcs_id = prd_lcs_id JOIN path ON pth_id = stt_pth_id
    JOIN barrel ON brl_id = stt_brl_id
     JOIN number_before ON nbf_tgt_number = prd_tgt_number AND nbf_brl_id = stt_brl_id AND nbf_number = pth_number;

-- v_came: every number that came, main numbers and Powerballs in one list
--   draw: the draw
--   barrel_id: 1 the main numbers, 2 the Powerball
--   place: the exit place; 1 for the Powerball
--   number: the number
--   row: the row of its box on the board, from 0
--   col: its column, from 0
CREATE VIEW v_came AS
SELECT dwn_drw_number AS draw, 1 AS barrel_id, dwn_place AS place, dwn_number AS number, (dwn_number - 1) / brl_cols AS
    row,
       (dwn_number - 1) % brl_cols AS col
FROM drawn JOIN barrel ON brl_id = 1
UNION ALL
SELECT drw_number, 2, 1, drw_powerball, (drw_powerball - 1) / brl_cols, (drw_powerball - 1) % brl_cols
FROM draw JOIN barrel ON brl_id = 2;

-- v_source_move: every earlier move behind a particle's direction, with its part in the average. Give it a prediction.
-- Empty under ANY
--   prediction: the prediction
--   barrel: MAIN or POWERBALL
--   particle: the particle
--   draw: the draw in which the move began
--   place: the exit place
--   from_number: the number it began from
--   to_number: the next draw's number at that place
--   down: the move, down, in boxes, the shorter way round; exactly half way round counts as none
--   across: the move, across
--   later: how many moves of this average came after it
--   share: its part in the average; all of them together make 1
CREATE VIEW v_source_move AS
WITH used AS (
    SELECT prd_id, brl_id, brl_name, brl_rows, brl_cols, stt_particle, one.draw, one.place, one.number AS from_number,
           two.number AS to_number, (two.row - one.row + brl_rows / 2 + brl_rows) % brl_rows - brl_rows / 2 AS down,
           (two.col - one.col + brl_cols / 2 + brl_cols) % brl_cols - brl_cols / 2 AS across,
           ROW_NUMBER() OVER (PARTITION BY prd_id, brl_id, stt_particle ORDER BY one.draw DESC) - 1 AS later,
           way_prior_history_length_considered = 'RECENT' AS recent, way_initial_vector_type =
               'EXIT_PLACE_AVERAGE_REVERSED' AS turned
    FROM prediction JOIN launch_set ON lcs_id = prd_lcs_id JOIN way ON way_id = lcs_way_id JOIN start ON stt_lcs_id =
        lcs_id
         JOIN path ON pth_id = stt_pth_id JOIN barrel ON brl_id = stt_brl_id
         JOIN v_came AS one ON one.barrel_id = brl_id AND one.draw < prd_tgt_number - 1
              AND (one.place = stt_place OR (stt_place IS NULL AND one.number = pth_number))
         JOIN v_came AS two ON two.barrel_id = brl_id AND two.draw = one.draw + 1 AND two.place = one.place
    WHERE way_initial_vector_type <> 'ANY')
SELECT prd_id AS prediction, brl_name AS barrel, stt_particle AS particle, draw, place, from_number, to_number,
       CASE WHEN 2 * ABS(down) = brl_rows THEN 0 ELSE down END * CASE WHEN turned THEN -1 ELSE 1 END AS down,
       CASE WHEN 2 * ABS(across) = brl_cols THEN 0 ELSE across END * CASE WHEN turned THEN -1 ELSE 1 END AS across,
           later,
       CASE WHEN recent THEN POW(0.5, later / 3.0) ELSE 1.0 END
           / SUM(CASE WHEN recent THEN POW(0.5, later / 3.0) ELSE 1.0 END) OVER (PARTITION BY prd_id, brl_id,
               stt_particle) AS share
FROM used;

-- v_flight: a flight: who flew, from where, how far, and who caught it
--   prediction: the prediction
--   target: its draw
--   recipe: its recipe's ID
--   barrel: MAIN or POWERBALL
--   order_of_capture: 1 to 7 made TOP; the later ones went on for WORST
--   end: TOP or WORST, accordingly
--   round: how often the particles had taken turns
--   particle: the particle, by its place in the launch order
--   start_number: the number it started from
--   launches: how often it was launched, turned by one radian each time
--   flown: how far it flew in the last launch, in boxes; each one before went the whole 1,000
--   caught_by: the number that caught it
CREATE VIEW v_flight AS
SELECT flt_prd_id AS prediction, prd_tgt_number AS target, prd_rcp_id AS recipe, brl_name AS barrel,
       flt_order AS order_of_capture,
       CASE WHEN flt_order <= brl_particles THEN 'TOP' ELSE 'WORST' END AS "end",
       (flt_order - 1) / brl_particles + 1 AS round, (flt_order - 1) % brl_particles + 1 AS particle,
           pth_number AS start_number,
       flt_launch AS launches, flt_millionths / 1e6 AS flown, flt_number AS caught_by
FROM flight JOIN barrel ON brl_id = flt_brl_id JOIN prediction ON prd_id = flt_prd_id
     JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = flt_brl_id AND stt_particle = (flt_order - 1) %
         brl_particles + 1
     JOIN path ON pth_id = stt_pth_id;

-- v_met: every circle that a flight met, and what came of it. Give it a prediction. In order: ORDER BY barrel,
-- order_of_capture, launch, millionths, tie_rank, box_row, box_col
--   prediction: the prediction
--   target: its draw
--   recipe: its recipe's ID
--   barrel: MAIN or POWERBALL
--   order_of_capture: the flight
--   launch: the launch
--   flown: how far along, in boxes
--   number: the number whose circle it was
--   times: how often the number had come
--   weight: its weight; 1 where the circles are not weighted
--   drawn_rank: 1 for the number drawn most often before; equal ones share a rank. By the true count, so that one never
--     drawn comes after one drawn once, though both have the same weight
--   radius: its circle's radius, in boxes
--   near: how near the path came to its centre
--   chance: 1 - near / radius
--   outcome: CAUGHT; MISSED; or TAKEN, caught earlier, where nothing was asked
--   millionths: how far along in whole millionths of a box, as the order has it
--   tie_rank: the number's place in the draw's order for ties
--   box_row: the row of the box, the board laid out again and again
--   box_col: its column
CREATE VIEW v_met AS
SELECT prd_id AS prediction, prd_tgt_number AS target, prd_rcp_id AS recipe, brl_name AS barrel,
       flt_order AS order_of_capture, pbx_launch AS launch, pbx_millionths / 1e6 AS flown,
       pbx_number AS number, circle.times, circle.weight,
       (SELECT COUNT(*) + 1 FROM number_before AS other WHERE other.nbf_tgt_number = prd_tgt_number
           AND other.nbf_brl_id = flt_brl_id
        AND other.nbf_times > circle.times) AS drawn_rank,
       circle.radius, pbx_near AS near, 1 - pbx_near / circle.radius AS chance,
       CASE WHEN pbx_launch = flt_launch AND pbx_row = flt_row AND pbx_col = flt_col THEN 'CAUGHT'
            WHEN EXISTS (SELECT 1 FROM flight AS earlier WHERE earlier.flt_prd_id = prd_id AND earlier.flt_brl_id =
                flight.flt_brl_id
                         AND earlier.flt_order < flight.flt_order AND earlier.flt_number = pbx_number) THEN 'TAKEN'
            ELSE 'MISSED' END AS outcome,
       pbx_millionths AS millionths, pbx_tie_rank AS tie_rank, pbx_row AS box_row, pbx_col AS box_col
FROM prediction JOIN recipe ON rcp_id = prd_rcp_id JOIN flight ON flt_prd_id = prd_id JOIN barrel ON brl_id = flt_brl_id
     JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = flt_brl_id AND stt_particle = (flt_order - 1) %
         brl_particles + 1
     JOIN number_before AS ending ON ending.nbf_tgt_number = prd_tgt_number AND ending.nbf_brl_id = flt_brl_id
          AND ending.nbf_number = flt_number
     JOIN path_box ON pbx_pth_id = stt_pth_id AND pbx_launch <= flt_launch
          AND (pbx_launch, pbx_millionths, pbx_tie_rank, pbx_row, pbx_col)
              <= (flt_launch, flt_millionths, ending.nbf_tie_rank, flt_row, flt_col)
     JOIN v_circle AS circle ON circle.target = prd_tgt_number AND circle.barrel_id = flt_brl_id
         AND circle.field = rcp_fld_id
          AND circle.number = pbx_number
WHERE pbx_near < circle.radius - 1e-9;

-- v_launch: every launch of every flight of a prediction, those that met nothing too. Give it a prediction
--   prediction: the prediction
--   barrel: MAIN or POWERBALL
--   order_of_capture: the flight
--   launch: 1 the first; each later one turned one radian clockwise
--   clockwise: its direction in degrees, clockwise from straight right
--   flown: how far it flew, in boxes: 1,000, or up to the catch
--   met: how many circles it met
--   ended: CAUGHT, or TURNED after 1,000 boxes without a catch
CREATE VIEW v_launch AS
WITH RECURSIVE counted(launch) AS (SELECT 1 UNION ALL SELECT launch + 1 FROM counted WHERE launch < 1000)
SELECT prd_id AS prediction, brl_name AS barrel, flt_order AS order_of_capture, counted.launch AS launch,
       ROUND(MOD(DEGREES(ATAN2(pth_down, pth_across) + counted.launch - 1) + 360, 360), 2) AS clockwise,
       CASE counted.launch WHEN flt_launch THEN flt_millionths / 1e6 ELSE 1000.0 END AS flown,
       (SELECT COUNT(*) FROM v_met WHERE v_met.prediction = prd_id AND v_met.barrel = brl_name
        AND v_met.order_of_capture = flt_order AND v_met.launch = counted.launch) AS met,
       CASE counted.launch WHEN flt_launch THEN 'CAUGHT' ELSE 'TURNED' END AS ended
FROM prediction JOIN flight ON flt_prd_id = prd_id JOIN barrel ON brl_id = flt_brl_id
     JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = flt_brl_id AND stt_particle = (flt_order - 1) %
         brl_particles + 1
     JOIN path ON pth_id = stt_pth_id JOIN counted ON counted.launch <= flt_launch;

-- v_bins: how many circles were met and how many caught, by their chance, over the 200 test draws
--   barrel: MAIN or POWERBALL
--   end: TOP, or WORST for the flights that went on after it
--   chance: the bin: for example 30% to 40%; exactly 100% by itself
--   asked: free circles met, where chance was asked
--   missed: how many did not catch
--   caught: how many caught
--   expected: how many their chances add up to
--   taken: circles met whose number was taken already
CREATE VIEW v_bins AS
SELECT brl_name AS barrel, bin_end AS "end", CASE bin_tenth WHEN 10 THEN 'exactly 100%'
       ELSE (10 * bin_tenth) || '% to ' || (10 * bin_tenth + 10) || '%' END AS chance, SUM(bin_asked) AS asked,
       SUM(bin_asked) - SUM(bin_caught) AS missed, SUM(bin_caught) AS caught, ROUND(SUM(bin_expected), 1) AS expected,
       SUM(bin_taken) AS taken
FROM chance_bin JOIN barrel ON brl_id = bin_brl_id JOIN experiment ON bin_tgt_number <= exp_last_marked
GROUP BY bin_brl_id, bin_end, bin_tenth;

-- v_count: B's counts for one prediction, ranked: the first seven are TOP, the last seven WORST. For the five seeds
-- added up too, where all five are there. Give it a prediction
--   prediction: the prediction
--   barrel: MAIN or POWERBALL
--   place: 1 for the number caught most often; equal counts go by the tie order
--   number: the number
--   times: in how many repeats it was caught
--   times_first_half: in how many of the first half
--   shared_by: how many numbers have this same count: more than 1 is a true tie
--   shared_from: the first place of those with this same count
CREATE VIEW v_count AS
WITH counted AS (
    SELECT cnt_prd_id AS prd_id, cnt_brl_id, cnt_number, cnt_times, cnt_times_first_half FROM capture_count
    UNION ALL
    SELECT prediction.prd_id, cnt_brl_id, cnt_number, SUM(cnt_times), SUM(cnt_times_first_half)
    FROM prediction JOIN recipe AS five ON five.rcp_id = prediction.prd_rcp_id AND five.rcp_kind = 'FIVE_SEEDS'
         JOIN recipe AS one ON one.rcp_kind = 'COMBINATION' AND one.rcp_way_id = five.rcp_way_id
             AND one.rcp_fld_id = five.rcp_fld_id
         JOIN capture_count ON cnt_prd_id = prediction.prd_tgt_number * 100000000 + one.rcp_id
    GROUP BY prediction.prd_id, cnt_brl_id, cnt_number HAVING COUNT(DISTINCT one.rcp_sed_id) = 5)
SELECT prd_id AS prediction, brl_name AS barrel,
       ROW_NUMBER() OVER (PARTITION BY prd_id, cnt_brl_id ORDER BY cnt_times DESC, nbf_tie_rank) AS place,
           cnt_number AS number,
       cnt_times AS times, cnt_times_first_half AS times_first_half,
       COUNT(*) OVER (PARTITION BY prd_id, cnt_brl_id ORDER BY cnt_times DESC RANGE BETWEEN CURRENT ROW
           AND CURRENT ROW) AS shared_by,
       RANK() OVER (PARTITION BY prd_id, cnt_brl_id ORDER BY cnt_times DESC) AS shared_from
FROM counted JOIN barrel ON brl_id = cnt_brl_id
     JOIN number_before ON nbf_tgt_number = prd_id / 100000000 AND nbf_brl_id = cnt_brl_id AND nbf_number = cnt_number;

-- v_edge: how far B's tie order, and not the particles, filled TOP or WORST. Give it a prediction
--   prediction: the prediction
--   barrel: MAIN or POWERBALL
--   end: TOP or WORST
--   edge_times: the count of the last number that got a seat
--   shared_by: how many numbers have that same count
--   seats_by_tie_order: how many of them got a seat by the tie order; 0 if all of them have one, and then nothing was
--     decided by it
CREATE VIEW v_edge AS
SELECT prediction, barrel, CASE WHEN place = brl_particles THEN 'TOP' ELSE 'WORST' END AS "end", times AS edge_times,
    shared_by,
       CASE WHEN place = brl_particles AND shared_from + shared_by - 1 > place THEN place - shared_from + 1
            WHEN place > brl_particles AND shared_from < place THEN shared_from + shared_by - place
                ELSE 0 END AS seats_by_tie_order
FROM v_count JOIN barrel ON brl_name = barrel
WHERE place IN (brl_particles, brl_numbers - brl_particles + 1);
