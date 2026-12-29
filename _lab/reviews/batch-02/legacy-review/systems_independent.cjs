const A=require('node:assert/strict'),test=require('node:test'),path=require('node:path');
const root=process.env.BATCH_ROOT||path.resolve(__dirname,'../../../..');
const close=(a,b,t=1e-9)=>A(Math.abs(a-b)<=t*Math.max(1,Math.abs(b)),`${a} != ${b}`);
test('P29 independent known-root oracle, trace invariants and jump rejection',()=>{
 const M=require(path.join(root,'p29-root-finder','model.js'));
 const oracle=(k,z,r)=>k==='cubic'?(z-r)**3:k==='exp'?Math.exp(z)-Math.exp(r):k==='tangent'?(z-r)**2:z<r?-1:1;
 let checked=0;
 for(const k of ['cubic','exp','tangent','jump'])for(const r of [-2.3,-.7,.13,1.8,3.7])for(const [lo,hi] of [[.1,2],[2,.1],[.7,1.4],[3,3]])for(const method of ['bisect','secant','hybrid']){
  const a=r-lo,b=r+hi,tol=1e-6,z=M.solve(k,r,a,b,method,tol,tol,80);checked++;
  A.equal(z.trace.length,z.evaluations);
  for(const q of z.trace)close(q.fx,oracle(k,q.x,r));
  if(k==='jump'){A.equal(z.truth,null);A.equal(z.error,null);A.notEqual(z.status,'success');}
  if(k!=='jump'&&z.status==='success'){
   close(z.error,Math.abs(z.x-r));A(Math.abs(z.fx)<=tol);
   if(method!=='secant')A(Math.abs(z.x-r)<=tol*1.00001||z.fx===0);
  }
  if(method!=='secant'&&k!=='tangent'){
   let l=a,h=b;
   for(const q of z.trace.slice(2)){
    A(q.x>=l&&q.x<=h,method+' must preserve bracket');
    if(q.step==='保护割线')A(q.x>l+(h-l)*.25&&q.x<h-(h-l)*.25);
    if(q.fx===0)break;
    if(Math.sign(q.fx)===Math.sign(oracle(k,l,r)))l=q.x;else h=q.x;
   }
  }
 }
 A.equal(checked,240);
});
test('P29 explicit failure categories and endpoint root',()=>{
 const M=require(path.join(root,'p29-root-finder','model.js'));
 A.equal(M.solve('tangent',2,1,3,'bisect').status,'failed');
 A.equal(M.solve('cubic',2,2,3,'hybrid').status,'success');
 A.equal(M.solve('cubic',2,1,2,'bisect').x,2);
 A.equal(M.solve('jump',.123,-1,1,'hybrid',1e-8,1e-8,20).status,'failed');
 A.throws(()=>M.solve('exp',0,1,-1,'bisect'));
});
function oracleQueue(jobs,horizon,policy){
 let arr=jobs.map((j,i)=>({...j,i})),done=[],t=0;
 // Deliberately independent scan: no persistent ready queue, integer
 // ratio cross-multiply instead of floating sort; one decision per time slot.
 while(arr.length){
  let ready=arr.filter(j=>j.arrival<=t);
  if(!ready.length){t++;continue}
  const key=(a,b)=>{
   if(policy==='SJF'&&a.service!==b.service)return a.service-b.service;
   if(policy==='HRRN'){
    const ab=(t-a.arrival+a.service)*b.service,ba=(t-b.arrival+b.service)*a.service;
    if(ab!==ba)return ba-ab;
   }
   return a.arrival-b.arrival||a.i-b.i;
  };
  const j=ready.reduce((a,b)=>key(a,b)<=0?a:b);
  arr=arr.filter(x=>x.i!==j.i);
  done.push({...j,start:t,end:t+j.service,wait:t-j.arrival,turn:t+j.service-j.arrival});
  t+=j.service;
 }
 const waits=done.map(x=>x.wait).sort((a,b)=>a-b),median=jobs.map(x=>x.service).sort((a,b)=>a-b)[Math.floor(jobs.length/2)],mean=a=>a.length?a.reduce((s,x)=>s+x,0)/a.length:null;
 const completed=done.filter(x=>x.end<=horizon).length,arrived=jobs.filter(x=>x.arrival<=horizon).length;
 return{trace:done,meanWait:mean(waits),meanTurn:mean(done.map(x=>x.turn)),p95Wait:waits[Math.ceil(.95*waits.length)-1],maxWait:waits.at(-1),shortMeanWait:mean(done.filter(x=>x.service<median).map(x=>x.wait)),longMeanWait:mean(done.filter(x=>x.service>=median).map(x=>x.wait)),completed,arrived,queueEnd:arrived-completed,makespan:t,busy:jobs.reduce((s,j)=>s+j.service,0),wholeThroughput:jobs.length/t,windowThroughput:completed/horizon};
}
function generate(seed,mode,n){
 let s=seed>>>0,rnd=()=>((s=(Math.imul(1664525,s)+1013904223)>>>0)/4294967296),t=0,jobs=[];
 for(let i=0;i<n;i++){
  if(i>0){let u=rnd();t+=mode==='burst'?Math.floor(2*u):mode==='sparse'?4+Math.floor(10*u):Math.floor(7*u);}
  let long=rnd()<.18,service=long?10+Math.floor(12*rnd()):1+Math.floor(5*rnd());
  jobs.push({id:'J'+(i+1),arrival:t,service});
 }
 return jobs;
}
function checkQueue(M,jobs,h,policy){
 let a=M.simulate(jobs,h,policy),b=oracleQueue(jobs,h,policy);
 A.deepEqual(a.trace,b.trace);
 for(const k of ['meanWait','meanTurn','p95Wait','maxWait','shortMeanWait','longMeanWait','completed','arrived','queueEnd','makespan','busy','wholeThroughput','windowThroughput']){
  if(b[k]===null)A.equal(a[k],null,k);else close(a[k],b[k]);
 }
 return b;
}
test('P30 independent hand ties, horizon inclusion and idle periods',()=>{
 const M=require(path.join(root,'p30-queue-lab','model.js'));
 let jobs=[{id:'A',arrival:0,service:7},{id:'B',arrival:3,service:5},{id:'C',arrival:7,service:1},{id:'D',arrival:7,service:1},{id:'E',arrival:60,service:2}];
 for(const policy of ['FCFS','SJF','HRRN'])for(const h of [1,7,8,60,61,100])checkQueue(M,jobs,h,policy);
 A.throws(()=>M.simulate([{id:'a',arrival:0,service:0}],1,'FCFS'));
});
test('P30 360 fixed-seed policy cases independently generated and scheduled',()=>{
 const M=require(path.join(root,'p30-queue-lab','model.js')),seed=27,n=40,h=100;
 const exp=M.experiment(seed,n,h);A.equal(exp.rows.length,360);
 let verified=0;
 for(const r of exp.rows){
  const jobs=generate(r.seed,r.mode,60);
  A.deepEqual(M.generate(r.seed,r.mode,60),jobs);
  const oracle=checkQueue(M,jobs,h,r.policy);
  for(const k of ['meanWait','p95Wait','longMeanWait','maxWait','completed','makespan','wholeThroughput'])close(r[k],oracle[k]);
  verified++;
 }
 A.equal(verified,360);
 for(const s of exp.summary){
  const rows=exp.rows.filter(r=>r.mode===s.mode&&r.policy===s.policy);
  A.equal(rows.length,s.n);
  for(const k of ['meanWait','p95Wait','longMeanWait','completed','makespan'])close(s[k],rows.reduce((v,r)=>v+r[k],0)/rows.length);
 }
});
