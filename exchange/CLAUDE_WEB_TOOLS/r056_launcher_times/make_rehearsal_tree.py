import shutil
from pathlib import Path
S=Path('/tmp/w53/D/DELETE_ME/full/full_DEV'); B=Path('/tmp/w53/D/DELETE_ME/r 56'); T=B/'t_DEV'; R=Path('.')
shutil.rmtree(B,ignore_errors=True); (B/'out').mkdir(parents=True); (B/'b').mkdir()
no=shutil.ignore_patterns('*.sqlite','__pycache__')
shutil.copytree(S,T,ignore=no,symlinks=True)
for d in ('installer','deploy','DB/system','DB/examples','src/research','src/reporting','src/updater','tests'):
    keep=T/d/'I_AM_INSTALLABLE'; flag=keep.read_bytes() if keep.exists() else None
    shutil.rmtree(T/d); shutil.copytree(R/d,T/d,ignore=no)
for f in [*R.glob('*.bat'),*R.glob('*.md')]: shutil.copy(f,T/f.name)
for f in [*(R/'DB').glob('*.bat'),*(R/'DB').glob('*.md')]: shutil.copy(f,T/'DB'/f.name)
e=T/'ENVIRONMENT.ini'; b=e.read_bytes(); assert b.count(rb'D:\DELETE_ME\full\b')==1; e.write_bytes(b.replace(rb'D:\DELETE_ME\full\b',rb'D:\DELETE_ME\r 56\b'))
