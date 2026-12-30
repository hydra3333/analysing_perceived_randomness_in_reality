"""Every line of the living system, and of the documents and scripts in use beside it, that names something that would move
in the owner's grouping (joint turn 4, 30 December 2026). Read as text, never run; it is the checklist of the move, and
after a move the same search must find nothing left but history.

For a Python file each line is told apart: CODE (it runs) or WORDS (a comment or a text of its own). Usage, at the top of the
repository: python3 -B every_reference.py            a summary by row and kind; then every line
"""
import ast
import io
import re
import subprocess
import tokenize
from collections import Counter, defaultdict
from pathlib import Path

MODULES = {'M01 backup': 'backup', 'M02 backup_exclude': 'backup_exclude', 'M03 db_record': 'db_record', 'M04 settings': 'settings',
           'M05 tree_lock': 'tree_lock', 'M06 package_list': 'package_list', 'M07 installed_record': 'installed_record'}
ROWS = {row: re.compile(rf'\bresearch\.{name}\b|from research import [^#]*\b{name}\b|research[\\/]+{name}\.py') for row, name in
        MODULES.items()}
SPLIT = r'(LAUNCHER_FILES|MISSING_LAUNCHER\w*|(updater|reporting|launchers)_(files|fingerprint))'
ROWS['M09 code_identity, the part that would leave'] = re.compile(rf'code_identity\.{SPLIT}\b|code_identity import [^#]*\b{SPLIT}\b')
ROWS['M10 the clock'] = re.compile(r'\bdb_times\b')
ROWS['S06 installer'] = re.compile(r"\binstaller[\\/]+(?!\s)|'installer'|/ INSTALLER_FOLDER")
ROWS['S07 deploy'] = re.compile(r"\bdeploy[\\/]+(?!\s)|'deploy'|/ DEPLOY_FOLDER")
ROWS['P the import path'] = re.compile(r"IMPORT_FOLDERS\s*=|/ 'src'(?! / '\w+\.py)(?!.*methods_root)|SOURCE_FOLDER =|'src', 'src/methods'")
TOP = 'a_p_r_i_r_DEV/'
IN_USE = ('CLAUDE.md', 'CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md', 'README.md', '.claude/settings.json', '.vscode/settings.json',
          'doc/CODING_PRACTICES_v0_1.md', 'Clone_diskDB_into_memory_for_quick__access.py')


def kind_of(name: str) -> str:
    """What sort of file a path is, in one word."""
    if not name.startswith(TOP):
        return 'beside'
    part = name[len(TOP):].split('/')[0]
    return {'tests': 'tests', 'method_template': 'template'}.get(part, 'launchers' if name.endswith('.bat') else
                                                                  'documents' if name.endswith(('.md', '.txt', '.ini')) else 'programs')


def words_only(text: str) -> set:
    """The line numbers of a Python file that hold only comments or texts standing by themselves."""
    lines, code = set(), set()
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type == tokenize.COMMENT:
            lines.add(token.start[0])
        elif token.type not in (tokenize.STRING, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER):
            code.update(range(token.start[0], token.end[0] + 1))
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            lines.update(range(node.lineno, node.end_lineno + 1))
    return lines - code


tracked = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout.split('\n')
living = [name for name in tracked if (name.startswith(TOP) and not name.startswith((f'{TOP}results/', f'{TOP}cpu_topology_tester/'))
                                       and name.endswith(('.py', '.bat', '.md', '.txt', '.ini', '.json', '.sql')))
          or name in IN_USE or name.startswith(('exchange/OWNER_SCRIPTS/', 'CLAUDE_CODE_WORKING_FOLDER_TREE/tools/'))]
found, counts, files = [], defaultdict(Counter), defaultdict(set)
for name in living:
    text = Path(name).read_bytes().decode('utf-8-sig', 'replace').replace('\r\n', '\n')
    words = words_only(text) if name.endswith('.py') else set()
    for number, line in enumerate(text.split('\n'), 1):
        for row, pattern in ROWS.items():
            if pattern.search(line):
                sort = kind_of(name) + (': WORDS' if name.endswith('.py') and number in words else ': CODE' if name.endswith('.py') else '')
                counts[row][sort] += 1
                files[sort].add(name)
                found.append((row, sort, name, number, line.strip()[:150]))
print(f'{len(living)} files read; {len(found)} lines found in {len({name for _, _, name, _, _ in found})} files\n')
print('LINES, BY ROW AND KIND')
for row in ROWS:
    print(f'  {row}: ' + '; '.join(f'{sort} {number}' for sort, number in sorted(counts[row].items())))
print('FILES, BY KIND: ' + '; '.join(f'{sort} {len(names)}' for sort, names in sorted(files.items())))
history = [name for name in tracked if name.startswith(('exchange/', 'CLAUDE_CODE_WORKING_FOLDER_TREE/', 'doc/')) and name not in living
           and name.endswith(('.py', '.bat'))]
old = [name for name in history if re.search(r'from (research|installer)(\.| import)|deploy[\\/]', Path(name).read_bytes().decode('utf-8', 'replace'))]
print(f'HISTORY, not to be changed: {len(old)} finished scripts of the two AIs and the runner name such files\n')
for row, sort, name, number, line in found:
    print(f'{row} | {sort} | {name}:{number} | {line}')
