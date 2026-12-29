"use strict";
const A=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");const root=path.resolve(__dirname,"../../..");const get=n=>require(path.join(root,n));
let m=get("p01-beam-mesh/model.js"),cases=0,maxR=0,maxRmirror=0,maxExact=0,mismatch=0,off=0,better=0;
for(let a of [.19,.37,.63,.81,.5])for(let n of [2,3,4,8,12,16,24,32]){
 let c=m.compare(n,a),f=m.fem(n,a,"consistent"),g=m.fem(n,1-a,"consistent");cases++;
 maxR=Math.max(maxR,Math.abs(f.rea[0]-(1-a)),Math.abs(f.rea[1]-a));
 for(let x of [0,.125,.25,.5,.75,.9,1]){maxRmirror=Math.max(maxRmirror,Math.abs(f.evalAt(x)-g.evalAt(1-x)));let b=1-a,z=x<=a?b*x*(1-b*b-x*x)/6:a*(1-x)*(1-a*a-(1-x)**2)/6;maxExact=Math.max(maxExact,Math.abs(m.exact(x,a)-z));}
 if(Math.abs(c.load-a)>1e-9){off++;if(c.cError<c.sError)better++;}else if(Math.abs(c.cError-c.sError)>1e-7)mismatch++;
}
A.equal(cases,40);A.equal(off,33);A.equal(better,33);A.equal(mismatch,0);A.ok(maxR<1e-9);A.ok(maxRmirror<1e-9);A.ok(maxExact<1e-12);A.ok(Math.abs(m.fem(2,.5,"consistent").evalAt(.5)-1/48)<1e-10);
console.log({slot:"P01",cases,off,better,mismatch,maxR,maxRmirror,maxExact});
m=get("p02-fourbar-branch/model.js");
A.equal(m.pose(100,100,80,90,0,1).kind,"unreachable");A.equal(m.pose(100,100,80,80,0,1).kind,"coincident");
let tested=0;for(let deg=0;deg<361;deg+=7){let p=m.pose(120,40,115,90,deg,1),q=m.pose(120,40,115,90,deg,-1);A.equal(p.kind,q.kind);if(p.B){A.ok(Math.abs(Math.hypot(p.B[0]-p.A[0],p.B[1]-p.A[1])-115)<1e-8);A.ok(Math.abs(Math.hypot(p.B[0]-120,p.B[1])-90)<1e-8);A.ok(p.cross*q.cross<=0);tested++;}}
console.log({slot:"P02",coincidentUnequal:"unreachable",coincidentEqual:"coincident",tested});
m=get("p03-bearing-duty/model.js");
let rows=m.parse("hours,rpm,load_kn\n2,100,2\n1,400,4\n2,0,6"),r=m.life(rows,10,3,10000),N=36000,D=(12000*(2/10)**3+24000*(4/10)**3)/1e6,Peq=Math.cbrt((12000*2**3+24000*4**3)/N);
A.ok(Math.abs(r.P-Peq)<1e-12);A.ok(Math.abs(r.Lhours-5/D)<1e-7);A.ok(Math.abs(m.life(rows,r.Cneeded,3,10000).Lhours-10000)<1e-6);A.equal(r.blocks[2].share,0);console.log({slot:"P03",P:r.P,Lhours:r.Lhours,target:m.life(rows,r.Cneeded,3,10000).Lhours});
m=get("p04-velocity-window/model.js");
let fits=0,worse=0,results={};
for(let f of [1,3,8])for(let s of [0,.05,.15])for(let w of [5,11,31]) {let marks=[];for(let seed=1;seed<=10;seed++){let r=m.demo(f,s,seed),z=m.metrics(m.estimate(r.data,w,2),r.truth,w);if(z.fit<z.central)fits++;if(z.fit>z.central)worse++;marks.push(z)}if((f===1&&s===.15&&w===11)||(f===8&&s===0&&w===31))results[f+","+s+","+w]={base:marks.reduce((a,r)=>a+r.central,0)/10,fit:marks.reduce((a,r)=>a+r.fit,0)/10};}
A.equal(fits,91);A.equal(worse,179);console.log({slot:"P04",fits,worse,results});
let code=fs.readFileSync(path.join(root,"p06-point-atlas/index.html"),"utf8").split("<script>")[1].split("let points=")[0],c=vm.createContext({});vm.runInContext(code,c);let data=c.experiment(100,21,16);let avg={};for(let method of ["uniform","strata","best"])for(let k of ["mean","min","cv","max"]){let r=data.filter(x=>x.method===method);(avg[method]??={})[k]=r.reduce((s,r)=>s+r[k],0)/r.length;}let v=c.assess([[0,0],[1,0]],1);A.equal(v.mean,1);A.equal(v.cv,0);A.ok(Math.abs(v.max-Math.sqrt(.5))<1e-12);A.equal(data.length,48);A.ok(avg.best.min>avg.uniform.min&&avg.best.cv<avg.uniform.cv&&avg.best.max<avg.uniform.max);console.log({slot:"P06",avg});
m=get("p10-path-harbor/model.cjs");let q=m.experiment(120,42);A.equal(q.opt,1003);A.equal(q.baseline,1818);A.equal(q.invalid,0);A.equal(q.cycles,94);function countCycles(mapping){let next=new Map(mapping.filter(([a,b])=>a!==b)),seen=new Set(),cy=0;for(let a of next.keys()){if(seen.has(a))continue;let chain=new Set;while(next.has(a)&&!seen.has(a)){if(chain.has(a)){cy++;break}chain.add(a);a=next.get(a);}for(let x of chain)seen.add(x)}return cy;}
for(let a=0;a<100;a++){let names=Array.from({length:5},(_,i)=>"f"+i),t=names.map((_,i)=>names[(i+a)%5]);if(a%4===0)t[2]="free";let mapping=names.map((n,i)=>[n,t[i]]),p=m.plan(mapping);A.equal(p.ops.length,mapping.filter(([x,y])=>x!==y).length+countCycles(mapping));A.ok(m.verify(mapping,p.ops));}
console.log({slot:"P10",optimized:q.opt,baseline:q.baseline,cycles:q.cycles,invalid:q.invalid});
