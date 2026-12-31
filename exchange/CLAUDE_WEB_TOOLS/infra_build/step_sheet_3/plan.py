"""What the owner's screens of step sheet 3 should say: the release of today's main, made by its own commands on throwaway copies.
Part 1: the real software, whole, flagged and released (no job, no tree). Part 2: the plan for a tree that has today's release.
Every tree that is installed into has a stub for the results updater, and nothing here runs it. The draws are invented.
Usage: python3 -B plan.py <OLD a_p_r_i_r_DEV, db9820c4> <NEW a_p_r_i_r_DEV> <a folder under /tmp, not there yet> <../../infra_trial>
Part 2 counts 29 files of infrastructure where the owner sees 30: the updater is the same stub on both sides, and is one of them."""
import shutil
import sys
from pathlib import Path

TRIAL = Path(sys.argv[4]).resolve()
del sys.argv[4]
sys.path.insert(0, str(TRIAL))
import transitions as t                                                             # noqa: E402

real = t.ROOT / 'real_DEV'
shutil.copytree(t.NEW, real)
t.give_environment(real, 'DEV')
code, said = t.deploy(real, 'make_installable', 'ALL', 'INFRA', 'DB')
print('make_installable', code)
print('\n'.join(line for line in said.split('\n') if not line.startswith('already flagged')))
print('already flagged:', said.count('already flagged, unchanged'))
out = t.ROOT / 'real_out'
out.mkdir()
code, said = t.deploy(real, 'make_release', str(out))
print('make_release', code)
print(said)
old = t.release_of(t.make_dev(t.OLD, 'old_DEV'))
tree = t.new_tree(old, 'plan_QA')
t.draws(tree)
print('old job', t.job(tree)[0])
new = t.release_of(t.make_dev(t.NEW, 'new_DEV'))
code, said = t.start(new, 'Install_Release.py', tree, '--show')
print('show', code)
print(said)
