"""DEV's tool for the parts of a game's database definition that are made from the reporting part's own columns.

What this file is for
    Each game's results database (R-052) is made from one plain SQL file, DB/system/definition_<GAME>.sql, which
    stays the authority and is written by hand, but for six parts of it that no hand should type: the two wide
    tables (track_result and method_result, one field for each column of the track CSV and of the method CSV)
    and the four tall views over them (v_track_measure, v_track_rank, v_method_measure, v_method_rank). This
    tool makes those six parts from the reporting part's own column definitions, and the entries of the same
    fields in the dictionary's source, DB/system/dictionary_<GAME>.txt, from the patterns that source holds. Each
    made part lies in its file between a line "GENERATED: BEGIN <name>" and a line "GENERATED: END <name>".
    CHECK compares the committed files with what the reporting part gives now and changes nothing; WRITE puts
    the made parts in their places. A test of the suite makes the same comparison, so that a new report column
    cannot slip past: the committed definition and the reports then differ until a new version is made.

When a report column is added, removed or renamed (a new version of the definition)
    Copy the game's definition, check and dictionary files into DB/system/archive with the game and their
    version in their names (definition_POWERBALL_v0004.sql); move the version on in each current file's header
    and in the definition's PRAGMA user_version; run WRITE; commit the archive and the new version together.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), sections 4.6 (the two wide
    tables), 5.4 (the dictionary's one source) and 6 (the tall views); the delivery paper's section 10.1 (the
    project's SQL, its versions and their archive).

Which of the project's own modules it uses
    db_report_fields (DB/system/)   what becomes of each column of the three ranking CSVs, and the field it gets
    db_dictionary (DB/system/)      the reader of the dictionary's source, and the form of an entry's lines
    reporting.fair_laws             laws_of_game: the game whose columns are asked for
    research.windows_text           text_of and text_bytes: project text read strictly and written CRLF, UTF-8

What uses it
    tests/test_research_db_definitions.py, and the Claude web chat or the owner in DEV:
        .venv\\Scripts\\python.exe -I -B infrastructure\\deploy\\db_definitions.py CHECK
        .venv\\Scripts\\python.exe -I -B infrastructure\\deploy\\db_definitions.py WRITE
    It reads and writes only the four files named above, in the tree it lies in. It is not part of a release.
"""
from __future__ import annotations

import sys
from pathlib import Path

TREE_ROOT = Path(__file__).resolve().parents[2]
for _folder in (TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT, TREE_ROOT / 'DB' / 'system'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import db_dictionary                                                          # noqa: E402  (after the path lines)
import db_report_fields as fields                                             # noqa: E402
from reporting import fair_laws                                               # noqa: E402
from research import windows_text                                             # noqa: E402

# Where the definitions and the dictionary sources lie, from the tree's root.
SYSTEM_FOLDER = ('DB', 'system')
DEFINITION_NAME = 'definition_{game}.sql'
DICTIONARY_NAME = 'dictionary_{game}.txt'
# The two words of the command.
CHECK, WRITE = 'CHECK', 'WRITE'
# The lines that begin and end a made part, after the file's own comment mark ('--' in SQL, '#' in a dictionary).
BEGIN_WORDS, END_WORDS = 'GENERATED: BEGIN ', 'GENERATED: END '
# The BEGIN lines and the opening remarks of the four files still say "deploy/db_definitions.py", where this tool lay
# before RAT-202. They are put right at the next change that gives a definition a new version, never for their own
# sake: a definition's bytes are part of what a database is.
SQL_MARK, DICTIONARY_MARK = '--', '#'
# The widest a line of the made parts may be (the coding practices' 120), and the column at which a field's
# comment begins where it fits on the field's own line.
WIDTH = 120
COMMENT_COLUMN = 78
# The made parts of a definition, in the file's order: the two wide tables, then the four tall views.
TRACK_TABLE, METHOD_TABLE = 'track_result', 'method_result'
TRACK_MEASURE_VIEW, TRACK_RANK_VIEW = 'v_track_measure', 'v_track_rank'
METHOD_MEASURE_VIEW, METHOD_RANK_VIEW = 'v_method_measure', 'v_method_rank'
DEFINITION_PARTS = (TRACK_TABLE, METHOD_TABLE, TRACK_MEASURE_VIEW, TRACK_RANK_VIEW, METHOD_MEASURE_VIEW,
                    METHOD_RANK_VIEW)
# The made parts of a dictionary source: the entries of the two wide tables' fields that have none by hand.
DICTIONARY_PARTS = {TRACK_TABLE: fields.TRACKS, METHOD_TABLE: fields.METHODS}
# What one row of each wide table is, after its three letters, as the definition's own comment says it.
TABLE_WORDS = {fields.TRACKS: 'a track (its TOP or WORST tickets) reported as at a draw; WIDE',
               fields.METHODS: 'a whole variant (ranking, TOP, WORST) reported as at a draw; WIDE'}
# The fields of each wide table's key, with the rest of each one's line in the definition, and the table the
# first of them refers to (a row can exist only for a draw whose CSV was loaded).
KEY_LINES = {
    fields.TRACKS: (('trk_drw_number', 'INTEGER NOT NULL REFERENCES track_ranking (trr_drw_number)'),
                    ('trk_var_identity', 'TEXT    NOT NULL REFERENCES variant (var_identity)'),
                    ('trk_type', 'TEXT    NOT NULL CHECK (trk_type IN (\'TOP\', \'WORST\'))')),
    fields.METHODS: (('mth_drw_number', 'INTEGER NOT NULL REFERENCES method_ranking (mtr_drw_number)'),
                     ('mth_var_identity', 'TEXT    NOT NULL REFERENCES variant (var_identity)'))}
# Each tall view: its three letters, what one row is, the wide table it reads, and the name of the field that
# holds the measure or the sort as a value.
VIEW_WORDS = {
    TRACK_MEASURE_VIEW: ('vtm', 'a track (TOPs or WORSTs), a draw and a measure: tall values', fields.TRACKS,
                         'mea_id'),
    TRACK_RANK_VIEW: ('vtk', 'a track (TOPs, WORSTs), a draw and a SORT: reported rank and tags', fields.TRACKS,
                      'srt_id'),
    METHOD_MEASURE_VIEW: ('vmm', 'a whole method (TOP and WORST), a draw and a measure: tall values',
                          fields.METHODS, 'mea_id'),
    METHOD_RANK_VIEW: ('vmk', 'one variant as a whole, a draw, a SORT: its reported rank and tags', fields.METHODS,
                       'srt_id')}
# What stands in a pattern for the measure or the sort an entry is made for.
MEASURE_PLACE, SORT_PLACE = '<measure>', '<sort>'


class DefinitionRefused(ValueError):
    """A definition or a dictionary source that this tool cannot work on, with what is wrong and what to do."""


def _field_lines(item, source_name: str) -> list:
    """The line of one ROW field in a wide table, with the CSV heading it holds as a comment: on the same line
    where that fits in WIDTH, otherwise on a line of its own above it. item: a db_report_fields.Heading.
    For example ['    trk_scored                    INTEGER NOT NULL,       -- TRK: scored']."""
    declaration = f'    {item.field:<29} {item.sql_type:<7}'
    if item.never_empty:
        declaration += ' NOT NULL'
    if item.check:
        declaration += f' CHECK ({item.field} {item.check})'
    declaration = declaration.rstrip() + ','
    comment = f'-- {source_name}: {item.heading}'
    one_line = f'{declaration:<{COMMENT_COLUMN - 1}} {comment}'
    return [one_line] if len(one_line) <= WIDTH else ['    ' + comment, declaration]


def wide_table_sql(kind: str, laws) -> str:
    """The CREATE TABLE statement of a game's wide table, made from the reporting part's own columns: its key,
    then one field for each ROW heading in the CSV's order, each with its type, NOT NULL where the reporting part
    never writes "-", and its rule. kind: db_report_fields.TRACKS or METHODS.  laws: the game's fair laws.
    Returns the statement as lines joined by line feeds, ending ') STRICT, WITHOUT ROWID;'."""
    table, acronym = fields.ROW_TABLE[kind]
    lines = [f'{f"CREATE TABLE {table} (":<46}-- {acronym}: {TABLE_WORDS[kind]}']
    lines += [f'    {name:<29} {rest},' for name, rest in KEY_LINES[kind]]
    for item in fields.row_fields(kind, fields.report_columns(laws, kind)):
        lines += _field_lines(item, fields.SOURCE_NAME[kind])
    lines += [f'    PRIMARY KEY ({", ".join(name for name, _ in KEY_LINES[kind])})', ') STRICT, WITHOUT ROWID;']
    return '\n'.join(lines)


def _select_lines(expressions: list, table: str) -> list:
    """One SELECT of a tall view as lines no wider than WIDTH: the expressions, a comma after each but the last,
    then 'FROM <table>'. For example ['SELECT trk_drw_number, trk_var_identity,', '       trk_type',
    'FROM track_result']."""
    lines, current = [], 'SELECT'
    for place, expression in enumerate(expressions):
        piece = expression + (',' if place < len(expressions) - 1 else '')
        if current != 'SELECT' and len(current) + 1 + len(piece) > WIDTH:
            lines.append(current)
            current = '      '
        current += ' ' + piece
    return lines + [current, f'FROM {table}']


def tall_view_sql(view: str, laws) -> str:
    """The CREATE VIEW statement of one of the four tall views of a game: one SELECT of the wide table for each
    measure (its parts) or each sort (its rank and its tags), joined by UNION ALL; the first SELECT names the
    view's fields. view: one of the four names of VIEW_WORDS.  laws: the game's fair laws.
    Returns the statement as lines joined by line feeds, ending ';'. Refuses (DefinitionRefused) a game with no
    measure or sort for the view: a view of no SELECT would be no SQL."""
    acronym, words, kind, name_field = VIEW_WORDS[view]
    table, table_acronym = fields.ROW_TABLE[kind]
    keys = [name for name, _ in KEY_LINES[kind]]
    if view in (TRACK_MEASURE_VIEW, METHOD_MEASURE_VIEW):
        parts = fields.track_parts() if kind == fields.TRACKS else fields.method_parts()
        names = fields.track_measures(laws) if kind == fields.TRACKS else fields.method_measures(laws)
    else:
        parts = ['rank', 'tags']
        names = fields.track_sorts(laws) if kind == fields.TRACKS else fields.method_sorts(laws)
    if not names:
        raise DefinitionRefused(f'{laws.game_id}: the reporting part gives {view} nothing to hold. The reporting '
                                f'part and this tool no longer fit; report it.')
    lines = [f'{f"CREATE VIEW {view} AS":<46}-- {acronym}: {words}']
    for place, name in enumerate(names):
        wide = [fields.field_of(table_acronym, f'{name}.{part}') for part in parts]
        if place == 0:
            expressions = [f'{key} AS {acronym}{key[len(table_acronym):]}' for key in keys]
            expressions += [f"'{name}' AS {acronym}_{name_field}"]
            expressions += [f'{field} AS {acronym}_{part}' for field, part in zip(wide, parts)]
        else:
            expressions = keys + [f"'{name}'"] + wide
            lines.append('UNION ALL')
        lines += _select_lines(expressions, table)
    lines[-1] += ';'
    return '\n'.join(lines)


def definition_parts(game: str) -> dict:
    """The six made parts of a game's definition, from the reporting part as it is now: {name: text}, in
    DEFINITION_PARTS' order. For example {'track_result': 'CREATE TABLE track_result ( ...', ...}."""
    laws = fair_laws.laws_of_game(game)
    return {TRACK_TABLE: wide_table_sql(fields.TRACKS, laws), METHOD_TABLE: wide_table_sql(fields.METHODS, laws),
            **{view: tall_view_sql(view, laws) for view in VIEW_WORDS}}


def _pattern_and_name(kind: str, column, measures: list) -> tuple:
    """Which pattern of the dictionary's source makes a column's entry, and the name that takes the pattern's
    place: ('trk.rank', '<sort>', 'MR7.MAIN.Z') for a sort's rank or ('trk.tags', ...) for its tags, and
    ('trk.observed', '<measure>', 'MR7.MAIN') for a part of one of the measures given. ('', '', '') for any
    other column: it has no pattern, and its entry is written by hand."""
    acronym = fields.ROW_TABLE[kind][1]
    for ending in (fields.RANK_ENDING, fields.TAGS_ENDING):
        if column.name.endswith(ending):
            return f'{acronym}{ending}', SORT_PLACE, column.name[:-len(ending)]
    if column.group in measures and column.name.startswith(column.group + '.'):
        return f'{acronym}.{column.name[len(column.group) + 1:]}', MEASURE_PLACE, column.group
    return '', '', ''


def dictionary_part(kind: str, laws, dictionary) -> str:
    """The made entries of one wide table's fields: one for each ROW field that has no entry by hand, from the
    pattern that serves it, in the CSV's order. kind: TRACKS or METHODS.  laws: the game's fair laws.
    dictionary: the game's dictionary source as read, WITHOUT its made parts (see hand_text).
    Returns the entries as lines joined by line feeds. Refuses (DefinitionRefused) a field that has neither an
    entry by hand nor a pattern."""
    columns = fields.report_columns(laws, kind)
    measures = fields.track_measures(laws) if kind == fields.TRACKS else fields.method_measures(laws)
    lines = []
    for column, item in zip(columns, fields.headings_of(kind, columns)):
        if item.disposition != fields.ROW or item.field in dictionary.entries:
            continue
        key, place, name = _pattern_and_name(kind, column, measures)
        if key not in dictionary.patterns:
            raise DefinitionRefused(f'The dictionary source of {laws.game_id} says nothing of the field '
                                    f'{item.field} (the column "{column.name}"): it has no entry of its own'
                                    + (f' and no pattern "% {key}"' if key else '') + '. Write its entry in the '
                                    'source, saying what the field means, and run this again.')
        pattern = dictionary.patterns[key]
        entry = db_dictionary.Entry(pattern.origin, pattern.source.replace(place, name),
                                    pattern.meaning.replace(place, name), pattern.unit, pattern.null_means,
                                    pattern.view_type)
        lines += db_dictionary.entry_lines(item.field, entry, WIDTH)
    return '\n'.join(lines)


def parts_in(text: str, mark: str) -> dict:
    """The made parts a file holds, by the lines that begin and end each: {name: the text between them}.

    text: the file's text with line feeds.  mark: SQL_MARK or DICTIONARY_MARK, the file's comment mark.
    Refuses (DefinitionRefused) a part that begins twice, never ends, or ends without having begun."""
    found, name, held = {}, None, []
    for line in text.split('\n'):
        if line.startswith(f'{mark} {BEGIN_WORDS}'):
            new = line[len(f'{mark} {BEGIN_WORDS}'):].split(' ')[0]
            if name is not None or new in found:
                raise DefinitionRefused(f'The made part "{new}" begins twice, or begins inside another. Put the '
                                        f'BEGIN and END lines right by hand.')
            name, held = new, []
        elif line.startswith(f'{mark} {END_WORDS}'):
            if name != line[len(f'{mark} {END_WORDS}'):].split(' ')[0]:
                raise DefinitionRefused(f'The line "{line}" ends a made part that had not begun. Put the BEGIN and '
                                        f'END lines right by hand.')
            found[name], name = '\n'.join(held), None
        elif name is not None:
            held.append(line)
    if name is not None:
        raise DefinitionRefused(f'The made part "{name}" begins and never ends. Put its END line back by hand.')
    return found


def with_parts(text: str, mark: str, parts: dict) -> str:
    """A file's text with each made part replaced by the text given for it; every other line as it was.

    text: the file's text with line feeds.  mark: its comment mark.  parts: {name: new text}.
    Refuses (DefinitionRefused) if the file has no BEGIN and END lines for one of the parts."""
    absent = sorted(set(parts) - set(parts_in(text, mark)))
    if absent:
        raise DefinitionRefused(f'The file has no "{mark} {BEGIN_WORDS}" and END lines for {", ".join(absent)}. Put '
                                f'them where the part belongs and run this again.')
    lines, name = [], None
    for line in text.split('\n'):
        if line.startswith(f'{mark} {BEGIN_WORDS}'):
            name = line[len(f'{mark} {BEGIN_WORDS}'):].split(' ')[0]
            lines.append(line)
            if name in parts:
                lines += parts[name].split('\n') if parts[name] else []
        elif line.startswith(f'{mark} {END_WORDS}'):
            name = None
            lines.append(line)
        elif name is None or name not in parts:
            lines.append(line)
    return '\n'.join(lines)


def hand_text(text: str) -> str:
    """A dictionary source without the text of its made parts (the BEGIN and END lines stay): what was written
    by hand, which says which fields need a made entry."""
    return with_parts(text, DICTIONARY_MARK, {name: '' for name in parts_in(text, DICTIONARY_MARK)})


def dictionary_parts(game: str, text: str) -> dict:
    """The made parts of a game's dictionary source, from the reporting part as it is now and the patterns and
    hand-written entries the source itself holds: {'track_result': entries, 'method_result': entries}."""
    laws = fair_laws.laws_of_game(game)
    dictionary = db_dictionary.read_dictionary(hand_text(text))
    return {name: dictionary_part(kind, laws, dictionary) for name, kind in DICTIONARY_PARTS.items()}


def file_of(tree_root: Path, name: str, game: str) -> Path:
    """Where one of a game's two files lies in a tree, for example <tree>/DB/system/definition_POWERBALL.sql."""
    return Path(tree_root).joinpath(*SYSTEM_FOLDER, name.format(game=game))


def text_at(path: Path) -> str:
    """A project text file's text with line feeds, read strictly (UTF-8, no signature, no NUL). Refuses
    (DefinitionRefused) a file that is not there, and windows_text.TextRefused passes through for bytes that are
    not project text."""
    if not path.is_file():
        raise DefinitionRefused(f'{path} is not there. It is one of the files of the database\'s definition; '
                                f'restore it from Git and run this again.')
    return windows_text.text_of(path.read_bytes(), str(path)).replace('\r\n', '\n')


def differences(game: str, tree_root: Path = TREE_ROOT) -> list:
    """Where a game's definition and dictionary source differ from what the reporting part gives now.

    Returns a list of plain lines, one for each made part that differs, each naming the file and the part and
    the first line at which they differ; [] when the files are exactly what this tool makes."""
    found = []
    for name, mark, made in ((DEFINITION_NAME, SQL_MARK, definition_parts),
                             (DICTIONARY_NAME, DICTIONARY_MARK, dictionary_parts)):
        path = file_of(tree_root, name, game)
        text = text_at(path)
        expected = made(game) if name == DEFINITION_NAME else made(game, text)
        held = parts_in(text, mark)
        for part, wanted in expected.items():
            if part not in held:
                found.append(f'{path.name}: it has no made part "{part}".')
            elif held[part] != wanted:
                pairs = zip(held[part].split('\n') + [''], wanted.split('\n') + [''])
                line = next((number for number, (a, b) in enumerate(pairs, 1) if a != b), 0)
                found.append(f'{path.name}: the made part "{part}" is not what the reporting part gives now; they '
                             f'first differ at line {line} of the part.')
    return found


def write(game: str, tree_root: Path = TREE_ROOT) -> list:
    """Put the made parts of a game's definition and dictionary source in their places.

    Returns the names of the files it changed, [] if both were already right. Each file is written whole, as
    project text (CRLF, UTF-8); nothing else in it changes."""
    changed = []
    for name, mark, made in ((DEFINITION_NAME, SQL_MARK, definition_parts),
                             (DICTIONARY_NAME, DICTIONARY_MARK, dictionary_parts)):
        path = file_of(tree_root, name, game)
        text = text_at(path)
        new = with_parts(text, mark, made(game) if name == DEFINITION_NAME else made(game, text))
        if new != text:
            path.write_bytes(windows_text.text_bytes(new))
            changed.append(path.name)
    return changed


def main(arguments: list) -> int:
    """Run the command. arguments: [CHECK] or [WRITE]; CHECK if none is given.
    Returns 0 if the files are what the reporting part gives (CHECK) or were put right (WRITE), 1 if
    CHECK found a difference, 2 if the command or a file is refused."""
    windows_text.set_up_standard_streams()
    word = (arguments[0].upper() if arguments else CHECK)
    if word not in (CHECK, WRITE) or len(arguments) > 1:
        windows_text.say_line(f'REFUSED: the command is "{CHECK}" (compare, change nothing) or "{WRITE}" (put the '
                              f'made parts in their places). Nothing was done.')
        return 2
    windows_text.say_line(f'DB DEFINITIONS - START - {word} in {TREE_ROOT}: the made parts of each game\'s '
                          f'definition and dictionary source, against the reporting part\'s own columns.')
    try:
        if word == WRITE:
            for game in fields.GAMES:
                changed = write(game, TREE_ROOT)
                windows_text.say_line(f'  {game}: ' + ('written: ' + ', '.join(changed) if changed
                                                       else 'both files were already right; nothing written.'))
        found = [line for game in fields.GAMES for line in differences(game, TREE_ROOT)]
    except (DefinitionRefused, db_dictionary.DictionaryRefused, windows_text.TextRefused, ValueError) as fault:
        windows_text.say_line(f'REFUSED: {fault}')
        windows_text.say_line('DB DEFINITIONS - END - refused; see the line above.')
        return 2
    for line in found:
        windows_text.say_line('  DIFFERENT: ' + line)
    if found:
        windows_text.say_line('DB DEFINITIONS - END - the files are NOT what the reporting part gives now. '
                              'If a report column changed, the definition needs a new version: see the head of '
                              'infrastructure/deploy/db_definitions.py.')
        return 1
    windows_text.say_line('DB DEFINITIONS - END - the files are exactly what the reporting part gives.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
