const assert=require('node:assert/strict'),path=require('node:path');
const base=path.resolve(__dirname,'../../../..');
const name=process.argv[2];
const load=(dir,file)=>require(path.join(base,dir,file));
if(name==='P18'){
 const m=load('p18-tolerance-stack','model.js');
 const mk=(modes)=>modes.map(([sign,tol,orientation],i)=>({name:`x${i}`,sign,nominal:12,tol,orientation}));
 const a=mk([[1,2,1],[-1,2,1]]),b=mk([[1,2,1],[1,2,1]]);
 let n=0;
 for(const [x,rho,sd] of [[a,1,0],[a,.75,Math.sqrt(2/3)],[a,0,Math.sqrt(8/3)],[b,1,Math.sqrt(16/3)],[b,.4,Math.sqrt(11.2/3)]]){
  const p=m.theoretical(x,rho);assert.ok(Math.abs(p.covarianceSD-sd)<1e-11);const z=m.simulate(x,rho,14,50000,-100,100);assert.ok(Math.abs(z.sd-sd)<.06);assert.ok(z.min>=p.center-p.worst-1e-10&&z.max<=p.center+p.worst+1e-10);assert.equal(z.passRate,1);n++;
 }
 assert.equal(m.simulate(a,1,0,100,-1,1).sd,0);
 assert.throws(()=>m.simulate(a,0,1,100,1,-1));console.log(`${n} independent covariance and Monte Carlo cases plus cancellation/bounds passed`);
}else if(name==='P27'){
 const m=load('p27-contrast-lab','model.cjs');
 const rgb=s=>[s.slice(1,3),s.slice(3,5),s.slice(5,7)].map(x=>parseInt(x,16));
 const lum=s=>rgb(s).map(x=>x/255).map(v=>v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0);
 const ratio=(a,b)=>(Math.max(lum(a),lum(b))+.05)/(Math.min(lum(a),lum(b))+.05);
 const hx=n=>'#'+[n&255,(n>>>8)&255,(n>>>16)&255].map(x=>x.toString(16).padStart(2,'0')).join('');
 let s=987654321,n=0,both=0,diff=0;function next(){s=(Math.imul(s,22695477)+1)|0;return s>>>0}
 for(let i=0;i<300;i++){
  const [f,b,t]=[hx(next()),hx(next()),[3,4.5,7][i%3]];const z=m.repair(f,b,t); assert.ok(Math.abs(z.original-ratio(f,b))<1e-10);const feasible=Math.max(ratio('#000000',b),ratio('#ffffff',b))>=t;
  for(const q of [z.hsl,z.blend]){assert.equal(!!q,feasible);if(q){assert.ok(ratio(q.hex,b)>=t);assert.ok(Math.abs(q.ratio-ratio(q.hex,b))<1e-10);if(z.original>=t)assert.equal(q.hex,f)}}
  if(z.hsl&&z.blend&&z.original<t){both++;if(z.hsl.distance>z.blend.distance+1e-9)diff++}n++;
 }console.log(`${n} independent W3C-ratio/feasibility cases; ${both} paired repairs; HSL RGB displacement larger in ${diff} of these`);
}else if(name==='P29'){
 const m=load('p29-root-finder','model.js');let n=0,verified=0;
 for(const k of ['cubic','exp','tangent','jump'])for(const r of [-9.1,-1.125,0.82,9.4])for(const [a,b] of [[r-2,r+.2],[r-.13,r+2],[r+.1,r+3]])for(const method of ['bisect','secant','hybrid']){
  const z=m.solve(k,r,a,b,method,1e-7,1e-7,150); assert.equal(z.evaluations,z.trace.length);if(k==='jump')assert.notEqual(z.status,'success');else if(z.status==='success'){assert.ok(Math.abs(z.fx)<=1e-7||z.fx===0); if(method!=='secant')assert.ok(Math.abs(z.x-r)<=1e-7+1e-13||z.fx===0,JSON.stringify({k,r,method,z})); if(Math.abs(z.x-r)<=1e-6)verified++}n++;
 }console.log(`${n} independent convergence/discontinuity cases; ${verified} known-root cases verified (not all methods guaranteed)`);
}else if(name==='P30'){
 const m=load('p30-queue-lab','model.js');let n=0;
 function reference(jobs,policy){let waiting=jobs.map((j,i)=>({...j,i})),t=0,out=[];while(waiting.length){let ready=waiting.filter(j=>j.arrival<=t);if(!ready.length){t++;continue;}let sort=(a,b)=>{if(policy==='SJF'&&a.service!==b.service)return a.service-b.service;if(policy==='HRRN'){let x=(t-a.arrival+a.service)*b.service,y=(t-b.arrival+b.service)*a.service;if(x!==y)return y-x;}return a.arrival-b.arrival||a.i-b.i};ready.sort(sort);let j=ready[0];waiting=waiting.filter(x=>x.id!==j.id);out.push([j.id,t,t+j.service]);t+=j.service}return out;}
 let s=2026;const next=()=>{s=(Math.imul(s,1103515245)+12345)>>>0;return s;};for(let i=0;i<100;i++){
  const jobs=Array.from({length:7},(_,j)=>({id:'j'+j,arrival:next()%20,service:1+next()%13}));for(const policy of m.policies){const t=m.simulate(jobs,12,policy),r=reference(jobs,policy);assert.deepEqual(t.trace.map(j=>[j.id,j.start,j.end]),r);assert.equal(t.completed,r.filter(j=>j[2]<=12).length);assert.equal(t.queueEnd,jobs.filter(j=>j.arrival<=12).length-t.completed);n++}
 }assert.throws(()=>m.experiment(-1,1,10));assert.throws(()=>m.experiment(1.5,1,10));console.log(`${n} integer time-step scheduling oracles, observation-window counts and seed limits passed`);
}else throw Error('Select P18/P27/P29/P30');
