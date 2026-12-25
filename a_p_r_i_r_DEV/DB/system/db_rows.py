"""A game's stored science as the rows of its results database: every source file read whole, every key placed.

What this file is for
    Once a game's science is accepted (db_acceptance), a build of its results database (R-052) reads each source
    file whole and turns it into rows, before any row is written anywhere: the accepted results and their ledger,
    each included variant's declaration, small files, forecast list and score list, the method figures the
    reviewed code works out from them, and both OV-1 series. This file does that reading. It hands over the rows
    of each table as plain records, {field: value}, parents before children, a source at a time (science_parts), so
    that a large game is never held in memory whole; the writer puts them in the database.
    Every key of every line has a known place: it is stored, or checked against what it must equal, or left out
    by name (the times, which are barred). A key this file does not know stops the build, naming the file, the
    line and the key, so that nothing is dropped silently. A file that is wrong stops the build before its first
    row exists, and each refusal says which of the five kinds of finding it is (the design's 7.3), for the report
    of a failed build. It reads; it writes nothing.
    The game's own rows (the game, its barrels, its fair reference, its measures) are db_reference's; the report
    tables' are still to come.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.1 step 6 and the file
    checks of 7.2 (each TARGET line's digest worked out afresh; a score line's copy of the draw; every line of
    both OV-1 files); exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md, sections 2.2 to 2.6.

Which of the project's own modules it uses
    research.reader             header_for, results_paths, LEDGER_COLUMNS: the results file and its ledger
    research.variant_lists      read_list, variant_list_paths and the kinds of list
    research.forecast_engine    content_digest: the digest of a TARGET line's content, worked out afresh
    research.method_flags       read_flag: IN_PLACE_SINCE, read (never written)
    research.ov1_ledger         where the two series are kept
    reporting.method_table      MethodHistory: each method's figures at each scored draw, by the reviewed code
    game_profiles (src/methods/_common)   get_profile: the game's barrels

What uses it
    db_build.py (the build: science_parts, a source at a time; a refusal's kind goes into the report of a failed
    build) and tests/test_research_db_rows.py.
"""
from __future__ import annotations

import csv
import io
import os
from fractions import Fraction
from pathlib import Path

from _common.game_profiles import get_profile
from reporting import method_table
from research import forecast_engine, method_flags, ov1_ledger, reader
from research import variant_lists as lists

MAIN, POWERBALL, SUPPLEMENTARY = 'MAIN', 'POWERBALL', 'SUPPLEMENTARY'
TOP, WORST = 'TOP', 'WORST'
# The one key of a line that is left out by name: the time it was written (the draw number is the only time axis).
BARRED = ('time',)
# The keys each kind of record may hold, as (those it must hold, those it may hold). A key outside them stops the
# build. What becomes of each is in the function that reads the record.
LIST_HEADER = (('family', 'format', 'game', 'line', 'list', 'variant', 'variant_fingerprint'), ('first_target',))
TARGET_LINE = (('content', 'content_digest', 'envelope', 'line'), ())
TARGET_CONTENT = (('configuration', 'family', 'game', 'permitted_view_digest', 'seed', 'status', 'target', 'variant'),
                  ('barrels', 'reason'))
CONFIGURATION = (('variant_fingerprint',), ())
BARREL_RECORD = (('label_high', 'label_low', 'ranking', 'scores', 'selected_count', 'top', 'worst'), ())
TARGET_ENVELOPE = (('computed_in', 'results_sha256', 'results_version', 'target_result_on_file', 'time'),
                   ('detail', 'rerun'))
COMPUTED_IN = (('role', 'tree_root'), ('pc',))
SCORE_LINE = (('content', 'envelope', 'line'), ())
SCORE_CONTENT = (('divisions', 'drawn', 'forecast_content_digest', 'matches', 'target'), ('supplementary_matches',))
SCORE_ENVELOPE = (('computed_in', 'results_sha256', 'results_version', 'time'), ())
PAIR = (('top', 'worst'), ())
SERIES_HEADER = (('bar', 'format', 'game', 'kernel_version', 'lambdas', 'line', 'list'), ())
SERIES_LINE = (('audit', 'content', 'line'), ())
SERIES_CONTENT = (('cohort', 'crossed', 'draw', 'factor_is_one', 'log_factors', 'running_logs', 'score_lower_bound',
                   'variance', 'weights', 'x', 'z'), ())
SERIES_MEMBER = (('state', 'variant'), ('reason',))
SERIES_AUDIT = (('computed_in', 'counted_after_result', 'counted_before_result'), ())
# The two series: the database's name for each, the file's kind of list, and where it is kept.
SERIES = (('EXPLORATORY', lists.EXPLORATORY_KIND, ov1_ledger.EXPLORATORY_LEDGER),
          ('PREVAILING', lists.PREVAILING_KIND, ov1_ledger.PREVAILING_LEDGER))
# How many lambdas a series has.
LAMBDAS = 6
# The kinds of file a build reads, as source_file records them.
RESULTS_FILE, LEDGER_FILE, FORECASTS_FILE, SCORES_FILE, SERIES_FILE = 'RESULTS', 'LEDGER', 'FORECASTS', 'SCORES', 'OV1'


# The five kinds of thing a build can find in a source, as its report of a failure names them (the design's 7.3).
HOLE, CONTRADICTION, UNEXPECTED_KEY = 'a hole', 'a contradiction', 'an unexpected key'
NOT_VALID, EVIDENCE = 'a value that is not valid', 'evidence that is missing or unclear'


class LoadRefused(ValueError):
    """A source file is not what a build can load. The message names the file and the line, says what was found
    and what to do; kind is which of the five kinds of finding it is (HOLE, CONTRADICTION, UNEXPECTED_KEY,
    NOT_VALID, EVIDENCE). No row of that file exists when this is raised."""

    def __init__(self, words: str, kind: str) -> None:
        super().__init__(words)
        self.kind = kind


def place_keys(record, kind: tuple, where: str) -> dict:
    """Check that a record holds the keys its kind must hold and none its kind does not know; return it.

    record: what was read.  kind: (the keys it must hold, the keys it may hold).  where: the file and the line,
    for the message. Refuses (LoadRefused) a value that is not a record, a missing key and an unknown key.
    """
    must, may = kind
    if type(record) is not dict:
        raise LoadRefused(f'{where}: a record is expected there and something else was found. The file is not in '
                          f'the form this build knows; report it.', NOT_VALID)
    missing = sorted(set(must) - set(record))
    unknown = sorted(set(record) - set(must) - set(may))
    if missing or unknown:
        raise LoadRefused(f'{where}: ' + '; '.join(part for part in (
            'it lacks the key ' + ', '.join(missing) if missing else '',
            'it holds a key this build does not know: ' + ', '.join(unknown) if unknown else '') if part)
            + '. Nothing is dropped silently: the definition and the loader must be taught the key; report it.',
            UNEXPECTED_KEY if unknown else HOLE)
    return record


def whole_number(text: str, where: str) -> int:
    """A plain whole number written as text, for example whole_number('1594', ...) is 1594. Refuses (LoadRefused)
    anything else."""
    if not reader.WHOLE_NUMBER_FORM.fullmatch(text):
        raise LoadRefused(f'{where}: "{text}" is not a plain whole number.', NOT_VALID)
    return int(text)


def sha256_text(text, where: str) -> str:
    """A SHA-256 copied from a stored line, as it is: 64 lower-case hexadecimal characters. Refuses (LoadRefused)
    anything else."""
    if type(text) is not str or reader.SHA256_FORM.fullmatch(text) is None:
        raise LoadRefused(f'{where}: "{str(text)[:70]}" is not a SHA-256 (64 lower-case hexadecimal characters).',
                          NOT_VALID)
    return text


def draw_rows(results) -> dict:
    """The draws and their numbers, from the accepted results as read (research.reader.ResultsOnFile, whose
    bytes the shared acceptance check has passed): one draw for each line, its numbers in the published order
    within each kind, and then N + 1 with no result.

    Returns {'draw': [...], 'drawn_number': [...]}. The Date column is never stored. Refuses (LoadRefused) a
    heading line that is not the game's, a line with another count of fields, and draws that do not run upward
    by one from the game's first.
    """
    where = f'{results.game_id}_results_master.csv'
    columns = reader.header_for(results.game_id)
    rows = list(csv.reader(io.StringIO(results.raw.decode('ascii'), newline=''), strict=True))
    if not rows or tuple(rows[0]) != columns:
        raise LoadRefused(f'{where}: its first line is not the heading of {results.game_id}\'s results.', NOT_VALID)
    draws, numbers = [], []
    for offset, row in enumerate(rows[1:]):
        line = f'{where} line {offset + 2}'
        if len(row) != len(columns):
            raise LoadRefused(f'{line}: it has {len(row)} fields where {len(columns)} are due.', NOT_VALID)
        draw = whole_number(row[0], line)
        if draw != results.first_draw + offset:
            raise LoadRefused(f'{line}: draw {draw} stands where draw {results.first_draw + offset} is due. The '
                              f'draws run upward by one from the game\'s first.', HOLE)
        draws.append({'drw_number': draw, 'drw_has_drawn_results': 1})
        drawn = [whole_number(text, line) for text in row[2:]]
        kinds = [(MAIN, MAIN, drawn[:7])]
        kinds.append((POWERBALL, POWERBALL, drawn[7:]) if results.game_id == POWERBALL else
                     (SUPPLEMENTARY, MAIN, drawn[7:]))
        for role, barrel, found in kinds:
            numbers += [{'dnm_drw_number': draw, 'dnm_role': role, 'dnm_drawn_order': order,
                         'dnm_is_supplementary': int(role == SUPPLEMENTARY), 'dnm_is_powerball': int(role == POWERBALL),
                         'dnm_bar_id': barrel, 'dnm_number': number} for order, number in enumerate(found, 1)]
    if not draws or draws[-1]['drw_number'] != results.last_draw:
        raise LoadRefused(f'{where}: its last draw is not draw {results.last_draw}, which its ledger names.',
                          CONTRADICTION)
    draws.append({'drw_number': results.last_draw + 1, 'drw_has_drawn_results': 0})
    return {'draw': draws, 'drawn_number': numbers}


def ledger_rows(tree_root: Path, game_id: str) -> dict:
    """Every line of the game's results ledger, as found: {'results_version': [...]}.

    Only the last line is the one the acceptance check certifies against the results file (rsv_is_latest 1);
    earlier lines are evidence as found. The time, the fetched and backup files, the tool and the note are not
    stored. Refuses (LoadRefused) a line that cannot be stored as it is: another count of fields, a version or a
    draw that is not a whole number, a version given twice, a SHA-256 that is not one.
    """
    _, path = reader.results_paths(Path(tree_root), game_id)
    rows = list(csv.reader(io.StringIO(path.read_bytes().decode('ascii'), newline=''), strict=True))
    found, versions = [], set()
    for number, row in enumerate(rows[1:], start=2):
        where = f'{path.name} line {number}'
        if len(row) != len(reader.LEDGER_COLUMNS):
            raise LoadRefused(f'{where}: it has {len(row)} fields where {len(reader.LEDGER_COLUMNS)} are due.',
                              NOT_VALID)
        line = dict(zip(reader.LEDGER_COLUMNS, row))
        version = whole_number(line['version'], where)
        if version in versions:
            raise LoadRefused(f'{where}: version {version} is given twice in the ledger.', CONTRADICTION)
        versions.add(version)
        added = [whole_number(line[key], where) if line[key] else None
                 for key in ('added_count', 'added_first', 'added_last')]
        found.append({'rsv_version': version, 'rsv_action': line['action'],
                      'rsv_master_sha256': sha256_text(line['master_sha256'], f'{where}, master_sha256'),
                      'rsv_first_drw_number': whole_number(line['first_draw'], where),
                      'rsv_last_drw_number': whole_number(line['last_draw'], where),
                      'rsv_draw_count': whole_number(line['draw_count'], where), 'rsv_added_count': added[0],
                      'rsv_added_first_drw_number': added[1], 'rsv_added_last_drw_number': added[2],
                      'rsv_is_latest': int(number == len(rows))})
    return {'results_version': found}


def in_place(folder: Path, game_id: str) -> tuple:
    """(E, the fingerprint the file was written for) from a method's IN_PLACE_SINCE, for one game; (None, None)
    where the file is absent, cannot be read, or names no draw for this game: E is then "not known"."""
    try:
        pairs = method_flags.read_flag(folder / method_flags.IN_PLACE_NAME)
        since, fingerprint = pairs.get(f'in_place_since_{game_id}'), pairs.get('fingerprint')
        if since is None or fingerprint is None or not reader.WHOLE_NUMBER_FORM.fullmatch(since):
            return None, None
        return int(since), fingerprint
    except method_flags.FlagFault:
        return None, None


def computed_in(envelope: dict, where: str) -> tuple:
    """(role, tree folder, PC or None) from an envelope's record of where a line was computed; an older line has
    no PC, which is kept distinct as None."""
    record = place_keys(envelope['computed_in'], COMPUTED_IN, f'{where}, computed_in')
    return record['role'], record['tree_root'], record.get('pc')


def forecast_rows(variant, game_id: str, listed, where: str) -> dict:
    """One variant's forecast list as rows: {'forecast': [...], 'forecast_number': [...], 'ticket_number': [...]}.

    listed: the list as read_list returns it.  where: the file, for messages.
    Each TARGET line's digest is worked out afresh from its content by the engine's own function and must be the
    one stored beside it. Refuses (LoadRefused) a line of another game or method, a barrel whose range or count
    is not the game's, and scores, ranking or tickets that do not fit the barrel.
    """
    barrels = {barrel.barrel_id: barrel for barrel in get_profile(game_id).barrels}
    forecasts, numbers, tickets = [], [], []
    for offset, line in enumerate(listed.lines):
        here = f'{where} line {offset + 2}'
        place_keys(line, TARGET_LINE, here)
        content = place_keys(line['content'], TARGET_CONTENT, f'{here}, content')
        envelope = place_keys(line['envelope'], TARGET_ENVELOPE, f'{here}, envelope')
        configuration = place_keys(content['configuration'], CONFIGURATION, f'{here}, configuration')
        if (content['game'], content['family'], content['variant']) != (game_id, variant.family, variant.variant):
            raise LoadRefused(f'{here}: the line is of another game or method than the list it lies in.', CONTRADICTION)
        if forecast_engine.content_digest(content) != line['content_digest']:
            raise LoadRefused(f'{here}: the digest stored beside the line\'s content is not the digest of that '
                              f'content, worked out afresh. The line was changed outside a job; run '
                              f'Run_Research.bat with --rebuild {variant.identity}.', CONTRADICTION)
        draw, role = content['target'], computed_in(envelope, here)
        forecasts.append({
            'fct_drw_number': draw, 'fct_var_identity': variant.identity, 'fct_status': content['status'],
            'fct_reason': content.get('reason'), 'fct_failure_detail': envelope.get('detail'),
            'fct_view_digest': sha256_text(content['permitted_view_digest'], f'{here}, permitted_view_digest'),
            'fct_content_digest': line['content_digest'],
            'fct_var_fingerprint': sha256_text(configuration['variant_fingerprint'], f'{here}, variant_fingerprint'),
            'fct_seed': None if content['seed'] is None else str(content['seed']),
            'fct_rsv_version': envelope['results_version'],
            'fct_results_sha256': sha256_text(envelope['results_sha256'], f'{here}, results_sha256'),
            'fct_computed_role': role[0], 'fct_computed_tree_root': role[1], 'fct_computed_pc': role[2],
            'fct_result_was_on_file': int(bool(envelope['target_result_on_file'])),
            'fct_rerun_name': envelope.get('rerun')})
        for barrel_id, record in (content.get('barrels') or {}).items():
            there = f'{here}, barrel {barrel_id}'
            place_keys(record, BARREL_RECORD, there)
            barrel = barrels.get(barrel_id)
            every = list(range(record['label_low'], record['label_high'] + 1))
            if barrel is None or (record['label_low'], record['label_high'], record['selected_count']) != (
                    barrel.low, barrel.high, barrel.selected):
                raise LoadRefused(f'{there}: its range or its count selected is not that of the game\'s barrel.',
                                  CONTRADICTION)
            if len(record['scores']) != len(every) or sorted(record['ranking']) != every:
                raise LoadRefused(f'{there}: it does not hold one score and one place for every number of the barrel.',
                                  NOT_VALID)
            key = {'drw_number': draw, 'var_identity': variant.identity, 'bar_id': barrel_id}
            score_of = dict(zip(every, record['scores']))
            numbers += [{**{f'fnm_{name}': value for name, value in key.items()}, 'fnm_number': number,
                         'fnm_forecast_score': float(score_of[number]), 'fnm_frozen_place': place}
                        for place, number in enumerate(record['ranking'], 1)]
            for kind, ticket in ((TOP, record['top']), (WORST, record['worst'])):
                tickets += [{**{f'tkn_{name}': value for name, value in key.items()}, 'tkn_type': kind,
                             'tkn_position': position, 'tkn_number': number}
                            for position, number in enumerate(ticket, 1)]
    return {'forecast': forecasts, 'forecast_number': numbers, 'ticket_number': tickets}


def score_rows(variant, game_id: str, listed, outcomes: dict, where: str) -> dict:
    """One variant's score list as rows: {'scoring': [...], 'ticket_result': [...]}.

    listed: the list as read_list returns it, or None if the variant has no score yet.
    outcomes: {draw: {'MAIN': [the mains sorted], 'POWERBALL': [...]}} from the accepted results.
    A score line's copy of the draw, in every barrel it records, must be the accepted results' (the mains as
    sorted lists; the Powerball). Refuses (LoadRefused) a copy that differs.
    """
    scorings, results = [], []
    for offset, line in enumerate(listed.lines if listed is not None else []):
        here = f'{where} line {offset + 2}'
        place_keys(line, SCORE_LINE, here)
        content = place_keys(line['content'], SCORE_CONTENT, f'{here}, content')
        envelope = place_keys(line['envelope'], SCORE_ENVELOPE, f'{here}, envelope')
        divisions = place_keys(content['divisions'], PAIR, f'{here}, divisions')
        draw, role = content['target'], computed_in(envelope, here)
        accepted = outcomes.get(draw)
        if accepted is None or {barrel: list(numbers) for barrel, numbers in content['drawn'].items()} != {
                barrel: list(numbers) for barrel, numbers in accepted.items() if barrel != SUPPLEMENTARY}:
            raise LoadRefused(f'{here}: the numbers drawn that the score records for draw {draw} are not those of '
                              f'the accepted results. Run Run_Research.bat; it makes the score again.', CONTRADICTION)
        matches = {barrel: place_keys(pair, PAIR, f'{here}, matches {barrel}')
                   for barrel, pair in content['matches'].items()}
        if set(matches) != set(content['drawn']) or MAIN not in matches:
            raise LoadRefused(f'{here}: it does not hold matches for each barrel it records as drawn.', HOLE)
        supplementary = content.get('supplementary_matches')
        if supplementary is not None:
            place_keys(supplementary, PAIR, f'{here}, supplementary_matches')
        scorings.append({'scg_drw_number': draw, 'scg_var_identity': variant.identity,
                         'scg_fct_content_digest': sha256_text(content['forecast_content_digest'],
                                                          f'{here}, forecast_content_digest'),
                         'scg_rsv_version': envelope['results_version'],
                         'scg_results_sha256': sha256_text(envelope['results_sha256'], f'{here}, results_sha256'),
                         'scg_computed_role': role[0],
                         'scg_computed_tree_root': role[1], 'scg_computed_pc': role[2]})
        for kind in (TOP, WORST):
            which = kind.lower()
            results.append({'tkr_drw_number': draw, 'tkr_var_identity': variant.identity, 'tkr_type': kind,
                            'tkr_main_matches': matches[MAIN][which],
                            'tkr_powerball_matches': matches[POWERBALL][which] if POWERBALL in matches else None,
                            'tkr_supplementary_matches': None if supplementary is None else supplementary[which],
                            'tkr_division': divisions[which]})
    return {'scoring': scorings, 'ticket_result': results}


def variant_rows(variant, game_id: str, entry: dict, headers: tuple) -> dict:
    """One included variant's own rows: {'variant': [one], 'variant_game': [one for each game it declares]}.

    entry: the variant's record in the game's science identity.  headers: its forecast list's header and its
    score list's header (None if it has no score list yet).
    Refuses (LoadRefused) a header of another game, method or version, two headers of different formats, and an
    identity that names another version or first target than the lists.
    """
    forecasts, scores = headers
    for header, name in ((forecasts, 'forecasts.jsonl'), (scores, 'scores.jsonl')):
        if header is None:
            continue
        where = f'{game_id} {variant.identity} {name} line 1'
        place_keys(header, LIST_HEADER, where)
        if (header['game'], header['family'], header['variant'], header['variant_fingerprint'],
                header['format']) != (game_id, variant.family, variant.variant, variant.fingerprint,
                                      forecasts['format']):
            raise LoadRefused(f'{where}: the header is of another game, method, version or format than the '
                              f'method\'s files in this tree. Run Run_Research.bat; it makes the list again.',
                              CONTRADICTION)
    if (entry['fingerprint'], entry['first_target']) != (variant.fingerprint, forecasts.get('first_target')):
        raise LoadRefused(f'{game_id} {variant.identity}: the science identity names another version or first '
                          f'target than its forecast list. Run Run_Research.bat.', CONTRADICTION)
    established, in_place_fingerprint = in_place(variant.folder, game_id)
    declaration = variant.declaration
    row = {'var_identity': variant.identity, 'var_family': variant.family, 'var_name': variant.variant,
           'var_title': declaration['title'], 'var_description': declaration['description'],
           'var_observation_view': declaration['observation_view'], 'var_fingerprint': variant.fingerprint,
           'var_list_format': forecasts['format'], 'var_first_target_drw_number': forecasts['first_target'],
           'var_established_drw_number': established, 'var_in_place_fingerprint': in_place_fingerprint,
           'var_counted_from_drw_number': entry['counted_from'], 'var_last_target_drw_number': entry['last_target'],
           'var_last_scored_drw_number': entry['last_scored']}
    games = [{'vgm_var_identity': variant.identity, 'vgm_game': game,
              'vgm_minimum_earlier_draws': variant.minimum_earlier_draws(game)} for game in declaration['games']]
    return {'variant': [row], 'variant_game': games}


def figure_rows(records, included: tuple) -> dict:
    """The method figures at every scored draw of every included variant, for each barrel, worked out by the
    reviewed code (reporting.method_table.MethodHistory): {'method_draw_figure': [...]}.

    records: the game's GameRecords from reporting.report_inputs.load_game.  included: the roster's variants.
    The means are the totals over the count of numbers drawn, as the workbook shows them. Refuses (LoadRefused),
    with the reviewed code's own words, a method whose stored forecasts it cannot follow.
    """
    try:
        history = method_table.MethodHistory(records)
    except method_table.MethodFault as fault:
        raise LoadRefused(f'{records.game_id}: the method figures cannot be worked out: {fault}',
                          CONTRADICTION) from None
    found = []
    for variant in included:
        draws = history.by_method.get(variant.identity, ((), {}))[0]
        for draw, by_barrel in zip(draws, history.items.get(variant.identity, ())):
            for barrel, item in by_barrel.items():
                picked = history.sizes[barrel][1]
                variance = item.rank_variance
                found.append({
                    'mdf_drw_number': draw, 'mdf_var_identity': variant.identity, 'mdf_bar_id': barrel,
                    'mdf_mid_rank_total': float(item.rank_total), 'mdf_mid_rank_fair_variance': float(variance),
                    'mdf_mid_rank_fair_variance_FRACTION': f'{variance.numerator}/{variance.denominator}',
                    'mdf_mean_mid_rank': float(item.rank_total / picked), 'mdf_frozen_place_total': item.place_total,
                    'mdf_mean_frozen_place': float(Fraction(item.place_total, picked)),
                    'mdf_mr10_gain': float(item.gains[False][0]), 'mdf_mr10_fair_gain': float(item.gains[False][1]),
                    'mdf_mr10_fair_variance': float(item.gains[False][2]),
                    'mdf_mr10_bottom_gain': float(item.gains[True][0]),
                    'mdf_mr10_bottom_fair_gain': float(item.gains[True][1]),
                    'mdf_mr10_bottom_fair_variance': float(item.gains[True][2]),
                    'mdf_top_less_worst_hits': item.difference})
    return {'method_draw_figure': found}


def series_rows(tree_root: Path, game_id: str) -> dict:
    """Both OV-1 series of a game, whole and exact, as rows of the seven ov1 tables.

    The large whole numbers, Z and the bound are kept as the text supplied. A file with a header alone gives a
    series with no line, which is legitimate. Refuses (LoadRefused) a series file that is missing or cannot be
    read, a header of another game, and a line that does not hold six log entries and one weight for each number
    of the main barrel.
    """
    main = next(barrel for barrel in get_profile(game_id).barrels if barrel.barrel_id == MAIN)
    rows = {name: [] for name in ('ov1_series', 'ov1_lambda', 'ov1_line', 'ov1_log', 'ov1_weight', 'ov1_member',
                                  'ov1_computed_in')}
    for series, kind, which in SERIES:
        path = ov1_ledger.ledger_path(Path(tree_root), game_id, which)
        try:
            listed = lists.read_list(path, kind)
        except lists.ListFault as fault:
            raise LoadRefused(f'{fault} Run Run_Research.bat; it makes both series again.', EVIDENCE) from None
        if listed is None:
            raise LoadRefused(f'{path}: the series file is missing or holds no complete line. Run Run_Research.bat; '
                              f'it makes both series again.', EVIDENCE)
        header = place_keys(listed.header, SERIES_HEADER, f'{path.name} line 1')
        if header['game'] != game_id or len(header['lambdas']) != LAMBDAS:
            raise LoadRefused(f'{path.name} line 1: the header is of another game, or does not hold six lambdas.',
                              CONTRADICTION)
        rows['ov1_series'].append({'ovs_id': series, 'ovs_kernel_version': header['kernel_version'],
                                   'ovs_bar': str(header['bar'])})
        rows['ov1_lambda'] += [{'ovd_ovs_id': series, 'ovd_index': index, 'ovd_lambda': float(Fraction(text)),
                                'ovd_lambda_FRACTION': text} for index, text in enumerate(header['lambdas'], 1)]
        for offset, line in enumerate(listed.lines):
            here = f'{path.name} line {offset + 2}'
            place_keys(line, SERIES_LINE, here)
            content = place_keys(line['content'], SERIES_CONTENT, f'{here}, content')
            audit = place_keys(line['audit'], SERIES_AUDIT, f'{here}, audit')
            draw, variance = content['draw'], content['variance']
            if (len(content['log_factors']), len(content['running_logs'])) != (LAMBDAS, LAMBDAS) or len(
                    content['weights']) != main.high - main.low + 1 or len(variance) != 2:
                raise LoadRefused(f'{here}: it does not hold six log entries, one weight for each number of the '
                                  f'main barrel and a variance of two parts.', NOT_VALID)
            key = {'ovs_id': series, 'drw_number': draw}
            rows['ov1_line'].append({
                'ovl_ovs_id': series, 'ovl_drw_number': draw, 'ovl_x': content['x'],
                'ovl_variance': float(Fraction(variance[0], variance[1])),
                'ovl_variance_FRACTION': f'{variance[0]}/{variance[1]}',
                'ovl_factor_is_one': int(bool(content['factor_is_one'])), 'ovl_z_text': content['z'],
                'ovl_score_lower_bound_text': content['score_lower_bound'],
                'ovl_crossed': int(bool(content['crossed'])),
                'ovl_counted_before_result': audit['counted_before_result'],
                'ovl_counted_after_result': audit['counted_after_result']})
            rows['ov1_log'] += [{**{f'ovg_{name}': value for name, value in key.items()}, 'ovg_ovd_index': index,
                                 'ovg_log_factor_text': factor, 'ovg_running_log_text': running}
                                for index, (factor, running) in enumerate(zip(content['log_factors'],
                                                                              content['running_logs']), 1)]
            rows['ov1_weight'] += [{**{f'ovw_{name}': value for name, value in key.items()},
                                    'ovw_number': main.low + place, 'ovw_weight': weight}
                                   for place, weight in enumerate(content['weights'])]
            for member in content['cohort']:
                place_keys(member, SERIES_MEMBER, f'{here}, cohort')
                rows['ov1_member'].append({**{f'ovm_{name}': value for name, value in key.items()},
                                           'ovm_variant_identity': member['variant'], 'ovm_state': member['state'],
                                           'ovm_reason': member.get('reason')})
            rows['ov1_computed_in'] += [{**{f'ovc_{name}': value for name, value in key.items()}, 'ovc_role': role,
                                         'ovc_count': count} for role, count in sorted(audit['computed_in'].items())]
    return rows


def source_file_row(tree_root: Path, path: Path, kind: str, identity, variant: str | None = None) -> dict:
    """One source_file row: a file the build read, from the tree's folder with forward slashes, with the size and
    SHA-256 the science identity records for it (identity: [size, SHA-256]), or its size alone (identity None:
    sfl_sha256 is then empty, "not hashed")."""
    size, digest = (path.stat().st_size, None) if identity is None else identity
    if digest is not None:
        sha256_text(digest, f'the science identity, {path.name}')
    return {'sfl_path': path.relative_to(tree_root).as_posix(), 'sfl_kind': kind, 'sfl_size': size,
            'sfl_sha256': digest, 'sfl_var_identity': variant, 'sfl_drw_number': None}


# The tables one variant's lists give rows to, in the order they are written (a parent before its children).
VARIANT_TABLES = ('variant', 'variant_game', 'forecast', 'forecast_number', 'ticket_number', 'scoring',
                  'ticket_result')


def not_due_yet(paths: tuple, variant, game_id: str, entry: dict | None, last_draw: int):
    """The forecast list of a variant that has none because no forecast is due yet: the header its list will have,
    and no line. None if that is not so, and the list is missing.

    paths: where its forecast list and its score list will lie.  entry: the variant's record in the science
    identity, or None.  last_draw: the accepted last draw.
    A variant is due a forecast from its first target on, the draw with enough earlier draws; the last draw due one is
    the pending draw, last_draw + 1. So its lists are rightly absent only while the first target lies beyond that.
    Then all of this must hold: the last finished job recorded no forecast list and no score list, and neither file
    is there. (A file that is there and holds no complete line reads as no list; it is evidence all the same, and
    is never passed over: the reviewer's S5-R1.)
    """
    if (entry is None or entry['forecasts'] is not None or entry['scores'] is not None
            or entry['first_target'] <= last_draw + 1 or any(os.path.lexists(path) for path in paths)):
        return None
    path = paths[0]
    return lists.ListOnFile(path, lists.make_header(lists.FORECASTS_KIND, game_id, variant.family, variant.variant,
                                                    variant.fingerprint, entry['first_target']))


def science_parts(tree_root: Path, acceptance):
    """The rows of a game's stored science, handed over a source at a time, parents before children.

    tree_root: the tree.  acceptance: db_acceptance.accept's result for the game, accepted.
    Yields {table: [row, ...]}: first the accepted results (the ledger, the draws and their numbers); then one for
    each included variant (its two lists); then the method figures, both OV-1 series, and last the files read. So
    that a large game is never held in memory whole, and each source file is still read and checked whole before
    any row of it is handed over. Refuses (LoadRefused) at the source at fault; an acceptance that was refused is
    itself refused, before anything is read.
    """
    if not acceptance.accepted:
        raise LoadRefused(f'{acceptance.game_id}: its science was not accepted, so nothing of it is read: '
                          + ' '.join(acceptance.refusals), EVIDENCE)
    tree_root, game_id = Path(tree_root), acceptance.game_id
    records, identity = acceptance.records, acceptance.identity
    results = records.results
    master_path, ledger_path = reader.results_paths(tree_root, game_id)
    first = {**ledger_rows(tree_root, game_id), **draw_rows(results)}
    files = [source_file_row(tree_root, master_path, RESULTS_FILE, [len(results.raw), results.sha256]),
             source_file_row(tree_root, ledger_path, LEDGER_FILE, None)]
    outcomes = {}
    for row in first['drawn_number']:
        if row['dnm_role'] != SUPPLEMENTARY:
            outcomes.setdefault(row['dnm_drw_number'], {}).setdefault(row['dnm_role'], []).append(row['dnm_number'])
    for outcome in outcomes.values():
        outcome[MAIN].sort()
    yield first
    entries = {entry['identity']: entry for entry in identity['methods']}
    for variant in acceptance.roster.included:
        entry = entries.get(variant.identity)
        paths = lists.variant_list_paths(tree_root, game_id, variant.family, variant.variant)
        where = f'{game_id} {variant.identity}'
        try:
            forecasts = lists.read_list(paths[0], lists.FORECASTS_KIND)
            scores = lists.read_list(paths[1], lists.SCORES_KIND)
        except lists.ListFault as fault:
            raise LoadRefused(f'{fault} Run Run_Research.bat; it makes the list again.', EVIDENCE) from None
        if forecasts is None and scores is None:
            forecasts = not_due_yet(paths, variant, game_id, entry, results.last_draw)
        if entry is None or forecasts is None:
            raise LoadRefused(f'{where}: it is in the tree and supports this game, and the science identity or its '
                              f'forecast list is not there' + (
                                  ' (a list file is there and holds no complete line, or the identity records a '
                                  'list)' if entry is not None and entry['first_target'] > results.last_draw + 1
                                  else '') + '. Run Run_Research.bat.', EVIDENCE)
        made = {**variant_rows(variant, game_id, entry, (forecasts.header, scores.header if scores else None)),
                **forecast_rows(variant, game_id, forecasts, f'{where} forecasts.jsonl'),
                **score_rows(variant, game_id, scores, outcomes, f'{where} scores.jsonl')}
        if entry['forecasts'] is not None:
            files.append(source_file_row(tree_root, paths[0], FORECASTS_FILE, entry['forecasts'], variant.identity))
        if scores is not None:
            files.append(source_file_row(tree_root, paths[1], SCORES_FILE, entry['scores'], variant.identity))
        yield {name: made[name] for name in VARIANT_TABLES}
    yield figure_rows(records, acceptance.roster.included)
    yield series_rows(tree_root, game_id)
    for series, _, which in SERIES:
        files.append(source_file_row(tree_root, ov1_ledger.ledger_path(tree_root, game_id, which), SERIES_FILE,
                                     identity['series'][series.lower()]))
    yield {'source_file': files}


def science_rows(tree_root: Path, acceptance) -> dict:
    """Every row of a game's stored science gathered into one: {table: [row, ...]}, the parts of science_parts
    joined in their order. For a game small enough to hold whole (the tests'); the build writes part by part."""
    rows = {}
    for part in science_parts(tree_root, acceptance):
        for name, found in part.items():
            rows.setdefault(name, []).extend(found)
    for name in VARIANT_TABLES:
        rows.setdefault(name, [])
    return rows
