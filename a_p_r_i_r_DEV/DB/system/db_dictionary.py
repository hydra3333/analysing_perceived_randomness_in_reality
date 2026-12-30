"""The reader of a game's dictionary source: what every supplied table, view and field of its database means.

What this file is for
    Each game's results database (R-052) describes itself: a table of every field's meaning, origin and source,
    and a line for every table and view saying what one row is. Both come from one source text kept beside the
    definition, DB/system/dictionary_<GAME>.txt. This file reads that text into objects, entries and patterns,
    and refuses a text that is not in its form, naming the line. It reads the text it is given and nothing else.

How the source text is written
    A line that begins '#' is a comment. A line that begins '@' describes a table or a view:
        @ <table or view> | <its three letters> | <what one row is>
    A line that begins '%' is a pattern, from which the entries of the two wide tables' many like fields are
    made by DEV's tool (infrastructure/deploy/db_definitions.py); '<measure>', '<sort>' and '<heading>' in it stand for
    the name:
        % <three letters>.<part> | <origin> | <source> | <meaning> [| <unit> [| <what an empty value means>]]
    Every other line is a field's entry, in the same form with the field's name first:
        <field> | <origin> | <source> | <meaning> [| <unit> [| <what an empty value means>]]
    origin is IN (copied), CALC (worked out at the build by reviewed code), LOADER (set by the loader), or VIEW
    followed by the field's type (VIEW INTEGER, VIEW REAL, VIEW TEXT), which SQLite cannot report for a view's
    field. A line that begins with four spaces continues the line above it.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 5.4: one source, from
    which the database's dictionary table and the readable field report are both made.

Which of the project's own modules it uses
    None: standard library only.

What uses it
    infrastructure/deploy/db_definitions.py and infrastructure/deploy/db_documents.py (DEV's tools: the made parts of
    the definitions; the readable field report and the diagrams), db_build.py and db_writer.py (the build fills the
    dictionary table and the descriptions of supplied_object from it), and the tests.
"""
from __future__ import annotations

from dataclasses import dataclass

# The marks that begin a comment, a table's or view's line and a pattern, and the spaces that begin a
# continuation of the line above.
COMMENT_MARK, OBJECT_MARK, PATTERN_MARK = '#', '@', '%'
CONTINUATION = '    '
# What separates the parts of a line; no part may itself hold it.
SEPARATOR = '|'
# The origins a field can have, and the types a view's field states with its origin.
ORIGINS = ('IN', 'CALC', 'LOADER', 'VIEW')
VIEW_ORIGIN = 'VIEW'
VIEW_TYPES = ('INTEGER', 'REAL', 'TEXT')
# The least and the most parts an entry or a pattern has: its name, origin, source and meaning, then optionally
# its unit and what an empty value means.
FEWEST_PARTS, MOST_PARTS = 4, 6


class DictionaryRefused(ValueError):
    """A dictionary source that is not in its form. Its words name the line and say what is wrong with it."""


@dataclass(frozen=True)
class Entry:
    """One field's entry, or one pattern.

    origin: IN, CALC, LOADER or VIEW.  source: where the value comes from, for example 'TRK: scored'.
    meaning: what the field holds, in plain words.  unit: for example 'draws'; '' where it is plain.
    null_means: what an empty value means; '' for a field that is never empty.
    view_type: INTEGER, REAL or TEXT for a view's field; '' for a table's.
    """
    origin: str
    source: str
    meaning: str
    unit: str
    null_means: str
    view_type: str


@dataclass(frozen=True)
class Dictionary:
    """A dictionary source, read.

    objects: {table or view: (its three letters, what one row is)}, for example
    {'draw': ('drw', 'a draw, from the game\'s first through N + 1')}.
    entries: {field: Entry}.  patterns: {'<three letters>.<part>': Entry}, for example 'trk.observed'.
    """
    objects: dict
    entries: dict
    patterns: dict


def _whole_lines(text: str) -> list:
    """The text's lines with each continuation joined to the line above it and the comments and empty lines left
    out, each with the number of its first line: [(line number, words), ...]. Refuses a continuation that
    continues nothing."""
    whole = []
    for number, line in enumerate(text.replace('\r\n', '\n').split('\n'), 1):
        if not line.strip() or line.startswith(COMMENT_MARK):
            continue
        if line.startswith(CONTINUATION):
            if not whole:
                raise DictionaryRefused(f'line {number} begins with spaces, as a continuation does, and no line '
                                        f'stands above it to continue. Begin it at the left edge.')
            whole[-1] = (whole[-1][0], whole[-1][1] + ' ' + line.strip())
        else:
            whole.append((number, line.rstrip()))
    return whole


def _entry_of(number: int, parts: list) -> Entry:
    """The Entry a line's parts after its name make. parts: [origin, source, meaning, unit?, null_means?].
    Refuses an origin that is not one of ORIGINS, a view's field with no type and a table's field with one."""
    origin, _, view_type = parts[0].partition(' ')
    if origin not in ORIGINS or (origin == VIEW_ORIGIN) != (view_type in VIEW_TYPES):
        raise DictionaryRefused(f'line {number}: the origin "{parts[0]}" is not one of IN, CALC, LOADER, or VIEW '
                                f'with its type (VIEW INTEGER, VIEW REAL, VIEW TEXT). Correct the line.')
    parts = parts + ['', '']
    if not parts[1] or not parts[2]:
        raise DictionaryRefused(f'line {number}: an entry has no source or no meaning. Give both.')
    return Entry(origin, parts[1], parts[2], parts[3], parts[4], view_type)


def read_dictionary(text: str) -> Dictionary:
    """Read a dictionary source.

    text: the whole source, with either line ending.
    Returns a Dictionary. Refuses (DictionaryRefused), naming the line, a line with too few or too many parts, an
    origin not in its form, and a table, view, field or pattern that is described twice.
    """
    objects, entries, patterns = {}, {}, {}
    for number, line in _whole_lines(text):
        mark = line[0] if line[0] in (OBJECT_MARK, PATTERN_MARK) else ''
        parts = [part.strip() for part in line[len(mark):].split(SEPARATOR)]
        name = parts[0]
        if mark == OBJECT_MARK:
            if len(parts) != 3 or not all(parts):
                raise DictionaryRefused(f'line {number}: a table\'s or view\'s line has three parts: its name, its '
                                        f'three letters and what one row is. Correct the line.')
            if name in objects:
                raise DictionaryRefused(f'line {number}: "{name}" is described twice. Keep one line for it.')
            objects[name] = (parts[1], parts[2])
            continue
        if not FEWEST_PARTS <= len(parts) <= MOST_PARTS or not name:
            raise DictionaryRefused(f'line {number}: an entry has its name, origin, source and meaning, and then at '
                                    f'most its unit and what an empty value means; this line has {len(parts)} '
                                    f'parts. Correct the line.')
        target = patterns if mark == PATTERN_MARK else entries
        if name in target:
            raise DictionaryRefused(f'line {number}: "{name}" has two entries. Keep one.')
        target[name] = _entry_of(number, parts[1:])
    return Dictionary(objects, entries, patterns)


def entry_lines(name: str, entry: Entry, width: int) -> list:
    """One entry as the source's own lines, wrapped at whole words to a width, each continuation beginning with
    four spaces. For example ['trk_scored | IN | TRK: scored | its scored draws through that draw | draws'].
    Parts left empty at the end are not written."""
    origin = entry.origin + (' ' + entry.view_type if entry.view_type else '')
    parts = [name, origin, entry.source, entry.meaning, entry.unit, entry.null_means]
    while not parts[-1]:
        parts.pop()
    lines, current = [], ''
    for word in f' {SEPARATOR} '.join(parts).split(' '):
        if current and len(current) + 1 + len(word) > width:
            lines.append(current)
            current = CONTINUATION + word
        else:
            current = word if not current else current + ' ' + word
    return lines + [current]
