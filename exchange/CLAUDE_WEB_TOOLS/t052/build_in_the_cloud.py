"""TASK_T052's `build` step run in the cloud workspace (Linux), on DEV's committed files, into a throwaway folder,
with REHEARSAL_HELPER.inside_scratch replaced so that a folder outside D:\\DELETE_ME is allowed (nothing else of
the program is changed). It shows that the committed BATs are as the program expects, that each version of
Run_Studies.bat differs from the committed one only in its list, and the expected lines of every case. The cases
themselves need cmd.exe: TASK_T052 runs them on the owner's PC. Usage:
python build_in_the_cloud.py <repository> <throwaway folder that does not exist>
"""
import difflib
import importlib.util
import sys
from pathlib import Path


def main():
    """Build, then print the differences of each version from the committed file and every case's expectation."""
    repository, folder = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    inbox = repository / 'CLAUDE_CODE_WORKING_FOLDER_TREE' / 'inbox'
    sys.path.insert(0, str(inbox))
    spec = importlib.util.spec_from_file_location('t052', inbox / 'TASK_T052_bat_check.py')
    program = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(program)
    program.helper.inside_scratch = lambda path: Path(path).resolve()
    tree = folder / 'bat_DEV'
    folder.mkdir()
    program.build(repository / 'a_p_r_i_r_DEV', tree)
    committed = (repository / 'a_p_r_i_r_DEV' / 'Run_Studies.bat').read_text(encoding='ascii').splitlines()
    for version in sorted((tree / program.VERSIONS_FOLDER).iterdir()):
        made = version.read_text(encoding='ascii').splitlines()
        changed = [line for line in difflib.unified_diff(committed, made, lineterm='', n=0)
                   if line[:1] in '+-' and not line.startswith(('+++', '---'))]
        print(f'{version.name}: lines changed from the committed file: {changed}')
    for name, shows, command, words, job_code, version, extra, expected, code in program.CASES:
        print(f'{name} {command} {words} job {job_code} version {version} {extra}: exit {code}')
        for line in expected:
            print(f'    {line}')


if __name__ == '__main__':
    main()
