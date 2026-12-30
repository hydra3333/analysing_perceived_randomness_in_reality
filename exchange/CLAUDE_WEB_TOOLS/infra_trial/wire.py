"""The trial's step 2: give infrastructure/shared and infrastructure/backup their part in the approval, a release, an install, a
copy and the installed record. On the throwaway copy only, after move.py.   Usage: python3 -B wire.py <its a_p_r_i_r_DEV>"""
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
assert '/tmp/' in str(ROOT), 'only on a throwaway copy'


def edit(name: str, *pairs):
    path = ROOT / name
    text = path.read_bytes().decode().replace('\r\n', '\n')
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old[:90])
        text = text.replace(old, new)
    path.write_bytes(text.replace('\n', '\r\n').encode())


INSTALLER, DEPLOY, SHARED = 'infrastructure/installer/', 'infrastructure/deploy/', 'infrastructure/shared/'
# The one list of the folders of infrastructure that every tree is given, their files and their one fingerprint.
parts = ROOT / SHARED / 'parts.py'
parts.write_bytes((parts.read_bytes().decode().replace('\r\n', '\n').rstrip('\n').replace(
    'from research.code_identity import sha256_of_file\n',
    'from research.code_identity import fingerprint_of_files, sha256_of_file\n\n'
    '# The folders of infrastructure that a release brings and every tree holds. The installer and DEV\'s own tools lie beside\n'
    '# them in DEV and are never among them. This one list serves the approval, a release, an install, a copy and the record.\n'
    "GIVEN_FOLDERS = ('infrastructure/backup', 'infrastructure/shared')\n") + '''


def folder_files(tree_root: Path) -> list:
    """Every file of the two folders a tree holds now, as paths from the tree root, in order; [] in a tree of the layout
    before them. Python's caches are passed over."""
    root = Path(tree_root)
    return sorted(path.relative_to(root).as_posix() for folder in GIVEN_FOLDERS for path in (root / folder).rglob('*')
                  if path.is_file() and '__pycache__' not in path.relative_to(root).parts and path.suffix not in ('.pyc', '.pyo'))


def folders_fingerprint(tree_root: Path) -> str | None:
    """One SHA-256 over those files, made as the engine's is; None if the tree has neither folder."""
    files = folder_files(tree_root)
    return fingerprint_of_files(tree_root, files) if files else None
''').replace('\n', '\r\n').encode())

# One fingerprint, the record's "launchers", now covers the root files that run AND the files of the two folders (what starts and runs
# a tree). For a tree without the folders it is, line for line, the fingerprint of before, so an old tree or backup is still sound. The
# record keeps its form and its four parts, so an older installer still reads the release's name and refuses an older release; and an
# older copier, which would leave the folders out, now finds a backup of the new layout unsound and refuses it (joint turn 5, J5-1).
path = ROOT / SHARED / 'parts.py'
edit(SHARED + 'parts.py',
     ("                   for name in sorted(LAUNCHER_FILES))\n",
      "                   for name in sorted(LAUNCHER_FILES))\n"
      "    text += ''.join(f'{name}\\t{sha256_of_file(root / name)}\\n' for name in folder_files(root))\n"),
     ('changes the fingerprint (S1 section 4)."""',
      'changes the fingerprint (S1 section 4); then, in the same form, over the files of GIVEN_FOLDERS the tree holds. A tree of\n'
      '    the layout before has none, and its fingerprint is what it always was."""'))
edit(SHARED + 'installed_record.py',
     ("code_identity.launchers_fingerprint(tree_root)}", "parts.launchers_fingerprint(tree_root)}"),
     ("from research import code_identity\n", "from research import code_identity\nfrom infrastructure.shared import parts\n"),
     ("    found += [f'the {part} differ{\"\" if part == \"launchers\" else \"s\"} from the record' for part in PARTS\n"
      "              if now[part] != record['parts'][part]]\n",
      "    words = {'launchers': 'the launchers, or the files of infrastructure\\\\shared or infrastructure\\\\backup, differ'}\n"
      "    found += [f'{words.get(part, f\"the {part} differs\")} from the record' for part in PARTS\n"
      "              if now[part] != record['parts'][part]]\n"))
edit(INSTALLER + 'layout.py',
     ("ROOT_FILES = code_identity.LAUNCHER_FILES", "ROOT_FILES = parts.LAUNCHER_FILES"),
     ("(code_identity.LAUNCHER_FILES:", "(shared/parts.py LAUNCHER_FILES:"),
     ("from infrastructure.shared import db_record\n", "from infrastructure.shared import db_record, parts\n"),
     ("RELEASE_FORM = 'RELEASE-2'", "RELEASE_FORM = 'RELEASE-3'"),
     ("INSTALLER_FOLDER = 'installer'\n", "INSTALLER_FOLDER = 'installer'\n# The folder of DEV that the installer's folder lies in.\nHOME_IN_DEV = 'infrastructure'\n"),
     ("PARTS = ('engine', 'updater', 'reporting', 'root', 'installer')",
      "PARTS = ('engine', 'updater', 'reporting', 'root', 'infrastructure_folders', 'installer')"),
     ("Path(dev_root) / INSTALLER_FOLDER, {}", "Path(dev_root) / HOME_IN_DEV / INSTALLER_FOLDER, {}"),
     ("            'root': root_files_of(tree_root)}", "            'root': root_files_of(tree_root),\n            'infrastructure_folders': parts.folder_files(tree_root)}"),
     ("            'installer_fingerprint': installer_fingerprint}",
      "            'folders_fingerprint': parts.folders_fingerprint(tree_root) or 'none',\n            'installer_fingerprint': installer_fingerprint}"))
edit(DEPLOY + 'release_tools.py',
     ("for part in ('engine', 'updater', 'reporting', 'root'):", "for part in files:"),
     ("('engine', None), ('updater', None), ('reporting', None), ('root', None))}",
      "('engine', None), ('updater', None), ('reporting', None), ('root', None), ('infrastructure_folders', None))}"),
     ("    parts['installer'] = {", "    parts['infrastructure_folders']['fingerprint'] = approval['folders_fingerprint']\n    parts['installer'] = {"))
edit(INSTALLER + 'release_check.py',
     ("    names = {layout.RELEASE_FILE} | set(document['parts']['installer']['files'])\n    for part in ('engine', 'updater', 'reporting', 'root'):",
      "    names = {layout.RELEASE_FILE} | set(document['parts']['installer']['files'])\n    for part in set(layout.PARTS) - {'installer'}:"),
     ("    for part in ('engine', 'updater', 'reporting', 'root'):\n        if found[part]", "    for part in found:\n        if found[part]"),
     ("'root': layout.root_fingerprint(tree),\n", "'root': layout.root_fingerprint(tree),\n           'infrastructure_folders': parts_of_a_tree.folders_fingerprint(tree) or 'none',\n"),
     ("from infrastructure.shared.settings import inside\n", "from infrastructure.shared import parts as parts_of_a_tree\nfrom infrastructure.shared.settings import inside\n"))
edit(INSTALLER + 'planner.py',
     ("return files['engine'] + files['updater'] + files['reporting'] + files['root']",
      "return files['engine'] + files['updater'] + files['reporting'] + files['infrastructure_folders'] + files['root']"),
     ("+ code_identity.reporting_files(target)) - set(wanted))",
      "+ code_identity.reporting_files(target) + parts.folder_files(target)) - set(wanted))"),
     ("from research.windows_text import", "from infrastructure.shared import parts\nfrom research.windows_text import"))
edit(DEPLOY + 'tree_parts.py',
     ("return files['engine'] + files['updater'] + files['reporting'] + files['root']",
      "return files['engine'] + files['updater'] + files['reporting'] + files['infrastructure_folders'] + files['root']"),
     ("if str(DEV_ROOT) not in sys.path:\n    sys.path.append(str(DEV_ROOT))",
      "for _folder in (DEV_ROOT, DEV_ROOT / 'infrastructure'):              # the package infrastructure; and the installer's own\n"
      "    if str(_folder) not in sys.path:\n        sys.path.append(str(_folder))"))
edit(DEPLOY + 'dev_command.py', ("/ 'deploy', TREE_ROOT)", "/ 'deploy', TREE_ROOT / 'infrastructure')"))
edit(INSTALLER + 'copying.py',
     ("    if (target / 'src').exists():\n        shutil.rmtree(target / 'src')\n    for relative in files_under(staged / 'src'):\n"
      "        planner.copy_file(staged, target, f'src/{relative}')\n",
      "    for folder in ('src', *parts.GIVEN_FOLDERS):        # each whole; nothing else of infrastructure is looked at\n"
      "        if (target / folder).exists():\n            shutil.rmtree(target / folder)\n"
      "        for relative in files_under(staged / folder):\n            planner.copy_file(staged, target, f'{folder}/{relative}')\n"
      "    home = target / layout.HOME_IN_DEV                  # a backup of the layout before leaves the folder itself empty\n"
      "    if home.is_dir() and not any(home.iterdir()):\n        home.rmdir()\n"),
     ("from infrastructure.shared import installed_record, package_list\n", "from infrastructure.shared import installed_record, package_list, parts\n"))
edit(INSTALLER + 'start_programs.py',
     ("    folder = Path(release_root) / 'tree' / 'DB' / 'system'\n    if STAGE_TWO in arguments or not (folder / 'command_times.py').is_file():\n"
      "        return work()\n    sys.path.append(str(folder))\n    from infrastructure.shared import command_times\n",
      "    if STAGE_TWO in arguments:\n        return work()\n"),
     ("from research.windows_text import say_line\n", "from research.windows_text import say_line\nfrom infrastructure.shared import command_times\n"))
for name in ('tests/test_research_tree_commands.py', 'tests/test_research_installed_record.py'):
    path = ROOT / name
    text = path.read_bytes().decode().replace('code_identity.LAUNCHER_FILES', 'parts.LAUNCHER_FILES')
    first = text.index('from infrastructure.shared import ')
    path.write_bytes((text[:first] + 'from infrastructure.shared import parts    # noqa: E402\r\n' + text[first:]).encode())
# J5-4: one line in the plan of an install or a copy that leaves a tree the DB programs it has (they use the shared modules too).
name = INSTALLER + 'db_delivery.py'
edit(name,
     ("def plan_delivery(", '''def kept_programs(delivery: Delivery, db_folder: Path) -> tuple:
    """The plan's line where a tree keeps DB programs that did not come with the software arriving; () elsewhere."""
    if delivery.project is not None or not (db_folder / 'system' / 'db_build.py').is_file():
        return ()
    return (f'  DB: the programs this tree keeps may not start with the software that arrives. That is put right by {REMEDY}.',)


def plan_delivery('''),
     ("        return DatabasePlan(lines=delivery.notes, box", "        return DatabasePlan(lines=delivery.notes + kept_programs(delivery, db_folder), box"),
     ("delivery.notes + tuple(lines + details), boxed", "delivery.notes + tuple(lines) + kept_programs(delivery, db_folder) + tuple(details), boxed"))
print('wired')
