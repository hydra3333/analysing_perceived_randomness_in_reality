"""The trial's step 3: the tests that build an invented DEV, or name a place in words, follow the move. On the throwaway copy only,
after wire.py.   Usage: python3 -B tests_fix.py <its a_p_r_i_r_DEV>"""
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
assert '/tmp/' in str(ROOT), 'only on a throwaway copy'


def change(name: str, *pairs):
    """Every place of each old text, which must be there."""
    path = ROOT / name
    text = path.read_bytes().decode().replace('\r\n', '\n')
    for old, new in pairs:
        assert old in text, (name, old[:90])
        text = text.replace(old, new)
    path.write_bytes(text.replace('\n', '\r\n').encode())


COPY = ("        shutil.copytree(TREE_OF_THIS_FILE / 'infrastructure', dev / 'infrastructure',\n"
        "                        ignore=shutil.ignore_patterns('__pycache__', 'deploy'))\n")
change('tests/test_research_release.py',
       ("        shutil.copytree(TREE_OF_THIS_FILE / 'installer', dev / 'installer',\n"
        "                        ignore=shutil.ignore_patterns('__pycache__'))\n", COPY),
       ("TREE_OF_THIS_FILE / 'installer' / 'start'", "TREE_OF_THIS_FILE / 'infrastructure' / 'installer' / 'start'"),
       ("'OPERATIONS_MANUAL.md', 'installer/receiver.py'):",
        "'OPERATIONS_MANUAL.md', 'infrastructure/installer/receiver.py',\n                       'infrastructure/shared/settings.py', 'infrastructure/backup/backup.py'):"),
       ("(TREE_OF_THIS_FILE / 'infrastructure' / 'deploy', TREE_OF_THIS_FILE)",
        "(TREE_OF_THIS_FILE / 'infrastructure' / 'deploy', TREE_OF_THIS_FILE, TREE_OF_THIS_FILE / 'infrastructure')"))
change('tests/test_research_tree_commands.py', ("', 'infrastructure/deploy', 'dev_command.py'", "', 'infrastructure\\\\deploy', 'dev_command.py'"))
change('tests/test_research_db_documents.py', ("\\bdeploy\\\\)[\\w", "\\binfrastructure\\\\)[\\w"),
       ("path.startswith('deploy/')", "path.startswith('infrastructure/')"))
change('tests/test_research_file_form_utf8.py', ("('src', 'infrastructure/deploy')", "('src', 'infrastructure')"))
print('tests follow')
# The times program is now always in a release (infrastructure/shared): the case "without it" ends, and so does the branch for it.
change('tests/test_research_release.py',
       ("_show_their_times_once_and_do_the_work_without_the_times_program(self)", "_show_their_times_once(self)"),
       ("        times = self.root / 'a release' / 'tree' / 'infrastructure' / 'shared' / 'command_times.py'\n        path_before = list(sys.path)\n        try:\n"
        "            for there, words, shown in ((False, ['T'], False), (True, ['T'], True), (True, ['T', '--stage-2'], False)):\n"
        "                if there and not times.exists():\n                    times.parent.mkdir(parents=True)\n"
        "                    shutil.copyfile(TREE_OF_THIS_FILE / 'infrastructure' / 'shared' / 'command_times.py', times)\n"
        "                with contextlib.redirect_stderr(io.StringIO()) as said:\n"
        "                    self.assertEqual(start_programs.with_times(times.parents[3], 'Install_Release', words, lambda: 6), 6)\n"
        "                self.assertEqual(bool(re.fullmatch(r'Install_Release - START\\nStarted .+\\.\\nStarted .+; ended .+; elapsed '\n"
        "                                                   r'.+\\.\\nInstall_Release - END\\n', said.getvalue())), shown, said.getvalue())\n"
        "        finally:\n            sys.path[:] = path_before\n            sys.modules.pop('command_times', None)\n",
        "        for words, shown in ((['T'], True), (['T', '--stage-2'], False)):\n"
        "            with contextlib.redirect_stderr(io.StringIO()) as said:\n"
        "                self.assertEqual(start_programs.with_times(self.root, 'Install_Release', words, lambda: 6), 6)\n"
        "            self.assertEqual(bool(re.fullmatch(r'Install_Release - START\\nStarted .+\\.\\nStarted .+; ended .+; elapsed '\n"
        "                                               r'.+\\.\\nInstall_Release - END\\n', said.getvalue())), shown, said.getvalue())\n"))
# zip_check.py's archive.open(name) reads a member of a ZIP; the checker takes it for a file. It never looked at the installer before.
change('tests/test_research_file_form_utf8.py', ("('src', 'infrastructure')",
       "('src', 'infrastructure/deploy', 'infrastructure/shared', 'infrastructure/backup')"))
change('infrastructure/deploy/db_documents.py',
       ("Made by DEV\\'s tool `infrastructure/deploy/db_documents.py` from '", "Made by DEV\\'s tool `db_documents.py` from '"))
change('infrastructure/deploy/db_documents.py', ("f'`infrastructure/deploy/db_documents.py` from", "f'`db_documents.py` from"))
# The invented trees that hold only src and DB now hold infrastructure too.
change('tests/test_research_db_delivery.py', ("b'RELEASE-2', b'RELEASE-1'", "b'RELEASE-3', b'RELEASE-2'"),
       ("is not RELEASE-2'", "is not RELEASE-3'"))
change('tests/test_research_job.py',
       ("        shutil.copy(TREE_OF_THIS_FILE / 'src/research_command.py'",
        "        shutil.copytree(TREE_OF_THIS_FILE / 'infrastructure', tree / 'infrastructure',\n"
        "                        ignore=shutil.ignore_patterns('__pycache__', 'installer', 'deploy'))\n"
        "        shutil.copy(TREE_OF_THIS_FILE / 'src/research_command.py'"))
change('tests/test_research_db_examples.py', ("for name in ('src/research', 'src/reporting', 'src/methods/_common'):", "for name in ('src/research', 'src/reporting', 'src/methods/_common', 'infrastructure'):"))
change('tests/test_research_db_query.py', ("for name in ('src/research', 'src/methods/_common', 'DB/system'):", "for name in ('src/research', 'src/methods/_common', 'infrastructure', 'DB/system'):"))
change('tests/test_research_game_definitions.py', ('[{str(TREE_OF_THIS_FILE / "src")!r}, ', '[{str(TREE_OF_THIS_FILE / "src")!r}, {str(TREE_OF_THIS_FILE)!r}, '))
change('tests/test_research_installed_record.py', ("'the launchers differ from the record'", "'the launchers, or the files of infrastructure\\\\shared or infrastructure\\\\backup, differ from the record'"))
