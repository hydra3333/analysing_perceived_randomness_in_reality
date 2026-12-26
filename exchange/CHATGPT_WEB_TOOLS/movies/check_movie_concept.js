// Independent arithmetic for the MV concept review, 27 December 2026.
// Run with node check_movie_concept.js. No files, history, random numbers or packages.
// Loops over invented masks and mathematical examples only. No study or viewer.
"use strict";
function check(yes) { if (!yes) throw Error("check failed"); }
const fmt = x => x.toFixed(6);
function choose(n,k) {
  if (k < 0 || k > n) return 0;
  let a=1;
  for (let i=1;i<=k;i++) a=a*(n-i+1)/i;
  return a;
}
function near(a,b,w) {
  return Math.max(Math.abs(Math.floor((a-1)/w)-Math.floor((b-1)/w)),
                  Math.abs((a-1)%w-(b-1)%w))<=1;
}
for(const [n,w,t] of [[35,5,303],[47,7,161]]) {
  const labels=Array.from({length:n},(_,i)=>i+1);
  const degrees=labels.map(i=>labels.filter(j=>i!==j && near(i,j,w)).length);
  const pairs=degrees.reduce((a,b)=>a+b,0);
  const out=[];
  for (let s=0;s<=1;s++) for (let h=0;h<=7-s;h++) {
    // Fix the box state s. Choose h neighbours and the rest from outside the closed neighbourhood.
    const exp=(t-1)*degrees.reduce((v,d)=>v+choose(d,h)*choose(n-1-d,7-s-h)/choose(n,7),0);
    out.push([s,h,exp]);
  }
  check(Math.abs(out.reduce((v,a)=>v+a[2],0)-(t-1)*n)<1e-6);
  console.log("n="+n+" visible frames="+t+" expected TOUCH per fair transition="+fmt(49*(pairs+n)/(n*n)));
  for(let s=0;s<=1;s++) console.log("  expected exposures, state="+s+" h=0.."+(7-s)+"  "+
    out.filter(r=>r[0]===s).map(r=>fmt(r[2])).join(" "));
}
// A balanced trade. The first, second and third choices encode three bits.
// Compare the even- and odd-parity groups of four sets, all legal 7-of-47.
const bags=[[],[]], counts=[new Map(),new Map()];
for(let m=0;m<8;m++) {
  const a=m&1,b=(m>>1)&1,c=(m>>2)&1,k=a^b^c;
  const s=[a?1:4,b?2:6,c?8:18,20,29,31,33];
  for(const i of s) for (const j of s) {
    const key=i+","+j;
    counts[k].set(key,(counts[k].get(key)||0)+1);
  }
  const left=new Set(s), sizes=[];
  while(left.size) {
    const stack=[left.values().next().value]; left.delete(stack[0]);
    let size=0;
    while(stack.length) {
      const i=stack.pop(); size++;
      for(const j of left) if(near(i,j,7)){ left.delete(j); stack.push(j); }
    }
    sizes.push(size);
  }
  bags[k].push([sizes.length,Math.max(...sizes)]);
}
for(const k of [0,1]) for (const [key,v] of counts[k]) check(counts[1-k].get(key)===v);
console.log("Equal counts for every label and pair. Mean groups, mean largest");
for(const k of [0,1]) console.log("  parity "+k+"  "+[0,1].map(j=>bags[k].reduce((s,r)=>s+r[j],0)/4).join(" "));
// Disjoint seven-box frames A, B, C. Query A with sigma=1, so distance squared is 0 or 14.
// Both histories have the same complete multiset and the same multiset of eligible contexts.
const v=Math.exp(-7),den=1+2*v;
for(const path of ["ABCA","ACBA"]) {
  const w=Array.from(path.slice(0,3),x=>x==="A"?1:v);
  const meanB=offset=>w.reduce((s,q,i)=>s+(path[i+offset]==="B"?q:0),0)/den;
  console.log(path+" weight on B in context average="+fmt(meanB(0))+" successor average="+fmt(meanB(1)));
}
// Integer comparison vs the strict floating comparison in invented_movie_2 at P=10.
// Centre coordinates use the same pad and coordinates as the HTML. Positive area only.
for(const [w,n] of [[5,35],[7,47]]){
  const hist={}; let first="";
  for(let i=0;i<n;i++) {
    const x=i%w,y=Math.floor(i/w),R=Math.SQRT1_2;
    let actual=0,exact=0;
    for(let b=0;b<90;b++) for(let a=0;a<(w+2)*10;a++) {
      const dx=Math.max(Math.abs((a+.5)/10-1-(x+.5))-.05,0);
      const dy=Math.max(Math.abs((b+.5)/10-1-(y+.5))-.05,0);
      const u=Math.max(Math.abs(2*a+1-20-(20*x+10))-1,0);
      const z=Math.max(Math.abs(2*b+1-20-(20*y+10))-1,0);
      if(dx*dx+dy*dy<R*R) actual++;
      if(u*u+z*z<200) exact++;
    }
    check(exact===180);
    hist[actual]=(hist[actual]||0)+1;
    if(!first && actual!==exact) first="box "+(i+1)+" has "+actual;
  }
  console.log("n="+n+" exact 180, movie floating mask sizes -> frequency "+JSON.stringify(hist)+" "+first);
}
// Default frame-to-frame intervals in the step logic. Count intervals, including arrival.
let held=0,sub=0,at=0,ticks=0;
while(!at) {
  ticks++;
  if(!sub && held<3){held++;continue;}
  held=0;
  sub++;
  if(sub>10){sub=0;at++;}
}
console.log("Intervals between draw arrivals="+ticks+", ideal seconds at 20 fps="+ticks/20);
