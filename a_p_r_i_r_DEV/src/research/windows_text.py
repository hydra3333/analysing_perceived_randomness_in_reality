"""The form of the project's text: UTF-8 without a signature, lines ending CRLF; how a text is written, read and
printed in that form.

What this file is for
    The project's standard gives every text file a program writes the Windows form: each line ends CRLF, the
    line-record files (.jsonl) included. The engine builds its texts with a plain line feed between lines, as
    Python code does, and turns them into the standard's form in one place, here (windows_lines), just before the
    bytes are written; a list line is written by research/variant_lists.py as its canonical bytes with the line
    feed turned to CRLF. Nothing is left to the platform's default, so the engine writes the same bytes on the
    owner's PC and in the cloud.

    The encoding (the UTF-8 amendment, RAT-142): ordinary project text (reports and their side files, settings,
    the small files beside a method, the lock file) is UTF-8 with no signature (text_bytes); text that is ASCII by
    definition (the canonical encoding, fingerprinted texts, the results master and its ledger) stays ASCII, which
    is valid UTF-8. A reader names the encoding and decodes strictly, and refuses a signature and a NUL itself
    (text_of). Each entry point sets its standard output and error to UTF-8 and CRLF (set_up_standard_streams).

Which part of the project's rules it carries out
    doc/FILE_FORM_STANDARD_v0_2.md (RAT-49) sections 1, 3 and 4, as the simple scheme changed it (everything CRLF),
    and doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md (RAT-142) rules 1 to 4, 6 and 8.

Which of the project's own modules it uses
    None.

What uses it
    The engine's, the reporting part's and the deploy tools' writers and readers of ordinary text, and the entry
    points (src/research_command.py, infrastructure/deploy/dev_command.py,
    infrastructure/deploy/compare_science_with_backup.py).
"""
from __future__ import annotations

import sys

# The line ending of every text file the engine writes, and the value to give open(..., newline=) so that each
# '\n' the code writes becomes exactly this.
LINE_ENDING = '\r\n'


def windows_lines(text: str) -> str:
    """Text built with a line feed between lines, in the form the standard gives a text file.

    text    what the code built, each line ending '\\n', for example 'file,made\\nREADME.txt,2026-12-01 20:10\\n'
    Returns the same text with every line ending CRLF: 'file,made\\r\\nREADME.txt,2026-12-01 20:10\\r\\n'. A last
    line with no line ending keeps none.
    Refuses (ValueError) text that already holds a carriage return: it has been through here once, or it is not
    text the engine built, and changing it again would write a wrong file.
    """
    if '\r' in text:
        raise ValueError('the text already holds a carriage return; it must be built with line feeds only and '
                         'pass through windows_lines exactly once')
    return text.replace('\n', LINE_ENDING)


# The encoding of every project text, and the signature (byte-order mark) no project text begins with, as bytes
# and as the character U+FEFF.
TEXT_ENCODING = 'utf-8'
SIGNATURE = b'\xef\xbb\xbf'
SIGNATURE_CHARACTER = chr(0xFEFF)


class TextRefused(ValueError):
    """Bytes that are not project text: not UTF-8, or holding a signature or a NUL. The message names the file
    (or what was read) and the place."""


def text_bytes(text: str) -> bytes:
    """Ordinary project text, built with line feeds, as the bytes of its file: CRLF, UTF-8, no signature.

    Refuses (TextRefused) text that begins with U+FEFF (it would be written as a signature) or holds a NUL, which
    no project text file holds; a lone surrogate cannot be encoded strictly (UnicodeEncodeError). Nothing is
    replaced or dropped: valid text is written as it is."""
    if text.startswith(SIGNATURE_CHARACTER):
        raise TextRefused('a text to be written begins with U+FEFF, which would be written as the UTF-8 signature; '
                          'no project text file begins with one.')
    if '\x00' in text:
        raise TextRefused(f'a text to be written holds a NUL at character {text.index(chr(0)) + 1}; no project text '
                          f'file holds one.')
    return windows_lines(text).encode(TEXT_ENCODING)


def text_of(data: bytes, where: str) -> str:
    """The text of a project text file, decoded strictly.

    data: the file's bytes.  where: what they are, for the message, for example 'REPORT_SETTINGS.ini'.
    Returns the text as it is (its line endings untouched). Refuses (TextRefused) bytes that begin with the
    UTF-8 signature, hold a NUL, or are not UTF-8, naming the byte where the fault is."""
    if data.startswith(SIGNATURE):
        raise TextRefused(f'{where} begins with the UTF-8 signature (bytes EF BB BF), which no project text file '
                          f'holds. Save it as UTF-8 without a byte-order mark.')
    if b'\x00' in data:
        raise TextRefused(f'{where} holds a NUL byte at byte {data.index(bytes(1)) + 1}; a text file holds none.')
    try:
        return data.decode(TEXT_ENCODING)
    except UnicodeDecodeError as fault:
        raise TextRefused(f'{where} is not UTF-8 at byte {fault.start + 1}. Save it as UTF-8 without a '
                          f'byte-order mark.') from None


def set_up_standard_streams() -> None:
    """At an entry point's start: standard output and error in UTF-8, each line ending CRLF (named outright, not
    left to the platform), and a character that cannot be encoded (a lone surrogate from a file name) written as
    a visible backslash escape. Programs give these streams lines ending in a line feed only. A stream that is
    not a text stream that can be set (a test's stand-in) is left as it is."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding=TEXT_ENCODING, errors='backslashreplace', newline=LINE_ENDING)


def say_line(text) -> None:
    """The programs' default way to say a line to the owner: print it with any carriage return made a line feed
    first (line_feeds_only), so that a traceback or a message quoting a file never ends a line with two on a CRLF
    stream (RAT-142 rule 8). Tests pass a say of their own."""
    print(line_feeds_only(str(text)))


def line_feeds_only(text: str) -> str:
    """Text that may hold carriage returns (a traceback, a child's output passed on) with each CRLF and each lone
    carriage return made a line feed, so that a stream that writes CRLF never ends a line with two."""
    return text.replace('\r\n', '\n').replace('\r', '\n')
