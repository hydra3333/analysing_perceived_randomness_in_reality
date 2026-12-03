"""Feasibility trial for the two-PC question (Claude, parallel-runner comparison, turn 5, 3 December 2026).

NOT part of the living system and not a result of the project. Software files only: it reads no results file and no
draw, and changes nothing in a_p_r_i_r_DEV. Question: does DEV's own install planner (deploy/install_tools.py) work
when its source is a folder unpacked from a ZIP that is not a tree (no settings file, no Python environment)?

    python -I -B trial_install_from_unpacked_zip.py <path to a_p_r_i_r_DEV> <an empty work folder>
"""
import shutil
import sys
import zipfile
from pathlib import Path

dev, work = Path(sys.argv[1]), Path(sys.argv[2])
sys.path[:0] = [str(dev / 'src'), str(dev / 'src' / 'methods'), str(dev / 'deploy')]
import install_tools
import tree_parts
from dev_tools import infrastructure_fingerprints
from research import code_identity, method_flags
from research.variant_folders import find_variants

FLAG = method_flags.INSTALLABLE_NAME
# 1. The "package": DEV's infrastructure and every method, with the flags, as one ZIP.
variants, refused = find_variants(dev / 'src' / 'methods')
names = set(tree_parts.infrastructure_paths(dev)) | {f'src/{FLAG}'}
for variant in variants:
    names |= set(tree_parts.method_paths(variant))
    if (variant.folder / FLAG).is_file():
        names.add(f'src/methods/{variant.identity}/{FLAG}')
names = sorted(names)
with zipfile.ZipFile(work / 'pkg.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for name in names:
        archive.write(dev / name, name)
print('package:', len(names), 'files,', (work / 'pkg.zip').stat().st_size, 'bytes;', len(variants), 'methods,',
      len(refused), 'refused')
# 2. Unpack it into a fresh folder that is not a tree.
pkg = work / 'pkg'
with zipfile.ZipFile(work / 'pkg.zip') as archive:
    archive.extractall(pkg)
print('unpacked folder has a settings file:', (pkg / 'ENVIRONMENT.ini').exists())
print('infrastructure flag state in the unpacked folder:',
      method_flags.installable_state(pkg / 'src', infrastructure_fingerprints(pkg)))
print('engine fingerprint equal to DEV:',
      code_identity.infrastructure_fingerprint(pkg) == code_identity.infrastructure_fingerprint(dev))
# 3. A stand-in destination: the flagged software; then one flagged method removed and one launcher changed.
flagged = [variant for variant in find_variants(pkg / 'src' / 'methods')[0]
           if install_tools.flag_state(variant) == method_flags.FLAGGED]
print('flagged methods in the package:', len(flagged))
prod = work / 'prod'
wanted = set(tree_parts.infrastructure_paths(pkg))
for variant in flagged:
    wanted |= set(tree_parts.method_paths(variant))
for name in sorted(wanted):
    tree_parts.copy_file(pkg, prod, name)
plan = install_tools.plan_install(pkg, prod)
print('A. identical destination -> anything to install:', plan.anything, '; passed over (not flagged):',
      len(plan.passed_over))
shutil.rmtree(prod / 'src' / 'methods' / flagged[0].identity)
with open(prod / 'Backup.bat', 'ab') as launcher:
    launcher.write(b'rem changed\r\n')
plan = install_tools.plan_install(pkg, prod)
print('B. one method removed, one launcher changed ->', [(step.kind, step.identity) for step in plan.steps],
      plan.infrastructure, 'engine differs:', plan.engine_differs)
install_tools.apply_plan(pkg, prod, plan)
print('C. after applying the plan -> anything still to install:', install_tools.plan_install(pkg, prod).anything)
