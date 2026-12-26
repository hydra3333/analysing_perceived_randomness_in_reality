import sys
from datetime import datetime
def words(s):
    ms=round(s*1000); w,t=divmod(ms,1000); m,sec=divmod(w,60); h,m=divmod(m,60); d,h=divmod(h,24)
    return f'{d:03d} {h:02d}:{m:02d}:{sec:02d}.{t:03d}'
now=datetime.now()
if sys.argv[1]=='NOW': print(now.isoformat(sep=' ',timespec='milliseconds'))
else: print(f'Started {sys.argv[2]}; ended {now.isoformat(sep=" ",timespec="milliseconds")}; elapsed {words((now-datetime.fromisoformat(sys.argv[2])).total_seconds())}.')
