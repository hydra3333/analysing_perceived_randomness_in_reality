function checkR046(){
 const C=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x};
 const sum=a=>a.reduce((a,b)=>a+b,0n), gcd=(a,b)=>{a=a<0n?-a:a;while(b){const t=a%b;a=b;b=t;}return a;};
 const frac=(a,b)=>{const d=gcd(a,b);return `${a/d}/${b/d}`};
 const asNum=(a,b)=>Number(a)/Number(b);
 const out=[];
 for(const [n,k] of [[35,7],[47,7]]){
  const N=C(n,k), r=Array.from({length:k+1},(_,i)=>i), mass=r.map(i=>C(k,i)*C(n-k,k-i));
  const k1=r.map(i=>BigInt(n*i-k*k)),k2=r.map(i=>BigInt((n-1)*(n-2))*C(i,2)-BigInt((n-1)*(k-1)**2*i)+BigInt(k*(k-1))*C(k,2));
  const dot=(a,b)=>sum(r.map(i=>mass[i]*a[i]*b[i]));
  const ones=r.map(()=>1n);
  if(sum(mass)!==N||dot(k1,ones)!==0n||dot(k2,ones)!==0n||dot(k1,k2)!==0n)throw Error("orthogonality");
  const cases=[...([2,3,4].map(c=>["cut"+c,r.map(i=>BigInt(i>=c))])),["2^r",r.map(i=>2n**BigInt(i))]];
  const shares=cases.map(([label,w])=>{
   const W=dot(w,ones),V=N*dot(w,w)-W*W;
   const coeff=K=>{const a=dot(w,K),b=dot(K,K),num=N*a*a,den=V*b;return {fraction:frac(num,den),share:asNum(num,den),signedCorrelation:Math.sign(Number(a))*Math.sqrt(asNum(num,den))}};
   return {label,d1:coeff(k1),d2:coeff(k2)};
  });
  const lambda=C(n-4,k-2), dim=C(n,2)-BigInt(n);
  const diag=k2[k], scale=BigInt((n-1)*(n-2));
  if(N*diag!==dim*lambda*scale)throw Error("projector trace");
  out.push({n,k,shares,dimensions:[n-1,Number(dim),Number(C(n,3)-C(n,2))],unscaledGramEigenvalue:String(lambda)});
 }
 const n=35,k=7,N=C(n,k),pnum=4n*C(n-4,k-2),cnum=BigInt(k*(n-k)),cden=BigInt(n*(n-1));
 return {barrels:out,toy35:{probabilityNonzero:frac(pnum,N),oracleGainEps1:frac(pnum*cnum,N*cden),oracleGain:asNum(pnum*cnum,N*cden)},fairHitMeanSE348:Math.sqrt(k*(k/n)*(1-k/n)*(n-k)/(n-1)/348)};
}
console.log(JSON.stringify(checkR046(),null,2));
