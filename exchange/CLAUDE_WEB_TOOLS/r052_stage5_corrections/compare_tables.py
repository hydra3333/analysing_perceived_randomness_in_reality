import sqlite3,sys,glob,hashlib
for g in ('POWERBALL','OZLOTTO'):
    a,b=sorted(glob.glob(f'/tmp/t5/full_DEV/DB/DB_{g}_d*.sqlite'))[:2]; print(a.rsplit('/',1)[1],'against',b.rsplit('/',1)[1])
    A,B=(sqlite3.connect(f'file:{p}?mode=ro',uri=True) for p in (a,b))
    names=[n for n, in A.execute("select name from sqlite_master where type='table' and name not like 'sqlite%' order by 1")]
    diff=[]
    for n in names:
        h=[]
        for d in (A,B):
            x=hashlib.sha256()
            for row in d.execute(f'select * from {n}'): x.update(repr(row).encode())
            h.append(x.digest())
        if h[0]!=h[1]: diff.append(n)
    print(g,len(names),'tables; differing:',diff)
    ra,rb=(d.execute('select * from build').fetchone() for d in (A,B)); c=[x[1] for x in A.execute('pragma table_info(build)')]
    print([n for n,x,y in zip(c,ra,rb) if x!=y])
