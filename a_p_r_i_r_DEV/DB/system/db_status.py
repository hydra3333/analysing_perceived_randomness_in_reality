"""How a results database stands against its tree: the lines said at every opening, with the five comparisons.

What this file is for
    A results database (R-052) is built by the owner's command and is not kept up to date by anything. So at every
    opening by a supplied tool these lines say two different things: which file this is, and which build made its
    data; and then compare, marker by marker, what that build was made from with the tree as it is now:
        accepted results     their version and digest
        science identity     its digest
        report inventory     its digest
        reporting part       its fingerprint, even where no ranking CSV was loaded: its code made the stored values
        database software    the project's own part of DB: its fingerprint
    Each gets one of four words from what was actually compared: matches; differs; not loaded (the database never
    held it); not checked (the tree is busy, or the evidence is missing or cannot be read), with why. Missing
    evidence is never called a match, and "differs" does not say why.
    It warns and never refuses. It takes no lock, reads and writes nothing, and looks neither at the owner's work in
    the file nor at whether the file has been changed since it was built.
    Then, loudly and only where it is so (the owner's S6-1, decision log entry 1461): a box that says the database
    lacks the ranking reports of some draws that can have them, and what to do, in the words of the box at the end
    of DB_BUILD. It is read from the database's own report_endpoint and report_coverage.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.4; and
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, "The status lines".

Which of the project's own modules it uses
    db_build                                   wrapped: long lines broken at whole words; boxed: the box of the loud
                                               notice
    db_report_state                            notice_lines: the notice's words (read when the notice is made)
    db_software                                fingerprint_as_it_stands: the project's DB files of the tree now
    infrastructure.shared.tree_lock            where the tree's lock lies
    reporting.inventory, reporting.printouts   where the report inventory lies
    research.code_identity                     reporting_fingerprint
    research.reader                            results_on_file: the accepted results, read by the engine's own reader
    research.science_identity                  identity_path
    (The modules outside DB are read as each comparison is made, so that a fault in one of them is that comparison's
    "not checked" and never keeps the owner from his database.)

What uses it
    db_session.py (every opening) and the tests.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path

import db_build
import db_software

# The four words.
MATCHES, DIFFERS, NOT_LOADED, NOT_CHECKED = 'matches', 'differs', 'not loaded', 'not checked'
# The report inventory's state in a build row when that build read one.
INVENTORY_READ = 'READ'
# The width the names of the five comparisons are set to, so that the words line up.
NAME_WIDTH = 19
# The draws that can have a ranking report, and each such draw's CSVs that are not loaded, with the reason.
ELIGIBLE_SQL = 'SELECT count(*) FROM report_endpoint WHERE rep_is_eligible = 1'
MISSING_SQL = ('SELECT rcv_reason, rcv_drw_number FROM report_coverage JOIN report_endpoint ON rep_drw_number = '
               'rcv_drw_number WHERE rep_is_eligible = 1 AND rcv_is_loaded = 0')
# Where the box at an opening says the reasons are to be read, draw by draw.
NOTICE_WHERE = 'the field rcv_reason of the table report_coverage, and the report of the build that made this database'


def digest_of(path: Path) -> str:
    """The SHA-256 of a file that must be there; a missing or unreadable file raises OSError with its name."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def results_now(settings, facts: dict) -> tuple:
    """The tree's accepted results now, as the build row holds them: (version, SHA-256 of the results file)."""
    from research.reader import results_on_file
    results = results_on_file(settings.tree_root, facts['bld_gam_id'])
    return results.version, results.sha256


def identity_now(settings, facts: dict) -> str:
    """The SHA-256 of the game's science identity as it lies in the tree now."""
    from research.science_identity import identity_path
    return digest_of(identity_path(settings.tree_root, facts['bld_gam_id']))


def inventory_now(settings, facts: dict) -> str:
    """The SHA-256 of the game's report inventory as it lies in the tree now."""
    from reporting import inventory, printouts
    return digest_of(inventory.inventory_path(printouts.reports_root(settings.tree_root, facts['bld_gam_id'])))


def reporting_now(settings, facts: dict) -> str:
    """The fingerprint of the tree's reporting part now."""
    from research.code_identity import reporting_fingerprint
    return reporting_fingerprint(settings.tree_root)


def software_now(settings, facts: dict) -> str:
    """The fingerprint of the project's database software as it stands in the tree now."""
    return db_software.fingerprint_as_it_stands(settings.tree_root, settings.role, db_build.TREE_ROOT)


# The five comparisons, in the order they are said: the name, the build row's fields, and what the tree holds now.
COMPARISONS = (
    ('accepted results', ('bld_rsv_version', 'bld_results_sha256'), results_now),
    ('science identity', ('bld_science_identity_sha256',), identity_now),
    ('report inventory', ('bld_report_inventory_sha256',), inventory_now),
    ('reporting part', ('bld_reporting_fingerprint',), reporting_now),
    ('database software', ('bld_database_fingerprint',), software_now),
)


def compare(settings, facts: dict) -> list:
    """The five comparisons of a database's build row with its tree now.

    settings: the tree's.  facts: the build row (db_find.build_facts).
    Returns [(name, word, why or None), ...] in order, for example [('accepted results', 'matches', None), ...,
    ('report inventory', 'not checked', 'the tree is busy: ...')]. Nothing is refused: whatever keeps a comparison
    from being made is that comparison's "not checked", with the reason.
    """
    from infrastructure.shared.tree_lock import LOCK_NAME, RECORDS_FOLDER
    lock = settings.tree_root / RECORDS_FOLDER / LOCK_NAME
    busy = f'the tree is busy: {lock} is there' if os.path.lexists(lock) else None
    found = []
    for name, fields, now in COMPARISONS:
        if name == 'report inventory' and facts.get('bld_report_inventory_state') != INVENTORY_READ:
            found.append((name, NOT_LOADED, None))
            continue
        held = tuple(facts.get(field) for field in fields)
        if busy or None in held:
            found.append((name, NOT_CHECKED, busy or 'the database does not say what it was built from here'))
            continue
        try:
            here = now(settings, facts)
        except Exception as fault:      # any fault of the evidence, whatever it is, means only "not checked"
            found.append((name, NOT_CHECKED, f'the evidence in this tree cannot be read: {fault}'))
            continue
        same = held == (here if isinstance(here, tuple) else (here,))
        found.append((name, MATCHES if same else DIFFERS, None))
    return found


def status_lines(settings, found, facts: dict) -> list:
    """The lines said at an opening: the file and how it was chosen, the build that made its data, the five
    comparisons, and the line about a later draw where there is one.

    settings: the tree's.  found: db_find.Found.  facts: the build row.
    """
    lines = [f'{found.path.name}   ({found.how}; in {found.path.parent})',
             f'  built {facts["bld_stamp"]} in {facts["bld_tree_role"]} at {facts["bld_tree_root"]}: '
             f'{facts["bld_gam_id"]} through draw {facts["bld_last_drw_number"]}',
             f'  against this tree now ({settings.role}, {settings.tree_root}):']
    lines += [f'    {name:<{NAME_WIDTH}}{word}' + (f' ({why})' if why else '')
              for name, word, why in compare(settings, facts)]
    return db_build.wrapped(lines + ([found.later] if found.later else []))


def study_lines(found, facts: dict) -> list:
    """The lines said at the opening of a database of the study AV: the file, that it is no results database, whether
    its draws are real, and what it was made from. found: db_find.Found.  facts: db_find.study_facts's."""
    kind = 'REAL draws' if facts['run_kind'] == 'REAL' else 'INVENTED DRAWS, PURE CHANCE'
    return db_build.wrapped([
        f'{found.path.name}   ({found.how}; in {found.path.parent})',
        f'  a database of the study AV, average vectors; not a results database. {kind}: {facts["run_game"]}, draws '
        f'{facts["run_first_draw"]} to {facts["run_last_draw"]}, from {facts["run_source"]}',
        f'  made {facts["run_stamp"]} by the rules {facts["run_rules"]}. What each table, view and column means is in '
        f'its table dictionary'])


def reports_notice(database, settings, facts: dict) -> list:
    """The boxed notice that a database lacks ranking reports of draws that can have them; [] where it lacks none.

    database: a connection to it.  settings: the tree's.  facts: the build row.
    It never keeps the owner from his database: where the two tables cannot be read as the build left them (he may
    have changed them), one plain line says that this was not checked, and why.
    """
    try:
        import db_report_state
        eligible, missing = database.execute(ELIGIBLE_SQL).fetchone()[0], {}
        for why, draw in database.execute(MISSING_SQL):
            missing.setdefault(why, set()).add(draw)
        lines = db_report_state.notice_lines(facts['bld_gam_id'], settings.tree_root, missing, eligible, NOTICE_WHERE,
                                             opening=True)
    except Exception as fault:          # whatever it is, it means only "not checked"
        return db_build.wrapped([f'  whether every ranking report is in it: not checked ({type(fault).__name__}: '
                                 f'{fault})'])
    return db_build.boxed(lines) if lines else []
