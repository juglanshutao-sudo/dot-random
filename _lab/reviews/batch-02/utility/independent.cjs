'use strict';
const path=require('node:path'),root=process.argv[2]||path.resolve(__dirname,'../../../..');
const a=require('node:assert/strict'),R=require(path.join(root,'p29-root-finder/model.js')),Q=require(path.join(root,'p30-queue-lab/model.js'));
let cases=0,calls=0,verified=0;
for(let kind of R.kinds)for(let r of [-2.3,-.7,.13,1.8,3.7])for(let [l,h] of [[.1,2],[2,.1],[.7,1.4],[3,3]])for(let method of R.methods){
 let lo=r-l,hi=r+h,z=R.solve(kind,r,lo,hi,method),trace=z.trace;
 a.equal(z.evaluations,trace.length);calls+=trace.length;cases++;
 const f=x=>kind==='cubic'?(x-r)**3:kind==='exp'?Math.exp(x)-Math.exp(r):kind==='tangent'?(x-r)**2:x<r?-1:1;
 for(let p of trace)a.ok(Math.abs(f(p.x)-p.fx)<1e-12*Math.max(1,Math.abs(p.fx)));
 if(method!=='secant'&&Math.sign(f(lo))!==Math.sign(f(hi)))for(const p of trace.slice(2)){
  let width=hi-lo;a.ok(p.x>=lo+.25*width-1e-11&&p.x<=hi-.25*width+1e-11);
  if(p.fx===0)break;
  if(Math.sign(p.fx)===Math.sign(f(lo)))lo=p.x;else hi=p.x;
  a.ok(hi-lo<=.75000001*width+1e-12);
  if(kind!=='jump')a.ok(lo<=r+1e-12&&hi>=r-1e-12);
 }
 if(z.status==='success'){
  a.notEqual(kind,'jump');a.ok(Math.abs(z.x-r)<1e-5);verified++;
 }
 if(kind==='jump')a.notEqual(z.status,'success');
}
console.log('P29 checked',cases,'trace and bracket samples, evaluations',calls,'verified roots',verified);
function oracle(jobs,horizon,policy){
 let indexed=jobs.map((j,i)=>({...j,i})),done=new Set(),trace=[],t=0;
 function better(j,k){
  if(policy==='SJF'&&j.service!==k.service)return j.service<k.service;
  if(policy==='HRRN'){
   let x=BigInt(t-j.arrival+j.service)*BigInt(k.service),y=BigInt(t-k.arrival+k.service)*BigInt(j.service);
   if(x!==y)return x>y
  }
  return j.arrival<k.arrival||(j.arrival===k.arrival&&j.i<k.i)
 }
 while(done.size<jobs.length){
  let eligible=indexed.filter(j=>!done.has(j.i)&&j.arrival<=t);
  if(!eligible.length){t++;continue}let j=eligible.reduce((p,q)=>better(q,p)?q:p),start=t;
  for(let k=0;k<j.service;k++)t++;
  done.add(j.i);trace.push({id:j.id,start,end:t,wait:start-j.arrival});
 }
 let w=trace.map(x=>x.wait).sort((a,b)=>a-b);return{trace,mean:w.reduce((a,b)=>a+b,0)/w.length,p95:w[Math.ceil(.95*w.length)-1],completed:trace.filter(x=>x.end<=horizon).length,makespan:t}
}
let n=0;
for(let mode of ['sparse','mixed','burst'])for(let seed=27;seed<67;seed++)for(let policy of Q.policies){
 let jobs=Q.generate(seed,mode,60),u=Q.simulate(jobs,100,policy),v=oracle(jobs,100,policy);
 a.deepEqual(u.trace.map(({id,start,end,wait})=>({id,start,end,wait})),v.trace);
 a.equal(u.meanWait,v.mean);a.equal(u.p95Wait,v.p95);a.equal(u.completed,v.completed);a.equal(u.makespan,v.makespan);
 a.equal(u.queueEnd,jobs.filter(x=>x.arrival<=100).length-v.completed);n++;
}
console.log('P30 independent tick oracle matched all jobs/times/mean/P95/end window in',n,'full traces');
let jobs=[{id:'A',arrival:0,service:9},{id:'L',arrival:0,service:8},{id:'B',arrival:8,service:2}];
console.log('P30 HRRN explicit aging witness',Q.simulate(jobs,9,'HRRN').trace.map(x=>x.id));
