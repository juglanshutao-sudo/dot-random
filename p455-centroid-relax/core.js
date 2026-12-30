(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const N=48;
function init(k,seed,n=N){let pool=Array.from({length:n*n},(_,i)=>i),r=[];for(let i=0;i<k;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;let j=i+Math.floor(seed/4294967296*(pool.length-i));[pool[i],pool[j]]=[pool[j],pool[i]];r.push([pool[i]%n+.5,(pool[i]/n|0)+.5])}return r}
function measure(centers,n=N){let counts=centers.map(()=>0),sum=centers.map(()=>[0,0]),labels=[],dist=0;
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){let a=x+.5,b=y+.5,best=Infinity,id=-1;for(let i=0;i<centers.length;i++){let u=a-centers[i][0],v=b-centers[i][1],d=u*u+v*v;if(d<best-1e-10){best=d;id=i}}counts[id]++;sum[id][0]+=a;sum[id][1]+=b;labels.push(id);dist+=best}
 const mean=n*n/centers.length;return {counts,labels,cv:Math.sqrt(counts.reduce((s,x)=>s+(x-mean)**2,0)/counts.length)/mean,mse:dist/(n**4),next:centers.map((p,i)=>counts[i]?sum[i].map(x=>x/counts[i]):p.slice())};
}
function run(k,seed,iterations){if(!Number.isInteger(k)||k<4||k>32||!Number.isInteger(seed)||seed<0||seed>4294967295||!Number.isInteger(iterations)||iterations<0||iterations>12)throw Error('点数 4–32、种子 0–4294967295、迭代 0–12，均为整数。');let c=init(k,seed),r=[];for(let i=0;i<=iterations;i++){let s=measure(c);r.push({centers:c,counts:s.counts,labels:s.labels,cv:s.cv,mse:s.mse});c=s.next}return r}
return {N,init,measure,run};
})
