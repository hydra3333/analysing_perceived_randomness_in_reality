"""Reading a workbook back for the tests, with nothing but the standard library: an .xlsx file is a ZIP of XML.

What this file is for
    The reporting part writes workbooks with XlsxWriter, which only writes. The tests must not assume Excel or
    add a dependency, so this small reader opens the ZIP and reads the XML: each sheet's cells with their kinds
    (a number, words), the fill colour, boldness, text colour and number format of a cell's style, merged ranges, frozen
    panes, and whether any cell holds a formula. It reads only what the tests ask of the workbooks this project writes.

Which part of the design it serves
    RAT-74 A15 ("standard ZIP/XML readback is sufficient"); the code plan v0.2 section 7; RAT-80 section 8.

Which of the project's own modules it uses
    none.

What uses it
    tests/test_research_reporting_workbook.py.
"""
import io
import re
import zipfile
from xml.etree import ElementTree

# The XML namespaces of a workbook's parts.
MAIN = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RELATION = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
PACKAGE = '{http://schemas.openxmlformats.org/package/2006/relationships}'
# The number formats a workbook names by number alone, of which this project's workbooks use these (the standard's
# built-in formats); every other format is written out in the workbook's own styles.
BUILT_IN_FORMATS = {0: 'General', 1: '0', 2: '0.00', 3: '#,##0', 4: '#,##0.00', 11: '0.00E+00'}


def column_number(letters: str) -> int:
    """A column's number from its letters: 1 for 'A', 27 for 'AA'."""
    number = 0
    for letter in letters:
        number = number * 26 + ord(letter) - ord('A') + 1
    return number


def place_of(reference: str) -> tuple:
    """(row, column), both from 1, of a cell reference: (2, 3) for 'C2'."""
    letters, digits = re.fullmatch(r'([A-Z]+)(\d+)', reference).groups()
    return int(digits), column_number(letters)


class Sheet:
    """One sheet as read back: cells {(row, column): (value, kind, style)}, kind 'number', 'words' or 'blank';
    merged (the merged ranges, for example 'B4:E4'); heights (the rows given a height); frozen; height; width."""

    def __init__(self, book, root) -> None:
        """book: the Book it belongs to.  root: the sheet's parsed XML."""
        self.book, self.cells, self.formulas = book, {}, 0
        for cell in root.iter(f'{MAIN}c'):
            place, style = place_of(cell.get('r')), int(cell.get('s', '0'))
            value, kind = cell.find(f'{MAIN}v'), cell.get('t')
            self.formulas += cell.find(f'{MAIN}f') is not None
            if value is None:
                self.cells[place] = (None, 'blank', style)
            elif kind == 's':
                self.cells[place] = (book.strings[int(value.text)], 'words', style)
            elif kind in (None, 'n'):
                self.cells[place] = (float(value.text), 'number', style)
            else:
                self.cells[place] = (value.text, kind, style)
        self.merged = [merge.get('ref') for merge in root.iter(f'{MAIN}mergeCell')]
        # {row: height} of the rows whose height the workbook sets itself.
        self.heights = {int(entry.get('r')): float(entry.get('ht')) for entry in root.iter(f'{MAIN}row')
                        if entry.get('customHeight') == '1'}
        pane = root.find(f'.//{MAIN}pane')
        self.frozen = None if pane is None or pane.get('state') != 'frozen' else (
            int(float(pane.get('ySplit', '0'))), int(float(pane.get('xSplit', '0'))))
        self.height = max((row for row, _ in self.cells), default=0)
        self.width = max((column for _, column in self.cells), default=0)
        self.column_widths = {}
        for entry in root.iter(f'{MAIN}col'):
            for column in range(int(entry.get('min')), int(entry.get('max')) + 1):
                self.column_widths[column] = float(entry.get('width', '0'))

    def value(self, row: int, column: int):
        """A cell's value: a float, words, or None for an empty or absent cell."""
        return self.cells.get((row, column), (None, 'blank', 0))[0]

    def kind(self, row: int, column: int) -> str:
        """'number', 'words' or 'blank'."""
        return self.cells.get((row, column), (None, 'blank', 0))[1]

    def fill(self, row: int, column: int):
        """The cell's background colour as 'RRGGBB', or None."""
        return self.book.fills[self.cells.get((row, column), (None, 'blank', 0))[2]]

    def bold(self, row: int, column: int) -> bool:
        """Whether the cell's font is bold."""
        return self.book.bolds[self.cells.get((row, column), (None, 'blank', 0))[2]]

    def italic(self, row: int, column: int) -> bool:
        """Whether the cell's font is italic."""
        return self.book.italics[self.cells.get((row, column), (None, 'blank', 0))[2]]

    def font_colour(self, row: int, column: int):
        """The cell's text colour as 'RRGGBB', or None for the default."""
        return self.book.font_colours[self.cells.get((row, column), (None, 'blank', 0))[2]]

    def number_format(self, row: int, column: int) -> str:
        """How the cell shows a number, for example '0.000E+00'; 'General' if its style names no format."""
        return self.book.number_formats[self.cells.get((row, column), (None, 'blank', 0))[2]]

    def row(self, row: int) -> list:
        """A row's values from its first column to the sheet's last."""
        return [self.value(row, column) for column in range(1, self.width + 1)]


class Book:
    """A workbook as read back from its bytes: sheet_names, sheet(name), tables (how many Excel tables)."""

    def __init__(self, data: bytes) -> None:
        """data: the .xlsx file's bytes."""
        self.archive = zipfile.ZipFile(io.BytesIO(data))
        names = self.archive.namelist()
        self.strings = []
        if 'xl/sharedStrings.xml' in names:
            for item in self.xml('xl/sharedStrings.xml').iter(f'{MAIN}si'):
                self.strings.append(''.join(text.text or '' for text in item.iter(f'{MAIN}t')))
        styles = self.xml('xl/styles.xml')
        fonts = [font.find(f'{MAIN}b') is not None for font in styles.find(f'{MAIN}fonts')]
        italics = [font.find(f'{MAIN}i') is not None for font in styles.find(f'{MAIN}fonts')]
        colours = []
        for font in styles.find(f'{MAIN}fonts'):
            colour = font.find(f'{MAIN}color')
            colours.append(colour.get('rgb')[-6:] if colour is not None and colour.get('rgb') else None)
        fills = []
        for fill in styles.find(f'{MAIN}fills'):
            colour = fill.find(f'{MAIN}patternFill/{MAIN}fgColor')
            fills.append(colour.get('rgb')[-6:] if colour is not None and colour.get('rgb') else None)
        formats = styles.find(f'{MAIN}cellXfs')
        self.fills = [fills[int(entry.get('fillId', '0'))] for entry in formats]
        self.bolds = [fonts[int(entry.get('fontId', '0'))] for entry in formats]
        self.italics = [italics[int(entry.get('fontId', '0'))] for entry in formats]
        self.font_colours = [colours[int(entry.get('fontId', '0'))] for entry in formats]
        written = dict(BUILT_IN_FORMATS)
        for entry in styles.iter(f'{MAIN}numFmt'):
            written[int(entry.get('numFmtId'))] = entry.get('formatCode')
        self.number_formats = [written[int(entry.get('numFmtId', '0'))] for entry in formats]
        targets = {relation.get('Id'): relation.get('Target')
                   for relation in self.xml('xl/_rels/workbook.xml.rels').iter(f'{PACKAGE}Relationship')}
        self.paths = {sheet.get('name'): 'xl/' + targets[sheet.get(f'{RELATION}id')]
                      for sheet in self.xml('xl/workbook.xml').iter(f'{MAIN}sheet')}
        self.sheet_names = list(self.paths)
        self.tables = sum(1 for name in names if name.startswith('xl/tables/'))
        self.created = self.archive.read('docProps/core.xml').decode('utf-8')

    def xml(self, name: str):
        """One part of the workbook, parsed."""
        return ElementTree.fromstring(self.archive.read(name))

    def sheet(self, name: str) -> Sheet:
        """A sheet by its name."""
        return Sheet(self, self.xml(self.paths[name]))
