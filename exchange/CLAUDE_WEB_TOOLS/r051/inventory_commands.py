# The factual inventory for R-051 (commands that are hard to find), turn 1, part (b) of the owner's choice of
# 21 December 2026, 22:51: facts only, no recommendation. Reads the repository's files (DEV's software and manual,
# the owner's helpers) and, if given, a release ZIP; writes nothing. Not a method; reads no draw.
# Run from the repository root: python -I -B exchange/CLAUDE_WEB_TOOLS/r051/inventory_commands.py [release.zip]
import re
import sys
import zipfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
MANUAL = (DEV / 'OPERATIONS_MANUAL.md').read_bytes().decode('utf-8').replace('\r\n', '\n')
README = (DEV / 'README.md').read_bytes().decode('utf-8').replace('\r\n', '\n')
# The manual's Appendix A (the command reference), where each command's own heading is looked for.
APPENDIX_A = MANUAL[MANUAL.index('## Appendix A.'):MANUAL.index('## Appendix B.')]

# name -> (where it lives in DEV, what starts it)
COMMANDS = [
    ('Run_Research.bat', 'DEV root', 'typed'), ('Run_Studies.bat', 'DEV root', 'typed; and by Run_Research.bat'),
    ('Run_Results_Updater.bat', 'DEV root', 'typed (the owner only)'), ('Run_Reports.bat', 'DEV root', 'typed'),
    ('Backup.bat', 'DEV root', 'typed; and by the jobs and installs'),
    ('Retire_Method.bat', 'DEV root', 'typed'), ('Reinstate_Method.bat', 'DEV root', 'typed'),
    ('create_venv.bat', 'DEV root', 'typed'), ('install_upgrade_dependencies_into_venv.bat', 'DEV root', 'typed'),
    ('activate_venv.bat', 'DEV root', 'typed'), ('deactivate_venv.bat', 'DEV root', 'typed'),
    ('Make_Installable.bat', 'DEV root', 'typed; and by helper 1'), ('Make_Release.bat', 'DEV root',
                                                                       'typed; and by helper 1'),
    ('Who_Uses.bat', 'DEV root', 'typed'),
    ('Install_Release.bat', 'DEV installer\\start\\ (copied to the top of every release)', 'typed; and by helpers 2a, '
                                                                                            '2b, 3'),
    ('Copy_From_Backup.bat', 'DEV installer\\start\\ (copied to the top of every release)', 'typed; and by helpers '
                                                                                             '3_QA and 4'),
    ('compare_science_with_backup.py', 'DEV deploy\\', 'typed with DEV\'s Python'),
    ('diagnose.py', 'DEV method_template\\', 'typed with DEV\'s Python'),
    ('unittest discover', 'DEV tests\\ (the test suite)', 'typed with DEV\'s Python'),
    ('Run_Study_E68.bat', 'src\\reporting\\studies\\E_068\\ (in every tree with src)', 'typed'),
    ('worker_spreading_probe.py', 'DEV cpu_topology_tester\\', 'typed'),
    ('hwmonitor_log_summary.py', 'DEV cpu_topology_tester\\', 'typed'),
]


def section_of(position):
    """The manual heading above a position."""
    headings = [m for m in re.finditer(r'^(#{2,3} .*)$', MANUAL, flags=re.M) if m.start() <= position]
    return headings[-1].group(1) if headings else '(before the first heading)'


def main():
    release_names = set()
    release_root = set()
    if len(sys.argv) > 1:
        with zipfile.ZipFile(sys.argv[1]) as archive:
            for name in archive.namelist():
                parts = name.split('/')
                release_names.add('/'.join(parts[1:]))
                if len(parts) == 2:
                    release_root.add(parts[1])
                if len(parts) == 3 and parts[1] == 'tree':
                    release_root.add('tree/' + parts[2])
    layout = (DEV / 'installer' / 'layout.py').read_bytes().decode('ascii')
    line = print
    line('R-051 inventory: where each command lives, whether a tree holds it, and where the manual describes it')
    line(f'(release ZIP read: {sys.argv[1] if len(sys.argv) > 1 else "none"})')
    line()
    for name, where, started in COMMANDS:
        in_tree_root = ('tree/' + name) in release_root if release_root else None
        at_release_top = name in release_root if release_root else None
        in_tree_src = any(n.startswith('tree/') and n.endswith('/' + name) for n in release_names)
        mentions = [m.start() for m in re.finditer(re.escape(name), MANUAL)]
        appendix = [m.group(0) for m in re.finditer(r'^### .*$', APPENDIX_A, flags=re.M)
                    if name in m.group(0) or (name.endswith('venv.bat') and 'environment scripts' in m.group(0))
                    or (name == 'unittest discover' and 'test suite' in m.group(0))]
        sections = sorted({section_of(p)[:70] for p in mentions})
        line(f'{name}')
        line(f'  lives: {where}; started: {started}')
        line(f'  in every tree\'s top folder (release tree/ root): {in_tree_root}; at the top of the unpacked release: '
             f'{at_release_top}; elsewhere inside a tree (under tree/): {in_tree_src and not in_tree_root}')
        line(f'  the manual: {len(mentions)} mention(s); Appendix A heading: {appendix[0] if appendix else "none"}')
        for heading in sections[:6]:
            line(f'    in: {heading}')
        line(f'  DEV README: {README.count(name)} mention(s)')
    line()
    line('The owner\'s helpers (outside every tree; master copies in exchange/OWNER_SCRIPTS/; run from')
    line('D:\\DELETE_ME\\a_p_r_i_r_transfer or the i5\'s E:\\a_p_r_i_r\\a_p_r_i_r_transfer):')
    for helper in sorted(Path('exchange/OWNER_SCRIPTS').glob('*.bat')):
        text = helper.read_bytes().decode('ascii', 'replace').replace('\r\n', '\n')
        first = next((l[4:] for l in text.split('\n') if l.startswith('rem ')), '')
        calls = sorted(set(re.findall(r'(\w+\.bat)', text)) - {helper.name})
        line(f'  {helper.name}: manual mentions {MANUAL.count(helper.name)}; calls {", ".join(calls) or "none"}')
        line(f'    {first[:110]}')
    line()
    named = 'Copy_From_Backup' in layout.split('ROOT_FILES')[1][:600]
    line(f'installer/layout.py ROOT_FILES (a tree\'s top-folder files) names Copy_From_Backup: {named}')


if __name__ == '__main__':
    main()
