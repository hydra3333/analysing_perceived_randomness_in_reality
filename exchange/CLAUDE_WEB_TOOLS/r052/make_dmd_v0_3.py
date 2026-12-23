"""R-052 stage 3: write the data model's diagrams and keys (R-052-DMD) from the sketch v0.3, so they cannot differ.

What this file is for
    It reads the sketch v0.3 back from SQLite and prints, as Markdown: a Crow's Foot diagram (Mermaid) for each
    group of tables, with every table and every key field in order; every enforced reference with both ends
    field by field, the minimum and maximum at each end as SQL enforces them (a table held to one row has one
    child at most), whether it is identifying, and apart from that the cardinality the loader is to check; every
    unique key; the joins that are real and not enforced; and all seventeen supplied views with their logical
    keys, what each reads and how its rows are made. The structure is SQLite's; the words are the two small
    tables below and the reader's view contracts. Nothing here is rendered: GitHub draws the Mermaid.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, section 4.1; R-052-DMD.
Which of the project's own modules it uses
    sketch_reader_v0_3 (beside this file).
What uses it
    Nothing: its printed output is exchange/Claude_R052_Stage_3_DMD_v0_3_20261223.md.
    Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/make_dmd_v0_3.py > <that file>
"""
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sketch_reader_v0_3 as reader      # noqa: E402

# What the LOADER checks of a reference, beyond what SQL enforces: (parent, child) -> words.
LOADER_CHECKS = {
    ('draw', 'drawn_number'): 'every number of each role for a draw through N; none at N + 1',
    ('draw', 'report_endpoint'): 'exactly one, for every draw of the database',
    ('supplied_object', 'dictionary'): 'every field of every supplied table and view, and no other',
    ('variant', 'variant_game'): 'one for each game the declaration supports; this game among them',
    ('draw', 'forecast'): 'none before any variant is due',
    ('variant', 'forecast'): 'exactly one for every draw from its first target through N + 1; none before',
    ('forecast', 'forecast_number'): 'every number of every barrel under a FORECAST; none under a NO_FORECAST',
    ('forecast_number', 'ticket_number'): 'a number is in the TOP ticket, in the WORST ticket, or in neither',
    ('forecast', 'scoring'): 'exactly one for a FORECAST through N; none for a NO_FORECAST; none at N + 1',
    ('scoring', 'ticket_result'): 'exactly two: TOP and WORST',
    ('scoring', 'method_draw_figure'): 'exactly one for each barrel of the game',
    ('report_endpoint', 'report_coverage'): 'exactly three: one for each kind of CSV',
    ('track_ranking', 'track_result'): 'two for each INCLUDED variant due by that draw; none if all were omitted',
    ('method_ranking', 'method_result'): 'one for each included variant due by that draw; none if all were omitted',
    ('event', 'hit_rate'): 'every event of the game for each track in a loaded hit-rate CSV',
    ('ov1_series', 'ov1_lambda'): 'exactly six',
    ('ov1_series', 'ov1_line'): 'every line of the file; none where the file is a header alone',
    ('ov1_line', 'ov1_log'): 'exactly six, on a line whose factor is one as on any other',
    ('ov1_lambda', 'ov1_log'): 'one for each line of the series',
    ('ov1_line', 'ov1_weight'): 'exactly one for each number of the main barrel',
    ('ov1_line', 'ov1_member'): 'the cohort as stored',
    ('ov1_line', 'ov1_computed_in'): 'the audit\'s roles as stored'}
# Joins that are real and not enforced: (from, to, on, why not enforced).
LOGICAL_JOINS = [
    ('forecast, scoring', 'results_version', 'the results version and its SHA-256, together',
     'a repaired ledger can lack an old version; the gap is shown (v_results_version_unmatched), never invented'),
    ('ov1_member', 'variant', 'ovm_variant_identity = var_identity',
     'an old cohort can name a variant since retired, which has no row here (the owner\'s express exception)'),
    ('ticket_result', 'track_result', 'draw, variant and type',
     'a draw\'s own result beside the report through that draw: related, neither the other\'s parent'),
    ('ticket_result', 'division', 'tkr_division = dvn_number', '0 means scored and no prize, and is no division'),
    ('track_result, method_result', 'measure, sort', 'by the field\'s name; the tall views make it a value',
     'the measure is in the field\'s name'),
    ('hit_rate', 'report_coverage', 'hit_drw_number = rcv_drw_number, with rcv_kind HIT_RATES',
     'the kind is a constant of the table, not a field of it'),
    ('variant_game', 'game', 'vgm_game = gam_id', 'the other game has no row in this game\'s database'),
    ('build', 'results_version', 'bld_rsv_version = rsv_version', 'checked by the loader at acceptance'),
    ('report_inventory', 'draw', 'rin_reported_to_drw_number = drw_number',
     'an inventory can name a draw this database does not hold; it is stored as found'),
    ('v_track_measure, v_method_measure', 'measure', 'the view\'s mea_id = mea_id', 'a view has no enforced key'),
    ('v_track_rank, v_method_rank', 'sort', 'the view\'s srt_id = srt_id', 'a view has no enforced key')]
def fill(words: str, indent: str = '') -> str:
    """Words wrapped to the records' 120 characters, each line after the first indented."""
    return textwrap.fill(words, 118, subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)


def marks_of(thing, references) -> dict:
    """{field: 'PK', 'FK', 'UK' or a combination} for a table's key fields, in the table's own field order."""
    primary = thing.unique_keys[0] if thing.unique_keys else []
    other = {name for key in thing.unique_keys[1:] for name in key}
    foreign = {name for reference in references if reference.child == thing.name for name in reference.child_fields}
    marks = {}
    for name, *_ in thing.fields:
        mark = [word for word, held in (('PK', name in primary), ('FK', name in foreign), ('UK', name in other))
                if held]
        if mark:
            marks[name] = ', '.join(mark)
    return marks


def main() -> int:
    """Print the document. Returns 0."""
    database = reader.open_sketch()
    things, references = reader.read_sketch(database)
    tables = [thing for thing in things if thing.kind == 'table']
    by_name = {thing.name: thing for thing in things}
    print('# R-052 stage 3: the data model\'s diagrams and keys (R-052-DMD), v0.3\n')
    print(fill('Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_dmd_v0_3.py` from `model_sketch_v0_3.sql` and '
               'Powerball\'s own file: the tables, keys and references are read back from SQLite, so nothing here '
               'can differ from the SQL. Read with paper A v0.4, section 4. **Nothing was rendered:** GitHub draws '
               'the Mermaid text when this file is opened there, and whether each diagram is legible is for the '
               'owner\'s eye and the reviewer\'s.'))
    print('\n## 1. How to read it\n')
    for line in (
            '`||` exactly one; `|o` none or one; `o{` none or many; `o|` none or one. The parent is on the left.',
            'A solid line: every joining field is part of the child\'s primary key (identifying). A dashed line: not.',
            'A line\'s label is the reference\'s number. Section 3 gives both ends of each, field by field, in order.',
            'The diagrams show what SQL ENFORCES. What the LOADER checks beyond that (exactly two, exactly six) is '
            'given apart, in section 3, and is not drawn.',
            'PK, FK and UK mark the fields of the primary key, of a reference and of another unique key, in the '
            'table\'s own field order. Section 4 lists every unique key with its fields in order.',
            'A table drawn in a group it does not belong to is the parent of a table that does; it is shown bare.',
            'Two tables are held to ONE ROW by a CHECK on their key (`build`, `report_inventory`): as a child, each '
            'gives its parent none or one child, never many.'):
        print(fill('- ' + line, '  '))
    print('\n## 2. The diagrams, one for each group of tables')
    groups = []
    for thing in tables:
        if thing.group not in groups:
            groups.append(thing.group)
    for group in groups:
        members = [thing for thing in tables if thing.group == group]
        print(f'\n### {group}\n\n```mermaid\nerDiagram')
        for reference in references:
            if by_name[reference.child].group != group:
                continue
            left = '||' if reference.parent_required else '|o'
            right = 'o|' if reference.at_most_one_child else 'o{'
            line = '--' if reference.identifying else '..'
            print(f'    {reference.parent} {left}{line}{right} {reference.child} : "R{reference.number:02}"')
        for thing in members:
            print(f'    {thing.name} {{')
            for name, mark in marks_of(thing, references).items():
                kind = next(f[1] for f in thing.fields if f[0] == name)
                print(f'        {kind} {name} {mark}')
            print('    }')
        print('```')
    print('\n## 3. Every enforced reference, both ends, in order\n')
    print(fill('For each: the parent and the child; how many parents a child has and how many children a parent '
               'may have, AS SQL ENFORCES IT; whether it is identifying; each pair of joining fields in sequence, '
               'parent = child; and, where there is one, the cardinality the loader checks.'))
    for reference in references:
        parents = 'exactly one' if reference.parent_required else 'none or one'
        children = 'none or one child' if reference.at_most_one_child else 'none or many children'
        one_row = ' (the child table holds one row at most)' if by_name[reference.child].single_row else ''
        print(f'\n**R{reference.number:02}. `{reference.parent}` to `{reference.child}`.** A child has {parents} '
              f'parent; a parent has')
        print(f'  {children}{one_row}. {"Identifying" if reference.identifying else "Not identifying"}.')
        for parent_field, child_field in zip(reference.parent_fields, reference.child_fields):
            print(f'  - `{parent_field}` = `{child_field}`')
        if (reference.parent, reference.child) in LOADER_CHECKS:
            print(fill(f'  - The loader checks: {LOADER_CHECKS[(reference.parent, reference.child)]}.', '    '))
    print('\n## 4. Every unique key, fields in order\n')
    for thing in tables:
        keys = ['(' + ', '.join(key) + ')' for key in thing.unique_keys]
        print(fill(f'- `{thing.name}`: primary key {keys[0]}' + (
            '; also unique: ' + '; '.join(keys[1:]) if keys[1:] else '') + '.', '  '))
    print('\n## 5. Joins that are real and not enforced\n')
    for source, target, on, why in LOGICAL_JOINS:
        print(fill(f'- `{source}` to `{target}`, on {on}. Not enforced: {why}.', '  '))
    print('\n## 6. The supplied views: what each reads, its logical key, and how its rows are made\n')
    print(fill('All seventeen are written in the sketch and run on planted rows. Each field\'s type, emptiness and '
               'meaning is in the field report. The check holds each key unique on the planted rows, and each list '
               'of sources equal to what the view\'s SQL names.'))
    print('\n```mermaid\nflowchart LR')
    views = [thing for thing in things if thing.kind == 'view']
    for view in views:
        for source in reader.VIEW_CONTRACTS[view.name][1]:
            print(f'    {source} --> {view.name}')
    print('```\n')
    for view in views:
        key, reads, made = reader.VIEW_CONTRACTS[view.name]
        print(fill(f'- `{view.name}` ({view.acronym}): {view.words}. **Logical key:** {", ".join(key)}. **Reads:** '
                   + ', '.join(reads) + f'. **Rows:** {made}.', '  '))
    print('\n' + fill('`v_draw_wide` has the same name and key in both games\' databases and its own fields in '
                      'each: Powerball\'s ends with `vdw_powerball_ball`; Oz Lotto\'s ends with '
                      '`vdw_as_drawn_supp_ball_1` to `3` and has no Powerball field. Where a join can multiply '
                      'counts is said under **Rows**: the tall views multiply the wide rows by the measures or the '
                      'sorts, and `v_track_division_running` multiplies the scored tickets by the divisions.'))
    print('\nEND.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
