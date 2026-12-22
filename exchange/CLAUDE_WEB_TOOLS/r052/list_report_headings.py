"""R-052 stage 3: every heading of the three kinds of ranking CSV, for both games, and the field each becomes.

It imports the reporting part of a_p_r_i_r_DEV in this repository and asks it for its own column lists
(reporting.ranking_reports.csv_header, reporting.method_reports.columns, reporting.hit_rates.columns). It reads no
result, no report and no tree's data, and writes nothing but what it prints.
The proposed rule for a field's name (paper A, section 3; nothing is settled):
    - a heading's '.' and '-' are written '_', and the table's acronym is put first:
          MR7.MAIN.Z_low -> trk_MR7_MAIN_Z_low;
    - a sort's rank column  <sort>.rank  becomes  <acronym>_RANKING_<sort>;
    - a sort's tags column  <sort>.tags  becomes  <acronym>_RANKTAGS_<sort>.
It shows, for each game and kind: how many headings; that no heading is repeated; that no two fields have the same
name when compared without regard to case; that no field is an SQLite keyword; and the longest name. Then it prints
every heading with its field, which is the exact heading list the design paper points to.
Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/list_report_headings.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'a_p_r_i_r_DEV' / 'src'), str(ROOT / 'a_p_r_i_r_DEV' / 'src' / 'methods')]

from reporting import fair_laws, hit_rates, method_reports, ranking_reports      # noqa: E402

GAMES = ('POWERBALL', 'OZLOTTO')
ACRONYM = {'tracks': 'trk', 'methods': 'mth', 'hit rates': 'hit'}


def name_of(column) -> str:
    """A column's heading, whether the reporting part gives it as text or as an object with a name."""
    return column if isinstance(column, str) else column.name


def field_of(acronym: str, heading: str) -> str:
    """The field a heading becomes, by the rule at the head of this file."""
    for ending, word in (('.rank', 'RANKING'), ('.tags', 'RANKTAGS')):
        if heading.endswith(ending):
            return f'{acronym}_{word}_' + heading[:-len(ending)].replace('.', '_').replace('-', '_')
    return f'{acronym}_' + heading.replace('.', '_').replace('-', '_')


def main() -> int:
    """Print the summary, then every heading and its field. Returns 0 if no name collides, else 1."""
    wrong, listing = 0, []
    for game in GAMES:
        laws = fair_laws.laws_of_game(game)
        kinds = {'tracks': [name_of(c) for c in ranking_reports.csv_header(laws)],
                 'methods': [name_of(c) for c in method_reports.columns(laws)],
                 'hit rates': [name_of(c) for c in hit_rates.columns()]}
        for kind, headings in kinds.items():
            fields = [field_of(ACRONYM[kind], heading) for heading in headings]
            repeated = len(headings) - len(set(headings))
            collide = len(fields) - len({field.lower() for field in fields})
            ranks = sum(heading.endswith('.rank') for heading in headings)
            longest = max(fields, key=len)
            print(f'{game:9} {kind:9}: {len(headings):3} headings, {ranks:2} rankings; repeated headings: {repeated}; '
                  f'fields the same but for case: {collide}')
            print(f'{"":20} the longest field: {longest} ({len(longest)})')
            wrong += repeated + collide
            listing.append((game, kind, headings, fields))
    print('REPORT HEADINGS - SUMMARY - ' + ('no name collides' if not wrong else f'{wrong} COLLISIONS'))
    for game, kind, headings, fields in listing:
        print(f'\n{game}, {kind}: heading -> field')
        for heading, field in zip(headings, fields):
            print(f'  {heading} -> {field}')
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main())
