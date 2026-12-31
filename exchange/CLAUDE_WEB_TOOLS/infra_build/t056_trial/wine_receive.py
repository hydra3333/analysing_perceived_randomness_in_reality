"""TASK_T056's program under Wine, with what Wine does wrong put right for the run: "cd /d X || (...)" says failed when it did not;
"dir /o-n" does not sort; and it says that it has made a link when it has made none (such a test is then skipped)."""
import re
import sys
from pathlib import Path
TASK = Path(r'E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox')
sys.path.insert(0, str(TASK))
import TASK_T056_layout_check as task
the_real, run_tests = task.stand_in, task.helper.run_tests


def newest_only(found):
    place = Path(re.sub(r'%(\w+)%', lambda word: PLACES[word[1]], found[1]))
    return f"('dir /b \"{sorted(place.parent.glob(place.name))[-1]}\" 2^>nul')"


def stand_in(*words):
    global PLACES
    path = the_real(*words)
    text = path.read_bytes().decode('ascii')
    PLACES = dict(re.findall(r'(?m)^set "(TRANSFER|BACKUPS)=([^"\r\n]*)"', text))
    text, sorts = re.subn(r"\('dir /b /a-d /o-n \"([^\"]*)\" 2\^>nul'\)", newest_only, text)
    text, folders = re.subn(r'(cd /d "%REL%") \|\| \(', r'\1' + '\r\nif errorlevel 1 (', text)
    print(f'for Wine only, changed in the stand-in: {sorts} sorted listings, {folders} changes of folder')
    path.write_bytes(text.encode('ascii'))
    return path


def without_links(tree, temporary):
    sys.path[:0] = [str(tree), str(tree / 'src'), str(tree / 'src/methods'), str(tree / 'tests')]
    import research_fixtures
    research_fixtures.make_folder_link = lambda link, target: None
    return run_tests(tree, temporary)


task.stand_in, task.helper.run_tests = stand_in, without_links
sys.stdout.reconfigure(encoding='ascii', errors='replace', line_buffering=True)
sys.exit(task.main(sys.argv[1:]))
