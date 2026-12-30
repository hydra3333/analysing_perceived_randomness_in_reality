"""The trial's step 6: does any live file of the moved tree still use an old place or an old name? The folder is read as it lies on the
disk (new files included), not from Git's list. A use is live if a program would act on it: code, a launcher's line, a list or a
settings file. Words (comments, documents) are counted apart: they are put right by hand in the real change.
Usage: python3 -B nothing_old.py <the throwaway copy's a_p_r_i_r_DEV>"""
import ast
import io
import re
import sys
import tokenize
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
MOVED = 'settings|tree_lock|package_list|installed_record|db_record|backup|backup_exclude'
OLD = {
    'a module by its old name': re.compile(
        rf'\bresearch\.({MOVED})\b|\bfrom research import [^#\n]*\b({MOVED})\b|\bfrom \.+({MOVED})?\s*import'),
    'a short name of a folder': re.compile(r'\b(from|import) (shared|backup)(\.|\s)'),
    'a file in its old place': re.compile(rf'research[\\/]+({MOVED})\.py|system[\\/]+db_times'),
    'the clock\'s old name': re.compile(r'\bdb_times\b'),
    'deploy at the top': re.compile(r"(?<!\w)deploy[\\/]+\w|/ 'deploy'|\('deploy'"),
    'installer at the top of a tree': re.compile(
        r"(TREE_ROOT|DEV_ROOT|TREE_OF_THIS_FILE|REPOSITORY_ROOT|dev) / 'installer'|%ROOT%installer"),
    'what left code_identity': re.compile(
        r'code_identity\.(LAUNCHER_FILES|MISSING|launchers_fingerprint)|'
        r'code_identity import [^#\n]*(LAUNCHER_FILES|launchers_fingerprint)'),
}


# What the new layout's own right names look like; taken out of a line before the old ones are looked for.
RIGHT = re.compile(r"'infrastructure' / 'deploy'|infrastructure[\\/]+deploy"
                   r"|(from|import) infrastructure\.(shared|backup)(\.\w+)? import [^#\n]*")


def words_lines(text: str) -> set:
    """The lines of a Python file that are comments alone or lie in a text that stands by itself."""
    found = set()
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type == tokenize.COMMENT and not text.split('\n')[token.start[0] - 1][:token.start[1]].strip():
            found.add(token.start[0])
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            found.update(range(node.lineno, node.end_lineno + 1))
    return found


SAID = []
live, words, files = [], 0, 0
for path in sorted(ROOT.rglob('*')):
    name = path.relative_to(ROOT).as_posix()
    if not path.is_file() or '__pycache__' in name or path.suffix not in ('.py', '.bat', '.ini', '.json', '.md', '.txt', '.sql', ''):
        continue
    text = path.read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n')
    files += 1
    talk = words_lines(text) if path.suffix == '.py' else None
    for number, line in enumerate(text.split('\n'), 1):
        kinds = [kind for kind, pattern in OLD.items() if pattern.search(RIGHT.sub('', line))]
        if not kinds:
            continue
        spoken = number in talk if talk is not None else (
            path.suffix in ('.md', '.txt') or line.lstrip().lower().startswith(('rem', '#', ';', '--')))
        if spoken:
            SAID.append(f'  {name}:{number}: {line.strip()[:150]}')
            words += 1
        else:
            live.append(f'  {name}:{number}: {"; ".join(kinds)}: {line.strip()[:120]}')
print(f'{files} files read; {len(live)} live lines name an old place or name; {words} lines of words do')
print('\n'.join(live + ['WORDS'] + SAID))
# Every program that finds its tree by counting folders up from itself: does it find the tree?
counted = []
for path in sorted(ROOT.rglob('*.py')):
    for found in re.finditer(r'^(\w*ROOT\w*) = Path\(__file__\)\.resolve\(\)\.parents?(\[(\d)\])?', path.read_text(encoding='utf-8'), re.M):
        counted.append((path.resolve().parents[int(found.group(3) or 0)] == ROOT, path.relative_to(ROOT).as_posix()))
print(f'{len(counted)} programs and tests find their tree by counting the folders above them; {sum(right for right, _ in counted)} find it')
print('\n'.join(f'  WRONG {name}' for right, name in counted if not right))
