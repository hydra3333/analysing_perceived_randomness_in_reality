"""Review a9a5c82d. Python 3 + Node.js, no browser. Invented databases only.
python -I -B check_mv_review.py path/to/exchange/CLAUDE_WEB_TOOLS/mv_viewer
"""
from pathlib import Path
import sqlite3, sys, runpy, random
import subprocess, json

tool = runpy.run_path(str(Path(sys.argv[1]) / 'draws_as_movies.py'))

def page_for(seed, whole=False, short=False):
    db = sqlite3.connect(':memory:')
    db.executescript("""CREATE TABLE game(gam_id,gam_first_drw_number);
    CREATE TABLE build(bld_last_drw_number);
    CREATE TABLE barrel(bar_id,bar_low,bar_high,bar_drawn_count);
    CREATE TABLE drawn_number(dnm_drw_number,dnm_role,dnm_number);""")
    db.execute("INSERT INTO game VALUES (?,?)",(name,start))
    db.execute("INSERT INTO build VALUES (?)",(end-1 if short else end+4,))
    db.execute("INSERT INTO barrel VALUES ('MAIN',1,?,7)",(n,))
    a,b=random.Random(101),random.Random(seed)
    for i in range(start,end+5):
        nums=(a if i<=end else b).sample(range(1,n+1),7)
        db.executemany("INSERT INTO drawn_number VALUES (?,'MAIN',?)",[(i,v) for v in nums])
        db.execute("INSERT INTO drawn_number VALUES (?,'OTHER',99)",(i,))
    db.commit()
    db.execute('PRAGMA query_only=ON')
    facts=tool['read_draws'](db,whole)
    db.close()
    assert all(len(d)==8 and max(d[1:])<=n for d in facts['draws'])
    return tool['make_page'](facts),facts['draws'][-1][0]

# Evaluate only the reviewed template from a9a5c82d. Stub controls and canvas, record alpha and state.
js=r"""
const pages=JSON.parse(require('fs').readFileSync(0,'utf8')),store=new Map();
function run(html,action){
 const elems={},window={devicePixelRatio:1},requestAnimationFrame=()=>{};
 const localStorage={getItem:k=>store.get(k),setItem:(k,v)=>store.set(k,v)};
 function Option(text,value){this.value=value}
 class Path2D{moveTo(){} lineTo(){} closePath(){}}
 const ctx=new Proxy({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),
 putImageData:a=>ctx.alpha=a.data.filter((x,i)=>i%4===3&&x>0).length},{get:(o,k)=>o[k]||(()=>{})});
 function el(){return {value:'',style:{},add(o){if(!this.value)this.value=o.value},getContext:()=>ctx,focus(){},setSelectionRange(){}}}
 const document={getElementById:id=>elems[id]||(elems[id]=el()),createElement:el};
 for(const id of ['cir','blo'])document.getElementById(id).checked=true;
 for(const [id,v] of Object.entries({mid:10,hold:3,fps:20,pct:50,seed:1}))document.getElementById(id).value=String(v);
 eval(html.split('<script>')[1].split('</script>')[0]+"\n$('show').value='real';$('show').onchange();"+action);
}
run(pages[0],`
go(hi-1);$('to').value=99999;range();$('pct').value=85;sub=1;draw();$('note').onclick();
console.log('85% fill note:', $('notes').value);
on=true;for(let i=0;i<40&&on;i++)step();draw();
console.log('range end',D[hi][0],where(),'running',on);
console.log('single circle alpha counts',[...new Set(Array.from({length:TOP},(_,i)=>{
 shade([[i%COLS+.5,Math.floor(i/COLS)+.5]]);return ctx.alpha}))]);
$('cir').checked=$('blo').checked=false;draw();console.log('both layers off',where(),$('banner').textContent);
`);
run(pages[1],"go(hi);$('note').onclick()");
run(pages[0],"console.log('first page with same storage, last note:', $('notes').value.split('\\n').pop())");
"""
for name,start,end,n in [('POWERBALL',1144,1446,35),('OZLOTTO',1474,1634,47)]:
    first,stop=page_for(11)
    assert stop==end and first==page_for(12)[0] and page_for(11,True)[0]!=page_for(12,True)[0]
    print(name,'reserve independence PASS, first ends',stop,'short DB accepted through',page_for(11,short=True)[1],flush=True)
    subprocess.run(['node','-e',js],input=json.dumps([first,page_for(11,True)[0]]),text=True,check=True)
