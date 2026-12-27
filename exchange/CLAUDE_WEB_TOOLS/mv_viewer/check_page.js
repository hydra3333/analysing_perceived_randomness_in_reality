// Check the viewer's page in a real browser (Playwright). Invented draws only.
// Run: node check_page.js <page>.html <picture>.png
const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1000,height:760},acceptDownloads:true});
const err=[],net=[];p.on('pageerror',e=>err.push(e.message));p.on('request',r=>{if(!/^(file|blob|data):/.test(r.url()))net.push(r.url())});
await p.goto('file://'+process.argv[2]);let bad=0;const ok=(w,g)=>{if(!g)bad++;console.log((g?'PASS':'FAIL')+': '+w)};
const t=s=>p.locator(s).textContent();
ok('starts with invented draws, not playing: '+await t('#banner'),/^INVENTED/.test(await t('#banner'))&&await t('#play')==='Play');
const one=await p.evaluate(()=>JSON.stringify(D));await p.fill('#seed','2');await p.dispatchEvent('#seed','change');const two=await p.evaluate(()=>JSON.stringify(D));
await p.fill('#seed','1');await p.dispatchEvent('#seed','change');ok('an invented movie comes back by its number',one!==two&&one===await p.evaluate(()=>JSON.stringify(D)));
const fair=await p.evaluate(()=>{const c=new Array(TOP+1).fill(0);let n=0;for(let s=1;s<=300;s++)for(const d of invented(s,40)){n++;for(const v of d.slice(1))c[v]++}const e=n*EACH/TOP;return c.slice(1).reduce((a,v)=>a+(v-e)**2/e,0)/(TOP-EACH)});
ok('invented draws use every number about equally (figure near 1): '+fair.toFixed(2),fair>.4&&fair<1.8);
await p.selectOption('#show','real');ok('real draws: '+await t('#banner'),/^REAL/.test(await t('#banner')));
const a=await p.evaluate(()=>[D[0][0],D[D.length-1][0],GIVEN.draws.length]);
await p.click('#play');await p.waitForTimeout(2000);const n=await p.evaluate(()=>{return (at-lo)*14+(sub?3+sub:held)});ok('plays at about 20 a second: '+n+' steps in 2 s',n>32&&n<44);
await p.fill('#fps','1');await p.waitForTimeout(100);const s0=await p.evaluate(()=>(at-lo)*14+(sub?3+sub:held));await p.waitForTimeout(3000);ok('and at 1 a second',Math.abs(await p.evaluate(()=>(at-lo)*14+(sub?3+sub:held))-s0-3)<=1);await p.fill('#fps','60');
await p.fill('#from',String(a[0]+100));await p.dispatchEvent('#from','change');await p.fill('#to',String(a[0]+102));await p.dispatchEvent('#to','change');
ok('a range starts at its first draw: '+await t('#posv'),await t('#posv')==='Draw '+(a[0]+100));
await p.click('#play');await p.waitForTimeout(1500);ok('and stops at its last: '+await t('#posv'),await t('#posv')==='Draw '+(a[0]+102)&&await t('#play')==='Play');
await p.fill('#to','99999');await p.dispatchEvent('#to','change');ok('a last draw beyond the page is brought back to '+a[1],await p.inputValue('#to')===String(a[1]));
await p.click('#full');await p.click('#next');await p.click('#next');await p.click('#back');await p.click('#note');await p.keyboard.type('a face in the clouds');
const note=await p.inputValue('#notes');ok('a note: '+note,note.includes('REAL')&&note.includes('pairing least distance, repeats stand still')&&note.endsWith('a face in the clouds'));
const [d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);ok('the notes save as '+d.suggestedFilename(),require('fs').readFileSync(await d.path(),'utf8')===note);
await p.reload();ok('the notes are still there after a reload',await p.inputValue('#notes')===note);
// The movie must stay where it is while it plays (the owner's finding, 27 December): its place is read at every step of
// four draws, in five window widths and every layout. "place" is its left edge, its top and its width.
const still=await (async()=>{let moved=0,seen=0;const all=await p.evaluate(()=>[...$('lay').options].map(o=>o.value));for(const w of [700,1000,1280,1600,1920]){await p.setViewportSize({width:w,height:900});
for(const l of all){await p.selectOption('#lay',l);const r=await p.evaluate(()=>{go(lo+97);const set=new Set();let n=0;for(let i=0;i<56;i++){on=true;step();draw();set.add(boards.map(q=>{const b=q.cv.getBoundingClientRect();return [b.left,b.top,b.width,b.height].join()}).join());n++}on=false;return [set.size,n]});moved+=r[0]-1;seen+=r[1]}}
await p.setViewportSize({width:1280,height:820});return [moved,seen]})();ok('the movie stays in one place while it plays: '+still[1]+' steps looked at, '+still[0]+' other places seen',still[0]===0);
await p.evaluate(()=>{$('lay').value=GIVEN.layout.join('x');$('lay').onchange();go(lo+3)});const px=()=>p.evaluate(()=>{const n=D[at][1]-1,c=$('mv'),s=c.width/(COLS+2);return [...c.getContext('2d').getImageData((n%COLS+1.12)*s,(Math.floor(n/COLS)+1.12)*s,1,1).data].join()});
await p.uncheck('#cir');await p.uncheck('#blo');ok('with circles and blobs both off, the drawn boxes are coloured',await px()==='181,212,244,255');await p.check('#cir');await p.check('#blo');
// Pairing: every rule, repeats held or not, against all 5,040 pairings of 25 pairs of draws in three layouts.
const pairs=await p.evaluate(()=>{const ways=[];const go2=(done,left)=>{if(!left.length){ways.push(done);return}left.forEach((v,i)=>go2([...done,v],left.filter((_,k)=>k!==i)))};go2([],[0,1,2,3,4,5,6]);
const value={distance:d=>d,squares:d=>d*d,greatest:d=>-d},out=[];for(const lay of [GIVEN.layout.join('x'),'1x'+TOP,TOP+'x1'])for(const still of [true,false])for(const way of ['distance','squares','greatest','drawn']){$('lay').value=lay;layout();$('still').checked=still;$('way').value=way;pair=[];
let good=0,stood=0,twice=0;for(let k=0;k<25;k++){const a=F[k],b=F[k+1],m=match(a,b),d=(i,j)=>Math.hypot(a[i][0]-b[j][0],a[i][1]-b[j][1]);const rep=a.filter(p=>b.some(q=>q[0]===p[0]&&q[1]===p[1])).length,zero=w=>w.filter((j,i)=>d(i,j)===0).length;twice+=rep;stood+=zero(m);
const whole=new Set(m).size===7;if(way==='drawn'){const rest=m.filter((j,i)=>!(still&&d(i,j)===0));good+=whole&&rest.every((j,i)=>!i||j>rest[i-1])&&(still||m.every((j,i)=>j===i));continue}
const sum=w=>w.reduce((s,j,i)=>s+value[way](d(i,j)),0);let best=1e9;for(const w of ways)if(!still||zero(w)===rep)best=Math.min(best,sum(w));good+=whole&&Math.abs(sum(m)-best)<1e-6}
out.push({lay,still,way,good,stood,twice})}$('lay').value=GIVEN.layout.join('x');$('still').checked=true;$('way').value='distance';layout();return out});
ok('every rule of pairing gives the best there is: '+pairs.length+' settings, 25 pairs of draws each',pairs.every(r=>r.good===25));
ok('ticked, every number drawn twice running stands still: '+pairs.filter(r=>r.still).map(r=>r.stood+' of '+r.twice).join(', '),pairs.every(r=>!r.still||r.stood===r.twice)&&pairs[0].twice>0);
console.log('      not ticked, first layout: '+pairs.filter(r=>!r.still).slice(0,4).map(r=>r.way+' '+r.stood+' of '+r.twice).join(', '));
const looks=await p.evaluate(()=>{const still=[],moving=[];for(const w of ['distance','squares','drawn','greatest']){$('way').value=w;$('way').onchange();go(lo+5);still.push($('mv').toDataURL());sub=5;draw();moving.push($('mv').toDataURL())}$('way').value='distance';$('way').onchange();return [new Set(still).size,new Set(moving).size]});
ok('the picture of a real draw is the same whatever the pairing; only the movement differs',looks[0]===1&&looks[1]>1);
// Five in a row, and eight in two rows: the right ones; every circle of every board where ITS layout puts it, at real draws
// and between them.
for(const [kind,names1,names2] of [['row','4x9 5x7 6x6 7x5 9x4','5x10 6x8 7x7 8x6 10x5'],['two','3x12 4x9 5x7 6x6 7x5 9x4 12x3 18x2','4x12 5x10 6x8 7x7 8x6 10x5 12x4 16x3']]){
await p.setViewportSize({width:1920,height:950});await p.selectOption('#lay',kind);
const five=await p.evaluate(()=>({names:boards.map(b=>b.shape).join(' '),game:GIVEN.game,low:Math.max(...boards.map(b=>b.cv.getBoundingClientRect().bottom)),right:Math.max(...boards.map(b=>b.cv.getBoundingClientRect().right))}));
ok('the right ones, all on a 1920 by 950 window: '+five.names,five.names===(five.game==='POWERBALL'?names1:names2)&&five.low<=950&&five.right<=1920);
const right=await p.evaluate(()=>{let bad=0,seen=0,alike=0;const own=(n,c)=>[(n-1)%c+.5,Math.floor((n-1)/c)+.5],key=v=>v.map(q=>q.map(z=>z.toFixed(6)).join()).sort().join(' ');
for(const way of ['distance','squares','drawn','greatest']){$('way').value=way;$('way').onchange();for(let k=0;k<12;k++){const moves=[];for(const s of [0,5]){at=lo+k;sub=s;draw();const t=s/(+$('mid').value+1);
for(const b of boards){use(b);const A=D[at].slice(1).map(n=>own(n,b.COLS)),B=D[at+1].slice(1).map(n=>own(n,b.COLS)),m=match(A,B);const want=A.map((p,i)=>s?[p[0]+(B[m[i]][0]-p[0])*t,p[1]+(B[m[i]][1]-p[1])*t]:p);seen++;if(key(spots())!==key(want))bad++;
if(s)moves.push(m.join())}}alike+=new Set(moves).size===1}}$('way').value='distance';$('way').onchange();go(lo);return [bad,seen,alike]});
ok('each board shows the same draw in its own layout with its own movement: '+right[1]+' pictures, '+right[0]+' wrong',right[0]===0);
await p.click('#next');await p.click('#note');const fiveNote=await p.inputValue('#notes');ok('a note names them',fiveNote.includes('layout '+five.names+';'));
const quick=await p.evaluate(async()=>{$('fps').value=20;on=false;$('play').click();const a=at*14+(sub?3+sub:held),t=performance.now();while(performance.now()-t<3000)await new Promise(requestAnimationFrame);const n=at*14+(sub?3+sub:held)-a;on=false;draw();return n});ok('together they still play at about 20 a second: '+quick+' steps in 3 s',quick>48&&quick<64)}
const big=await p.evaluate(()=>{const w=()=>$('screen').getBoundingClientRect().width,out=[w()];for(const v of [70,30,100]){$('big').value=v;$('big').oninput();out.push(w())}return out});
ok('the size of the picture can be made smaller and comes back: widths '+big.map(Math.round).join(', '),big[1]<big[0]*.8&&big[2]<big[1]&&big[3]===big[0]);
await p.selectOption('#lay',await p.evaluate(()=>GIVEN.layout.join('x')));await p.setViewportSize({width:1280,height:820});
const lays=await p.evaluate(()=>[...$('lay').options].map(o=>o.value));let drawn=0;for(const l of lays){await p.selectOption('#lay',l);drawn+=await p.evaluate(()=>{sub=5;draw();return boards.every(({cv:c})=>c.width>0&&c.offsetParent&&c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(v=>v>0))})}ok('every layout draws: '+lays.join(' '),drawn===lays.length);
await p.selectOption('#lay',await p.evaluate(()=>GIVEN.layout.join('x')));await p.selectOption('#show','real');await p.evaluate(()=>go(lo+3));await p.screenshot({path:process.argv[3]});
ok('no fault, and nothing asked of the network',!err.length&&!net.length);if(err.length)console.log(err);console.log(bad?bad+' FAILED':'ALL PASS');await b.close();process.exitCode=bad?1:0})()
