import sys, ast
from pathlib import Path
print(sys.platform, sys.version.split()[0])
root=Path(r'Z:/home/claude/analysing_perceived_randomness_in_reality/a_p_r_i_r_DEV'); db=Path(r'Z:/tmp/w/wt/DB')
# the function as it stands, taken from the program's own source
src=(root/'DB/AV/av_report.py').read_text(encoding='utf-8'); tree=ast.parse(src)
f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='finished_report')
class av_database: REAL='REAL'
space={'Path':Path,'TEXT_NAME':'AV_REPORT_{name}.txt','av_database':av_database}
exec(compile(ast.Module([f],[]),'x','exec'),space)
mark = sys.argv[1]
print('as made:', space['finished_report'](mark,db))
for p in list(db.iterdir()): p.rename(p.with_name('20261228-'+p.name))
print('both renamed 20261228-...:', space['finished_report'](mark,db))
