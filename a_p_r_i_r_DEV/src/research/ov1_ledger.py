"""OV-1: one draw's line, and the two series of a game, both from the one passed kernel.

What this file is for
    OV-1 is the one overall evidence score of a game. For each counted draw, every counted method adds +1 to
    each number of its TOP seven and -1 to each number of its WORST seven of the main barrel; X is the sum of
    those weights over the seven numbers drawn; the kernel turns X into six exact log-factors (one for each
    lambda), each a proved lower bound, and the running sums give the score, whose reference bar is 40. This
    file works out one draw's line from the lists, and never chooses a number itself: the arithmetic is the
    kernel's (research/ov1_numeric.py, unchanged).

    Two series, one calculation, one of each per game. The exploratory series counts every method at every draw
    it has a scored pair. The second series (called "prevailing" in the files and reports) counts each method
    only from the draw after its establishment draw (IN_PLACE_SINCE) up to, and not including, its retirement
    draw. Both are made again by every job, both are exploratory indicators, and neither claims that any result
    was unseen when a method was written.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md section 5 step 6;
    doc/Predictive_Randomness_MHUPB_Design_Supplement_v0_8.md sections 6.1, 6.3 and 6.5 (the mathematics);
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140) Part B: a draw's line is made in three
    steps, the arithmetic and its order unchanged: prepare_line (the job: cohort, weights, X, audit), factors (a
    worker, or the job at one worker: the kernel's exact factor table, read at X) and finish_line (the job, in draw
    order: the running sums, the bound, the crossing, the Z text). Each series' lines are byte for byte a one-process
    job's. No cache.

Which of the project's own modules it uses
    research.ov1_numeric    the kernel: factor_table, mixture_lower, crossing, z_text, fixed_text
    research.game_state     MAIN_BARREL; the VariantStates it is given hold each method's summarised lines
    research.variant_lists  the two series are written as plain lists
    research.work_pool      Workers, Task, PoolFatal: the factor tables on the job's workers
    _common.game_profiles   get_profile: the size of the main barrel

What uses it
    research/research_job.py (the line on the prevailing series in its ending), reporting/printouts.py (prints
    both series), and the tests.
"""
from __future__ import annotations

import math
import time
from collections import deque
from pathlib import Path

from _common.game_profiles import get_profile
from research import ov1_numeric as kernel
from research import variant_lists as lists
from research.game_state import MAIN_BARREL
from research.work_pool import PoolFatal, Task, Workers

# The two series of a game, under the tree's research folder.
PREVAILING_LEDGER = 'ov1/prevailing.jsonl'
EXPLORATORY_LEDGER = 'ov1/exploratory.jsonl'
# The two states of a cohort member in a line.
COUNTED = 'counted'
NO_PAIR = 'no_pair'
# The function a worker runs for a draw's factor table. Only the tests change it, to plant a fault.
FACTORS_TASK = ('research.ov1_ledger', 'factors')
# What the line on the prevailing series says before any method has an establishment draw.
NOT_STARTED_TEXT = 'prevailing OV-1: not started; no method has an establishment draw yet'


class Blocked(Exception):
    """A line of the second series cannot be made: a method that counts at the draw has no line for it, or a
    forecast for it that is not scored (its calculation failed in this job). The series stops at that draw."""


def ledger_path(tree_root: Path, game_id: str, which: str = PREVAILING_LEDGER) -> Path:
    """Where a series is kept, for example <tree>/results/research/POWERBALL/ov1/prevailing.jsonl."""
    return Path(tree_root) / lists.RESEARCH_FOLDER / game_id / which


def series_header(game_id: str, kind: str) -> dict:
    """The header line of a series file: the game, the kernel's version, the bar and the lambdas."""
    return {'line': lists.HEADER_LINE, 'format': lists.LIST_FORMAT, 'list': kind, 'game': game_id,
            'kernel_version': kernel.KERNEL_VERSION, 'bar': kernel.BAR,
            'lambdas': [f'{numerator}/{denominator}' for numerator, denominator in kernel.LAMBDAS]}


def write_series(tree_root: Path, game_id: str, prevailing: list, exploratory: list) -> int:
    """Write both series of a game as plain lists, each afresh. Returns how many of the two files changed."""
    written = 0
    for which, kind, line_name, series in (
            (PREVAILING_LEDGER, lists.PREVAILING_KIND, lists.PREVAILING_LINE, prevailing),
            (EXPLORATORY_LEDGER, lists.EXPLORATORY_KIND, lists.EXPLORATORY_LINE, exploratory)):
        lines = [{'line': line_name, 'content': made['content'], 'audit': made['audit']} for made in series]
        written += lists.write_whole(ledger_path(tree_root, game_id, which), series_header(game_id, kind), lines)
    return written


def prevailing_start(states) -> int | None:
    """The draw the second series starts at: the smallest first-counted draw among the methods (the draw after
    an establishment draw), or None while no method has one. For example 1607."""
    eligible = [state.status.eligible_from for state in states if state.status.eligible_from is not None]
    return min(eligible) if eligible else None


def prevailing_cohort(states, draw: int) -> list:
    """Who counts in the second series at a draw: every method in place before it and not retired from a draw
    at or below it; in identity order."""
    return sorted((state for state in states if state.status.in_prevailing_cohort_at(draw)),
                  key=lambda state: state.variant.identity)


def exploratory_cohort(states, draw: int) -> list:
    """The exploratory cohort of a draw: every variant that is not held and has a scored pair or a NO_FORECAST
    line at the draw, in identity order (specification 10.5: every variant wherever it has one)."""
    return sorted((state for state in states if not state.held and draw in state.targets
                   and (draw in state.score_contents or state.targets[draw].status == 'NO_FORECAST')),
                  key=lambda state: state.variant.identity)


def draw_line(game_id: str, draw: int, cohort, drawn_main, running_logs) -> dict:
    """Work out one draw's OV-1 line for a cohort.

    game_id: the game.  draw: the draw.  cohort: the VariantStates that count at it.
    drawn_main: the seven main numbers drawn.  running_logs: the six running sums before this draw, as whole
    numbers in the kernel's fixed point (all 0 before the first line).
    Returns {'content': ..., 'audit': ...}. The content is the scientific part that the full check compares:
        {'draw': 1607, 'cohort': [{'variant': 'E_002/RECUR_MEAN_ALL_V1', 'state': 'counted'},
                                  {'variant': 'E_901/X_V1', 'state': 'no_pair', 'reason': 'METHOD_FAILED'}],
         'weights': [1, 0, -2, ...] (one for each number of the main barrel), 'variance': [28, 5] (a fraction;
         [0, 1] when V is zero), 'x': -3, 'z': '-0.716114874039' (None when the factor is exactly 1),
         'factor_is_one': False, 'log_factors': ['...', ...] and 'running_logs': ['...', ...] (six whole numbers
         each, as text), 'score_lower_bound': '0.998765432109', 'crossed': False}
    The audit counts, from the forecasts' envelopes: how many counted forecasts were made with the result not yet
    on file and how many after, and where they were computed, for example
        {'counted_before_result': 40, 'counted_after_result': 0, 'computed_in': {'PROD': 40}}.
    Raises Blocked, naming the variant, if a cohort member is held, has no TARGET line for the draw, or holds a
    FORECAST for it that is not scored. Raises ValueError if X from the weights and X from the score lines
    disagree, and the kernel's Refuse if no bound can be established.
    """
    prepared = prepare_line(game_id, draw, cohort, drawn_main)
    reply = factors_reply(factors(draw, prepared['weights'], prepared['x']), draw, prepared['weights'])
    return finish_line(prepared, reply, running_logs)


def prepare_line(game_id: str, draw: int, cohort, drawn_main) -> dict:
    """The first step of draw_line, in the job: the cohort's members, the weights, X (checked against the score
    lines) and the audit, for example
        {'draw': 1607, 'members': [...], 'weights': [1, 0, -2, ...], 'x': -3, 'audit': {...}}.
    Raises as draw_line does (Blocked; ValueError if the two Xs disagree); the kernel is not called here.
    """
    barrel = next(b for b in get_profile(game_id).barrels if b.barrel_id == MAIN_BARREL)
    weights = [0] * (barrel.high - barrel.low + 1)
    members, x_from_scores = [], 0
    audit = {'counted_before_result': 0, 'counted_after_result': 0, 'computed_in': {}}
    for state in cohort:
        identity = state.variant.identity
        if state.held:
            raise Blocked(f'draw {draw}: {identity} is held (a foreign list stands in its place)')
        facts = state.targets.get(draw)
        if facts is None:
            raise Blocked(f'draw {draw}: {identity} has no line for it yet')
        if facts.status != 'FORECAST':
            members.append({'variant': identity, 'state': NO_PAIR, 'reason': facts.reason})
            continue
        score = state.score_contents.get(draw)
        if score is None:
            raise Blocked(f'draw {draw}: the forecast of {identity} is not scored yet')
        members.append({'variant': identity, 'state': COUNTED})
        for number in facts.sets[MAIN_BARREL]['top']:
            weights[number - barrel.low] += 1
        for number in facts.sets[MAIN_BARREL]['worst']:
            weights[number - barrel.low] -= 1
        x_from_scores += score['matches'][MAIN_BARREL]['top'] - score['matches'][MAIN_BARREL]['worst']
        audit['counted_after_result' if facts.result_on_file else 'counted_before_result'] += 1
        audit['computed_in'][facts.role] = audit['computed_in'].get(facts.role, 0) + 1
    x = sum(weights[number - barrel.low] for number in drawn_main)
    if x != x_from_scores:
        raise ValueError(f'{game_id} draw {draw}: X is {x} from the weights and {x_from_scores} from the score '
                         f'lines. The lists disagree with themselves; nothing is written.')
    return {'draw': draw, 'members': members, 'weights': weights, 'x': x, 'audit': audit}


def factors(draw: int, weights: list, x: int) -> dict:
    """The second step of draw_line, in a worker (or the job at one worker): the kernel's exact factor table for
    the weights, read at X. Returns a small reply that names its draw and the seconds the kernel took here
    (perf_counter; never part of a line):
        {'draw': 1607, 'seconds': 0.06, 'factor_is_one': True}     (the kernel says the factor is exactly 1)
        {'draw': 1607, 'seconds': 0.06, 'variance': [28, 5], 'log_factors': [...]}   (six whole numbers in the
                                                                     kernel's fixed point)
        {'draw': 1607, 'seconds': 0.06, 'refused': 'table: ...'}   (the kernel's refusal, described)
    Anything else the kernel raises is not caught: the job treats it as a failure of the workers.
    """
    started = time.perf_counter()
    try:
        table = kernel.factor_table(weights)
    except kernel.Refuse as refusal:
        return {'draw': draw, 'seconds': time.perf_counter() - started, 'refused': str(refusal)}
    seconds = time.perf_counter() - started
    if table is None:
        return {'draw': draw, 'seconds': seconds, 'factor_is_one': True}
    return {'draw': draw, 'seconds': seconds, 'variance': list(table['variance']),
            'log_factors': [row[x] for row in table['rows']]}


def factors_reply(value, draw: int, weights: list) -> dict:
    """Check a factors reply against the draw due and its weights, and return it; or raise the kernel's refusal it
    describes, as a one-process job would have raised it (the same class and text).

    value: the reply.  draw, weights: the draw due and the weights the job prepared for it.
    The reply must name that draw (checked first, so that a refusal for another draw is never taken for this one's)
    and give a proper float time. A refusal is raised as it is. "The factor is exactly 1" is accepted only if the
    weights' variance is zero (the kernel's registered skip), and a variance with six factors only if it is the
    weights' variance and positive: the kernel's cheap exact variance is worked out here from the weights; the six
    factors are not worked out again. Anything else is a failure of the workers (PoolFatal).
    """
    if (type(value) is not dict or any(type(key) is not str for key in value) or type(value.get('draw')) is not int
            or type(draw) is not int or value['draw'] != draw or not proper_seconds(value.get('seconds'))):
        raise PoolFatal(f'the OV-1 factor reply for draw {draw} is not well formed or is for another draw.')
    if set(value) == {'draw', 'seconds', 'refused'} and type(value['refused']) is str:
        raise kernel.Refuse(value['refused'])
    try:
        expected = kernel.variance(weights)
    except kernel.Refuse:
        expected = None                          # weights the kernel refuses: only a refusal agrees with them
    if set(value) == {'draw', 'seconds', 'factor_is_one'} and value['factor_is_one'] is True:
        if expected is None or expected[0] != 0:
            raise PoolFatal(f'the OV-1 factor reply for draw {draw} says the factor is exactly 1, but the weights\' '
                            f'variance is not zero.')
        return value
    variance, logs = value.get('variance'), value.get('log_factors')
    if (set(value) != {'draw', 'seconds', 'variance', 'log_factors'} or type(variance) is not list
            or len(variance) != 2 or type(logs) is not list or len(logs) != len(kernel.LAMBDAS)
            or any(type(number) is not int for number in variance + logs)):
        raise PoolFatal(f'the OV-1 factor reply for draw {draw} is not well formed.')
    if expected is None or expected[0] <= 0 or variance != list(expected):
        raise PoolFatal(f'the OV-1 factor reply for draw {draw} gives a variance that is not the weights\'.')
    return value


def proper_seconds(seconds) -> bool:
    """True if a calculation's time is a finite float of zero or more (what factors gives)."""
    return type(seconds) is float and math.isfinite(seconds) and seconds >= 0


def new_timing() -> dict:
    """The time of a series' factor tables, filled by series_lines: the tables accepted (each finished into a line,
    in draw order), their seconds summed where they ran, the longest with its draw, and apart the seconds of a
    table the kernel refused; for example
        {'draws': 433, 'seconds': 41.2, 'longest': 0.31, 'longest_draw': 1502, 'refused_seconds': 0.0}.
    Work handed out and never received or used (after a failure or a stop) is not counted."""
    return {'draws': 0, 'seconds': 0.0, 'longest': 0.0, 'longest_draw': None, 'refused_seconds': 0.0}


def finish_line(prepared: dict, reply: dict, running_logs) -> dict:
    """The last step of draw_line, in the job, in draw order: from the prepared draw, its checked factors reply and
    the running sums before it, the line {'content': ..., 'audit': ...} exactly as draw_line describes it."""
    if reply['draw'] != prepared['draw']:
        raise PoolFatal(f'an OV-1 factor reply for draw {reply["draw"]} came where draw {prepared["draw"]} was due.')
    x = prepared['x']
    if reply.get('factor_is_one'):
        variance, log_factors, z_text = [0, 1], [0] * len(kernel.LAMBDAS), None
    else:
        variance, log_factors = reply['variance'], reply['log_factors']
        z_text = kernel.z_text(x, *variance)
    running = [before + factor for before, factor in zip(running_logs, log_factors)]
    content = {'draw': prepared['draw'], 'cohort': prepared['members'], 'weights': prepared['weights'],
               'variance': variance, 'x': x, 'z': z_text, 'factor_is_one': bool(reply.get('factor_is_one')),
               'log_factors': [str(value) for value in log_factors],
               'running_logs': [str(value) for value in running],
               'score_lower_bound': kernel.fixed_text(kernel.mixture_lower(running)),
               'crossed': kernel.crossing(running)}
    return {'content': content, 'audit': prepared['audit']}


def series_lines(game_id: str, draws, cohort_of, outcome_of, workers, phase: str, timing: dict | None = None) -> tuple:
    """The lines of one series in draw order, the factor tables made by the workers (the design's 3.2 and 3.3).

    draws: the series' draws, in order.  cohort_of, outcome_of: a draw's cohort, and its seven main numbers drawn.
    workers: the job's Workers, or None (one worker: everything here, in this process).  phase: for progress lines.
    timing: None, or a dict from new_timing to which each draw's factor-table time is added (said by the job).
    Returns (lines, kept): kept is None, or the exception that preparing a draw raised; no draw after it was
    prepared, every draw before it was finished in order (a kernel refusal at an earlier draw is raised first, as in
    a one-process job), and answers already asked for later draws are dropped.
    """
    workers = workers if workers is not None else Workers(1)
    prepared, kept = deque(), [None]

    def tasks():
        for draw in draws:
            try:
                line = prepare_line(game_id, draw, cohort_of(draw), outcome_of(draw))
            except Exception as fault:
                kept[0] = fault
                return
            prepared.append(line)
            yield Task(*FACTORS_TASK, (draw, line['weights'], line['x']), f'OV-1 draw {draw}')
    lines, running = [], [0] * len(kernel.LAMBDAS)
    stream = workers.run(tasks(), phase)
    try:
        for _, reply in stream:
            if not reply.ok:
                raise PoolFatal(f'{game_id}: an OV-1 factor table could not be made by a worker ({reply.error_type}: '
                                f'{reply.error_text}).')
            due = prepared[0]
            try:
                checked = factors_reply(reply.value, due['draw'], due['weights'])
            except kernel.Refuse:
                if timing is not None:              # the refused table's time, counted apart
                    timing['refused_seconds'] += reply.value['seconds']
                raise
            line = finish_line(prepared.popleft(), checked, running)
            if timing is not None:
                timing['draws'] += 1
                timing['seconds'] += checked['seconds']
                if checked['seconds'] > timing['longest'] or timing['longest_draw'] is None:
                    timing['longest'], timing['longest_draw'] = checked['seconds'], checked['draw']
            running = running_logs_of(line['content'])
            lines.append(line)
    finally:
        stream.close()
    return lines, kept[0]


def running_logs_of(content: dict | None) -> list:
    """The six running sums a line's content holds, as whole numbers; all 0 for None (before the first line)."""
    if content is None:
        return [0] * len(kernel.LAMBDAS)
    return [int(value) for value in content['running_logs']]


def exploratory_series(game_id: str, states, outcomes: dict, through: int, workers=None, timing=None) -> list:
    """The exploratory score, draw by draw: the same calculation over every draw that has any scored pair.

    states: the game's VariantStates.  outcomes: {draw: the seven main numbers drawn}.  through: the last draw
    to include.  workers: the job's Workers, or None (everything in this process).  timing: as series_lines.
    Returns the list of draw_line results, in draw order, for every draw up to `through` at which at least one
    variant that is not held has a scored forecast. It is a print-out: nothing is stored, and no error bound
    applies to it. A draw that cannot be prepared raises, after the draws before it, as in a one-process job.
    """
    scored_draws = sorted({draw for state in states if not state.held for draw in state.score_contents
                           if draw <= through})
    series, kept = series_lines(game_id, scored_draws, lambda draw: exploratory_cohort(states, draw),
                                lambda draw: outcomes[draw], workers, f'{game_id} OV-1 exploratory', timing)
    if kept is not None:
        raise kept
    return series


def prevailing_series(game_id: str, states, outcome_of, through: int, workers=None, timing=None) -> tuple:
    """The second series, draw by draw: each method counting from the draw after its establishment draw up to,
    and not including, its retirement draw.

    states: the game's VariantStates.  outcome_of: gives the seven main numbers drawn at a draw.
    through: the last draw to include.  workers: the job's Workers, or None (everything in this process).
    timing: as series_lines.
    Returns (series, blocked): the list of draw_line results for each draw from the series' start, in order;
    and None, or the one line saying at which draw it had to stop and why (see Blocked).
    """
    start = prevailing_start(states)
    if start is None:
        return [], None
    series, kept = series_lines(
        game_id, range(start, through + 1),
        lambda draw: [state for state in prevailing_cohort(states, draw) if state.first_target <= draw],
        outcome_of, workers, f'{game_id} OV-1 prevailing', timing)
    if isinstance(kept, Blocked):
        return series, str(kept)
    if kept is not None:
        raise kept
    return series, None


def prevailing_status_line(records) -> str:
    """One line saying where the prevailing OV-1 stands, for example 'prevailing OV-1: lines for draws 1592 to
    1600; score (numerical lower bound) 0; reference line 40: not reached'. records: the game's GameRecords (its
    states, its second series' lines and why that series stopped, if it did). The research job ends with this
    line and the prevailing print-out shows it, so it lives here, beside the series it describes."""
    eligible = [s.status.eligible_from for s in records.states if s.status.eligible_from is not None]
    if not eligible:
        return NOT_STARTED_TEXT
    if not records.ledger_lines:
        text = f'prevailing OV-1: starts at draw {min(eligible)}; no line yet'
    else:
        last = records.ledger_lines[-1]['content']
        text = (f'prevailing OV-1: lines for draws {records.ledger_lines[0]["content"]["draw"]} to {last["draw"]}; '
                f'score (numerical lower bound) {last["score_lower_bound"]}; reference line {kernel.BAR}: '
                + ('reached' if any(line['content']['crossed'] for line in records.ledger_lines) else 'not reached'))
    return text + (f'; BLOCKED: {records.blocked}' if records.blocked else '')
