"""The track table: every track's figures through a draw, read relative to that draw.

What this file is for
    A track is one readout of one method: its TOP ticket or its WORST ticket. Forty methods give eighty tracks a
    game. For a requested draw T this file gives each track as it stood at T: how many targets were expected of
    it, how many are scored, its hits in each barrel, its prizes by division, and its tags. It counts; it
    computes no chance (reporting/measures.py and reporting/fair_laws.py do that) and it scores nothing: every
    figure is taken from the score lines the engine stored. The game's draw number is the only order: the table
    is built in one pass over the draws, and at each draw a report is wanted for, the figures are taken as they
    stand. Nothing is read from a file here; the game's records are given by the caller.

    The grid tag (RAT-74 A3). A track's expected targets follow from its declaration and the draw numbers alone:
    every draw from the first with at least its declared minimum of earlier draws, to the requested draw. The
    draws before that first target are the genuine, fixed case of too little history: they are not expected
    targets and are not counted. Every expected target without a score is counted, by reason, and sets the tag
    "selection unverified" with the reason and the count: a forecast the method did not make (too little history
    answered inside the declared grid included: nothing in the records shows that such an answer did not depend
    on the outcomes, so it is taken conservatively; the reviewer's S2-C03); a forecast without a score; a target
    the records hold no line for; a target from the track's retirement draw on. The figures are shown either
    way. A retirement from draw R shows, and counts, only in a table through R or a later draw.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A3 (tracks, each
    on its own scored draws; the grid tag; LOW_N; everything read relative to the report's own endpoint) and the
    counted columns of A8.2; the code plan v0.2 section 5; R3 v0.5 17.3.4 and 17.3.7A. The phase 3 amendment,
    RAT-105 (doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md) section 4: for MR8, each track's
    stretches of consecutive scored draw numbers (a draw without a score ends one) and its longest run, within a
    stretch, of draws with at least three main hits.

Which of the project's own modules it uses
    research.game_state        MAIN_BARREL, and the GameRecords the caller gives (read only)
    _common.game_profiles      get_profile: whether the game has a Powerball barrel
    research.forecast_engine   the words FORECAST and INSUFFICIENT_HISTORY of a TARGET line
    evaluation.divisions       DIVISION_COUNT: how many prize divisions the game has; ENTRY_SIZE: the main
                               numbers of a ticket (7), the most main hits a draw can give
    reporting.fair_laws        LONGEST_RUN_HITS: MR8's h, the main hits that make a draw a success

What uses it
    reporting/measures.py (its rows), and the tests. The ranking reports of slice S3 will.
"""
from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass

from _common.game_profiles import get_profile
from evaluation.divisions import DIVISION_COUNT, ENTRY_SIZE
from research.forecast_engine import FORECAST, INSUFFICIENT_HISTORY
from research.game_state import MAIN_BARREL
from reporting.fair_laws import LONGEST_RUN_HITS

# The two readouts of a method, in the order their tracks are listed, and the name a score line gives each.
TOP, WORST = 'TOP', 'WORST'
READOUTS = (TOP, WORST)
SCORE_KEY = {TOP: 'top', WORST: 'worst'}
# The second barrel of Powerball, as the score lines name it. Oz Lotto has none.
POWERBALL_BARREL = 'POWERBALL'
# A track with fewer scored draws than this is tagged LOW_N (MRD-19; R3 17.3.7).
LOW_N_BELOW = 30
# How many of a track's latest scored draws are shown one by one (A8.2, "last ten").
LAST_DRAWS_SHOWN = 10
# The other tags of a row (A3), as a report prints them.
LOW_N_TAG = 'LOW_N'
RETIRED_TAG = 'RETIRED from draw {draw}: {reason}'
# The two values of the grid tag (A3).
GRID_AS_DECLARED, SELECTION_UNVERIFIED = 'grid as declared', 'selection unverified'
# Why an expected target has no score. Each sets the tag "selection unverified".
TOO_LITTLE_HISTORY = 'too little history inside the declared grid'
NO_FORECAST_MADE = 'no forecast ({reason})'
FORECAST_NOT_SCORED = 'forecast not scored'
NO_LINE = 'the records hold no line'
RETIRED = 'retired from draw {draw}'


class TableFault(ValueError):
    """The track table cannot be made as asked, or a stored score is not what a score line holds. The message
    says what was found and what to do."""


@dataclass(frozen=True)
class TrackRow:
    """One track as it stood at one draw.

    identity: the method, for example 'E_009/EXP_DECAY_5_6_V1'.  readout: TOP or WORST.
    endpoint_draw: the draw the row is read at (the report's "through draw").
    first_target_draw: the first draw the method can forecast, from its declared minimum of earlier draws.
    expected_count: its expected targets, first_target_draw to endpoint_draw.
    scored_count: n, the expected targets that have a score.  first_scored_draw, last_scored_draw: or None.
    missing_by_reason: the expected targets without a score, as ((reason, count), ...) in the order of reason;
    these are the reasons of a "selection unverified" tag.
    grid_tag: GRID_AS_DECLARED, or SELECTION_UNVERIFIED if any expected target has no score.
    retired_from_draw, retired_reason: the retirement, only if it is from endpoint_draw or an earlier draw.
    main_hits: the total of main-barrel numbers of this ticket that were drawn, over its scored draws.
    main_hit_counts: how many of its scored draws had 0, 1, ... 7 main hits, for example (40, 120, 90, 30, 8, 1,
    0, 0); they add up to scored_count, and their weighted sum is main_hits (MR16's events, phase 2).
    powerball_hits: how often this ticket's Powerball was drawn; None in a game without one.
    division_wins: how often the ticket would have won each prize division, Division 1 first.
    last_main_hits: the main-barrel hits at its latest scored draws (at most ten), oldest first.
    made_before_count, made_after_count: scored forecasts made before, and after, the result was on file.
    prevailing_from_draw: the first draw at which the method counts in the prevailing OV-1 in this tree, or None.
    stretch_lengths: the lengths, in draw order, of the runs of consecutive draw numbers its scored draws fall in,
    for example (120, 30, 141) for two gaps; they add up to scored_count; () with no scored draw (MR8).
    longest_run: the longest run of consecutive scored draws, within one stretch, at each of which this ticket had
    at least LONGEST_RUN_HITS main hits, for example 4; 0 if none had (MR8).
    longest_run_last_draw: the last draw of the first run of that length, or None if longest_run is 0.
    """
    identity: str
    readout: str
    endpoint_draw: int
    first_target_draw: int
    expected_count: int
    scored_count: int
    first_scored_draw: int | None
    last_scored_draw: int | None
    missing_by_reason: tuple
    grid_tag: str
    retired_from_draw: int | None
    retired_reason: str | None
    main_hits: int
    powerball_hits: int | None
    division_wins: tuple
    last_main_hits: tuple
    made_before_count: int
    made_after_count: int
    prevailing_from_draw: int | None
    main_hit_counts: tuple
    stretch_lengths: tuple
    longest_run: int
    longest_run_last_draw: int | None

    @property
    def longest_run_first_draw(self) -> int | None:
        """The first draw of the first longest run, for example 1203 for a run of 4 ending at 1206; None if none."""
        return None if self.longest_run_last_draw is None else self.longest_run_last_draw - self.longest_run + 1

    @property
    def missing_count(self) -> int:
        """The expected targets that have no score, for example 2."""
        return self.expected_count - self.scored_count

    @property
    def low_n(self) -> bool:
        """True for fewer than 30 scored draws."""
        return self.scored_count < LOW_N_BELOW

    @property
    def prizes(self) -> int:
        """The prizes of any division, for example 9."""
        return sum(self.division_wins)

    @property
    def tags(self) -> tuple:
        """The row's tags as text, for example ('LOW_N', 'selection unverified: no forecast (METHOD_FAILED) x2')
        or ('grid as declared',); a retirement that shows is named with its reason."""
        found = [LOW_N_TAG] if self.low_n else []
        if self.retired_from_draw is not None:
            found.append(RETIRED_TAG.format(draw=self.retired_from_draw, reason=self.retired_reason))
        if self.missing_by_reason:
            found.append(f'{self.grid_tag}: '
                         + '; '.join(f'{reason} x{count}' for reason, count in self.missing_by_reason))
        else:
            found.append(self.grid_tag)
        return tuple(found)


class _Running:
    """The running counts of one method while the table walks the draws: what is shared by its two tracks, and
    for each readout its hits, prizes and latest draws."""

    def __init__(self, division_count: int) -> None:
        """division_count: how many prize divisions the game has."""
        self.expected_count = 0
        self.scored_count = 0
        self.first_scored_draw = None
        self.last_scored_draw = None
        self.missing = Counter()
        self.made_before_count = 0
        self.made_after_count = 0
        self.main_hits = {readout: 0 for readout in READOUTS}
        self.main_hit_counts = {readout: [0] * (ENTRY_SIZE + 1) for readout in READOUTS}
        self.powerball_hits = {readout: 0 for readout in READOUTS}
        self.division_wins = {readout: [0] * division_count for readout in READOUTS}
        self.last_main_hits = {readout: deque(maxlen=LAST_DRAWS_SHOWN) for readout in READOUTS}
        self.stretch_lengths = []
        self.run_now = {readout: 0 for readout in READOUTS}
        self.longest_run = {readout: 0 for readout in READOUTS}
        self.longest_run_last_draw = {readout: None for readout in READOUTS}


class TrackTable:
    """The track table of one game, built draw by draw from the game's records.

    through(T) walks the draws up to T and gives every track's row at T. The draws are walked once, upward:
    ask for the draws a run needs in rising order (or use snapshots, which does). A track is in the table at T
    only if it has a target at or before T.
    """

    def __init__(self, records) -> None:
        """records: the game's GameRecords, as reporting/report_inputs.py or the research job holds them. They
        are read as they stand and never changed."""
        self.records = records
        self.game_id = records.game_id
        self.division_count = DIVISION_COUNT[self.game_id]
        self.has_powerball = any(barrel.barrel_id == POWERBALL_BARREL for barrel in get_profile(self.game_id).barrels)
        self.states = list(records.workable)
        self.running = {state.variant.identity: _Running(self.division_count) for state in self.states}
        self.first_draw = min((state.first_target for state in self.states), default=None)
        self.walked_to = None if self.first_draw is None else self.first_draw - 1

    def scored_draws(self) -> list:
        """Every draw at which some track has a score, rising: the draws a ranking report can run to. For
        example [1147, 1148, ..., 1160]; [] for a game in which nothing is scored yet."""
        return sorted({draw for state in self.states for draw in state.score_contents})

    def _take_in(self, draw: int) -> None:
        """Count one draw for every method that has it as an expected target."""
        for state in self.states:
            if draw < state.first_target:
                continue
            running = self.running[state.variant.identity]
            running.expected_count += 1
            retired_from = state.status.withdrawn_from
            if retired_from is not None and draw >= retired_from:
                running.missing[RETIRED.format(draw=retired_from)] += 1
                continue
            facts, score = state.targets.get(draw), state.score_contents.get(draw)
            if facts is None:
                running.missing[NO_LINE] += 1
            elif facts.status != FORECAST:
                running.missing[TOO_LITTLE_HISTORY if facts.reason == INSUFFICIENT_HISTORY
                                else NO_FORECAST_MADE.format(reason=facts.reason)] += 1
            elif score is None:
                running.missing[FORECAST_NOT_SCORED] += 1
            else:
                self._count_score(state.variant.identity, running, draw, facts, score)

    def _count_score(self, identity: str, running: _Running, draw: int, facts, score: dict) -> None:
        """Add one score line to a method's running counts, for both its tracks.

        score: the score line's content (research/scoring.py): the matches in each barrel and the division, for
        'top' and for 'worst'. Refuses (TableFault) a line whose figures are not what a score line can hold.
        """
        follows = running.last_scored_draw is not None and draw == running.last_scored_draw + 1
        if follows:
            running.stretch_lengths[-1] += 1
        else:
            running.stretch_lengths.append(1)      # the first scored draw, or one after a draw without a score
        running.scored_count += 1
        running.first_scored_draw = draw if running.first_scored_draw is None else running.first_scored_draw
        running.last_scored_draw = draw
        if facts.result_on_file:
            running.made_after_count += 1
        else:
            running.made_before_count += 1
        for readout in READOUTS:
            key = SCORE_KEY[readout]
            main_hits, division = score['matches'][MAIN_BARREL][key], score['divisions'][key]
            powerball_hits = score['matches'][POWERBALL_BARREL][key] if self.has_powerball else 0
            if (type(main_hits) is not int or type(division) is not int or type(powerball_hits) is not int
                    or not 0 <= division <= self.division_count or powerball_hits not in (0, 1)
                    or not 0 <= main_hits <= ENTRY_SIZE):
                raise TableFault(f'{self.game_id}: {identity}: the {readout} score for draw {draw} holds main hits '
                                 f'{main_hits!r}, Powerball hits {powerball_hits!r} and division {division!r}, '
                                 f'which a score line cannot hold. Run Run_Research.bat; if it recurs, report it.')
            running.main_hits[readout] += main_hits
            running.main_hit_counts[readout][main_hits] += 1
            running.powerball_hits[readout] += powerball_hits
            running.last_main_hits[readout].append(main_hits)
            success = main_hits >= LONGEST_RUN_HITS
            running.run_now[readout] = (running.run_now[readout] + 1 if follows else 1) if success else 0
            if running.run_now[readout] > running.longest_run[readout]:
                running.longest_run[readout] = running.run_now[readout]
                running.longest_run_last_draw[readout] = draw
            if division:
                running.division_wins[readout][division - 1] += 1

    def through(self, draw: int) -> list:
        """Every track's row as it stood at a draw, in method order, TOP before WORST.

        draw: the requested draw, from the first target of any method to the last draw on file.
        Returns a list of TrackRow, for example 160 rows for 80 methods; a method whose first target is after
        the draw has no row. Refuses (TableFault) a draw that is not a whole number in that range, or one below
        a draw already asked for (the draws are walked once, upward).
        """
        last_on_file = self.records.results.last_draw
        if type(draw) is not int or self.first_draw is None or not self.first_draw <= draw <= last_on_file:
            raise TableFault(f'{self.game_id}: no track table can be read at draw {draw!r}: the draws run from '
                             f'{self.first_draw} to {last_on_file}.')
        if draw < self.walked_to:
            raise TableFault(f'{self.game_id}: the track table was already read at draw {self.walked_to}; draw '
                             f'{draw} is before it. Ask for the draws in rising order, or make a new table.')
        while self.walked_to < draw:
            self.walked_to += 1
            self._take_in(self.walked_to)
        rows = []
        for state in self.states:
            if state.first_target <= draw:
                rows.extend(self._rows_of(state, draw))
        return rows

    def _rows_of(self, state, draw: int) -> list:
        """The TOP row and the WORST row of one method at a draw, from its running counts."""
        running = self.running[state.variant.identity]
        missing = tuple(sorted(running.missing.items()))
        retired_from = state.status.withdrawn_from
        shows_retired = retired_from is not None and retired_from <= draw
        return [TrackRow(
            identity=state.variant.identity, readout=readout, endpoint_draw=draw,
            first_target_draw=state.first_target, expected_count=running.expected_count,
            scored_count=running.scored_count, first_scored_draw=running.first_scored_draw,
            last_scored_draw=running.last_scored_draw, missing_by_reason=missing,
            grid_tag=SELECTION_UNVERIFIED if missing else GRID_AS_DECLARED,
            retired_from_draw=retired_from if shows_retired else None,
            retired_reason=state.status.withdrawn_reason if shows_retired else None,
            main_hits=running.main_hits[readout],
            powerball_hits=running.powerball_hits[readout] if self.has_powerball else None,
            division_wins=tuple(running.division_wins[readout]),
            last_main_hits=tuple(running.last_main_hits[readout]),
            made_before_count=running.made_before_count, made_after_count=running.made_after_count,
            prevailing_from_draw=state.status.eligible_from,
            main_hit_counts=tuple(running.main_hit_counts[readout]),
            stretch_lengths=tuple(running.stretch_lengths), longest_run=running.longest_run[readout],
            longest_run_last_draw=running.longest_run_last_draw[readout]) for readout in READOUTS]

    def snapshots(self, draws):
        """The table at each of several draws, walking the draws once: yields (draw, rows) in rising order of
        draw, for example (1159, [TrackRow, ...]) then (1160, [...]). A draw given twice is yielded once."""
        for draw in sorted(set(draws)):
            yield draw, self.through(draw)
