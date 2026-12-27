"""Independent review checks at 8172b911. Linux, invented fixtures only.
python -I -B exchange/CHATGPT_WEB_TOOLS/average_vectors/review_v04.py
Needs Python 3.11+, gcc, numpy. Uses an isolated temporary directory.
"""
import math
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'exchange/CLAUDE_WEB_TOOLS/average_vectors'
sys.path.insert(0, str(ROOT / 'a_p_r_i_r_DEV/deploy'))
import db_lists

def fair(n, draws):
    # Mark seven positions among n. In Oz three of the non-mains are supplementary.
    hits, pts = np.zeros(8), np.zeros(19)
    for h in range(8):
        for s in range(1 if n == 35 else 4):
            if h+s > 7:
                continue
            a = 0 if n == 35 else 3
            p = math.comb(7,h)*math.comb(a,s)*math.comb(n-7-a,7-h-s)/math.comb(n,7)
            hits[h] += p
            score = ([0,0,1,2,4,5,7,18][h] if n == 35 else
                     [0,0,0,int(s>0),2,3+(s>0),5+(s>0),14][h])
            pts[score] += p
    for label,law in [('hits',hits),('points',pts)]:
        v = np.array([1.0])
        for _ in range(draws):
            v = np.convolve(v,law)
        assert abs(v.sum()-1)<1e-10
        tail = v[::-1].cumsum()[::-1]
        k = next(i for i,z in enumerate(tail) if z<=.05)
        print(n,draws,label,'inclusive 5% cut',k,'tails below/at cut',f'{tail[k-1]:.6f}',f'{tail[k]:.6f}')

def check_walk(program,n,T,seed):
    def run(*args):
        return subprocess.run([str(program),*map(str,args)],check=True,capture_output=True,text=True).stdout.splitlines()
    rows = run(n,T,1,seed,0,0,'MASKS')
    d, m, f = [], {}, {}
    for line in rows:
        w = line.split()
        if w[0]=='DRAW':
            z = list(map(int,w[2:]))
            assert len(set(z))==len(z)==(7 if n==35 else 10) and min(z)>=1 and max(z)<=n
            d.append(tuple(sum(1<<(j-1) for j in a) for a in (z[:7],z[7:])))
        if w[0]=='MASK':
            i,t,b=map(int,w[1:])
            assert b.bit_count()==7 and b>>n==0
            m[i,t]=b
        if w[0]=='FOLLOW':
            t,a,b=map(int,w[1:])
            f[t]=(a,b)
    M=500 if n==35 else 600
    sums=[[0,0] for i in range(M)]
    totals=[0]*4
    last=[0,0]
    diff=0
    def score(mask):
        h=(mask&d[t][0]).bit_count()
        s=int(bool(mask&d[t][1]))
        return h, ([0,0,1,2,4,5,7,18] if n==35 else [0,0,0,s,2,3+s,5+s,14])[h]
    for t in range(6,T):
        if t>=56:
            a,b=(max(range(M),key=lambda i:(sums[i][j],sums[i][1-j],-i)) for j in (0,1))
            assert f[t]==(a,b)
            diff+=a!=b
            totals=[v+w for v,w in zip(totals,score(m[a,t])+score(m[b,t]))]
        last=[v+w for v,w in zip(last,score(d[t-1][0]))]
        for i in range(M):
            h,p=score(m[i,t])
            sums[i][0]+=h
            sums[i][1]+=p
    assert sorted(f)==list(range(56,T))
    observed=list(map(int,run(n,T,1,seed,0,0)[0].split()))
    assert [max(x) for x in zip(*sums)]+totals+last+[diff]==observed
    print(n,'sets verified/rescored',M*(T-6),'extra masks beyond cutoff',sum(t==T for i,t in m),
          'two choices matched on',len(f),'targets. Matched full C summary',observed)
    if n==35:
        batched=run(n,T,2,seed,0,0)
        print('Batch row 2 equals standalone seed+1?',batched[1]==run(n,T,1,seed+1,0,0)[0])

def edge(program):
    # Fresh seed and smaller sample. Aggregate by legal category ourselves.
    x=subprocess.run([str(program),'35','454','20','308','0','0','SPACE'],capture_output=True,text=True,check=True)
    shapes=[(r,math.ceil(35/r)) for r in range(1,35) if math.ceil(35/math.ceil(35/r))==r]
    first=shapes.index((7,5))*50
    counts={}
    for line in x.stdout.splitlines():
        if line.startswith('SPACE'):
            m,s,b,k,_=map(int,line.split()[1:])
            if b and s==2:
                counts[m,b]=k
    for label,off in [('least, x=2',2),('greatest, x=1',30),('together, x=5',48)]:
        for e,name in enumerate(['wrap','stop']):
            z=[0]*3
            for j in range(35):
                z[int(j%5 in (0,4))+int(j//5 in (0,6))]+=counts[first+off+e,j+1]
            assert sum(z)==20*448*7
            print('7x5 given',label,name,'inside/edge/corner ratios',*[round(35*k/sum(z)/b,3) for k,b in zip(z,(15,16,4))])

def trial():
    db=sqlite3.connect(':memory:')
    db.executescript((SRC/'trial_schema.sql').read_text())
    db.execute("INSERT INTO layout VALUES('7x5',7,5,0,NULL)")
    db.execute("INSERT INTO combination VALUES(0,'k','APART','7x5','DIST',1,'STOPS')")
    for n in range(1,8):
        db.execute("INSERT INTO landing VALUES(0,7,?,?,0,0,0,0,?,?)",(n,n,n,n))
        for t in range(2,7):
            db.execute("INSERT INTO link VALUES('7x5','DIST',?,?,?,0)",(t,n,n))
    def test():
        return db.execute("""SELECT count(*), coalesce(sum(from_number<>lnd_trail_start),0)
            FROM v_trail v JOIN landing l ON v.lnd_number=l.lnd_number
            AND v.lnd_target=l.lnd_target AND l.lnd_cmb_id=0""").fetchone()
    before=test()
    db.execute("DELETE FROM link WHERE lnk_drw_number=2 AND lnk_number=1")
    print('x=1 trail rows, wrong starts before and after removing unused 5th link',before,test())
    assert before==(7,0) and test()==(6,0)
    db.close()

def lists(root):
    db=root/'DB'
    (db/'AV').mkdir(parents=True)
    (db/'system').mkdir()
    (db/'DB_INSTALL_PROJECT.ini').write_text('[Folders]\nsystem\nAV\n[Files]\nDB_INSTALL_PROJECT.ini\n')
    for s in ['AV/check.py','AV/chance.csv','AV/not.sqlite','AV_local.sqlite','AV_report.html']:
        (db/s).write_text('fixture')
    p,o=db_lists.read_both(root)
    assert not p.faults and not o.faults
    before=db_lists.digests_of(root,p)
    (db/'AV/chance.csv').write_text('changed')
    assert before!=db_lists.digests_of(root,p)
    print('Real list reader, synthetic tree',p.files,'chance edit changes digests')
    (db/'DB_INSTALL_OWNER.ini').write_text('[Folders]\nAV\n')
    assert db_lists.read_both(root)[1].faults
    print('Owner list overlap refused')


def geometry(root):
    # Exercise the C routines directly. Program's labels are zero based.
    adapter=root/'geometry.c'
    adapter.write_text(r"""
#define main av_program
#include "av_walk.c"
#undef main
int main(void) {
    N = 35;
    int old[] = {19,17,21,0,24,18,22}, now[] = {20,8,7,28,4,30,1};
    int from[7], wx[7], wy[7], want[7], final[7], flags[7];
    double x[7], y[7];
    pair(old,now,5,2,from);
    for(int i=0;i<7;i++){
        wx[i]=now[i]%5-old[from[i]]%5;
        wy[i]=now[i]/5-old[from[i]]/5;
    }
    land(now,wx,wy,3,7,5,0,want,final,x,y,flags);
    for(int i=0;i<7;i++) printf("%d ",final[i]+1);
    printf("\n");
    int a[]={0,6,30,31,32,33,34},b[]={1,5,30,31,32,33,34};
    int tie=pair(a,b,5,0,from);
    printf("%d %d %d\n",tie,from[0],from[1]);
    return 0;
}
""")
    exe=root/'geometry'
    subprocess.run(['gcc','-O2','-I',str(SRC),str(adapter),'-lm','-o',str(exe)],check=True)
    result,tie=subprocess.check_output([str(exe)],text=True).splitlines()
    chosen=sorted(map(int,result.split()))
    assert chosen==[3,4,5,9,25,32,35] and tie=='1 0 1'
    print('C regression AV-2',chosen,'and geometric tie 1->2, 7->6 passed')

def distribution():
    # One illustration of why an AV-A step can point inward from a boundary.
    old=[1,6,11,16,21,26,31]
    now=[1,5,10,15,20,25,30]
    dx=sum((b-1)%5-(a-1)%5 for a,b in zip(old,now))/7
    print('7x5 shared step at box 1: dx',round(dx,6),'wanted column (zero-based)',round(dx))
    # Duplicated class moments cannot generally be inferred from box moments.
    for counts in (np.array([[0,0,2,2],[2,2,0,0]]),np.array([[0,2,0,2],[2,0,2,0]])):
        print('Individual sums / sums of squares',counts.sum(0).tolist(),(counts**2).sum(0).tolist(),
              'first two together, sum of squares',int((counts[:,:2].sum(1)**2).sum()))

with tempfile.TemporaryDirectory() as temp:
    root=Path(temp)
    program=root/'av_walk'
    subprocess.run(['gcc','-O2',str(SRC/'av_walk.c'),'-lm','-o',str(program)],check=True)
    for n,T,seed in [(35,454,51),(47,241,53)]:
        fair(n,T-56)
        check_walk(program,n,T,seed)
    geometry(root)
    distribution()
    edge(program)
    trial()
    lists(root)
print('Done. Diagnostic discrepancies above are intentional observations.')
