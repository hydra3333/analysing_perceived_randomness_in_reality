// E77 v0.1 + comparison review; 17 December 2026. Run node check_e77_review_1262.js.
// Standalone independent transcription (JS double, ordinary sums, Gaussian elimination), not project code.
// Seed1262 LCG; legal invented histories only; no power test or native timing.
function e77check(){
  // Standalone ECMAScript, invented histories only. No project imports.
  // Route 1 scalar recurrence, route 2 full complex matrix and lag sums.
  // Also checks Schur residual against direct residual Gram and joint 4D fit.
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
  const scale=(a,b)=>[a[0]*b,a[1]*b],abs=a=>Math.hypot(...a);
  const div=(a,b)=>{const d=b[0]*b[0]+b[1]*b[1];return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]};
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sum=a=>a.reduce((s,x)=>s+x,0);
  function solve(A,b){
    A=A.map((r,i)=>[...r,b[i]]);const n=b.length;
    for(let i=0;i<n;i++){
      let p=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;
      [A[i],A[p]]=[A[p],A[i]];if(!A[i][i])throw Error("singular");
      const q=A[i][i];A[i]=A[i].map(v=>v/q);
      for(let j=0;j<n;j++)if(j!==i){const q=A[j][i];A[j]=A[j].map((v,l)=>v-q*A[i][l]);}
    }return A.map(r=>r[n]);
  }
  const shape=V=>4*(V[0][0]*V[1][1]-V[0][1]*V[1][0])/(V[0][0]+V[1][1])**2;
  const usable=V=>V[0][0]+V[1][1]>1e-12&&shape(V)>1e-9;
  const ratio=(a,b)=>Math.abs(a-b)/Math.max(1e-12,1e-9*Math.max(Math.abs(a),Math.abs(b)));
  let seed=1262;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
  function draw(n,k){let a=[];while(a.length<k){let j=rand(n);if(!a.includes(j))a.push(j)}return a.sort((a,b)=>a-b)}
  function features(ds,n,k,m,linear,second,toy=false){
    const p=k/n,R=toy?[0,1]:[Math.cos(2*Math.PI*p),Math.sin(2*Math.PI*p)],eta=1/Math.sqrt(m*p*(1-p)),rho=toy?.75:51/52;
    const a1=linear?1-p:toy?.5:Math.tanh(eta*(1-p)),a0=linear?-p:toy?-.25:Math.tanh(-eta*p);
    let z=Array.from({length:n},()=>[0,0]),P=Array.from({length:n},()=>[[1,0],[0,0],[0,0],[1,0]]),F=[],rim=0;
    let kernel=[[1,0]];if(linear&&second)for(let i=1;i<ds.length;i++)kernel.push(scale(mul(kernel[i-1],R),rho));
    for(let t=0;t<=ds.length;t++){
      let W;
      if(linear&&second){
        W=Array.from({length:n},(_,j)=>{let v=[0,0];for(let s=0;s<t;s++)v=add(v,scale(kernel[t-1-s],ds[s].includes(j)?a1:a0));return mul(R,v)});
      }else W=z.map(v=>mul(R,v));
      if(!linear)rim=Math.max(rim,...W.map(abs));
      let mean=[sum(W.map(v=>v[0]))/n,sum(W.map(v=>v[1]))/n];F.push(W.map(v=>[v[0]-mean[0],v[1]-mean[1]]));
      if(t===ds.length)break;
      if(linear&&second)continue;
      for(let j=0;j<n;j++){
        const a=ds[t].includes(j)?a1:a0;
        if(linear)z[j]=add(scale(W[j],rho),[a,0]);
        else if(!second)z[j]=div(add(W[j],[a,0]),add([1,0],scale(W[j],a)));
        else{
          const [u,v,h,l]=P[j],ru=mul(R,u),rv=mul(R,v);
          const Q=[add(ru,scale(h,a)),add(rv,scale(l,a)),add(scale(ru,a),h),add(scale(rv,a),l)];
          P[j]=Q.map(x=>scale(x,1/abs(Q[3])));
          z[j]=div(P[j][1],P[j][3]);
        }
      }
    }return {F,rim};
  }
  function stats(F,ds,c){
    const d=F[0][0].length,G=Array(d).fill(0),V=Array.from({length:d},()=>Array(d).fill(0));
    for(let t=0;t<ds.length;t++){for(let j of ds[t])for(let a=0;a<d;a++)G[a]+=F[t][j][a];for(const f of F[t])for(let a=0;a<d;a++)for(let b=0;b<d;b++)V[a][b]+=c*f[a]*f[b]}
    return {G,V};
  }
  function beyond(M,L,ds,c,direct){
    const F=M.map((row,t)=>row.map((f,j)=>[...f,...L[t][j]])),{G,V}=stats(F,ds,c),LL=V.slice(2).map(r=>r.slice(2)),ML=V.slice(0,2).map(r=>r.slice(2)),MM=V.slice(0,2).map(r=>r.slice(0,2));
    if(!usable(LL))return null;
    const B=ML.map(r=>solve(LL,r)),res=M.map((row,t)=>row.map((f,j)=>f.map((x,i)=>x-dot(B[i],L[t][j]))));
    const g=direct?stats(res,ds,c).G:G.slice(0,2).map((v,i)=>v-dot(B[i],G.slice(2)));
    const v=direct?stats(res,ds,c).V:MM.map((row,i)=>row.map((x,j)=>x-dot(B[i],ML[j])));
    if(!usable(v))return null;
    const beta=solve(v,g),scores=res[ds.length].map(f=>dot(f,beta)),q=dot(g,beta),joint=dot(G,solve(V,G))-dot(G.slice(2),solve(LL,G.slice(2)));
    return {scores,q,joint,shape:shape(v),relTrace:(v[0][0]+v[1][1])/(MM[0][0]+MM[1][1]),g};
  }
  let out={baseCases:0,baseMaxToleranceFraction:0,beyondCases:0,beyondMaxToleranceFraction:0,beyondRefusals:0,minResidualShape:1,minResidualTraceFraction:1,maxQIdentityError:0,maxRimExcess:0};
  let discrepancies=[];
  for(const [n,k,T] of [[35,7,452],[20,1,452],[47,7,239]]){
    const A=Array.from({length:k},(_,i)=>i),B=Array.from({length:k},(_,i)=>n-k+i),C=draw(n,k);
    for(const [label,ds] of [["constant",Array(T).fill(A)],["alternating",Array.from({length:T},(_,i)=>i%2?B:A)],["late switch",[...Array(T-20).fill(A),...Array(20).fill(B)]],["periodic",Array.from({length:T},(_,i)=>i%5===0?A:i%5===1?B:C)],["random",Array.from({length:T},()=>draw(n,k))]]){
      for(const cut of [104,T]){
        const h=ds.slice(0,cut),c=k*(n-k)/(n*(n-1)),fs=[];
        for(const [m,linear] of [[26,false],[52,false],[52,true]]){
          const a=features(h,n,k,m,linear,false),b=features(h,n,k,m,linear,true),x=stats(a.F,h,c),y=stats(b.F,h,c);
          const sa=a.F[cut].map(f=>dot(f,solve(x.V,x.G))),sb=b.F[cut].map(f=>dot(f,solve(y.V,y.G)));
          const err=Math.max(...sa.map((v,j)=>ratio(v,sb[j])));
          out.baseCases++;out.baseMaxToleranceFraction=Math.max(out.baseMaxToleranceFraction,err);
          if(!linear)out.maxRimExcess=Math.max(out.maxRimExcess,a.rim-1,b.rim-1);
          if(err>1)discrepancies.push({n,k,label,cut,m,linear,err});
          fs.push([a.F,b.F]);
        }
        const x=beyond(fs[1][0],fs[2][0],h,c,false),y=beyond(fs[1][1],fs[2][1],h,c,true);
        out.beyondCases++;
        if(!x||!y){out.beyondRefusals++;if(Boolean(x)!==Boolean(y))discrepancies.push({n,label,cut,refusalMismatch:true});continue;}
        const err=Math.max(...x.scores.map((v,j)=>ratio(v,y.scores[j])));
        out.beyondMaxToleranceFraction=Math.max(out.beyondMaxToleranceFraction,err);
        out.minResidualShape=Math.min(out.minResidualShape,x.shape,y.shape);
        out.minResidualTraceFraction=Math.min(out.minResidualTraceFraction,x.relTrace,y.relTrace);
        out.maxQIdentityError=Math.max(out.maxQIdentityError,Math.abs(x.q-x.joint),Math.abs(y.q-y.joint));
        if(err>1)discrepancies.push({n,label,cut,beyond:err});
      }
    }
  }
  // Exhaustive toy: random estimated projection B is not predictable at
  // earlier origins. Equal-weight enumeration under fair independent draws.
  const n=3,k=1,T=6,c=1/3;let mean=[0,0],count=0,refused=0;
  for(let i=0;i<n**T;i++){let q=i,h=[];for(let t=0;t<T;t++){h.push([q%n]);q=Math.floor(q/n);}
    const M=features(h,n,k,52,false,false,true).F,L=features(h,n,k,52,true,false,true).F;
    const r=beyond(M,L,h,c,true);
    if(!r){refused++;continue;}count++;mean=add(mean,r.g);
  }
  return {out,discrepancies,toyFair:{histories:n**T,usable:count,refused,meanG:scale(mean,1/count)},rimExpansionFactorAtRepellingPoint:(1+.693595)/(1-.693595)};
}
console.log(JSON.stringify(e77check(),null,2));
