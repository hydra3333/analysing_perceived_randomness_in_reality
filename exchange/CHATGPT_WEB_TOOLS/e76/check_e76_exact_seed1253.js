// E76 exact arithmetic check, seed 1253, re-executed for the owner on 17 December 2026.
// Run: node check_e76_exact_seed1253.js
// Independent transcription/oracle, not an execution of imported project code.
// LCG invented cases are not a fair-draw simulation or a power study.
// Compares rational fields, G and raw V; no float-output or timing claim.
function checkE76() {
  // Invented histories only. No repository imports, file access or network.
  // Direct vector oracle versus compact windows and right transpose product.
  // Pure ECMAScript BigInt; runnable with Node.js, no external packages.
  const gcd = (a,b) => b ? gcd(b,a%b) : a;
  let seed = 1253;
  function rnd(n) {
    seed = (Math.imul(seed,1664525)+1013904223)>>>0;
    return seed%n;
  }
  function sample(n,k) {
    const a=[];
    while(a.length<k) {
      const j=rnd(n);
      if(!a.includes(j)) a.push(j);
    }
    return a.sort((a,b)=>a-b);
  }
  const sum=a=>a.reduce((s,x)=>s+x,0n);
  const dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
  const vec=(a,n,k)=>Array.from({length:n},(_,i)=>BigInt(n*Number(a.includes(i))-k));
  function direct(ds,n,k,m) {
    const den=BigInt(n*k*(n-k)),u=ds.map(a=>vec(a,n,k)),o=[];
    for(let t=m==null?1:m+1;t<=ds.length;t++){
      const older=u.slice(m==null?0:t-1-m,t-1),p=u[t-1];
      let a=p,b=p;
      const step=(v,x)=>{
        const z=2n*dot(v,x);
        return v.map((v,i)=>den*v-z*x[i]);
      };
      for(const x of older) a=step(a,x);
      for(const x of [...older].reverse()) b=step(b,x);
      o.push({t,f:a.map((v,i)=>v-b[i]),s:BigInt(n)*den**BigInt(older.length)});
    }
    return o;
  }
  function compact(ds,n,k,m) {
    const K=BigInt(k*(n-k)),P=Array.from({length:m+1},(_,i)=>K**BigInt(i)),o=[];
    const gam=(a,b)=>BigInt(n*a.filter(j=>b.includes(j)).length-k*k);
    for(let t=m+1;t<=ds.length;t++){
      const old=ds.slice(t-1-m,t-1),g=old.map(a=>gam(a,ds[t-1]));
      const L=Array(m).fill(0n),U=Array(m).fill(0n);
      for(let i=0;i<m;i++)
        L[i]=P[i]*g[i]-2n*sum(old.slice(0,i).map((a,l)=>gam(old[i],a)*P[i-1-l]*L[l]));
      for(let i=m-1;i>=0;i--)
        U[i]=P[m-1-i]*g[i]-2n*sum(old.slice(i+1).map((a,l)=>gam(a,old[i])*P[l]*U[i+1+l]));
      const w=L.map((v,i)=>-2n*(P[m-1-i]*v-P[i]*U[i]));
      o.push({t,f:Array.from({length:n},(_,j)=>sum(w.map((v,i)=>
        v*BigInt(n*Number(old[i].includes(j))-k)))),s:BigInt(n)*P[m]});
    }
    return o;
  }
  function transpose(ds,n,k) {
    const d=BigInt(n*k*(n-k)),g=gcd(2n,d),den=d/g,two=2n/g;
    let S=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
    let s=BigInt(n);
    const o=[];
    for(let t=1;t<=ds.length;t++){
      if(t>1){
        const u=vec(ds[t-2],n,k),su=S.map(row=>dot(row,u));
        S=S.map((row,i)=>row.map((v,j)=>den*v-two*su[i]*u[j]));
        s*=den;
      }
      const p=vec(ds[t-1],n,k);
      o.push({t,f:p.map((_,i)=>sum(p.map((x,j)=>(S[j][i]-S[i][j])*x))),s});
    }
    return o;
  }
  function fit(o,ds) {
    const {s,f}=o[o.length-1];
    let G=0n,V=0n;
    for(const a of o.slice(0,-1)){
      const q=s/a.s;
      if(s%a.s) throw Error("scale");
      G+=q*sum(ds[a.t].map(j=>a.f[j]));
      V+=q*q*dot(a.f,a.f);
    }
    return {G,V,s,f};
  }
  const c={cases:0,fields:0,refused:0,neutral:0,nonneutral:0};
  for(const [n,k] of [[35,7],[20,1],[47,7],[5,2]]){
    const T=n>5?104:16;
    const A=Array.from({length:k},(_,i)=>i),B=Array.from({length:k},(_,i)=>n-k+i);
    const C=sample(n,k),D=sample(n,k);
    const histories=[
      Array(T).fill(A),
      [...Array(T-2).fill(A),B,C],
      [...Array(T-3).fill(A),B,C,D],
      Array.from({length:T},(_,i)=>i%2?B:A),
      Array.from({length:T},()=>sample(n,k))
    ];
    for(const ds of histories) for(const m of [2,8,null]){
      const a=direct(ds,n,k,m),b=m===null?transpose(ds,n,k):compact(ds,n,k,m);
      if(a.length!==b.length||a.some((x,i)=>x.t!==b[i].t||
        x.f.some((z,j)=>z*b[i].s!==b[i].f[j]*x.s)))
        throw Error(`field mismatch ${n},${m}`);
      const x=fit(a,ds),y=fit(b,ds);
      if(x.G*y.s!==y.G*x.s||x.V*y.s*y.s!==y.V*x.s*x.s)
        throw Error("fit mismatch");
      c.cases++;
      c.fields+=a.length;
      if(!x.V) c.refused++;
      else if(!x.G||x.f.every(z=>z===0n)) c.neutral++;
      else c.nonneutral++;
    }
  }
  return c;
}
console.log(JSON.stringify(checkE76()));
