"""The tidy's exact removal list (P1): every tracked path that the rules of the tidy candidate v0.3 remove.

What this file is for
    exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_3_20261201.md, section 3.2, states the rules R0 to R6 and
    the files kept by name (T-C01). This script applies them to the tracked files of one commit and writes the list,
    one path a line, under a header with the counts and sizes of each rule. It reads Git only; it changes nothing.
    Run it again at the owner's operational GO against the commit then current: what differs from the ratified list
    is reported, and a path not in the ratified list is removed only with the owner's explicit approval (T-C02).
    Its assertions stop it (no list is written) if a named file is not tracked, a path falls under two rules, a path
    in a kept area (results/, a_p_r_i_r_DEV/, the runner's folder, .claude/, exchange/DECISIONS/) or a file kept by
    name is listed, or a handover or register newer than the ones named as in force is tracked (T-C03).
    v0.3 (from make_p1.py of v0.2): doc/METHOD_TEMPLATE/ removed (the owner's answer to Q1); five files kept by name
    (T-C01); the check that the handovers and register named are the newest (T-C03).

How to run it (in the repository)
    python make_p1.py <commit> <output file>
"""
import os, re, subprocess, sys
from collections import OrderedDict
commit, out = sys.argv[1], sys.argv[2]
listing = subprocess.run(['git', 'ls-tree', '-r', '-l', commit], capture_output=True, text=True, check=True).stdout
size_of = {}
for line in listing.splitlines():
    meta, path = line.split('\t', 1)
    size_of[path] = int(meta.split()[3])

ROOT_FILES = ['Claude_Safety_Review_POC_Coordinator_Termination_v2.md', 'ENVIRONMENT.example.ini', 'Run_Coordinator.bat',
              'Run_Evaluation.bat', 'Run_Experiment.bat', 'Run_Method_Rankings.bat', 'Run_Research.bat',
              'Run_Results_Updater.bat', 'Withdraw_Variant.bat', 'activate_venv.bat', 'create_venv.bat',
              'deactivate_venv.bat', 'install_upgrade_dependencies_into_venv.bat', 'requirements.txt']
FOLDERS = OrderedDict([('R1 first system software', ['src/', 'tests/', 'deploy/', 'archive/']),
                       ('R2 first system data stubs', ['source_data/', 'transitory_data/']),
                       ('R3 the other project', ['GAIS/']),
                       ('R4 old review copies', ['review/'])])
# doc/: what is superseded. The handovers in force at the baseline and their blurbs are kept.
DOC_FOLDERS = ['doc/superseded/', 'doc/how_things_work/', 'doc/experiments/', 'doc/contracts/superseded/',
               'doc/METHOD_TEMPLATE/']
DOC_FILES = ['0_exploring_speculative_potential_use_of_ClaudeCode_in_VSCODE_in_addition_to_web_chat.md',
             'Direction_for_operational_procedures_v0_2_to_v0_2r1.diff', 'Direction_for_operational_procedures_v0_2r1.md',
             'Direction_for_operational_procedures_v0_2r1_to_v0_3r1.diff', 'Direction_for_operational_procedures_v0_3r1.md',
             'FILE_FORM_STANDARD_v0_1.md', 'Powerball_OzLotto_Architecture_Exploration_v0_1.md',
             'Powerball_OzLotto_MultiGame_Architecture_Consolidated_Discussion_v0_2.md',
             'Predictive_Randomness_CODE3_and_E1_Revision2_Design_v0_1r2.md', 'Predictive_Randomness_Deployment_Design_v0_12.md',
             'Predictive_Randomness_E1_ALIGN_Specification_v0_2r1.md', 'Predictive_Randomness_E2R_CODE2_Design_v0_1r1.md',
             'Predictive_Randomness_E2R_Code_Scope_v0_1.md',
             'Predictive_Randomness_E2_Readiness_Method_Contract_Specification_v0_3r3.md',
             'Predictive_Randomness_Experimental_Method_Specifications_R2_v0_3.md',
             'Predictive_Randomness_MHUPB_Code_Plan_v0_3.md', 'Predictive_Randomness_MHUPB_Design_Supplement_v0_7.md',
             'Predictive_Randomness_MHUPB_Design_Supplement_v0_8.md', 'Predictive_Randomness_MR_Integration_Candidates_v1.zip',
             'Predictive_Randomness_ModeH_Update_Prospective_Design_v0_1r5.md',
             'Predictive_Randomness_ModeH_Update_Prospective_Design_v0_1r6.md',
             'Predictive_Randomness_MultiGame_Infrastructure_P3_Task_Specification_v0_2.md',
             'Predictive_Randomness_NAMES1_Rename_Specification_v0_2.md', 'Predictive_Randomness_Releases_and_WF1_Design_v0_1r1.md',
             'Predictive_Randomness_Software_Architecture_Discussion_v0_9.md',
             'Predictive_Randomness_WF1B_Supplement_Design_v0_1r1.md',
             'Predictive_Randomness_Windows_POC_Implementation_Task_Specification_v0_2.md',
             'Review_Checkpoint_Predictive_Randomness_EX256_EX258_2026-11-21.md'] + [
             f'RATIFICATION_REGISTER_v0_{n}.md' for n in range(5, 33)]
HANDOVERS_KEPT = {'doc/HANDOVER/Claude_Primary_Handover_H1_v29.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v29_introductory_blurb.md',
                  'doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v26_20261130.md',
                  'doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v26_20261130_introductory_blurb.md'}
REGISTER_KEPT = 'doc/RATIFICATION_REGISTER_v0_33.md'
# Kept by name (the reviewer's T-C01): scientific references, and the README that explains the third.
KEPT_BY_NAME = ['review/W1_Install_v1/tools/reference_wave1_examples.py', 'review/W2_Install_v1/tools/reference_wave2.py',
                'review/Claude_Review_Methods_Kit_v2/scripts/07_statistical_toys.py',
                'review/Claude_Review_Methods_Kit_v2/README_How_Claude_Checked_v2.md',
                'exchange/CLAUDE_WEB_TOOLS/mhupb/slice2/ov1_bruteforce_evidence.py']
# exchange/: only the copies of code and data. Every message and written file stays.
COPY_FOLDERS = {'repo_overlay', 'overlay', 'package', 'src', 'tests', 'deploy', 'slice1', 'slice2', 'slice3', 'slice1_new',
                'slice2_new', 'slice3_new', 'a_p_r_i_r_DEV'}
CODE_ENDINGS = ('.py', '.bat', '.ini', '.cmd', '.sh', '.template')
SCIENCE = re.compile(r'(probe|reference_|independent|oracle|counterexample|prototype|design_checks|math_check)', re.I)

rules = OrderedDict()
rules['R0 first system root files'] = [p for p in ROOT_FILES if p in size_of]
assert len(rules['R0 first system root files']) == len(ROOT_FILES), 'a root file named is not tracked'
for name, prefixes in FOLDERS.items():
    rules[name] = [p for p in size_of if any(p.startswith(prefix) for prefix in prefixes)]
doc = [p for p in size_of if any(p.startswith(f) for f in DOC_FOLDERS)]
doc += [f'doc/{name}' for name in DOC_FILES]
missing = [p for p in doc if p not in size_of]
assert not missing, missing
doc += [p for p in size_of if p.startswith('doc/HANDOVER/') and p not in HANDOVERS_KEPT]
assert all(p in size_of for p in HANDOVERS_KEPT), 'a handover in force is not tracked'
rules['R5 superseded documents in doc/'] = doc
# T-C03: the handovers and the register named as in force are the newest tracked.
for pattern, kept in ((r'doc/HANDOVER/Claude_Primary_Handover_H1_v(\d+)\.md$', 'H1_v29.md'),
                      (r'doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v(\d+)_\d{8}\.md$', 'H2_v26_20261130.md'),
                      (r'doc/RATIFICATION_REGISTER_v0_(\d+)\.md$', 'v0_33.md')):
    found = {int(m.group(1)): p for p in size_of for m in [re.match(pattern, p)] if m}
    assert found[max(found)].endswith(kept), ('a newer one than the one named as in force', found[max(found)])
assert REGISTER_KEPT in size_of and REGISTER_KEPT not in doc
exchange, kept_by_name = [], []
for p in size_of:
    if not p.startswith('exchange/') or p.startswith('exchange/DECISIONS/'):
        continue
    low, parts = p.lower(), p.split('/')
    name = parts[-1]
    copy = any(part in COPY_FOLDERS for part in parts[1:-1])
    if SCIENCE.search(name) and not low.endswith(('.zip', '.diff')):
        kept_by_name.append(p)              # a probe, a check or a reference: kept, wherever it lies
        continue
    if low.endswith(('.zip', '.diff')) or (copy and (low.endswith(CODE_ENDINGS) or '.' not in name)):
        exchange.append(p)
rules['R6 copies of code and data in exchange/'] = exchange

assert all(p in size_of for p in KEPT_BY_NAME), 'a file kept by name is not tracked'
for name in rules:
    rules[name] = [p for p in rules[name] if p not in KEPT_BY_NAME]
removed = [p for paths in rules.values() for p in paths]
assert len(removed) == len(set(removed)), 'a path is under two rules'
for kept in ('results/', 'a_p_r_i_r_DEV/', 'CLAUDE_CODE_WORKING_FOLDER_TREE/', '.claude/', 'exchange/DECISIONS/'):
    assert not [p for p in removed if p.startswith(kept)], kept
total = sum(size_of.values())
lines = [f'# The tidy: the exact removal list (P1), tidy candidate v0.3.',
         f'# Baseline commit: {commit}. Made by the rules of the candidate, section 3.2; one tracked path a line.',
         f'# Tracked at the baseline: {len(size_of)} files, {total / 1e6:.2f} MB.',
         f'# Removed: {len(removed)} files, {sum(size_of[p] for p in removed) / 1e6:.2f} MB. '
         f'Kept: {len(size_of) - len(removed)} files, {(total - sum(size_of[p] for p in removed)) / 1e6:.2f} MB.']
for name, paths in rules.items():
    lines.append(f'# {name}: {len(paths)} files, {sum(size_of[p] for p in paths) / 1e6:.2f} MB')
lines.append('# Kept by name (T-C01), although a rule covers their folders:')
lines += [f'#   {p}' for p in KEPT_BY_NAME]
lines.append('# In force and kept (T-C03; checked to be the newest tracked): ' + REGISTER_KEPT + ',')
lines += [f'#   {p}' for p in sorted(HANDOVERS_KEPT)]
lines.append('# Kept by name although in a copy folder of exchange/ (a probe, a check or a reference):')
lines += [f'#   {p}' for p in sorted(p for p in kept_by_name if any(part in COPY_FOLDERS for part in p.split('/')[1:-1]))]
lines.append('# Not in this list (explicit changes of the candidate, section 4): P3 in a_p_r_i_r_DEV;')
lines.append('# README.md, ARCHIVE_INDEX.md and .vscode/settings.json in P4.')
for name, paths in rules.items():
    lines.append(f'# ---- {name}')
    lines += sorted(paths)
text = '\r\n'.join(lines) + '\r\n'
text.encode('ascii')
open(out, 'wb').write(text.encode('ascii'))
for line in lines[:24]:
    print(line)
