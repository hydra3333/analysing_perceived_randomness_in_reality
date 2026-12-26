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
const note=await p.inputValue('#notes');ok('a note: '+note,note.includes('REAL')&&note.endsWith('a face in the clouds'));
const [d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);ok('the notes save as '+d.suggestedFilename(),require('fs').readFileSync(await d.path(),'utf8')===note);
await p.reload();ok('the notes are still there after a reload',await p.inputValue('#notes')===note);
// The movie must stay where it is while it plays (the owner's finding, 27 December): its place is read at every step of
// four draws, in five window widths and every layout. "place" is its left edge, its top and its width.
const still=await (async()=>{let moved=0,seen=0;const all=await p.evaluate(()=>[...$('lay').options].map(o=>o.value));for(const w of [700,1000,1280,1600,1920]){await p.setViewportSize({width:w,height:900});
for(const l of all){await p.selectOption('#lay',l);const r=await p.evaluate(()=>{go(lo+97);const set=new Set();let n=0;for(let i=0;i<56;i++){on=true;step();draw();const b=$('mv').getBoundingClientRect();set.add([b.left,b.top,b.width].join());n++}on=false;return [set.size,n]});moved+=r[0]-1;seen+=r[1]}}
await p.setViewportSize({width:1280,height:820});return [moved,seen]})();ok('the movie stays in one place while it plays: '+still[1]+' steps looked at, '+still[0]+' other places seen',still[0]===0);
await p.evaluate(()=>{$('lay').value=GIVEN.layout.join('x');$('lay').onchange();go(lo+3)});const px=()=>p.evaluate(()=>{const n=D[at][1]-1,c=$('mv'),s=c.width/(COLS+2);return [...c.getContext('2d').getImageData((n%COLS+1.12)*s,(Math.floor(n/COLS)+1.12)*s,1,1).data].join()});
await p.uncheck('#cir');await p.uncheck('#blo');ok('with circles and blobs both off, the drawn boxes are coloured',await px()==='181,212,244,255');await p.check('#cir');await p.check('#blo');
const lays=await p.evaluate(()=>[...$('lay').options].map(o=>o.value));let drawn=0;for(const l of lays){await p.selectOption('#lay',l);drawn+=await p.evaluate(()=>{sub=5;draw();const c=$('mv');return c.width>0&&c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(v=>v>0)})}ok('every layout draws: '+lays.join(' '),drawn===lays.length);
await p.selectOption('#lay',await p.evaluate(()=>GIVEN.layout.join('x')));await p.selectOption('#show','real');await p.evaluate(()=>go(lo+3));await p.screenshot({path:process.argv[3]});
ok('no fault, and nothing asked of the network',!err.length&&!net.length);if(err.length)console.log(err);console.log(bad?bad+' FAILED':'ALL PASS');await b.close();process.exitCode=bad?1:0})()
