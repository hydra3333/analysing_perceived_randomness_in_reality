"""Independent AV and DB_MOVIE review of 7cec1cf1. Invented cases only.
python -I -B check_av.py <repo-root>   (Python 3, SciPy, NumPy, gcc, Node.js on Linux)
No simulation of a study or access to project databases. Compiles only the reviewed sizing source.
"""
import sys, math, tempfile, pathlib, subprocess, ctypes, itertools, runpy, ast, sqlite3
from types import SimpleNamespace
from fractions import Fraction
import numpy as np
from scipy.optimize import linear_sum_assignment as solve

root = pathlib.Path(sys.argv[1]).resolve()
src = root / 'exchange/CLAUDE_WEB_TOOLS/average_vectors'
dev = root / 'a_p_r_i_r_DEV'
db = dev / 'DB/system'
division = runpy.run_path(str(dev / 'src/evaluation/divisions.py'))['division']
C = math.comb

with tempfile.TemporaryDirectory() as tmp:
    adapter = pathlib.Path(tmp) / 'adapter.c'
    adapter.write_text("""
#define main original_main
#include "average_vectors.c"
#undef main
uint64_t test_land(int *a, double *x, double *y, int e){
  N=35; return land(a,x,y,7,5,e,0);
}
int test_points(int n,int m,int s){ N=n;return points(m,s); }
void test_pair(int *a,int *b,int *z){pair(a,b,5,0,z);}
""")
    binary = pathlib.Path(tmp) / 'adapter.so'
    subprocess.run(['gcc','-O2','-fPIC','-shared','-I',str(src),str(adapter),'-lm','-o',str(binary)],check=True)
    lib = ctypes.CDLL(str(binary))
    lib.test_land.restype=ctypes.c_uint64

for n,k in [(35,448),(47,235)]:
    game = 'POWERBALL' if n==35 else 'OZLOTTO'
    masses = {}
    print(game, 'forecasts',k,'LEADER',k-50)
    for m in range(8):
        # Drawn labels held fixed, count all possible tickets by class.
        for s in range(1 if n==35 else min(3,7-m)+1):
            count = C(7,m)*C(28,7-m) if n==35 else C(7,m)*C(3,s)*C(37,7-m-s)
            div = division(game,m,powerball_match=1) if n==35 else division(game,m,supplementary_matches=s)
            score = 0 if not div else (10-div if n==35 else 8-div)*(1+(div==1))
            assert score==lib.test_points(n,m,s)
            masses[m,s] = (Fraction(count,C(n,7)),score)
    assert sum(p for p,_ in masses.values())==1
    mean=sum(p*z for p,z in masses.values())
    print('points match evaluator, mean',mean,'=',round(float(mean),9),
          'total',round(float(k*mean),3),'wins',round(float(k*sum(p for p,z in masses.values() if z)),3))
    if n==47:
        print('four mains reciprocal',round(1/float(sum(p for (m,s),(p,z) in masses.items() if m==4)),4))
    for typ in ['hits','points']:
        a=np.zeros(19)
        for (m,s),(p,z) in masses.items():
            a[m if typ=='hits' else z]+=float(p)
        for size in [k,k-50]:
            pmf=np.array([1.])
            for _ in range(size):
                pmf=np.convolve(pmf,a)
            tail=pmf[::-1].cumsum()[::-1]
            cut=next(i for i,x in enumerate(tail) if x<=.05)
            print(typ,size,'smallest total with upper tail <= .05',cut,
                  'tail at cut/one lower',round(tail[cut],6),round(tail[cut-1],6))

def coord(num):
    return ((num-1)%5,(num-1)//5)

def costs(a,b,t):
    return sum(math.dist((*coord(i),0),(*coord(j),t)) for i,j in zip(a,b))

pairs=list(itertools.combinations(range(1,31),2))
def reversal():
    for a in pairs:
        for b in pairs:
            if set(a)&set(b): continue
            v=[costs(a,b,0),costs(a,b[::-1],0),costs(a,b,1),costs(a,b[::-1],1)]
            if v[0]<v[1]-1e-8 and v[2]>v[3]+1e-8: return a,b,v
a,b,v=reversal()
print('2D vs 3D reversal (five more repeats 31..35 held)',a,b,'direct/swapped',np.round(v,6))

ii=ctypes.c_int*7
dd=ctypes.c_double*7
def labels(m):return [j+1 for j in range(35) if m>>j&1]
grid=np.array([coord(i) for i in range(1,36)],dtype=float)
def check(old,now,x,edge):
    # Drawn-order trails. Intervening frames can repeat old exactly.
    assert not set(old)&set(now)
    at=grid[np.array(now)-1]
    d=(at-grid[np.array(old)-1])/x
    goal=at+d
    goal=(goal+.5)%[5,7]-.5 if edge==0 else np.clip(goal,[0,0],[4,6])
    dist=np.linalg.norm(goal[:,None]-grid,axis=-1)
    mask=lib.test_land(ii(*(np.array(now)-1)),dd(*d[:,0]),dd(*d[:,1]),edge)
    chosen=labels(mask)
    actual=dist[:,np.array(chosen)-1]
    opt=dist[solve(dist)].sum()
    found=actual[solve(actual)].sum()
    if found>opt+1e-8:
        print('strict loss',edge,'0 wrap 1 stop, x',x,old,now)
        print('C set',chosen,'true cost %.9f'%found,'optimal example',sorted((solve(dist)[1]+1).tolist()),'cost %.9f'%opt)
        return True
    return False
# 3 draws repeating old, then now: drawn-order pairing, no common label in final step.
assert check([20,18,22,1,25,19,23],[21,9,8,29,5,31,2],3,0)
# Symmetric two-way tie. Five common balls locked.
arr=[1,7,31,32,33,34,35]
to=[2,6,31,32,33,34,35]
z=ii()
lib.test_pair(ii(*(i-1 for i in arr)),ii(*(i-1 for i in to)),z)
print('C first two destinations:',[to[list(z).index(k)] for k in [0,1]])
js=(db/'movie_page.txt').read_text('ascii')
section=js[js.index("function match("):js.index("// Where a board")]
node="""const DRAWN=7,HELD=1e5,COST={distance:d=>d,squares:d=>d*d,greatest:d=>-d};
const $=id=>({checked:true,value:'distance'});
"""+section+"""
const coord=n=>[(n-1)%5+.5,Math.floor((n-1)/5)+.5];
for (const b of [[2,6,31,32,33,34,35],[6,2,31,32,33,34,35]]){
 const pairing=match([1,7,31,32,33,34,35].map(coord),b.map(coord));
 console.log('movie first two destinations:',pairing.slice(0,2).map(j=>b[j]).join(' '));
}
"""
print(subprocess.check_output(['node','-e',node],text=True).strip())

# Isolate the unmodified exporter function from launcher imports. Tiny four-table-style fixture.
tree=ast.parse((db/'db_movie.py').read_text('ascii'))
tree.body=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=='game_facts']
context={'MAIN':'MAIN','SHOWN_NAMES':{'POWERBALL':'Powerball'},'FIRST_LAYOUTS':{'POWERBALL':'7x5'},'NotMade':ValueError}
exec(compile(tree,'db_movie.py','exec'),context)
con=sqlite3.connect(':memory:')
con.executescript("""CREATE TABLE game(gam_first_drw_number);
INSERT INTO game VALUES(1144);
CREATE TABLE barrel(bar_low,bar_high,bar_drawn_count,bar_id);
INSERT INTO barrel VALUES(1,35,7,'MAIN');
CREATE TABLE drawn_number(dnm_drw_number,dnm_number,dnm_role,dnm_drawn_order);""")
fake=SimpleNamespace(execute=con.execute,found=SimpleNamespace(path=pathlib.Path('fixture.sqlite')),
                     facts={'bld_gam_id':'POWERBALL','bld_last_drw_number':1145})
for t in [1144,1145,1147]:
    con.executemany("INSERT INTO drawn_number VALUES(?,?,'MAIN',?)",[(t,j,j) for j in range(1,8)])
print('Synthetic edited DB, declared 1144..1145, actual page IDs:',
      [row[0] for row in context['game_facts'](fake)['draws']])
con.close()

# Single invented prefix of 56 draws and one next fixture. Observe the existing sizing code's first LEADER decision.
# Keep all MAIN draws including their order fixed. Replace only the three evaluator-only Oz supplementaries.
# Instrumentation prints forecast masks and the existing per-edge leader, without changing selection.
raw=(src/'average_vectors.c').read_text()
def prepend(s,token,observation):
    assert s.count(token)==1
    return s.replace(token,observation+'\n'+token)
raw=prepend(raw,'static int up[MAXT][D];',"""
if(getenv("OTHER_EXTRAS")) for(int t=0;t<T;t++){
    extra[t]=0;
    for(int b=0; __builtin_popcountll(extra[t])<3;b++)
        if(!(drawn[t]>>b&1)) extra[t]|=1ull<<b;
}
""")
raw=prepend(raw,'int m = __builtin_popcountll(f & drawn[t + 1]);',"""
if(t==55)printf("MASK %d %d %llu\\n", e, L*25+P*5+x-1, (unsigned long long)f);
""")
raw=prepend(raw,'lead += all[b * MAXT + t];','printf("PICK %d %d %d\\n", k,e,b);')
with tempfile.TemporaryDirectory() as tmp:
    source=pathlib.Path(tmp)/'trace.c'
    trace=source.with_suffix('')
    source.write_text(raw)
    subprocess.run(['gcc','-O2',str(source),'-lm','-o',str(trace)],check=True)
    def observe(other):
        lines=subprocess.check_output([str(trace),'47','57','1','11','0','0'],text=True,env=other,
                                      stderr=subprocess.DEVNULL).splitlines()
        masks,picks={},{}
        for line in lines:
            if line.startswith(('MASK','PICK')):
                kind,a,b,c=line.split()
                (masks if kind=='MASK' else picks)[int(a),int(b)]=int(c)
        return masks,picks
    masks,picks=observe({})
    changed,alternate=observe({'OTHER_EXTRAS':'1'})
    assert masks==changed and len(masks)==600
    print('Oz, forecast 51. All 600 component masks unchanged. Zero-based winning indices within edge.')
    for k in [0,1]:
        for e in [0,1]:
            b=picks[k,e]
            c=alternate[k,e]
            print(('hits','points')[k],('wrap','stop')[e],b,c,'leader forecast changed',masks[e,b]!=masks[e,c])
