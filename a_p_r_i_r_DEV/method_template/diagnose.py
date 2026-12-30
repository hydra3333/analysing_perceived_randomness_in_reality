r"""The method template's diagnostic: run the template's proof, or check one living variant, and print what happens.

What this file is for
    Two forms, run from DEV with DEV's own Python:

        .venv\Scripts\python.exe -I -B method_template\diagnose.py template
        .venv\Scripts\python.exe -I -B method_template\diagnose.py E_009/EXP_DECAY_5_6_V1

    "template" copies the inert payload (method_template/payload) into a temporary invented tree and runs every
    case of the template's proof (diagnostic_cases.TEMPLATE_CASES) against the real engine, on the template's
    invented draws and hand-worked answers, printing what each case observed and PASS or FAIL.
    "<family>/<variant>" runs the INTERFACE CHECK of one variant of DEV's src/methods (read only) on invented
    draws: found, loaded, a forecast at its first target that verify() accepted, the same again, untouched by
    later draws, refused by verify() when a score is altered. It is never a proof of the method's science.

    Everything is made in a temporary folder that is removed at the end. Nothing is written to DEV, no real
    results are read, the results updater never runs (the fixtures put a stand-in that refuses in its place) and
    no backup is made.

Which part of the design it carries out
    a_p_r_i_r_DEV/method_template/Method_Template_Detailed_Design_v0_3_CANDIDATE_20261130.md (RAT-101), section
    4.2 (the two command forms) and 4.4 (the interface check).

Which of the project's own modules it uses
    diagnostic_cases (this folder)            the cases, the report, the interface check
    test_research_method_template (tests/)    the template's invented draws and hand-worked answers (KNOWN)

What uses it
    The owner or a developer, by hand. tests/test_research_method_template.py calls main() to prove its exits.
"""
from __future__ import annotations

import platform
import sys
import tempfile
from pathlib import Path

# The DEV tree this file lies in, and the folders the cases import from, in the order they go on the path: the
# engine (src), the methods' shared code (src/methods), the fixtures and the template's answers (tests), the
# deployment helpers (deploy) and this folder. With -I Python takes nothing from the environment, so they are put
# on the path here.
TEMPLATE_FOLDER = Path(__file__).resolve().parent
DEV_ROOT = TEMPLATE_FOLDER.parent
IMPORT_FOLDERS = ('src', 'src/methods', '.', 'tests', 'infrastructure/deploy', 'method_template')
# What the command answers: every case passed; a case failed (or the check found something wrong); the command
# was given something it cannot work on, and nothing was tried.
EXIT_PASSED, EXIT_FAILED, EXIT_REFUSED = 0, 1, 2
USAGE = ('Use:  diagnose.py template                 the template\'s proof on its payload\n'
         '      diagnose.py <family>/<variant>       the interface check of one variant of DEV\'s src/methods,\n'
         '                                           for example diagnose.py E_009/EXP_DECAY_5_6_V1')


def put_folders_on_path() -> None:
    """Put DEV's folders the cases import from first on Python's import path, each once. Returns nothing."""
    for folder in reversed(IMPORT_FOLDERS):
        place = str(DEV_ROOT / folder)
        if place not in sys.path:
            sys.path.insert(0, place)


def run_template(say, cases=None) -> int:
    """Run the template's proof and print it.

    say: prints one line, for example print.  cases: the cases to run; None for every case of the proof (a test
        gives others, to show a failure's exit).
    Returns EXIT_PASSED if every case passed, else EXIT_FAILED; for example 0.
    """
    import diagnostic_cases as dc
    import test_research_method_template as answers
    with tempfile.TemporaryDirectory(prefix='method_template_') as folder:
        say(f'Working in a temporary folder, removed at the end: {folder}')
        say(f'Payload: {dc.PAYLOAD_FOLDER} ({len(answers.SUBJECT.copies)} files); family '
            f'{answers.SUBJECT.family}, variants {", ".join(answers.SUBJECT.variants)}; games {", ".join(dc.GAMES)}')
        outcomes = dc.run_cases(cases or dc.TEMPLATE_CASES, answers.SUBJECT, answers.KNOWN, Path(folder),
                                dc.Report(say))
    failed = [title for title, message in outcomes if message is not None]
    if failed:
        say(f'METHOD TEMPLATE DIAGNOSTIC - END - FAILED: {len(failed)} of {len(outcomes)} cases failed: '
            f'{", ".join(failed)}. The template or the engine has changed: read the FAIL lines above.')
        return EXIT_FAILED
    say(f'METHOD TEMPLATE DIAGNOSTIC - END - TEMPLATE PROOF PASS: all {len(outcomes)} cases passed.')
    return EXIT_PASSED


def run_named(identity: str, say) -> int:
    """Run the interface check of one living variant and print it.

    identity: for example 'E_009/EXP_DECAY_5_6_V1'.  say: prints one line.
    Returns EXIT_PASSED, EXIT_FAILED, or EXIT_REFUSED if no such variant folder exists in DEV's src/methods.
    """
    import diagnostic_cases as dc
    matched = dc.IDENTITY_PATTERN.match(identity)
    if matched is None or not (dc.LIVING_METHODS / matched.group(1) / matched.group(2)).is_dir():
        say(f'REFUSED: "{identity}" is not a variant folder of {dc.LIVING_METHODS}. Name one as <family>/<variant>, '
            f'as the folders are named, for example E_009/EXP_DECAY_5_6_V1. Nothing was tried.')
        return EXIT_REFUSED
    with tempfile.TemporaryDirectory(prefix='method_check_') as folder:
        say(f'Working in a temporary folder, removed at the end: {folder}')
        try:
            result = dc.check_named_variant(dc.Report(say), identity, Path(folder))
        except dc.CaseFailed as failure:
            say(f'FAIL: {failure}')
            say(f'METHOD TEMPLATE DIAGNOSTIC - END - INTERFACE CHECK FAILED for {identity}: see the FAIL line.')
            return EXIT_FAILED
    say(f'METHOD TEMPLATE DIAGNOSTIC - END - {identity}: {result}.')
    return EXIT_PASSED


def main(arguments, say=print, cases=None) -> int:
    """The command: check its one argument, say where it runs, and run the proof or the check.

    arguments: the words after diagnose.py, for example ['template'] or ['E_009/EXP_DECAY_5_6_V1'].
    say: prints one line.  cases: see run_template().
    Returns the exit code: 0 passed, 1 failed, 2 refused (with the usage printed), for example 0.
    """
    if len(arguments) != 1:
        say(USAGE)
        return EXIT_REFUSED
    put_folders_on_path()
    say(f'METHOD TEMPLATE DIAGNOSTIC - START - {arguments[0]} - the DEV tree at {DEV_ROOT}; Python '
        f'{platform.python_version()}. Invented draws only; nothing is written to DEV; the updater never runs.')
    if arguments[0] == 'template':
        return run_template(say, cases)
    return run_named(arguments[0], say)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
