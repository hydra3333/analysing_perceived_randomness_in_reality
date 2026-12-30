"""Whether a file's name fits a pattern with * or ?: the one rule for every list in which the owner may write them.

What this file is for
    Two kinds of list take * and ? in a file's own name: what a backup leaves out (BACKUP_EXCLUDE.ini) and what is
    installed from DB (DB_INSTALL_PROJECT.ini and DB_INSTALL_OWNER.ini). Each list has rules of its own about which
    paths it may name; what the two characters mean is the same in both, and is here once (RAT-202, which ended the
    second copy that RAT-201 had allowed).

Which part of the design it carries out
    exchange/Claude_R064_Short_Design_v0_2_20261230.md, A1 and B1 (RAT-200, RAT-201);
    exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md, section 3, point 2 (RAT-202).

Which of the project's own modules it uses
    None.

What uses it
    infrastructure/backup/backup_exclude.py, infrastructure/deploy/db_lists.py, and the tests.
"""
from __future__ import annotations

import re

# The two characters of a pattern, and what each stands for: any run of characters, and exactly one.
MEANINGS = {'*': '.*', '?': '.'}
WILDCARDS = ''.join(MEANINGS)


def matches(pattern: str, name: str) -> bool:
    """Whether a file's name fits a pattern: * any run of characters (none too), ? exactly one, every other character
    itself, capitals and small letters the same. For example matches('AV_*.sqlite', 'av_x.SQLITE') is True and
    matches('*.*', 'README') is False."""
    form = ''.join(MEANINGS.get(character, re.escape(character)) for character in pattern)
    return re.fullmatch(form, name, re.IGNORECASE | re.DOTALL) is not None
